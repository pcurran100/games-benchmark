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

Register new methods with @register("name").
"""

from __future__ import annotations

from typing import Callable, Dict, List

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


@register("budget")
class Budget(MemoryMethod):
    """Fixed memory budget across several context parts (context setup A, 15 Dec 2026).

    The combined size of `targets` is cut to `max_tokens` (absolute) or `ratio` (fraction of their
    current size). Line-level, so the text stays readable. Policies:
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
    comparable if targets = [rules, book, history, notes].
    Parts are cut in proportion to their size; a cut part gets a "[... N lines omitted ...]" marker.
    """

    def apply(self, parts):
        out = dict(parts)
        tg = [t for t in self.targets if out.get(t)]
        total = sum(_approx_tokens(out[t]) for t in tg)
        if not tg or total == 0:
            return out
        if self.kw.get("max_tokens") is not None:
            budget = int(self.kw["max_tokens"])
        else:
            budget = int(total * float(self.kw.get("ratio", 0.5)))
        if budget >= total:
            return out
        policy = self.kw.get("policy", "recent")
        pols = {t: (self.kw.get("policies") or {}).get(t, policy) for t in tg}
        kept = sum(_approx_tokens(out[t]) for t in tg if pols[t] == "keep")
        cut = [t for t in tg if pols[t] != "keep"]
        rest_total = total - kept
        rest_budget = max(0, budget - kept)
        for t in cut:
            share = max(1, int(rest_budget * _approx_tokens(out[t]) / rest_total))
            if pols[t] == "games":
                out[t] = _cut_sections(out[t], share)
            else:
                out[t] = _cut_lines(out[t], share, pols[t], int(self.kw.get("sink_lines", 3)))
        return out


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


@register("llm_summary")
class LLMSummary(MemoryMethod):
    """Abstractive prompt compression: an LLM rewrites each target part into at most `max_tokens`
    (or `ratio` of its size), keeping facts that matter for later decisions. Uses the configured
    LLM client (cached on disk, counted in the spend ledger). Re-summarises only when the part has
    grown by `refresh_tokens` since the last summary (summary + new lines in between)."""

    PROMPT = ("Compress the following {segment} of a board game into at most {n} tokens. Keep every "
              "concrete fact a player may need later (who did what, values seen once, cards played, "
              "commitments), drop repetition and filler. Output only the compressed text.\n\n{text}")

    def __init__(self, targets=("history",), **kw):
        super().__init__(targets, **kw)
        from scbench.llm.client import client_from_dict
        self.client = client_from_dict(kw.get("llm"))
        self._cache = {}  # segment -> (source_len, summary)

    def transform(self, text, segment):
        n = int(self.kw["max_tokens"]) if self.kw.get("max_tokens") else int(_approx_tokens(text) * float(self.kw.get("ratio", 0.3)))
        if _approx_tokens(text) <= n:
            return text
        src_len, summ = self._cache.get(segment, (0, ""))
        refresh = int(self.kw.get("refresh_tokens", 300))
        if summ and _approx_tokens(text[src_len:]) < refresh:
            return summ + "\n" + text[src_len:]
        r = self.client.complete([{"role": "user", "content": self.PROMPT.format(segment=segment, n=n, text=text)}],
                                 tag="memory:llm_summary", max_tokens=max(64, n * 2))
        self.spent_in_tokens += r.input_tokens
        self.spent_out_tokens += r.output_tokens
        summ = "[compressed earlier record]\n" + r.text.strip()
        self._cache[segment] = (len(text), summ)
        return summ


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


# Methods built on other branches; referenced by name in configs before they are merged.
PENDING = {"llmlingua2": "LLMLingua-2 prompt compression (required baseline, decision of 2026-12-31) is being "
                         "built on a separate branch; merge it before running a config that uses it."}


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
