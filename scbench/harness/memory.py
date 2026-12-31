"""Memory-method plug-ins applied to the LLM player's context (book / rules / history).

Interface
---------
A memory method receives the *context parts* that would be placed in the
prompt, as an ordered dict of named text segments, e.g.

    {"rules": ..., "book": ..., "history": ..., "state": ..., "moves": ...}

and returns a (possibly) transformed dict. Text-level methods (prompt
compression, truncation, retrieval) implement `apply`. Methods that act on the
model's KV cache (H2O, SnapKV, StreamingLLM ...) cannot be expressed as text
transformations; they set `requires_local_model = True` and implement
`wrap_model(model)` instead. Those are Phase 2 and only work with a local
HF-transformers provider.

Which segments a method may touch is controlled by `targets` (default: the
book only), so the experiment can isolate "memory pressure on the strategy
book" from pressure on the rules or the game history.

Same compression level (31 Dec 2026): the budget-style methods (`budget`, `llmlingua2`, `llm_summary`; class
JointBudget) share one sizing rule: `ratio` = the share of the targeted parts' tokens that is kept, counted in
the TESTED model's tokenizer (the LLM player calls `bind`; scbench/harness/tokens.py). With targets = every
compressible part (rules, book, library, past_games, history, notes) this is the same quantity as a KV press's
keep fraction (1 - compression_ratio). The LLM player logs the achieved ratio over the whole compressible
context for every move (`compression` in moves.jsonl). LLMLingua-2 and the LLM summary are required
comparison baselines for every compression or KV-eviction method, at the same level (lead, 31 Dec 2026).

Register new methods with @register("name").
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Callable, Dict, List, Optional

REGISTRY: Dict[str, Callable] = {}


def register(name):
    def deco(cls):
        REGISTRY[name] = cls
        return cls
    return deco


class MemoryMethod:
    requires_local_model = False
    # model tokens a method spends itself (e.g. the LLM summary's own calls); the LLM player reports the
    # increase per move, so tokens-to-threshold in scbench/learning.py includes the method's overhead
    spent_in_tokens = 0
    spent_out_tokens = 0

    def __init__(self, targets: List[str] = ("book",), **kw):
        self.targets = list(targets)
        self.kw = kw
        self.count = _approx_tokens           # tested model's token counter; set by bind()
        self.tokenizer_name = "approx"
        self.llm_cfg = None                   # tested model's LLM config; set by bind()
        self.last_stats: dict = {}

    def bind(self, tokenizer: Optional[str] = None, llm_cfg: Optional[dict] = None):
        """Called by the LLM player: count tokens with the tested model's tokenizer (``tokens.py``), so that
        ratios and budgets mean the same thing for every method; `llm_cfg` is the tested model's config."""
        from scbench.harness.tokens import token_counter
        name = self.kw.get("tokenizer") or tokenizer or "approx"
        self.tokenizer_name = name
        self.count = _approx_tokens if name == "approx" else token_counter(name)
        self.llm_cfg = llm_cfg
        return self

    def apply(self, parts: Dict[str, str]) -> Dict[str, str]:
        out = dict(parts)
        for t in self.targets:
            if t in out and out[t]:
                out[t] = self.transform(out[t], t)
        return out

    def transform(self, text: str, segment: str) -> str:
        return text

    def describe(self) -> str:
        return f"{type(self).__name__}({self.kw}, targets={self.targets})"


@register("identity")
class Identity(MemoryMethod):
    """No-op baseline."""


