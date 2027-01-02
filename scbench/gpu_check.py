"""GPU memory check for the local hf provider (CLI: scripts/gpu_memory_check.py; notebook: STAGE = "check").

One short Kaggle session (2x T4, Qwen2.5-7B-Instruct fp16; ~25-30 min incl. the model downloads) that shows
whether the memory fixes of scbench/llm/gpu_memory.py work and do not change results:

  probe  which SDPA kernels accept the prefill call on this GPU (memory-efficient with explicit KV heads vs
         enable_gqa): confirms the diagnosis;
  d      equivalence at real short prompts (book condition, 3 games x plies 0/8/16, 2.2-3.3k tokens, where the
         old math-kernel path still fits): patched vs unpatched, greedy tokens and logits per step, without a
         press and with SnapKV 0.5 (also: are the same tokens kept, per layer and KV head);
  e      row-chunked MLP vs unchunked at ~12k tokens (both with the patched attention), with and without SnapKV;
  c      no accumulation: the real book_notes agent (its notes grow) for 50 moves with the prompt padded to ~6k
         tokens, through the production client; allocated memory after each move and peak per move;
  a      one library32k move (YaRN) at >= 38k tokens without a press (production client path);
  b      the same with SnapKV 0.5 (library32k_snapkv50);
  f      the prefix-cache equivalence check for library32k (scbench/prefix_check.py, 2 moves), whose record the
         runner needs before it caches that condition; the record is written into the output directory.

Writes <out>/gpu_memory_check.json (and prints a summary). Exit status 0 if every part that ran passed.
CPU smoke with a small model: --model Qwen/Qwen2.5-0.5B-Instruct --device cpu --dtype float32 --quick.
"""

from __future__ import annotations

import copy
import json
import os
import platform
import random
import time
from pathlib import Path

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

PARTS = ("probe", "d", "e", "c", "a", "b", "f")
PATCHED = "auto"            # gpu_memory.PREFILL_MODE for the patched runs ("always" with --force-patch, CPU smoke)
PAD_HEADER = "\n\n# Reference notes (padding added by the GPU memory check)\n"


def _versions() -> dict:
    v = {"python": platform.python_version()}
    for m in ("torch", "transformers", "kvpress", "accelerate"):
        try:
            v[m] = __import__(m).__version__
        except Exception:
            v[m] = None
    return v


def _gpus() -> list:
    try:
        import torch
        return [{"name": torch.cuda.get_device_name(i), "capability": list(torch.cuda.get_device_capability(i)),
                 "total_gib": round(torch.cuda.get_device_properties(i).total_memory / 2**30, 2)}
                for i in range(torch.cuda.device_count())]
    except Exception:
        return []


def probe_kernels() -> dict:
    """Which SDPA backends accept (a) the patched prefill call (explicit KV heads, is_causal), (b) the old call
    (enable_gqa=True) and (c) the question pass (boolean mask, explicit heads), at Qwen2.5-7B's shapes (28 query
    heads, 4 KV heads, head dim 128), fp16. Expected on a T4: efficient accepts (a) and (c), refuses (b)."""
    import torch
    import torch.nn.functional as F
    if not torch.cuda.is_available():
        return {"skipped": "no CUDA"}
    from torch.nn.attention import SDPBackend, sdpa_kernel
    q = torch.randn(1, 28, 1024, 128, device="cuda", dtype=torch.float16)
    kv = torch.randn(1, 4, 1024, 128, device="cuda", dtype=torch.float16)
    k7 = kv.repeat_interleave(7, dim=1)
    # the question pass after a long context: 256 query rows, a boolean causal mask with an offset, explicit heads
    qq = q[:, :, -256:]
    mask = torch.ones(256, 1024, dtype=torch.bool, device="cuda").tril(diagonal=1024 - 256)[None, None]
    out = {}
    for name, be in (("flash", SDPBackend.FLASH_ATTENTION), ("efficient", SDPBackend.EFFICIENT_ATTENTION),
                     ("math", SDPBackend.MATH)):
        for call, fn in (("explicit_kv_heads", lambda: F.scaled_dot_product_attention(q, k7, k7, is_causal=True)),
                         ("enable_gqa", lambda: F.scaled_dot_product_attention(q, kv, kv, is_causal=True,
                                                                              enable_gqa=True)),
                         ("masked_question_pass", lambda: F.scaled_dot_product_attention(qq, k7, k7, attn_mask=mask))):
            try:
                with sdpa_kernel([be]):
                    fn()
                out[f"{name}/{call}"] = "ok"
            except Exception as e:
                out[f"{name}/{call}"] = f"refused ({type(e).__name__})"
    torch.cuda.synchronize()
    return out


