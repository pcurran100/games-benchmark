"""Re-run the search-player reference measurements with the repaired search (v0.2, 31 Dec 2026).

    ./run.sh python results/experiments/v02_reference_rerun/run_rerun.py [--workers 4] [--only filters ladder creativity]

Repaired = every gmcts level gets the same two changes as the default opponent `gmcts:50:w8:t0.08`
(root priors averaged over 8 sampled worlds, prior temperature 0.08); simulation counts unchanged.
Thresholds, sample sizes, seeds, early stopping and near-miss rules are those of configs/default.yaml and
scbench/filters.py / scbench/pipeline.py; only the agent specs change. Each (game, task) is one
single-process job; up to --workers jobs run at once, longest first. Resumable: finished jobs are skipped.

Tasks per v0.1 game:
  filters     (a)-(c) as scbench/pipeline.py does them (fast mode, near-miss confirmations, skipped checks)
  ladder      random, gmcts:10/50/200/1000 repaired; adjacent pairs + random vs top; 20 games per pair
  creativity  subjects random / greedy / gmcts:200 repaired (reference) / gmcts:200 old vs gmcts:50:w8:t0.08,
              4 games per cell (as exp0_baselines); novelty v2 on 12 evenly spaced subject positions per
              (game, subject), search reference gmcts:1000:w8:t0.08. Read with summarize.py (creativity v3).
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import get_context
from pathlib import Path

import yaml

import os
OUT = Path(os.environ.get("RERUN_OUT", "results/experiments/v02_reference_rerun"))
R = ":w8:t0.08"
LEVELS = ["random", "gmcts:10" + R, "gmcts:50" + R, "gmcts:200" + R, "gmcts:1000" + R]
LADDER_N = 20
OPPONENT = "gmcts:50" + R
CONDITIONS = [{"label": "random", "agent": "random"},
              {"label": "greedy", "agent": "greedy"},
              {"label": "search_ref", "agent": "gmcts:200" + R},
              {"label": "search_ref_old", "agent": "gmcts:200"}]
CR_GAMES = int(os.environ.get("RERUN_CR_GAMES", 4))
CR_POSITIONS = int(os.environ.get("RERUN_CR_POSITIONS", 12))

# single-process seconds per game, measured 31 Dec 2026 (4 jobs in parallel): gmcts:1000r vs gmcts:200r, gmcts:200r self-play
T1000 = {"turning_point": 11, "mirror_locks": 15, "lamplight_ledger": 26, "gaffers_frontier": 75, "silt_stargazers": 19,
         "slag_ledger": 120, "ferrymans_assay": 57, "meridian_ledger": 45, "monsoon_ropewalk": 156, "saros_seals": 55,
         "tidepress": 12}
T200 = {"turning_point": 4, "mirror_locks": 5, "lamplight_ledger": 9, "gaffers_frontier": 26, "silt_stargazers": 7,
        "slag_ledger": 43, "ferrymans_assay": 20, "meridian_ledger": 14, "monsoon_ropewalk": 56, "saros_seals": 19,
        "tidepress": 3}

# mean seconds per novelty position in the old filter (d) runs (results/filters/<game>.json)
NOVELTY_S = {"turning_point": 7, "mirror_locks": 26, "lamplight_ledger": 8, "gaffers_frontier": 77, "silt_stargazers": 4,
             "slag_ledger": 109, "ferrymans_assay": 21, "meridian_ledger": 15, "monsoon_ropewalk": 57, "saros_seals": 17,
             "tidepress": 13}


def configs():
    base = yaml.safe_load(open("configs/default.yaml"))
    f = json.loads(json.dumps(base["filters"]))
    f["skill"].update(strong="gmcts:1000" + R, weak="gmcts:10" + R)
    f["heuristic"].update(opponent="gmcts:1000" + R)
    f["balance"].update(agent="gmcts:200" + R)
    f["creativity"].update(agent="gmcts:200" + R)          # (d), not re-run here
    f["hidden_info"].update(cheat="gcheat:200" + R, honest="gmcts:200" + R)  # (e), not re-run here
    n = dict(base["novelty"])
    n["search_agent"] = "gmcts:1000" + R
    return f, n


def log(msg):
    line = f"{time.strftime('%H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(OUT / "progress.log", "a") as fh:
        fh.write(line + "\n")


def task_filters(g):
    from scbench.filters import (complete_skipped, confirm_heuristic, confirm_skill_balance, run_filters_fast)
    fcfg, _ = configs()
    fd = str(OUT / "filters")
    p = Path(fd, f"{g}.json")
    if p.exists() and json.loads(p.read_text()).get("rerun_done"):
        return "skip"
    rep = run_filters_fast(g, fcfg, out_dir=fd, processes=1)
    he = fcfg["heuristic"]
    if any(abs(v["score"] - he["max_score"]) <= 0.05 for v in rep["checks"]["heuristic"].values()):
        log(f"[{g}] (b) near miss -> confirmation")
        rep = confirm_heuristic(g, fcfg, extra_n=he["n"], out_dir=fd, processes=1)
    rep, ran = confirm_skill_balance(g, fcfg, out_dir=fd, processes=1)
    if ran:
        log(f"[{g}] (a)/(c) near miss -> confirmation")
    rep, ran = complete_skipped(g, fcfg, out_dir=fd, processes=1)
    if ran:
        log(f"[{g}] skipped checks run after a confirmation")
        rep, _ = confirm_skill_balance(g, fcfg, out_dir=fd, processes=1)
    rep = json.loads(p.read_text())
    rep["rerun_done"] = True
    p.write_text(json.dumps(rep, indent=2))
    return f"(a-c) {'PASS' if rep['pass'] else 'FAIL'}"


def task_ladder(g):
    from scbench.ladder import run_ladder
    p = OUT / "ladder" / f"{g}.json"
    if p.exists():
        return "skip"
    rep = run_ladder(g, LEVELS, LADDER_N, out_dir=str(OUT / "ladder"), processes=1, seed=5000, pairs="adjacent")
    return f"Elo gap {rep['elo'][LEVELS[-1]]:.0f}"


def task_creativity(g):
    from scbench.experiment import _job as play_job
    from scbench.games import BENCHMARK_SETS
    from scbench.novelty import _job as nov_job
    _, ncfg = configs()
    d = OUT / "creativity" / g
    d.mkdir(parents=True, exist_ok=True)
    gi = BENCHMARK_SETS["v0.1"].index(g)
    if not (d / "games.jsonl").exists():
        games, moves = [], []
        for cond in CONDITIONS:
            for i in range(CR_GAMES):
                seed = 100000 * gi + i          # run_experiment's deal seeds (seed 0, one opponent): paired
                for rec, mv in play_job((g, cond, OPPONENT, [seed], i % 2)):
                    games.append(rec)
                    moves += mv
        with open(d / "moves.jsonl", "w") as fh:
            fh.writelines(json.dumps(m) + "\n" for m in moves)
        with open(d / "games.jsonl", "w") as fh:
            fh.writelines(json.dumps(r) + "\n" for r in games)
    moves = [json.loads(x) for x in open(d / "moves.jsonl")]
    jobs = []
    for cond in CONDITIONS:
        ms = sorted((m for m in moves if m["condition"] == cond["label"] and len(m["legal"]) >= 2),
                    key=lambda m: (m["seed"], m["ply"]))
        k = min(CR_POSITIONS, len(ms))
        idx = sorted({round(j * (len(ms) - 1) / max(1, k - 1)) for j in range(k)}) if k else []
        jobs += [ms[i] for i in idx]
    out = d / "novelty.jsonl"
    done = {json.loads(x)["key"] for x in open(out)} if out.exists() else set()
    with open(out, "a") as fh:
        for m in jobs:
            key = f"{m['game']}|{m['condition']}|{m['opponent']}|{m['seed']}|{m['ply']}"
            if key in done:
                continue
            fh.write(json.dumps(nov_job((m, ncfg))) + "\n")
            fh.flush()
    (d / "done").write_text("ok")
    return f"{len(jobs)} positions"


TASKS = {"filters": task_filters, "ladder": task_ladder, "creativity": task_creativity}


def estimate(kind, g):
    if kind == "ladder":
        return LADDER_N * (T1000[g] * 1.85 + T200[g] * 0.8)
    if kind == "filters":
        return 80 * T200[g] + 50 * T1000[g] * 0.85
    return CR_POSITIONS * len(CONDITIONS) * NOVELTY_S[g] + 16 * T200[g]


def run_one(kind, g):
    t0 = time.time()
    log(f"start {kind} {g}")
    try:
        res = TASKS[kind](g)
    except Exception:
        log(f"FAILED {kind} {g}\n{traceback.format_exc()}")
        return kind, g, "FAILED"
    log(f"done  {kind} {g} in {time.time() - t0:.0f}s: {res}")
    return kind, g, res


def main(argv=None):
    from scbench.games import BENCHMARK_SETS
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*", default=["filters", "ladder", "creativity"])
    ap.add_argument("--games", nargs="*", default=BENCHMARK_SETS["v0.1"])
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    # filters and ladders longest first; creativity last so that it is the part cut if time runs out
    main_jobs = sorted([(k, g) for k in a.only if k != "creativity" for g in a.games], key=lambda x: -estimate(*x))
    cr_jobs = sorted([("creativity", g) for g in a.games if "creativity" in a.only], key=lambda x: -estimate(*x))
    with ProcessPoolExecutor(a.workers, mp_context=get_context("fork")) as ex:
        futs = [ex.submit(run_one, k, g) for k, g in main_jobs + cr_jobs]
        for f in as_completed(futs):
            f.result()
    log("all done")


if __name__ == "__main__":
    main()