def _approx_tokens(text: str) -> int:
    return max(1, len(text) // 4)


@register("truncate")
class Truncate(MemoryMethod):
    """Keep a fraction (or fixed token budget) of the segment.

    mode = "head"   keep the beginning   (what naive context limits do)
           "tail"   keep the end         (StreamingLLM-like recency without sinks)
           "sink"   keep first `sink_tokens` + most recent rest (StreamingLLM-like)
    ratio = fraction of approximate tokens to keep (ignored if max_tokens set)
    """

    def transform(self, text, segment):
        ratio = float(self.kw.get("ratio", 0.5))
        max_tokens = self.kw.get("max_tokens")
        mode = self.kw.get("mode", "head")
        total = _approx_tokens(text)
        keep = int(max_tokens) if max_tokens else int(total * ratio)
        if keep >= total:
            return text
        keep_chars = keep * 4
        if mode == "head":
            cut = text[:keep_chars]
            return cut[: cut.rfind("\n")] if "\n" in cut else cut
        if mode == "tail":
            cut = text[-keep_chars:]
            return cut[cut.find("\n") + 1:] if "\n" in cut else cut
        if mode == "sink":
            sink = int(self.kw.get("sink_tokens", 64)) * 4
            rest = max(0, keep_chars - sink)
            return text[:sink] + "\n[...]\n" + (text[-rest:] if rest else "")
        raise ValueError(mode)


@register("drop_sections")
class DropSections(MemoryMethod):
    """Drop markdown sections of the book whose heading matches any of `drop`
    (useful for ablations: e.g. remove 'Common mistakes')."""

    def transform(self, text, segment):
        drop = [d.lower() for d in self.kw.get("drop", [])]
        out, skipping = [], False
        for line in text.splitlines():
            if line.startswith("#"):
                skipping = any(d in line.lower() for d in drop)
            if not skipping:
                out.append(line)
        return "\n".join(out)


class JointBudget(MemoryMethod):
    """Shared sizing for the budget-style methods (budget, llmlingua2, llm_summary), so that they compress
    to the SAME level when given the same settings.

    The combined size of `targets`, in tokens of the tested model's tokenizer (see ``bind``), is reduced to
    `max_tokens` (absolute) or `ratio` (keep fraction of their current size). `policies: {part: policy}`
    sets a policy per part; `keep` = never compressed but counted in the total, so its share of the cut goes
    to the other parts. The other parts get the remaining budget in proportion to their size and are passed
    to ``compress_part(text, part, budget_tokens, policy)``. ``last_stats`` records, per part, tokens before
    and after, the target and the achieved keep ratio over the targets.
    """

    default_policy = "compress"

    def apply(self, parts):
        out = dict(parts)
        tg = [t for t in self.targets if out.get(t)]
        size = {t: self.count(out[t]) for t in tg}
        total = sum(size.values())
        self.last_stats = {"method": type(self).__name__, "tokenizer": self.tokenizer_name,
                           "target_ratio": self.kw.get("ratio") if self.kw.get("max_tokens") is None else None,
                           "max_tokens": self.kw.get("max_tokens"), "before": total, "after": total, "parts": {}}
        if not tg or total == 0:
            return out
        if self.kw.get("max_tokens") is not None:
            budget = int(self.kw["max_tokens"])
        else:
            budget = int(total * float(self.kw.get("ratio", 0.5)))
        self.last_stats["budget"] = budget
        if budget < total:
            policy = self.kw.get("policy", self.default_policy)
            pols = {t: (self.kw.get("policies") or {}).get(t, policy) for t in tg}
            kept = sum(size[t] for t in tg if pols[t] == "keep")
            cut = [t for t in tg if pols[t] != "keep"]
            rest_total = total - kept
            rest_budget = max(0, budget - kept)
            for t in cut:
                share = max(1, int(rest_budget * size[t] / rest_total))
                out[t] = self.compress_part(out[t], t, share, pols[t])
        after = {t: (self.count(out[t]) if out[t] != parts[t] else size[t]) for t in tg}
        self.last_stats.update({"after": sum(after.values()),
                                "parts": {t: [size[t], after[t]] for t in tg},
                                "achieved_ratio": round(sum(after.values()) / total, 4)})
        return out

    def compress_part(self, text, part, budget_tokens, policy):
        raise NotImplementedError


@register("budget")
class Budget(JointBudget):
    """Fixed memory budget across several context parts (context setup A, 15 Dec 2026).

    Sizing as in JointBudget (ratio / max_tokens over `targets`, in the tested model's tokens; `keep`).
    Line-level, so the text stays readable. Policies:
      recent  keep the most recent lines (drop oldest first)          -- recency / sliding window
      sink    keep the first `sink_lines` lines + the most recent     -- StreamingLLM-like
      head    keep the earliest lines                                  -- naive truncation
      spread  keep evenly spaced lines                                 -- for reference texts
      games   keep evenly spaced whole sections ("### " headings, e.g. the games of the library, setup D);
              text before the first section is always kept
      keep    never cut this part, but count it in the total: its share of the cut goes to the others
    `policies: {part: policy}` overrides the policy for single parts. Recency makes sense for the
    history but not for a book: `recent` on a book always deletes its core principles and openings
    and keeps the endgame section. Use e.g. policies: {rules: spread, book: spread}.

    Comparing with KV presses: a press compresses EVERYTHING before the current decision (system
    text, rules, book, history, notes). A text condition with the same keep ratio is only
    comparable if targets = [rules, book, history, notes] (+ library, past_games when present).
    Parts are cut in proportion to their size; a cut part gets a "[... N lines omitted ...]" marker.
    """

    default_policy = "recent"

    def compress_part(self, text, part, budget_tokens, policy):
        # the cutters work in characters/4; convert the budget (tested-model tokens) with this part's own
        # characters-per-token, so the result is close to `budget_tokens` real tokens
        n = self.count(text)
        share = max(1, int(budget_tokens * _approx_tokens(text) / n)) if n else budget_tokens
        if policy == "games":
            return _cut_sections(text, share)
        return _cut_lines(text, share, policy, int(self.kw.get("sink_lines", 3)))



def _cut_sections(text, keep_tokens):
    """Keep the preamble and the largest number of evenly spaced whole '### ' sections that fits."""
    chunks = text.split("\n### ")
    pre, secs = chunks[0], ["### " + c for c in chunks[1:]]
    if pre.startswith("### "):
        pre, secs = "", [pre] + secs
    if _approx_tokens(text) <= keep_tokens or not secs:
        return text
    room = keep_tokens - _approx_tokens(pre)
    idx = []
    for k in range(len(secs), 0, -1):
        idx = [int((i + 0.5) * len(secs) / k) for i in range(k)]
        if sum(len(secs[i]) + 1 for i in idx) / 4 <= room:
            break
    else:
        idx = []
    body = [secs[i] for i in idx]
    note = f"[... {len(secs) - len(idx)} of {len(secs)} sections omitted ...]"
    return "\n".join(([pre] if pre else []) + [note] + body)


def _line_tokens(line):
    """Unrounded, newline included: rounding each line down let budgets keep ~10% too much."""
    return (len(line) + 1) / 4


def _cut_lines(text, keep_tokens, policy, sink_lines=3):
    lines = text.splitlines()
    if _approx_tokens(text) <= keep_tokens:
        return text
    kept, used = [], 0
    if policy not in ("recent", "sink", "head", "spread"):
        raise ValueError(f"unknown budget policy {policy!r}")
    if policy == "spread":
        # largest number of evenly spaced lines that fits
        idx = []
        for k in range(len(lines), 0, -1):
            idx = [int((i + 0.5) * len(lines) / k) for i in range(k)]
            if sum(_line_tokens(lines[i]) for i in idx) <= keep_tokens:
                break
        else:
            idx = []
        return "\n".join([lines[i] for i in idx] + [f"[... {len(lines) - len(idx)} lines omitted throughout ...]"])
    if policy == "head":
        for ln in lines:
            if used + _line_tokens(ln) > keep_tokens:
                break
            kept.append(ln); used += _line_tokens(ln)
        omitted = len(lines) - len(kept)
        return "\n".join(kept + [f"[... {omitted} later lines omitted ...]"])
    head = lines[:sink_lines] if policy == "sink" else []
    used = sum(_line_tokens(ln) for ln in head)
    tail = []
    for ln in reversed(lines[len(head):]):
        if used + _line_tokens(ln) > keep_tokens:
            break
        tail.append(ln); used += _line_tokens(ln)
    tail.reverse()
    omitted = len(lines) - len(head) - len(tail)
    return "\n".join(head + [f"[... {omitted} earlier lines omitted ...]"] + tail)


def _trim_to(text, n, count):
    """Keep whole lines from the start until `n` tokens (last resort when a method overshoots its budget)."""
    if count(text) <= n:
        return text
    mark = "\n[... cut to the token budget ...]"
    room = n - count(mark)
    kept, used = [], 0
    for ln in text.splitlines():
        c = count(ln) + 1
        if used + c > room:
            break
        kept.append(ln); used += c
    return "\n".join(kept) + mark


def _cache_path(cache_dir, payload):
    key = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return Path(cache_dir) / "memory" / key[:2] / f"{key}.json"


def _text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ------------------------------------------------------------------------------------------------ LLMLingua-2

_LINGUA = {}   # (model, device) -> PromptCompressor, loaded once per process


class _MemoForward:
    """Wraps the LLMLingua-2 token classifier: a batch already seen (same chunks) is not computed again. The
    search for the rate that hits a token budget then costs one forward pass; only llmlingua's cheap word
    selection is repeated."""

    def __init__(self, model, size=512):
        from collections import OrderedDict
        self._m, self._memo, self._size = model, OrderedDict(), size

    def __call__(self, input_ids=None, attention_mask=None, **kw):
        from types import SimpleNamespace
        k = hashlib.sha1(str(tuple(input_ids.shape)).encode() + input_ids.cpu().numpy().tobytes()
                         + attention_mask.cpu().numpy().tobytes()).hexdigest()
        if k in self._memo:
            self._memo.move_to_end(k)
        else:
            self._memo[k] = self._m(input_ids=input_ids, attention_mask=attention_mask, **kw).logits.detach()
            if len(self._memo) > self._size:
                self._memo.popitem(last=False)
        return SimpleNamespace(loss=None, logits=self._memo[k])

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)
        return getattr(self._m, name)


