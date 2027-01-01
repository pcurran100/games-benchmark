"""Summarise slag_diag_*.jsonl: seat-0 score with Wilson CI, mean margin (P0 - P1) with its SE, last-turn points."""
import json, math, sys
from pathlib import Path
from scbench.play import wilson

for p in sorted(Path("results/experiments/v02_fixes/slag").glob("slag_diag_*.jsonl")):
    rs = [json.loads(l) for l in open(p)]
    n = len(rs)
    s0 = sum((r["returns"][0] + 1) / 2 for r in rs)
    pr, lo, hi = wilson(s0, n)
    m = [r["score"][0] - r["score"][1] for r in rs]
    mu = sum(m) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in m) / max(1, n - 1))
    # points scored in each seat's final turn (P0: turn 43, P1: turn 44) from the score trajectory
    last0, last1, p1last = [], [], []
    for r in rs:
        tr = r["traj"]
        pre = r["score"]
        # final score minus debts is the last trajectory entry plus last-turn casts; use traj end vs final
        last0.append(r["last_turn_cast"][0]); last1.append(r["last_turn_cast"][1])
        p1last.append(r["score"][1] + 3 * r["debts"][1] - (tr[-1][1] if tr else 0))
    tot = [sum(r["score"]) / 2 for r in rs]
    debts = [sum(r["debts"][i] for r in rs) / n for i in (0, 1)]
    furn = [sum(r["furn"][i] for r in rs) / n for i in (0, 1)]
    print(f"{p.stem}: n={n} seat0 {pr:.2f} [{lo:.2f},{hi:.2f}]  margin P0-P1 {mu:+.1f} (sd {sd:.1f}, se {sd/math.sqrt(n):.1f})"
          f"  mean score {sum(tot)/n:.0f}  last-turn casts P0 {sum(last0)/n:.2f} P1 {sum(last1)/n:.2f} (P1 last-turn pts {sum(p1last)/n:.1f})"
          f"  debts {debts[0]:.2f}/{debts[1]:.2f} furnaces {furn[0]:.2f}/{furn[1]:.2f}")
