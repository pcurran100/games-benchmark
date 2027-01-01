"""Prefix caching for the local hf (kvpress) provider (lead's decision, 31 Dec 2026).

Why: in the long-context conditions (creativity `library32k`, learning-track carried records) the rules, book,
library or carried records are identical on every move of a game, yet the model re-read 30-50k tokens per
move (~70 s on a T4). Here the model's KV state for the unchanged start of the prompt is kept in memory and
reused; only the rest of the prompt is processed. Decoding stays greedy and deterministic.

Where it is used (the rule, enforced by `eligibility`):
  * condition flag `prefix_cache: true` (or {mode, require_check, tolerance}); default off;
  * hf provider only;
  * never with a KV press. Presses compress during the prefill, and question-aware presses (SnapKV and
    similar) choose what to keep using the final question window, so a cache built for one move would not
    be what the press builds on the next. No press is on the safe list (`SAFE_PRESSES` is empty); adding one
    would also need press-aware chunking, which this module does not do;
  * never with a text memory method other than identity: those (budget, llmlingua2, llm_summary, at_level,
    ...) rewrite the context as the history grows, so the prefix changes from move to move;
  * the runner (`resolve_conditions`, called by scbench/experiment.py and the dry run) additionally requires
    a passing equivalence check for the condition and model setting (scripts/prefix_cache_check.py), unless the
    condition sets `require_check: false`, in which case caching runs and the condition is marked unverified.
    A refused condition runs exactly as before (the flag is removed, so its disk-cache keys are the uncached
    ones).

Modes:
  stable (default)  the cache holds exactly the game-stable part of the context: system text, rules, book,
                    carried records or notebook, library (LLMAgent passes its length as `prefix_chars`). Every
                    move is computed as [stable part][rest of context][current decision][answer], with the
                    same chunk boundaries whatever happened before, so results do not depend on call order or
                    on resuming from the disk cache. A new stable part (new game, new carried record) is
                    rebuilt from scratch in one pass.
  incremental       the cache also keeps the game's own history: each move reuses the longest common token
                    prefix with the previous move's context and processes only the appended lines. Faster
                    for long histories, but floating-point results depend on where earlier chunks ended (call
                    order, resumes), so the equivalence check matters more.

The prefix boundary is found in token space: the token ids of the stable text (chat-template head included)
are compared with the token ids of the whole context, and only the common token prefix is cached, so a
token that would merge across the boundary is never reused. The protected current decision always comes after
the cached part (it follows `=== CURRENT DECISION ===`, which is after the history).

Memory: at most ONE cached prefix per process (module global `_ENTRY`); a new game, model or condition replaces
it. Qwen2.5-7B (28 layers, 4 KV heads x 128 dims, GQA) needs 57,344 bytes per token in fp16: 32,768 tokens =
1.88 GB (1.75 GiB), 49k tokens = 2.8 GB, split over the GPUs like the layers.

Equivalence: `check_equivalence` runs a sequence of real prompts both ways and compares the generated tokens
one by one and the logits of every generated step (max absolute difference <= tolerance).
"""

from __future__ import annotations

import time
from typing import Any, Dict, List, Optional, Tuple

MODES = ("stable", "incremental")
SAFE_PRESSES: frozenset = frozenset()      # none proven safe; see module docstring
SAFE_MEMORY = frozenset({"identity"})
CHECKS_DIR = "results/prefix_cache_checks"
DEFAULT_TOLERANCE = {"float32": 1e-3, "float16": 0.1, "bfloat16": 0.25, "auto": 0.1}

_ENTRY: Dict[str, Any] = {}               # {"pipe": id(pipe), "ids": list[int], "cache": DynamicCache}


# ---------------------------------------------------------------------------------------------------------
# rule: which conditions may use it
# ---------------------------------------------------------------------------------------------------------
def settings(cond: Optional[dict]) -> Optional[dict]:
    """Normalised `prefix_cache` setting of a condition, or None when not requested."""
    v = (cond or {}).get("prefix_cache")
    if not v:
        return None
    d = {"mode": "stable", "require_check": True, "tolerance": None}
    if isinstance(v, dict):
        d.update(v)
    elif isinstance(v, str):
        d["mode"] = v
    if d["mode"] not in MODES:
        raise ValueError(f"prefix_cache mode must be one of {MODES}, not {d['mode']!r}")
    return d


def _memory_name(cond: dict) -> str:
    mem = cond.get("memory")
    if mem is None:
        return "identity"
    return mem if isinstance(mem, str) else str(mem.get("name"))


