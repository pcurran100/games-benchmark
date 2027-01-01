"""v0.2 fixes (31 Dec 2026): filter (e) with the repaired search, Night Dial (b), Slag Ledger re-evaluation.

    ./run.sh python results/experiments/v02_fixes/run_fixes.py --workers 3 --tasks e:turning_point nd_b ...

Each task is one single-process job; up to --workers run at once. Every finished game is cached
(cache/<game>.jsonl, keyed by agents and seed), so a crash loses at most the games in progress; a finished
task writes its result file and is skipped on a re-run.

Machinery = the v0.1 pipeline's (scbench/filters.py), only the agent specs change (repaired search
`:w8:t0.08` at the same simulation counts), same seeds, thresholds from configs/default.yaml:
  e:<game>    filter (e) as run_relevance + confirm_hidden_info do it: gcheat:200r vs gmcts:200r, blocks of
              10 games with early stopping (n <= 40, base seed 41500), near-miss confirmation (+40 games,
              seed 53000, pooled).
  nd_b        Night Dial filter (b): greedy vs gmcts:1000r first (early stopping, seed 1100, n <= 30), then
              random / first if greedy passes; near-miss confirmation as in pipeline.py.
  ac:<game>   filters (a)-(c) as reference re-run (run_filters_fast + confirmations), out dir filters/.
  check:<game>:<seed>:<n>  reviser's check, gmcts:200r self-play seat-0 score.
  ladder:<game> ladder (f): random, gmcts:10/50/200/1000 repaired, adjacent pairs + random vs top, 20 per pair.
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import get_context
from pathlib import Path

import yaml

OUT = Path(os.environ.get("FIXES_OUT", "results/experiments/v02_fixes"))
R = ":w8:t0.08"
LEVELS = ["random", "gmcts:10" + R, "gmcts:50" + R, "gmcts:200" + R, "gmcts:1000" + R]


def install_cache():
    """Cache every played game (scbench.play._worker) in OUT/cache/<game>.jsonl."""
    import scbench.play as play
    if getattr(play, "_fixes_cached", False):
        return
    orig = play._worker
    mem = {}

    def key(job):
        g, s0, s1, seed, kw = job
        return f"{s0}|{s1}|{seed}"

    def load(g):
        if g not in mem:
            mem[g] = {}
            p = OUT / "cache" / f"{g}.jsonl"
            if p.exists():
                for line in open(p):
                    try:
                        r = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    mem[g][f"{r['specs'][0]}|{r['specs'][1]}|{r['seed']}"] = r
        return mem[g]

    def cached(job):
        g = job[0]
        c = load(g)
        k = key(job)
        if k in c:
            return c[k]
        r = orig(job)
        (OUT / "cache").mkdir(parents=True, exist_ok=True)
        with open(OUT / "cache" / f"{g}.jsonl", "a") as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            fh.write(json.dumps(r) + "\n")
            fcntl.flock(fh, fcntl.LOCK_UN)
        c[k] = r
        return r

    play._worker = cached
    play._fixes_cached = True


def fcfg():
    base = yaml.safe_load(open("configs/default.yaml"))
    f = json.loads(json.dumps(base["filters"]))
    f["skill"].update(strong="gmcts:1000" + R, weak="gmcts:10" + R)
    f["heuristic"].update(opponent="gmcts:1000" + R)
    f["balance"].update(agent="gmcts:200" + R)
    f["creativity"].update(agent="gmcts:200" + R)
    f["hidden_info"].update(cheat="gcheat:200" + R, honest="gmcts:200" + R)
    return f


def log(msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(OUT / "progress.log", "a") as fh:
        fh.write(line + "\n")


def task_e(g):
    from scbench.filters import _seq_matches
    from scbench.play import run_matches, score_for, wilson
    p = OUT / "hidden_info" / f"{g}.json"
    if p.exists():
        return "skip"
    hi = fcfg()["hidden_info"]
    seed = 41000
    dec_e = lambda p_, lo, h_: True if lo >= hi["min_score"] else (False if h_ < hi["min_score"] else None)
    res, s, n = _seq_matches(g, hi["cheat"], hi["honest"], hi["n"], seed + 500, dec_e, 1)
    pr, lo, h_ = wilson(s, n)
    ok = pr >= hi["min_score"] and lo > 0.5
    rep = {"game": g, "config": hi, "hidden_info": {"cheat": hi["cheat"], "honest": hi["honest"], "score": pr,
           "ci": [lo, h_], "n": n, "pass": ok, "draws": sum(1 for r in res if r["returns"][0] == 0)}}
    # near-miss rule of confirm_hidden_info
    if not (abs(pr - hi["min_score"]) > 0.05 and (ok or pr < hi["min_score"] - 0.05)):
        res2 = run_matches(g, hi["cheat"], hi["honest"], hi["n"], base_seed=53000, processes=1)
        s2, n2 = score_for(res2, hi["cheat"])
        ts, tn = s2 + pr * n, n2 + n
        pr2, lo2, h2 = wilson(ts, tn)
        ok = pr2 >= hi["min_score"] and lo2 > 0.5
        rep["hidden_info_confirm"] = {"score": pr2, "ci": [lo2, h2], "n": tn, "extra_score": s2 / n2, "pass": ok}
    rep["pass"] = ok
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rep, indent=2))
    c = rep.get("hidden_info_confirm") or rep["hidden_info"]
    return f"(e) {c['score']:.2f} [{c['ci'][0]:.2f},{c['ci'][1]:.2f}] n={c['n']} {'PASS' if ok else 'FAIL'}"


def task_nd_b(g="night_dial"):
    from scbench.filters import _seq_matches, confirm_heuristic
    from scbench.play import wilson
    p = OUT / "night_dial" / "filter_b.json"
    if p.exists():
        return "skip"
    he = fcfg()["heuristic"]
    rep = {"game": g, "config": {"heuristic": he}, "checks": {"heuristic": {}}, "reasons": []}
    failed = False
    for h in ["greedy", "random", "first"]:
        if failed:
            rep["checks"]["heuristic"][h] = {"skipped": "after greedy failed"}
            continue
        dec_b = lambda p_, lo, hi: True if hi <= he["max_score"] else (False if lo > he["max_score"] else None)
        res, s, n = _seq_matches(g, h, he["opponent"], he["n"], 1100, dec_b, 1)
        pr, lo, hi = wilson(s, n)
        ok = pr <= he["max_score"]
        rep["checks"]["heuristic"][h] = {"score": pr, "ci": [lo, hi], "n": n, "pass": ok}
        rep["reasons"].append(f"(b) {h} vs {he['opponent']}: {pr:.2f} [{lo:.2f},{hi:.2f}] n={n} -> {'PASS' if ok else 'FAIL'}")
        failed = not ok and abs(pr - he["max_score"]) > 0.05
    # near-miss confirmation (pipeline.py rule) for the checks that ran
    ran = {h: v for h, v in rep["checks"]["heuristic"].items() if "score" in v}
    if any(abs(v["score"] - he["max_score"]) <= 0.05 for v in ran.values()):
        from scbench.filters import run_matches, score_for
        conf = {}
        for h, old in ran.items():
            res = run_matches(g, h, he["opponent"], he["n"], base_seed=31000, processes=1)
            s, n = score_for(res, h)
            pr, lo, hi = wilson(s + old["score"] * old["n"], n + old["n"])
            conf[h] = {"score": pr, "ci": [lo, hi], "n": n + old["n"], "pass": pr <= he["max_score"]}
            rep["reasons"].append(f"(b-confirm) {h} pooled n={n + old['n']}: {pr:.2f} [{lo:.2f},{hi:.2f}]")
        rep["checks"]["heuristic_confirm"] = conf
    hv = rep["checks"].get("heuristic_confirm") or ran
    rep["pass"] = all(v["pass"] for v in hv.values()) and not any("skipped" in v for v in rep["checks"]["heuristic"].values())
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(rep, indent=2))
    return "; ".join(rep["reasons"])


def task_ac(g):
    from scbench.filters import complete_skipped, confirm_heuristic, confirm_skill_balance, run_filters_fast
    f = fcfg()
    fd = str(OUT / "filters")
    p = Path(fd, f"{g}.json")
    if p.exists() and json.loads(p.read_text()).get("done"):
        return "skip"
    rep = run_filters_fast(g, f, out_dir=fd, processes=1)
    he = f["heuristic"]
    if any(abs(v["score"] - he["max_score"]) <= 0.05 for v in rep["checks"]["heuristic"].values()):
        log(f"[{g}] (b) near miss -> confirmation")
        rep = confirm_heuristic(g, f, extra_n=he["n"], out_dir=fd, processes=1)
    rep, ran = confirm_skill_balance(g, f, out_dir=fd, processes=1)
    if ran:
        log(f"[{g}] (a)/(c) near miss -> confirmation")
    rep, ran = complete_skipped(g, f, out_dir=fd, processes=1)
    if ran:
        rep, _ = confirm_skill_balance(g, f, out_dir=fd, processes=1)
    rep = json.loads(p.read_text())
    rep["done"] = True
    p.write_text(json.dumps(rep, indent=2))
    return f"(a-c) {'PASS' if rep['pass'] else 'FAIL'}"


def task_ladder(g):
    from scbench.ladder import run_ladder
    p = OUT / "ladder" / f"{g}.json"
    if p.exists():
        return "skip"
    rep = run_ladder(g, LEVELS, 20, out_dir=str(OUT / "ladder"), processes=1, seed=5000, pairs="adjacent")
    return f"Elo gap {rep['elo'][LEVELS[-1]] - rep['elo'][LEVELS[0]]:.0f}"


def task_check(arg):
    """Reviser's check: check:<game>:<base_seed>:<n> = gmcts:200r self-play, seat-0 score (games cached)."""
    from scbench.play import run_matches, seat_score, wilson
    g, seed, n = arg.split(":")
    res = run_matches(g, "gmcts:200" + R, "gmcts:200" + R, int(n), base_seed=int(seed), processes=1)
    s, k = seat_score(res)
    p, lo, hi = wilson(s, k)
    return f"seat0 {p:.3f} [{lo:.2f},{hi:.2f}] n={k} draws={sum(1 for r in res if r['returns'][0] == 0)}"


def run_one(t):
    install_cache()
    kind, _, g = t.partition(":")
    fn = {"e": task_e, "nd_b": task_nd_b, "ac": task_ac, "ladder": task_ladder, "check": task_check}[kind]
    t0 = time.time()
    log(f"start {t}")
    try:
        res = fn(g) if g else fn()
    except Exception:
        log(f"FAILED {t}\n{traceback.format_exc()}")
        return t, "FAILED"
    log(f"done  {t} in {time.time() - t0:.0f}s: {res}")
    return t, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--tasks", nargs="+", required=True)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.workers == 1:
        for t in a.tasks:
            run_one(t)
    else:
        with ProcessPoolExecutor(a.workers, mp_context=get_context("fork")) as ex:
            for f in as_completed([ex.submit(run_one, t) for t in a.tasks]):
                f.result()
    log("batch done: " + " ".join(a.tasks))


if __name__ == "__main__":
    main()