# ---------------------------------------------------------------------------------------------------------
# prompts from the benchmark's own prompt builder
# ---------------------------------------------------------------------------------------------------------
def load_conditions(config: str = "configs/v02_creativity.yaml", stage2: str = "configs/kaggle_v02_stage2.yaml") -> dict:
    import yaml
    conds = {c["label"]: c for c in yaml.safe_load(open(config, encoding="utf-8"))["experiment"]["conditions"]}
    if stage2 and Path(stage2).exists():            # stage-2 definitions win (no prefix_cache flag there)
        conds.update({c["label"]: c for c in yaml.safe_load(open(stage2, encoding="utf-8"))["experiment"]["conditions"]})
    return conds


def position(game_name: str, seed: int, plies: int):
    """The notebook's sanity-check positions: random play for `plies` decisions, chance sampled."""
    from scbench.play import load_game
    game = load_game(game_name)
    s = game.new_initial_state()
    rng = random.Random(seed)
    while True:
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        if plies <= 0 or s.is_terminal():
            break
        s.apply_action(rng.choice(s.legal_actions()))
        plies -= 1
    return game, s


def pad_prompt(prompt: str, tok, target_tokens: int, context_of=None) -> str:
    """Insert filler (the prompt's own context lines, cycled) before the current-decision marker until the whole
    prompt has about `target_tokens` tokens. Memory checks only: real prompts are never padded."""
    from scbench.llm.client import QUESTION_MARKER
    n = len(tok.encode(prompt))
    if n >= target_tokens:
        return prompt
    head, tail = prompt.split(QUESTION_MARKER, 1)
    lines = [l for l in head.splitlines() if l.strip()] or ["filler"]
    need_chars = int((target_tokens - n) * len(prompt) / max(n, 1))
    buf, i = [], 0
    while sum(len(x) + 1 for x in buf) < need_chars:
        buf.append(lines[i % len(lines)])
        i += 1
    out = head.rstrip() + PAD_HEADER + "\n".join(buf) + "\n\n" + QUESTION_MARKER + tail
    # one correction step (token/char ratio of the filler differs a little)
    m = len(tok.encode(out))
    if m < target_tokens:
        return pad_prompt(out, tok, target_tokens)
    return out


def _cond_for(conds: dict, label: str, model_over: dict, tmp: str) -> dict:
    c = copy.deepcopy(conds[label])
    c.pop("prefix_cache", None)
    c["llm"] = {**c["llm"], **model_over, "cache_dir": f"{tmp}/llm_cache", "ledger": f"{tmp}/ledger.jsonl",
                "cache_salt": f"gpu-check-{time.time()}"}          # never served from a disk cache
    c["label"] = f"gpucheck_{label}"
    return c


def _agent(cond: dict, game, pad_to: int = 0):
    from scbench.harness.llm_player import LLMAgent
    a = LLMAgent(game, cond, seed=0)
    if pad_to:
        tok = a.client._hf_pipe().tokenizer
        orig = a.build_prompt
        a.build_prompt = lambda s, p: pad_prompt(orig(s, p), tok, pad_to)
    return a


def _call_parts(a, state):
    """(context, question) the hf provider sees for this agent's prompt at `state`."""
    from scbench.harness.llm_player import SYSTEM
    from scbench.llm.client import split_prompt
    prompt = a.build_prompt(state, state.current_player())
    c, q, _ = split_prompt([{"role": "user", "content": prompt}], SYSTEM)
    return c, q


# ---------------------------------------------------------------------------------------------------------
# parts
# ---------------------------------------------------------------------------------------------------------
def one_move(cond: dict, game_name: str, plies: int, pad_to: int, log) -> dict:
    from scbench.llm import gpu_memory as gm
    game, s = position(game_name, 0, plies)
    a = _agent(cond, game, pad_to)
    gm.reset_peaks()
    t = time.time()
    try:
        mv = a.step(s.clone())
    except Exception as e:
        if not gm.is_oom(e):
            raise
        err = str(e).splitlines()[0]
        r = {"ok": False, "oom": True, "error": err}
    else:
        i = a.info()
        r = {"ok": bool(i.get("parse_ok")) and mv in s.legal_actions(), "oom": False, "prompt_tokens": i.get("in_tokens"),
             "move": mv, "parse_ok": i.get("parse_ok"), "raw": (i.get("raw") or "")[:300]}
    if r.get("oom"):
        gm.free()
    r.update({"seconds": round(time.time() - t, 1), **gm.memory_report()})
    log(f"   {cond['label']}: {'OK' if r['ok'] else 'FAILED'} prompt={r.get('prompt_tokens')} tok "
        f"{r['seconds']} s, peak GiB/GPU {r.get('peak')}" + (f"  OOM: {r.get('error')}" if r.get("oom") else ""))
    return r