def eligibility(cond: dict) -> Tuple[bool, str]:
    """(allowed, reason) by the rule alone (no equivalence check). See the module docstring."""
    if not settings(cond):
        return False, "not requested"
    llm = cond.get("llm") or {}
    if llm.get("provider") != "hf":
        return False, f"only the hf provider caches (provider {llm.get('provider')!r})"
    press = llm.get("kv_press")
    if press and (press.get("name") if isinstance(press, dict) else press) not in SAFE_PRESSES:
        return False, (f"KV press {press.get('name') if isinstance(press, dict) else press} compresses during "
                       "the prefill (question-aware presses use the current decision): runs uncached")
    m = _memory_name(cond)
    if m not in SAFE_MEMORY:
        return False, f"memory method {m!r} changes the prefix from move to move: runs uncached"
    return True, "eligible"


def signature(cond: dict) -> dict:
    """Model setting a check is valid for."""
    llm = cond.get("llm") or {}
    return {"model": llm.get("model"), "dtype": llm.get("dtype", "auto"), "rope_scaling": llm.get("rope_scaling"),
            "mode": (settings(cond) or {}).get("mode", "stable")}


def find_checks(cond: dict, checks_dir: str = CHECKS_DIR) -> List[dict]:
    """Equivalence-check records for this condition label and model setting."""
    import json
    from pathlib import Path
    sig = signature(cond)
    out = []
    for p in sorted(Path(checks_dir).glob("*.json")):
        try:
            r = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if r.get("condition") == cond.get("label") and r.get("signature") == sig:
            r["_path"] = str(p)
            out.append(r)
    return out


def resolve(cond: dict, checks_dir: str = CHECKS_DIR) -> Tuple[dict, dict]:
    """(condition to run, status). The returned condition has `prefix_cache` removed when caching is refused.
    status: {requested, enabled, verified, reason, mode, checks}."""
    st = settings(cond)
    if not st:
        return cond, {"requested": False, "enabled": False, "verified": None, "reason": "not requested"}
    ok, why = eligibility(cond)
    status = {"requested": True, "enabled": False, "verified": False, "mode": st["mode"], "reason": why, "checks": []}
    if ok:
        recs = find_checks(cond, checks_dir)
        status["checks"] = [r["_path"] for r in recs]
        failed = [r for r in recs if not r.get("passed")]
        if failed:
            ok, why = False, f"equivalence check FAILED ({failed[0]['_path']}): runs uncached"
        elif recs:
            status["verified"] = True
            why = f"verified ({len(recs)} passing check(s))"
        elif st.get("require_check", True):
            ok, why = False, ("no equivalence check for this condition and model setting "
                              f"(run scripts/prefix_cache_check.py; records in {checks_dir}): runs uncached")
        else:
            why = "UNVERIFIED (require_check: false): cached without an equivalence check"
    status["enabled"], status["reason"] = ok, why
    if ok:
        return cond, status
    c = dict(cond)
    c.pop("prefix_cache", None)
    return c, status


def resolve_conditions(conditions: List[dict], checks_dir: str = CHECKS_DIR) -> Tuple[List[dict], Dict[str, dict]]:
    out, statuses = [], {}
    for c in conditions:
        c2, st = resolve(c, checks_dir)
        out.append(c2)
        if st["requested"]:
            statuses[c["label"]] = st
    return out, statuses


# ---------------------------------------------------------------------------------------------------------
# mechanics (mirror kvpress KVPressTextGenerationPipeline._forward / generate_answer, press=None)
# ---------------------------------------------------------------------------------------------------------
def _prepare(pipe, context: str, question: str):
    """Exactly the pipeline's own tokenisation (chat template, no truncation beyond the pipeline's)."""
    max_len = min(pipe.tokenizer.model_max_length, int(1e10))
    t = pipe.preprocess(context, [question], "", max_len)
    return t["context_ids"], t["questions_ids"][0]


def _templated_head(pipe, context: str) -> Optional[str]:
    """The text the pipeline puts before `context` (chat-template head, or BOS), or None if the template does
    not keep the context verbatim."""
    tok = pipe.tokenizer
    if tok.chat_template is None:
        return getattr(tok, "bos_token", "") or ""
    sep = "#" * (len(context) + 10)
    full = tok.apply_chat_template([{"role": "user", "content": context + sep}], add_generation_prompt=True,
                                   tokenize=False, enable_thinking=False)
    ctx = full.split(sep)[0]
    if not ctx.endswith(context):
        return None
    return ctx[:len(ctx) - len(context)]


def _lcp(a, b) -> int:
    n = min(len(a), len(b))
    i = 0
    while i < n and a[i] == b[i]:
        i += 1
    return i


def _prefill(model, ids, cache):
    if ids.shape[1] > 0:
        model.model(input_ids=ids, past_key_values=cache)


def _crop(cache, n: int):
    for layer in cache.layers:
        layer.keys = layer.keys[:, :, :n]
        layer.values = layer.values[:, :, :n]


