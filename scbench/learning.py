"""Learning rate in match mode: does play improve game after game, and does that need the earlier games?

Input: an experiment run with `match_length: K` (scbench/experiment.py). For every condition:

    learning gain   mean(second half of the match) - mean(first half), for score and for regret
                    (value lost per move; negative = improving). Regret uses every move, so it is far
                    less noisy than win/loss.
    carry effect    condition minus control ON THE SAME DEALS, second half only. Comparing a condition
                    only with its own first half mixes learning with the luck of which deals came late;
                    the paired comparison does not. The control is the condition without carry_games.

Confidence intervals resample whole matches (games of one match are not independent).

A carry effect needs something to learn. Check first that the opponent is exploitable:
`python -m scbench.exploit` measures how much a player gains from knowing the opponent.

    python -m scbench.learning --exp results/experiments/<name> [--control LABEL]
"""

from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path


def _score(r):
    return 1.0 if r > 0 else (0.5 if r == 0 else 0.0)


def _boot(vals, n=2000, seed=0):
    """Mean and 95% CI of per-match values."""
    if not vals:
        return None
    rng = random.Random(seed)
    m = sum(vals) / len(vals)
    if len(vals) < 2:
        return m, float("nan"), float("nan")
    b = sorted(sum(rng.choice(vals) for _ in vals) / len(vals) for _ in range(n))
    return m, b[int(.025 * n)], b[int(.975 * n)]


def collect(games, nov=()):
    """{condition: {(game, opponent, match): {game_index: {"score":, "regret":}}}}"""
    out = defaultdict(lambda: defaultdict(dict))
    where = {}
    for g in games:
        if "game_index" not in g:
            continue
        mk = (g["game"], g["opponent"], g["match"])
        out[g["condition"]][mk][g["game_index"]] = {"score": _score(g["subject_return"]), "regret": None}
        where[(g["condition"], g["game"], g["opponent"], g["seed"])] = (mk, g["game_index"])
    acc = defaultdict(list)
    for r in nov:
        k = where.get((r["condition"], r["game"], r["opponent"], r["seed"]))
        if k:
            acc[(r["condition"], *k)].append(r["chosen_regret"])
    for (c, mk, i), v in acc.items():
        out[c][mk][i]["regret"] = sum(v) / len(v)
    return out


def _mean(d, idx, key):
    v = [d[i][key] for i in idx if i in d and d[i][key] is not None]
    return sum(v) / len(v) if v else None


def analyse(games, nov=(), control=None):
    data = collect(games, nov)
    if not data:
        return {}
    K = 1 + max(i for c in data.values() for d in c.values() for i in d)
    early, late = range(0, K // 2), range(K - K // 2, K)
    res = {}
    for c, ms in data.items():
        r = {"matches": len(ms), "K": K, "curve": {}}
        for key in ("score", "regret"):
            r["curve"][key] = [_avg([d[i][key] for d in ms.values() if i in d and d[i][key] is not None]) for i in range(K)]
            pairs = [(_mean(d, late, key), _mean(d, early, key)) for d in ms.values()]
            r[f"gain_{key}"] = _boot([a - b for a, b in pairs if a is not None and b is not None])
            if control and c != control and control in data:
                o = data[control]
                pr = [(_mean(d, late, key), _mean(o[m], late, key)) for m, d in ms.items() if m in o]
                r[f"carry_{key}"] = _boot([a - b for a, b in pr if a is not None and b is not None])
        res[c] = r
    return res


def _avg(v):
    return sum(v) / len(v) if v else None


def default_control(games):
    """The LLM-style control is the condition labelled '<x>_nocarry' or 'nocarry', if there is one."""
    labels = sorted({g["condition"] for g in games})
    return next((c for c in labels if c.endswith("nocarry")), None)


def report(games, nov=(), control=None):
    control = control or default_control(games)
    res = analyse(games, nov, control)
    ci = lambda x: "-" if not x else f"{x[0]:+.3f} [{x[1]:+.3f},{x[2]:+.3f}]"
    cv = lambda v: " ".join("-" if x is None else f"{x:.2f}" for x in v)
    rows = [f"**Learning over a match** (scbench/learning.py; control: `{control}`)", "",
            "| condition | matches | score by game | learning gain (score) | regret by game | learning gain (regret, "
            "negative = better) | vs control, 2nd half: score | vs control, 2nd half: regret |",
            "|---|---|---|---|---|---|---|---|"]
    for c in sorted(res):
        r = res[c]
        rows.append(f"| {c} | {r['matches']} | {cv(r['curve']['score'])} | {ci(r['gain_score'])} | "
                    f"{cv(r['curve']['regret'])} | {ci(r['gain_regret'])} | {ci(r.get('carry_score'))} | "
                    f"{ci(r.get('carry_regret'))} |")
    return "\n".join(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    ap.add_argument("--control", default=None)
    a = ap.parse_args(argv)
    rd = lambda p: [json.loads(x) for x in open(p, encoding="utf-8")] if p.exists() else []
    e = Path(a.exp)
    print(report(rd(e / "games.jsonl"), rd(e / "novelty.jsonl"), a.control))


if __name__ == "__main__":
    main()