def part_equivalence(cond: dict, positions, max_new: int, log, press_ratio: float = 0.5) -> dict:
    """Patched vs unpatched prefill attention at real (short) prompts, without and with SnapKV."""
    from kvpress import SnapKVPress
    from scbench.llm import gpu_memory as gm
    rows = []
    for game_name, plies in positions:
        game, s = position(game_name, 0, plies)
        a = _agent(cond, game)
        pipe = a.client._hf_pipe()
        c, q = _call_parts(a, s)
        for press_name in ("none", "SnapKV"):
            mk = (lambda: None) if press_name == "none" else (lambda: SnapKVPress(compression_ratio=press_ratio))
            res = {}
            for mode in ("never", PATCHED):
                gm.PREFILL_MODE = mode
                gm.reset_peaks()
                t = time.time()
                try:
                    res[mode] = gm.run_instrumented(pipe, c, q, max_new, press=mk())
                    res[mode]["seconds"] = round(time.time() - t, 1)
                    res[mode]["peak"] = gm.memory_report().get("peak")
                except Exception as e:
                    if not gm.is_oom(e):
                        raise
                    res[mode] = {"oom": str(e).splitlines()[0]}
                finally:
                    gm.PREFILL_MODE = PATCHED
                if "oom" in res[mode]:
                    gm.free()
            row = {"game": game_name, "plies": plies, "press": press_name}
            pa, un = res[PATCHED], res["never"]
            if "oom" in un or "oom" in pa:
                row.update({"oom_unpatched": un.get("oom"), "oom_patched": pa.get("oom")})
            else:
                row.update(gm.compare_runs(pa, un))
                row.update({"context_tokens": pa["context_tokens"], "peak_unpatched": un["peak"], "peak_patched": pa["peak"],
                            "seconds_unpatched": un["seconds"], "seconds_patched": pa["seconds"],
                            "text": pa["text"][:160]})
            rows.append(row)
            log(f"   {game_name} ply {plies} press={press_name}: "
                + (f"{row['context_tokens']} tok, {'IDENTICAL' if row['identical'] else 'DIFFERENT at ' + str(row['first_divergence'])}"
                   f" ({row['tokens']} tokens), max |dlogit| {row['max_logit_diff']:.4g}, top-2 margin {row['min_top2_margin']}"
                   + (f", kept layers identical {row['kept_layers_identical']}/{row['kept_layers']} (min Jaccard "
                      f"{row['kept_min_jaccard']:.4f})" if 'kept_layers' in row else "")
                   + f"; peak GiB {row['peak_unpatched']} -> {row['peak_patched']}"
                   if "identical" in row else f"OOM (unpatched: {row.get('oom_unpatched')}, patched: {row.get('oom_patched')})"))
    done = [r for r in rows if "identical" in r]
    return {"rows": rows, "n": len(rows), "n_compared": len(done), "n_identical": sum(r["identical"] for r in done),
            "max_logit_diff": max((r["max_logit_diff"] for r in done), default=None),
            "ok": bool(done) and all(r["identical"] for r in done)}


def part_mlp(cond: dict, game_name: str, pad_to: int, max_new: int, log, press_ratio: float = 0.5) -> dict:
    from kvpress import SnapKVPress
    from scbench.llm import gpu_memory as gm
    game, s = position(game_name, 0, 8)
    a = _agent(cond, game, pad_to)
    pipe = a.client._hf_pipe()
    c, q = _call_parts(a, s)
    rows = []
    above = gm.MLP_CHUNK_ABOVE
    for press_name in ("none", "SnapKV"):
        mk = (lambda: None) if press_name == "none" else (lambda: SnapKVPress(compression_ratio=press_ratio))
        res = {}
        for chunked in (False, True):
            gm.MLP_CHUNK_ABOVE = above if chunked else 10 ** 9
            gm.reset_peaks()
            n0 = gm.STATS["mlp_chunked"]
            try:
                res[chunked] = gm.run_instrumented(pipe, c, q, max_new, press=mk())
            finally:
                gm.MLP_CHUNK_ABOVE = above
            res[chunked]["peak"] = gm.memory_report().get("peak")
            res[chunked]["chunked_calls"] = gm.STATS["mlp_chunked"] - n0
        row = {"press": press_name, "context_tokens": res[True]["context_tokens"], **gm.compare_runs(res[True], res[False]),
               "peak_unchunked": res[False]["peak"], "peak_chunked": res[True]["peak"],
               "chunked_calls": res[True]["chunked_calls"]}
        rows.append(row)
        log(f"   MLP chunks press={press_name}: {row['context_tokens']} tok, "
            f"{'IDENTICAL' if row['identical'] else 'DIFFERENT at ' + str(row['first_divergence'])}, max |dlogit| "
            f"{row['max_logit_diff']:.4g}; peak GiB {row['peak_unchunked']} -> {row['peak_chunked']}"
            + (f"; kept layers identical {row['kept_layers_identical']}/{row['kept_layers']}" if "kept_layers" in row else ""))
    return {"rows": rows, "ok": all(r["identical"] and r["chunked_calls"] > 0 for r in rows)}


