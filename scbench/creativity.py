"""Creativity v3: does the player find moves that BEAT the conventional advice?

Why a new measure. Novelty v2 (scbench/novelty.py) counts the best move as "conventional", so a NOVEL
move is by construction never better than the best conventional move, only about as good (within eps)
and different. It measures variety among equivalent moves. The player who sees that the book is wrong
here and plays the winning alternative scores zero. v3 measures exactly that case.

For each position and an ADVISOR (the strategy book, or a reference player such as `greedy`):

    advice        the moves the advisor recommends (book: labels from `scbench judge`)
    gap           V(best move) - V(best advised move)
    opportunity   gap > eps and gap > z * SE: the advice clearly falls short here
    gain          V(chosen) - V(best advised move)
    INSIGHT       opportunity, chosen not advised, gain > eps and gain > z * SE
    blunder       chosen not advised and gain < -eps and -gain > z * SE (deviating made it worse)

Reported per condition:
    opportunity rate        how often the advice can be beaten at all (a property of game + advisor)
    INSIGHT / opportunity   headline creativity score
    deviation rate          how often the player leaves the advice
    mean gain of deviation  > 0: deviations are good judgement; < 0: they are mistakes

A player that is merely erratic deviates a lot with negative gain; a player that only follows the
book never deviates; only good independent judgement gives INSIGHT with a non-negative mean gain.

Uses the rollout values already stored in novelty.jsonl: no new simulation and no API cost.
Limits: (i) values come from heuristic rollouts, so plans the heuristic cannot see are undervalued;
(ii) the best of many noisy values is biased upwards, hence the z rule; (iii) the stored SEs are
paired against the best move only; for two other moves they are combined as if independent.

    python -m scbench.creativity --exp results/experiments/<name> --advisor book|greedy|search
"""

from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

EPS = 0.05
Z = 2.0


def _gain(rec, a, b):
    """V(a) - V(b) and its standard error, from regrets measured against the best move."""
    a, b = str(a), str(b)
    if a == b:
        return 0.0, 0.0
    return rec["regret"][b] - rec["regret"][a], math.hypot(rec["se"][a], rec["se"][b])


def score_position(rec, advised, eps=EPS, z=Z):
    """Creativity flags for one novelty.jsonl record; None if there is no usable advice."""
    adv = [int(a) for a in (advised or []) if str(a) in rec["regret"]]
    if not adv:
        return None
    top = min(adv, key=lambda a: rec["regret"][str(a)])
    gap, gap_se = _gain(rec, rec["best"], top)
    gain, se = _gain(rec, rec["chosen"], top)
    deviates = rec["chosen"] not in adv
    opp = gap > eps and gap > z * gap_se
    return {"opportunity": opp, "deviates": deviates, "gap": gap, "gain": gain, "gain_se": se,
            "insight": bool(opp and deviates and gain > eps and gain > z * se),
            "blunder": bool(deviates and gain < -eps and -gain > z * se)}


def advice_for(rec, advisor, labels=None):
    if advisor == "book":
        lab = (labels or {}).get(rec["key"])
        return lab["book_moves"] if lab else None
    a = rec["refs"].get(advisor)
    return None if a is None else [a]


def summarise(recs, advisor="book", labels=None, eps=EPS, z=Z):
    """{condition: metrics}; rates with n so that small denominators are visible."""
    agg = defaultdict(lambda: defaultdict(float))
    for r in recs:
        s = score_position(r, advice_for(r, advisor, labels), eps, z)
        a = agg[r["condition"]]
        a["moves"] += 1
        if s is None:
            continue
        a["advised"] += 1
        a["opp"] += s["opportunity"]
        a["insight"] += s["insight"]
        a["blunder"] += s["blunder"]
        if s["deviates"]:
            a["dev"] += 1
            a["dev_gain"] += s["gain"]
    out = {}
    for c, a in agg.items():
        d = lambda x, y: (x / y) if y else None
        out[c] = {"moves": int(a["moves"]), "advised": int(a["advised"]), "opportunities": int(a["opp"]),
                  "opportunity_rate": d(a["opp"], a["advised"]), "insight_rate": d(a["insight"], a["opp"]),
                  "deviation_rate": d(a["dev"], a["advised"]), "deviation_gain": d(a["dev_gain"], a["dev"]),
                  "blunder_rate": d(a["blunder"], a["advised"])}
    return out


def load(exp):
    exp = Path(exp)
    rd = lambda p: [json.loads(x) for x in open(p, encoding="utf-8")] if p.exists() else []
    return rd(exp / "novelty.jsonl"), {r["key"]: r for r in rd(exp / "book_labels.jsonl")}


def table(summary, advisor):
    f = lambda x, s="": "-" if x is None else format(x, s or ".3f")
    rows = [f"**Creativity v3: beating the advice of `{advisor}`** (scbench/creativity.py)", "",
            "| condition | moves with advice | opportunity rate | INSIGHT / opportunity (n) | deviation rate | "
            "mean gain of deviation | blunder rate |", "|---|---|---|---|---|---|---|"]
    for c in sorted(summary):
        m = summary[c]
        rows.append(f"| {c} | {m['advised']}/{m['moves']} | {f(m['opportunity_rate'])} | {f(m['insight_rate'])} "
                    f"({m['opportunities']}) | {f(m['deviation_rate'])} | {f(m['deviation_gain'], '+.3f')} | "
                    f"{f(m['blunder_rate'])} |")
    return "\n".join(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    ap.add_argument("--advisor", default="book", choices=["book", "greedy", "search"])
    a = ap.parse_args(argv)
    recs, labels = load(a.exp)
    print(table(summarise(recs, a.advisor, labels), a.advisor))


if __name__ == "__main__":
    main()