def _generate(pipe, question_ids, cache, context_length: int, max_new_tokens: int, keep_logits: bool = False):
    """kvpress generate_answer, also returning token ids (and float32 logits per step if asked)."""
    import torch
    model = pipe.model
    position_ids = torch.arange(context_length, context_length + question_ids.shape[1],
                                device=model.device).unsqueeze(0)
    outputs = model(input_ids=question_ids.to(model.device), past_key_values=cache, position_ids=position_ids,
                    logits_to_keep=1)
    position_ids = position_ids[:, -1:] + 1
    logits = [outputs.logits[0, -1].float().cpu()] if keep_logits else []
    generated = [outputs.logits[0, -1].argmax()]
    stop = model.generation_config.eos_token_id
    if not isinstance(stop, list):
        stop = [stop]
    for i in range(max_new_tokens - 1):
        outputs = model(input_ids=generated[-1].unsqueeze(0).unsqueeze(0), past_key_values=cache,
                        position_ids=position_ids + i)
        if keep_logits:
            logits.append(outputs.logits[0, -1].float().cpu())
        new_id = outputs.logits[0, -1].argmax()
        generated.append(new_id)
        if new_id.item() in stop:
            break
    ids = [int(x) for x in torch.stack(generated).tolist()]
    text = str(pipe.tokenizer.decode(torch.stack(generated), skip_special_tokens=True))
    return text, ids, logits


def clear():
    """Drop the cached prefix (frees its GPU memory)."""
    _ENTRY.clear()
    try:
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    except Exception:
        pass


def cache_bytes(cache) -> int:
    return sum(l.keys.numel() * l.keys.element_size() + l.values.numel() * l.values.element_size()
               for l in cache.layers if getattr(l, "keys", None) is not None)


def entry_info() -> dict:
    if not _ENTRY:
        return {"tokens": 0, "bytes": 0}
    return {"tokens": len(_ENTRY["ids"]), "bytes": cache_bytes(_ENTRY["cache"])}


def run_uncached(pipe, context: str, question: str, max_new_tokens: int, keep_logits: bool = False):
    """The pipeline's computation with press=None (one prefill of the whole context), instrumented."""
    import torch
    from transformers import DynamicCache
    with torch.no_grad():
        ci, qi = _prepare(pipe, context, question)
        ci = ci.to(pipe.model.device)
        cache = DynamicCache()
        _prefill(pipe.model, ci, cache)
        text, ids, logits = _generate(pipe, qi, cache, ci.shape[1], max_new_tokens, keep_logits)
    return text, {"ids": ids, "logits": logits, "context_tokens": int(ci.shape[1])}


def run_cached(pipe, context: str, question: str, max_new_tokens: int, stable_chars: Optional[int] = None,
               mode: str = "stable", keep_logits: bool = False):
    """Answer with the cached prefix. Returns (text, info); info has mode, hit, reused, computed tokens (and
    ids/logits when keep_logits). Falls back to an uncached computation when no boundary can be found."""
    import torch
    from transformers import DynamicCache
    if mode not in MODES:
        raise ValueError(mode)
    with torch.no_grad():
        ci, qi = _prepare(pipe, context, question)
        ci = ci.to(pipe.model.device)
        ids = ci[0].tolist()
        n = len(ids)
        # target: how many context tokens the cache holds after this call
        if mode == "stable":
            head = _templated_head(pipe, context) if stable_chars is not None else None
            if head is None:
                text, info = run_uncached(pipe, context, question, max_new_tokens, keep_logits)
                info.update({"mode": mode, "hit": False, "reused": 0, "computed": n, "note": "no boundary"})
                return text, info
            sids = pipe.tokenizer.encode(head + context[:stable_chars], add_special_tokens=False)
            target = _lcp(sids, ids)
        else:
            target = n
        same = _ENTRY.get("pipe") == id(pipe)
        old = _ENTRY.get("ids", []) if same else []
        common = _lcp(old, ids[:target])
        try:
            if mode == "stable":
                hit = same and common == len(old) == target and target > 0
                if not hit:                                    # rebuild the stable part in one pass
                    _ENTRY.clear()
                    cache = DynamicCache()
                    _prefill(pipe.model, ci[:, :target], cache)
                    _ENTRY.update({"pipe": id(pipe), "ids": ids[:target], "cache": cache})
                    reused = 0
                else:
                    cache = _ENTRY["cache"]
                    reused = target
                _prefill(pipe.model, ci[:, target:], cache)    # rest of the context (this game's history ...)
            else:
                hit = same and common > 0
                if hit:
                    cache = _ENTRY["cache"]
                    _crop(cache, common)
                else:
                    _ENTRY.clear()
                    cache = DynamicCache()
                    common = 0
                _prefill(pipe.model, ci[:, common:], cache)
                _ENTRY.update({"pipe": id(pipe), "ids": ids, "cache": cache})
                reused = common
            text, out_ids, logits = _generate(pipe, qi, cache, n, max_new_tokens, keep_logits)
            _crop(cache, target)                               # keep only the reusable part
        except BaseException:
            _ENTRY.clear()
            raise
    info = {"mode": mode, "hit": bool(hit), "reused": int(reused), "computed": int(n - reused),
            "cached_tokens": int(target)}
    if keep_logits:
        info.update({"ids": out_ids, "logits": logits, "context_tokens": n})
    return text, info