def part_accumulation(cond: dict, moves: int, pad_to: int, log, tol_gib: float = 0.1) -> dict:
    """The real book_notes agent through the production client, `moves` moves over successive games."""
    from scbench.agents import make_agent
    from scbench.llm import gpu_memory as gm
    from scbench.play import load_game
    game = load_game("lamplight_ledger")
    a = _agent(cond, game, pad_to)
    rows, gi = [], 0
    while len(rows) < moves:
        opp = make_agent("random", game, seed=gi + 1)
        a.reset()
        opp.reset()
        s, rng = game.new_initial_state(), random.Random(gi)
        seat = gi % 2
        while not s.is_terminal() and len(rows) < moves:
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
            elif s.current_player() == seat:
                gm.reset_peaks()
                t = time.time()
                s.apply_action(a.step(s))
                i = a.info()
                m = gm.memory_report()
                rows.append({"move": len(rows), "game": gi, "prompt_tokens": i.get("in_tokens"),
                             "parse_ok": i.get("parse_ok"), "seconds": round(time.time() - t, 1),
                             "allocated": m.get("allocated"), "peak": m.get("peak"), "reserved": m.get("reserved")})
                if len(rows) % 10 == 0 or len(rows) == 1:
                    r = rows[-1]
                    log(f"   move {len(rows)}: prompt {r['prompt_tokens']} tok, {r['seconds']} s, allocated "
                        f"{r['allocated']} peak {r['peak']} reserved {r['reserved']} GiB")
            else:
                s.apply_action(opp.step(s))
        gi += 1
    first, last = rows[0].get("allocated") or [], rows[-1].get("allocated") or []
    growth = [round(b - x, 3) for x, b in zip(first, last)]
    peak = [max((r["peak"] or [0] * len(first))[k] for r in rows) for k in range(len(first))]
    return {"moves": len(rows), "allocated_first": first, "allocated_last": last, "growth_gib": growth,
            "max_peak": peak, "prompt_tokens_range": [min(r["prompt_tokens"] or 0 for r in rows),
                                                      max(r["prompt_tokens"] or 0 for r in rows)],
            "parse_ok": sum(bool(r["parse_ok"]) for r in rows), "rows": rows,
            "ok": all(g < tol_gib for g in growth)}