def _lingua_device(device):
    if device in (None, "auto"):
        import torch
        return "cuda" if torch.cuda.is_available() else "cpu"
    return device


def _get_lingua(model, device, batch_size=50):
    key = (model, device)
    if key not in _LINGUA:
        from llmlingua import PromptCompressor
        pc = PromptCompressor(model_name=model, use_llmlingua2=True, device_map=device,
                              llmlingua2_config={"max_batch_size": int(batch_size)})
        pc.model = _MemoForward(pc.model)
        _LINGUA[key] = pc
    return _LINGUA[key]


@register("llmlingua2")
class LLMLingua2(JointBudget):
    """LLMLingua-2 (Pan et al. 2024; Microsoft's `llmlingua` package): a small token classifier marks which
    words to keep; required baseline for every compression method (lead, 31 Dec 2026).

    Sizing exactly as `budget` (JointBudget: `ratio` / `max_tokens` over `targets` in the tested model's
    tokens, `policies: {part: keep}` for parts never compressed). LLMLingua-2 takes a `rate` in its own
    (GPT-3.5) tokens and applies it per 512-token chunk; we search the rate (secant steps inside a bracket,
    at most `max_iter` passes, forward pass computed once) until the part has at most its budget in the
    tested model's tokens and at least (1 - `tolerance`) of it.

    Options: model (default microsoft/llmlingua-2-xlm-roberta-large-meetingbank; the small
    microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank for CPU tests), device (auto | cpu | cuda |
    cuda:1 ...), force_tokens (default ["\\n"]: line structure kept), drop_consecutive (default true),
    chunk_end_tokens (default [".", "\\n"]), batch_size (50), tolerance (0.03), max_iter (10), cache_dir
    (default: the tested model's LLM cache dir). Long inputs: llmlingua splits every part into 512-token chunks
    itself (checked up to 128k tokens, docs/v0.2/logs/baselines.md). Deterministic (greedy selection, model in
    eval mode); results are cached on disk under <cache_dir>/memory/, keyed by the text, the budget, the
    settings, the tokenizer and the device type (cpu / cuda numerics may differ in the last digit).
    """

    DEFAULT_MODEL = "microsoft/llmlingua-2-xlm-roberta-large-meetingbank"

    def _settings(self):
        kw = self.kw
        return {"model": kw.get("model", self.DEFAULT_MODEL),
                "force_tokens": list(kw.get("force_tokens", ["\n"])),
                "drop_consecutive": bool(kw.get("drop_consecutive", True)),
                "chunk_end_tokens": list(kw.get("chunk_end_tokens", [".", "\n"])),
                "tolerance": float(kw.get("tolerance", 0.03)), "max_iter": int(kw.get("max_iter", 10))}

    def _cache_dir(self):
        return self.kw.get("cache_dir") or (self.llm_cfg or {}).get("cache_dir") or "data/llm_cache"

    def compress_part(self, text, part, budget_tokens, policy):
        n0 = self.count(text)
        if n0 <= budget_tokens:
            return text
        st = self._settings()
        device = _lingua_device(self.kw.get("device", "auto"))
        path = _cache_path(self._cache_dir(), ["llmlingua2", st, device.split(":")[0], self.tokenizer_name,
                                               int(budget_tokens), _text_hash(text)])
        if path.exists():
            d = json.loads(path.read_text(encoding="utf-8"))
            self.last_stats.setdefault("lingua", {})[part] = {"rate": d.get("rate"), "passes": d.get("passes"),
                                                             "fallback_trim": d.get("fallback_trim"),
                                                             "cached_from_disk": True}
            return d["text"]
        pc = _get_lingua(st["model"], device, self.kw.get("batch_size", 50))

        def run(rate):
            r = pc.compress_prompt(text, rate=float(rate), force_tokens=st["force_tokens"],
                                   drop_consecutive=st["drop_consecutive"], chunk_end_tokens=st["chunk_end_tokens"])
            out = r["compressed_prompt"]
            return out, self.count(out)

        lo, hi = 0.0, 1.0
        rate = min(0.98, max(0.02, budget_tokens / n0))
        best, passes = None, 0
        for passes in range(1, st["max_iter"] + 1):
            out, n = run(rate)
            if n <= budget_tokens:
                lo = rate
                if best is None or n > best[1]:
                    best = (out, n, rate)
                if n >= budget_tokens * (1 - st["tolerance"]):
                    break
            else:
                hi = rate
            nxt = rate * budget_tokens / max(1, n)
            if not lo < nxt < hi:
                nxt = (lo + hi) / 2
            if abs(nxt - rate) < 1e-4:
                break
            rate = nxt
        fallback = best is None
        if fallback:                              # even the smallest rate tried is over budget: cut its end
            out, n = run(max(0.01, lo or 0.01))
            best = (_trim_to(out, budget_tokens, self.count), None, max(0.01, lo or 0.01))
        res = {"text": best[0], "rate": round(best[2], 5), "passes": passes, "fallback_trim": fallback,
               "budget": int(budget_tokens), "tokens_before": n0}
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(res), encoding="utf-8")
        self.last_stats.setdefault("lingua", {})[part] = {"rate": res["rate"], "passes": passes,
                                                         "fallback_trim": fallback, "cached_from_disk": False}
        return best[0]