# ---------------------------------------------------------------------------------------------------------
# equivalence check
# ---------------------------------------------------------------------------------------------------------
def compare(a: dict, b: dict) -> dict:
    """Token-by-token and logit comparison of two instrumented runs (cached a, uncached b)."""
    ia, ib = a["ids"], b["ids"]
    same = _lcp(ia, ib)
    steps = min(len(a["logits"]), len(b["logits"]), same + 1)
    max_diff, min_margin = 0.0, float("inf")
    for k in range(steps):
        la, lb = a["logits"][k], b["logits"][k]
        max_diff = max(max_diff, float((la - lb).abs().max()))
        top = lb.topk(2).values
        min_margin = min(min_margin, float(top[0] - top[1]))
    return {"identical": ia == ib, "tokens": len(ib), "first_divergence": None if ia == ib else same,
            "max_logit_diff": max_diff, "min_top2_margin": None if min_margin == float("inf") else min_margin}


def check_equivalence(client, calls: List[dict], max_new_tokens: Optional[int] = None, mode: str = "stable",
                      tolerance: Optional[float] = None, verify_reference: bool = False, log=print) -> dict:
    """Run each call (dict with messages, system, prefix_chars) cached and uncached, in order; compare.

    client: an LLMClient with provider hf. verify_reference: also run the unmodified kvpress pipeline and
    require that the instrumented uncached path gives the same text (checks that the reference is the
    production computation). Passed = every move identical token by token and max logit diff <= tolerance."""
    from scbench.llm.client import split_prompt
    pipe = client._hf_pipe()
    dtype = str(client.cfg.extra.get("dtype", "auto"))
    tol = DEFAULT_TOLERANCE.get(dtype, 0.1) if tolerance is None else float(tolerance)
    mnt = int(max_new_tokens or client.cfg.max_tokens)
    clear()
    moves, peak_bytes = [], 0
    for i, c in enumerate(calls):
        context, question, stable = split_prompt(c["messages"], c.get("system", ""), c.get("prefix_chars"))
        t0 = time.time()
        _, ca = run_cached(pipe, context, question, mnt, stable_chars=stable, mode=mode, keep_logits=True)
        t1 = time.time()
        _, un = run_uncached(pipe, context, question, mnt, keep_logits=True)
        t2 = time.time()
        r = compare(ca, un)
        r.update({"move": i, "context_tokens": un["context_tokens"], "reused": ca["reused"], "hit": ca["hit"],
                  "cached_tokens": ca.get("cached_tokens"), "seconds_cached": round(t1 - t0, 2),
                  "seconds_uncached": round(t2 - t1, 2)})
        if verify_reference:
            ref = pipe(context, question=question, press=None, max_new_tokens=mnt)["answer"]
            r["reference_matches_pipeline"] = ref == pipe.tokenizer.decode(un["ids"], skip_special_tokens=True)
        e = entry_info()
        peak_bytes = max(peak_bytes, e["bytes"])
        r["prefix_bytes"] = e["bytes"]
        moves.append(r)
        log(f"  move {i}: {r['context_tokens']} context tokens, reused {r['reused']}, "
            f"{'IDENTICAL' if r['identical'] else 'DIFFERENT at token ' + str(r['first_divergence'])}, "
            f"max |dlogit| {r['max_logit_diff']:.4g}, cached {r['seconds_cached']} s vs uncached {r['seconds_uncached']} s")
    ok = bool(moves) and all(m["identical"] and m["max_logit_diff"] <= tol for m in moves)
    if verify_reference:
        ok = ok and all(m["reference_matches_pipeline"] for m in moves)
    e = entry_info()
    per_tok = (e["bytes"] / e["tokens"]) if e["tokens"] else None
    return {"passed": ok, "tolerance": tol, "mode": mode, "max_new_tokens": mnt, "moves": moves,
            "n_moves": len(moves), "n_identical": sum(m["identical"] for m in moves),
            "max_logit_diff": max((m["max_logit_diff"] for m in moves), default=None),
            "min_top2_margin": min((m["min_top2_margin"] for m in moves if m["min_top2_margin"] is not None),
                                   default=None),
            "prefix_bytes_per_token": per_tok, "prefix_bytes_peak": peak_bytes,
            "prefix_gb_at_32k": None if per_tok is None else round(per_tok * 32768 / 1e9, 3)}