def run_check(args, log=print) -> dict:
    import yaml  # noqa: F401
    from scbench.llm import client as C
    from scbench.llm import gpu_memory as gm
    C._ensure_pipes_module()                # kvpress imports `pipes` (removed in Python 3.13) via fire
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    tmp = str(out / "tmp")
    parts = [p for p in PARTS if p not in (args.skip or [])]
    model_over = {k: v for k, v in (("model", args.model), ("device", args.device), ("dtype", args.dtype)) if v}
    if args.no_yarn:
        model_over["rope_scaling"] = None
    conds = load_conditions()
    rec = {"date": time.strftime("%Y-%m-%d %H:%M"), "versions": _versions(), "gpus": _gpus(),
           "alloc_conf": os.environ.get("PYTORCH_CUDA_ALLOC_CONF"), "args": vars(args), "parts": {}}
    path = out / "gpu_memory_check.json"

    def save():
        path.write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")

    def run(name, fn):
        t = time.time()
        log(f"== part {name}")
        try:
            r = fn()
        except Exception as e:              # a failing part is recorded; the others still run
            import traceback
            r = {"ok": False, "error": f"{type(e).__name__}: {e}", "traceback": traceback.format_exc()[-3000:]}
            log(f"   part {name} ERROR: {r['error']}")
            gm.free()
        r["seconds"] = round(time.time() - t, 1)
        rec["parts"][name] = r
        save()
        return r

    q = args.quick
    global PATCHED
    PATCHED = "always" if args.force_patch else "auto"
    gm.PREFILL_MODE = PATCHED
    gm.MLP_CHUNK_ABOVE = args.mlp_chunk_above
    if "probe" in parts:
        run("probe", lambda: {**probe_kernels(), "ok": True})
    short = _cond_for(conds, "book", model_over, tmp)
    if "d" in parts:
        pos = [("turning_point", 0), ("lamplight_ledger", 8), ("saros_seals", 16)] if q else \
            [(g, p) for g in ("turning_point", "lamplight_ledger", "saros_seals") for p in (0, 8, 16)]
        run("d", lambda: part_equivalence(short, pos, args.max_new_tokens, log))
    if "e" in parts:
        run("e", lambda: part_mlp(short, "saros_seals", args.mlp_tokens, args.max_new_tokens, log))
    if "c" in parts:
        notes = _cond_for(conds, "book_notes", model_over, tmp)
        run("c", lambda: part_accumulation(notes, args.notes_moves, args.notes_tokens, log))
    if any(p in parts for p in ("a", "b", "f")):
        C.release_local_models()
        gm.free()
    if "a" in parts:
        run("a", lambda: one_move(_cond_for(conds, "library32k", model_over, tmp), "saros_seals", 10, args.long_tokens, log))
    if "b" in parts:
        run("b", lambda: one_move(_cond_for(conds, "library32k_snapkv50", model_over, tmp), "saros_seals", 10,
                                  args.long_tokens, log))
    if "f" in parts:
        def pc_check():
            from scbench.prefix_check import main as pc_main
            argv = ["--config", "configs/v02_creativity.yaml", "--condition", "library32k", "--moves",
                    str(args.prefix_moves), "--out", str(out / "prefix_cache_checks")]
            for k, v in model_over.items():
                argv += ["--override", f"{k}={json.dumps(v) if v is None else v}"]
            if args.max_new_tokens_prefix:
                argv += ["--max-new-tokens", str(args.max_new_tokens_prefix)]
            rc = pc_main(argv)
            recs = [json.loads(p.read_text()) for p in sorted((out / "prefix_cache_checks").glob("*.json"))]
            return {"ok": rc == 0, "records": [{k: r.get(k) for k in ("condition", "passed", "n_moves", "n_identical",
                                                                       "max_logit_diff", "max_memory_allocated_gb",
                                                                       "seconds")} for r in recs]}
        run("f", pc_check)
    C.release_local_models()
    # verdicts
    P = rec["parts"]
    for k in ("a", "b"):
        if k in P and "peak" in P[k]:
            P[k]["ok"] = bool(P[k].get("ok")) and max(P[k]["peak"]) < args.max_peak_gib
    rec["passed"] = all(v.get("ok") for v in P.values())
    rec["summary"] = {k: v.get("ok") for k, v in P.items()}
    save()
    log(f"== GPU memory check: {'PASSED' if rec['passed'] else 'FAILED'} {rec['summary']} -> {path}")
    return rec


def main(argv=None) -> int:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default="results/gpu_memory_check")
    ap.add_argument("--skip", nargs="*", choices=PARTS, default=[])
    ap.add_argument("--quick", action="store_true", help="3 equivalence positions instead of 9")
    ap.add_argument("--model", default=None, help="override the configs' model (e.g. a small one for a CPU smoke)")
    ap.add_argument("--device", default=None)
    ap.add_argument("--dtype", default=None)
    ap.add_argument("--no-yarn", action="store_true", help="drop rope_scaling (small models, CPU smoke)")
    ap.add_argument("--long-tokens", type=int, default=38000, help="parts a/b: pad the library prompt to this")
    ap.add_argument("--mlp-tokens", type=int, default=12000, help="part e: prompt length")
    ap.add_argument("--notes-tokens", type=int, default=6000, help="part c: pad the book_notes prompt to this")
    ap.add_argument("--notes-moves", type=int, default=50)
    ap.add_argument("--max-new-tokens", type=int, default=300, help="parts d/e (answers stop at EOS)")
    ap.add_argument("--prefix-moves", type=int, default=2, help="part f: moves compared")
    ap.add_argument("--max-new-tokens-prefix", type=int, default=None)
    ap.add_argument("--max-peak-gib", type=float, default=14.0, help="parts a/b pass below this peak per GPU")
    ap.add_argument("--force-patch", action="store_true", help="patch the prefill attention on any device (CPU smoke)")
    ap.add_argument("--mlp-chunk-above", type=int, default=8192, help="row-chunk the MLP above this many tokens")
    a = ap.parse_args(argv)
    return 0 if run_check(a)["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