# ------------------------------------------------------------------------------------------------ LLM summary

SEGMENT_NAMES = {"rules": "rules of the game", "book": "strategy book for the game",
                 "library": "library of annotated example games of the game",
                 "history": "record of everything this player has observed so far in the current game",
                 "notes": "player's own notes from earlier moves of the current game",
                 "past_games": "records of the earlier games of this match against the same opponent"}
GROWING_PARTS = ("history", "notes", "past_games")


def _split_chunks(text, size, count):
    """Chunks of at most ~`size` tokens: whole '### ' sections (e.g. library games) packed together, a longer
    section split at line boundaries. Joining the chunks with '\\n' gives the text back."""
    secs = text.split("\n### ")
    secs = [secs[0]] + ["### " + s for s in secs[1:]]
    units = []
    for s in secs:
        if count(s) <= size:
            units.append(s)
        else:
            units.extend(s.split("\n"))
    chunks, cur, used = [], [], 0
    for u in units:
        c = count(u) + 1
        if cur and used + c > size:
            chunks.append("\n".join(cur)); cur, used = [], 0
        cur.append(u); used += c
    if cur:
        chunks.append("\n".join(cur))
    return chunks


@register("llm_summary")
class LLMSummary(JointBudget):
    """Abstractive compression by an LLM; required baseline for every compression method (lead, 31 Dec 2026).

    Sizing exactly as `budget` / `llmlingua2` (JointBudget: `ratio` / `max_tokens` over `targets` in the
    tested model's tokens, `policies: {part: keep}`). Each compressed part is rewritten by an LLM to at most
    its budget:
      * summariser: `llm` (any LLM config), default = the tested model's own config without its kv_press
        (so the hf provider runs Qwen2.5-7B for the summary when Qwen2.5-7B is tested);
      * long inputs: the part is cut into chunks (whole '### ' sections where possible) small enough that no
        call has to write more than `max_chunk_output` tokens (default 1000) or read more than `chunk_tokens`
        (default 6000); each chunk gets its share of the budget (map); if the joined summaries are still
        more than 10% over budget they are summarised again (reduce, at most 2 levels);
      * budget: requested lengths are in the tested model's tokens (prompt also gives characters); one retry
        if an answer is >15% too long, then whole lines are cut from the end. LLMs usually write LESS than
        asked, so the achieved ratio can be below the target; it is reported per move;
      * reuse: a part's summary is reused while it plus the new text appended since (verbatim) still fits
        the budget; for growing parts (history, notes, past_games) the summary is written to
        (1 - `headroom`) of the budget (default 0.2) so that it is not rewritten every move; budgets are
        rounded down to steps of `budget_step` (default 5%) of the part so prompts repeat across games;
      * cache: every call goes through the LLM client (disk cache, spend ledger), seed 0.
    """

    PROMPT = ("You are compressing part of the context of a player in a two-player board game with hidden "
              "information, so that it fits a memory budget. Below is the {segment}.\n\n{text}\n\n{marker}\n"
              "Rewrite the {segment} above in at most {n} tokens (about {chars} characters). Keep every concrete "
              "fact a player may need later (who did what and when, values or cards seen even once, commitments, "
              "results, the key lessons); drop repetition and filler. Output only the compressed text.")
    SHORTEN = "That is {m} tokens; the limit is {n} tokens (about {chars} characters). Shorten it. Output only the text."
    HEADER = "[summary of this part, written by a language model]\n"

    def __init__(self, targets=("history",), **kw):
        super().__init__(targets, **kw)
        self._client = None
        self._state = {}     # part -> {"src": text summarised, "summary": str, "tokens": int}
        self._calls = {}

    @property
    def client(self):
        if self._client is None:
            from scbench.llm.client import client_from_dict
            cfg = self.kw.get("llm")
            if cfg is None:
                if self.llm_cfg is None:
                    raise ValueError("llm_summary needs an `llm` config or a tested model (bind)")
                cfg = {k: v for k, v in self.llm_cfg.items() if k != "kv_press"}
            self._client = client_from_dict(cfg)
        return self._client

    def apply(self, parts):
        self._calls = {"calls": 0, "cached": 0, "in_tokens": 0, "out_tokens": 0}
        out = super().apply(parts)
        self.last_stats["summary_calls"] = dict(self._calls)
        return out

    def compress_part(self, text, part, budget_tokens, policy):
        n = int(budget_tokens)
        st = self._state.get(part)
        if st and text.startswith(st["src"]):
            tail = text[len(st["src"]):].lstrip("\n")
            if st["tokens"] + self.count(tail) + 1 <= n:
                return st["summary"] + ("\n" + tail if tail else "")
        total = self.count(text)
        headroom = float(self.kw.get("headroom", 0.2 if part in GROWING_PARTS else 0.0))
        target = max(1, int(n * (1 - headroom)) - self.count(self.HEADER))
        step = max(64, int(float(self.kw.get("budget_step", 0.05)) * total))
        if target > step:
            target = target // step * step
        summ = self.HEADER + self._summarise(text, part, target).strip()
        summ = _trim_to(summ, n, self.count)
        self._state[part] = {"src": text, "summary": summ, "tokens": self.count(summ)}
        return summ

    def _summarise(self, text, part, target, depth=0):
        total = self.count(text)
        max_out = int(self.kw.get("max_chunk_output", 1000))
        size = max(256, min(int(self.kw.get("chunk_tokens", 6000)), int(max_out * total / max(1, target))))
        chunks = _split_chunks(text, size, self.count) if total > size else [text]
        if len(chunks) == 1:
            return self._call(text, part, target)
        outs = [self._call(c, part, max(16, int(target * self.count(c) / total))) for c in chunks]
        joined = "\n".join(o.strip() for o in outs)
        if self.count(joined) > target * 1.1 and depth < 2:
            return self._summarise(joined, part, target, depth + 1)
        return joined

    def _call(self, text, part, n):
        from scbench.llm.client import QUESTION_MARKER
        cpt = len(text) / max(1, self.count(text))
        fmt = {"segment": SEGMENT_NAMES.get(part, part), "n": n, "chars": int(n * cpt)}
        msgs = [{"role": "user", "content": self.PROMPT.format(text=text, marker=QUESTION_MARKER, **fmt)}]
        mx = int(n * 1.25) + 32
        r = self._complete(msgs, mx)
        out = r.text.strip()
        m = self.count(out)
        if m > n * 1.15 and int(self.kw.get("retries", 1)) > 0:
            msgs += [{"role": "assistant", "content": out}, {"role": "user", "content": self.SHORTEN.format(m=m, **fmt)}]
            out2 = self._complete(msgs, mx).text.strip()
            if out2 and self.count(out2) < m:
                out = out2
        return out

    def _complete(self, msgs, max_tokens):
        r = self.client.complete(msgs, tag="memory:llm_summary", max_tokens=max_tokens, seed=0)
        self._calls["calls"] += 1
        self._calls["cached"] += int(r.cached)
        self._calls["in_tokens"] += r.input_tokens
        self._calls["out_tokens"] += r.output_tokens
        self.spent_in_tokens += r.input_tokens      # cumulative, read by the player (memory_in/out_tokens)
        self.spent_out_tokens += r.output_tokens
        return r



