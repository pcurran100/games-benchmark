"""Follow-up runs for the v0.2 long games (lead's decisions of 2026-12-31; pre-registration in
docs/v0.2/logs/longgames-followup.md).

    ./run.sh python -m membench.longfollowup budgets     # relative summary budgets from the original runs
    ./run.sh python -m membench.longfollowup plan        # writes the plan file for membench.longrun --plan
    ./run.sh python -m membench.longfollowup report      # tables.md + summary.json from the follow-up raw files

Run the plan (resumable; finished games are skipped):
    LONGRUN_OUT=results/experiments/v02_longgames_followup/raw \
        ./run.sh python -m membench.longrun --plan results/experiments/v02_longgames_followup/plan.json --processes 3

"Lossless size" L(game, load): the median (statistics.median) over every end-of-game player record of the
original long-game runs (results/experiments/v02_long_games/raw, all pairings, both seats) of
``summary_qwen_est``, the in-game estimate of the complete fact summary in Qwen2.5 tokens (the same units
in which the s<B> summary player's budget is counted). Budget B = round(0.25 * L).
"""

from __future__ import annotations

import json
import statistics
import sys
from pathlib import Path

from membench.longreport import score, verdict

ROOT = Path(__file__).resolve().parent.parent
ORIG = ROOT / "results" / "experiments" / "v02_long_games"
EXP = ROOT / "results" / "experiments" / "v02_longgames_followup"
M = ":w8:t0.08:rel"
FRACTION = 0.25
FAMS = ("firn_long", "waggle_long")
SEEDS = {"a": 600, "control": 650, "hs": 700}          # disjoint from the original runs' seeds (0-6, 50-53,
                                                       # 100-103, 200-205, 300-303)
N_A, N_CONTROL = 24, 24
N_HS = {1: 20, 2: 16, 3: 12}                          # original pre-registered HS sample sizes


def L(mode):
    return f"lfmcts:20:{mode}{M}"


def lossless_sizes(raw_dir=ORIG / "raw"):
    vals = {}
    for p in sorted(Path(raw_dir).glob("*.jsonl")):
        game = p.name.split("__")[0]
        for line in p.read_text().splitlines():
            vals.setdefault(game, []).extend(json.loads(line).get("summary_qwen_est", []))
    return {g: statistics.median(v) for g, v in sorted(vals.items()) if v}


def budgets(sizes=None):
    sizes = lossless_sizes() if sizes is None else sizes
    return {g: int(round(FRACTION * s)) for g, s in sizes.items()}


def tests(bud=None):
    """[(game, label, A, B, rule, n, seed, block)] of the follow-up, in priority order."""
    bud = budgets() if bud is None else bud
    out = []
    for fam in FAMS:
        out.append((f"{fam}_1", "(a) gmcts:100 vs gmcts:10", "gmcts:100" + M, "gmcts:10" + M,
                    ("ge_ci", 0.65), N_A, SEEDS["a"], 0))
    out.append(("waggle_long_1", "sampler control gmcts vs lfmcts:all", "gmcts:20" + M, L("all"),
                ("range", 0.40, 0.60), N_CONTROL, SEEDS["control"], 0))
    for lv in (3, 2, 1):             # longest games first, so the run does not end on a long tail
        for fam in FAMS:
            g = f"{fam}_{lv}"
            out.append((g, f"HS full vs 25% summary (s{bud[g]})", L("all"), L(f"s{bud[g]}"),
                        ("ge", 0.60), N_HS[lv], SEEDS["hs"], 1))
    return out


def plan():
    return [{"game": g, "a": a, "b": b, "n": n, "seed": seed, "block": blk}
            for g, _, a, b, _, n, seed, blk in tests()]


def _rows(raw_dir, game, a, b):
    p = Path(raw_dir) / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}.jsonl"
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def _rr(rule):
    return (f">= {rule[1]}, CI > 0.5" if rule[0] == "ge_ci" else f">= {rule[1]}" if rule[0] == "ge"
            else f"{rule[1]}-{rule[2]}")


def report():
    bud = budgets()
    sizes = lossless_sizes()
    out = ["| game | test | score of A | 95% CI | n | rule | verdict | min/game (median) |", "|---|---|---|---|---|---|---|---|"]
    summ = {"lossless_size": sizes, "budget": bud, "tests": []}
    for g, label, a, b, rule, n_plan, seed, _ in tests(bud):
        rows = _rows(EXP / "raw", g, a, b)
        s, n, p, lo, hi = score(rows, a)
        v = verdict(rule, p, lo, hi, n) + ("" if n >= n_plan else f" (incomplete {n}/{n_plan})")
        walls = sorted(r["wall"] for r in rows)
        mins = statistics.median(walls) / 60 if walls else float("nan")
        out.append(f"| {g} | {label} | {p:.3f} | {lo:.2f}-{hi:.2f} | {n} | {_rr(rule)} | {v} | {mins:.1f} |")
        e = {"game": g, "test": label, "A": a, "B": b, "score": round(p, 3), "ci": [round(lo, 3), round(hi, 3)],
             "n": n, "verdict": v, "seeds": sorted({r["seed"] for r in rows})}
        old = _rows(ORIG / "raw", g, a, b)
        if old:                                   # (a) and the control: earlier n=8, and the pool (info only)
            s0, n0, p0, lo0, hi0 = score(old, a)
            pp, plo, phi = __import__("scbench.play", fromlist=["wilson"]).wilson(s + s0, n + n0)
            e["earlier"] = {"score": round(p0, 3), "ci": [round(lo0, 3), round(hi0, 3)], "n": n0}
            e["pooled_info_only"] = {"score": round(pp, 3), "ci": [round(plo, 3), round(phi, 3)], "n": n + n0}
            out.append(f"| {g} | ↳ earlier run (n={n0}) | {p0:.3f} | {lo0:.2f}-{hi0:.2f} | {n0} | | not used to decide | |")
            out.append(f"| {g} | ↳ pooled, information only | {pp:.3f} | {plo:.2f}-{phi:.2f} | {n + n0} | | not used to decide | |")
        summ["tests"].append(e)
    head = ["Lossless size L (median end-of-game in-game estimate, original runs) and 25% budgets:", "",
            "| game | L (Qwen est.) | budget B = round(0.25 L) |", "|---|---|---|"]
    head += [f"| {g} | {sizes[g]:g} | {bud[g]} |" for g in sizes]
    text = "\n".join(head + [""] + out)
    print(text)
    (EXP / "tables.md").write_text(text + "\n")
    (EXP / "summary.json").write_text(json.dumps(summ, indent=1))


def main(argv=None):
    cmd = (argv or sys.argv[1:] or ["budgets"])[0]
    if cmd == "budgets":
        sizes = lossless_sizes()
        for g, b in budgets(sizes).items():
            print(g, sizes[g], b)
    elif cmd == "plan":
        EXP.mkdir(parents=True, exist_ok=True)
        (EXP / "plan.json").write_text(json.dumps(plan(), indent=1) + "\n")
        print(json.dumps(plan(), indent=1))
    elif cmd == "report":
        report()


if __name__ == "__main__":
    main()