# Compressible context: everything placed before the current decision (QUESTION_MARKER) in the prompt. A KV
# press compresses all of it; the state and the legal moves come after the marker and are never compressed.
COMPRESSIBLE = ("rules", "book", "past_games", "library", "history", "notes")


@register("at_level")
class AtLevel(MemoryMethod):
    """Run a text method at a stated compression LEVEL of the whole compressible context (learning track,
    31 Dec 2026), so that text methods and KV presses are compared at the same level.

        memory: {name: at_level, level: 0.5, inner: {name: llm_summary, targets: [past_games], llm: {...}}}

    `level` = share of the compressible context (COMPRESSIBLE parts, i.e. what a KV press with
    compression_ratio 1 - level would see) that is kept. The inner method compresses only its targets (e.g.
    the carried game records); the other parts stay whole, so the inner method's ratio is set at every move to

        ratio = (level * (targets + others) - others) / targets        (clipped to [0.02, 1])

    which keeps `level` of the total. The inner method must accept `ratio` (budget, truncate, llm_summary,
    and the LLMLingua-2 method, by the shared convention). If even ratio 0.02 cannot reach the level, the
    move is compressed as far as that allows (logged as context_tokens_after_memory)."""

    def __init__(self, targets=None, **kw):
        super().__init__(targets or [], **kw)
        self.level = float(kw.get("level", 0.5))
        self.inner = make_memory(kw["inner"])

    @property
    def spent_in_tokens(self):
        return self.inner.spent_in_tokens

    @property
    def spent_out_tokens(self):
        return self.inner.spent_out_tokens

    def inner_ratio(self, parts: Dict[str, str]) -> float:
        tg = set(self.inner.targets)
        t = sum(_approx_tokens(parts[k]) for k in COMPRESSIBLE if parts.get(k) and k in tg)
        o = sum(_approx_tokens(parts[k]) for k in COMPRESSIBLE if parts.get(k) and k not in tg)
        if t == 0:
            return 1.0
        return min(1.0, max(0.02, (self.level * (t + o) - o) / t))

    def apply(self, parts):
        r = self.inner_ratio(parts)
        if r >= 1.0:
            return dict(parts)
        self.inner.kw["ratio"] = r
        self.inner.kw.pop("max_tokens", None)
        return self.inner.apply(parts)


# Methods built on other branches; referenced by name in configs before they are merged (none at present).
PENDING: dict = {}


def make_memory(spec) -> MemoryMethod:
    """spec: "identity" | {"name": "truncate", "ratio": 0.3, "targets": ["book"]}"""
    if spec is None:
        return Identity()
    name = spec if isinstance(spec, str) else spec.get("name")
    if name not in REGISTRY:
        hint = PENDING.get(name, "")
        raise KeyError(f"memory method {name!r} is not registered. {hint}".strip())
    if isinstance(spec, str):
        return REGISTRY[spec]()
    spec = dict(spec)
    spec.pop("name")
    return REGISTRY[name](**spec)
