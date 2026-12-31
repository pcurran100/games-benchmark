"""Cheap screen of the batch-4 memory games (branch v02-memgames-a), one process.

    ./run.sh python -m membench.memgames_screen plan spurious_hands seedline ...   # write plan.json
    LONGRUN_OUT=results/experiments/v02_memgames_a/raw ./run.sh python -m membench.longrun \
        --plan results/experiments/v02_memgames_a/plan.json --processes 1
    ./run.sh python -m membench.memgames_screen summary                             # tables

Screen (small n; mirrored pairs, same deal with seats swapped):
  load 0: greedy vs gmcts:50 (8), random vs gmcts:50 (4), lfmcts:20 all vs k0 (12), gmcts:100 vs gmcts:10 (8)
  load 1: lfmcts:20 all vs k0 (4)
Seat balance: first-player score pooled over all screen games of a load.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_memgames_a"
S = ":w8:t0.08:rel"


def screen_entries(base):
    g0, g1 = f"{base}_0", f"{base}_1"
    return [
        {"game": g0, "a": "greedy", "b": "gmcts:50" + S, "n": 8, "block": 0},
        {"game": g0, "a": "lfmcts:20:all" + S, "b": "lfmcts:20:k0" + S, "n": 12, "block": 0},
        {"game": g0, "a": "random", "b": "gmcts:50" + S, "n": 4, "block": 1},
        {"game": g1, "a": "lfmcts:20:all" + S, "b": "lfmcts:20:k0" + S, "n": 4, "block": 2},
        {"game": g0, "a": "gmcts:100" + S, "b": "gmcts:10" + S, "n": 8, "block": 3},
    ]


def write_plan(bases):
    EXP.mkdir(parents=True, exist_ok=True)
    path = EXP / "plan.json"
    old = json.loads(path.read_text()) if path.exists() else []
    have = {(e["game"], e["a"], e["b"]) for e in old}
    for b in bases:
        for e in screen_entries(b):
            if (e["game"], e["a"], e["b"]) not in have:
                old.append(e)
    path.write_text(json.dumps(old, indent=1))
    return path


def wilson(s, n, z=1.96):
    from scbench.play import wilson as w
    return w(s, n, z)


def summary():
    rows = defaultdict(list)
    for f in sorted((EXP / "raw").glob("*.jsonl")):
        for line in f.read_text().splitlines():
            r = json.loads(line)
            rows[(r["game"], r["specs_pair"] if "specs_pair" in r else f.stem)].append(r)
    out, seat = [], defaultdict(lambda: [0.0, 0])
    for (game, stem), rs in sorted(rows.items()):
        a, b = stem.split("__")[1:]
        sA = n = first = 0.0
        secs, mv = defaultdict(float), defaultdict(int)
        for r in rs:
            ret = r["returns"]
            fp = 1.0 if ret[0] > 0 else (0.5 if ret[0] == 0 else 0.0)
            first += fp
            seat[game.rsplit("_", 1)[0], game.rsplit("_", 1)[1]][0] += fp
            seat[game.rsplit("_", 1)[0], game.rsplit("_", 1)[1]][1] += 1
            for i, sp in enumerate(r["specs"]):
                secs[sp] += r["agent_seconds"][i]
                mv[sp] += r["agent_moves"][i]
                if sp.replace(":", "-") == a:
                    sA += 1.0 if ret[i] > 0 else (0.5 if ret[i] == 0 else 0.0)
                    n += 1
        p, lo, hi = wilson(sA, n) if n else (float("nan"),) * 3
        dec = sorted(r["num_moves"] for r in rs)
        tok = sorted(t for r in rs for t in r.get("tok_qwen_est", []))
        out.append({"game": game, "A": a, "B": b, "n": int(n), "score_A": round(p, 3), "ci": [round(lo, 3), round(hi, 3)],
                    "first_player": round(first / len(rs), 3), "median_decisions": dec[len(dec) // 2],
                    "median_tok_qwen_est": tok[len(tok) // 2] if tok else None,
                    "sec_per_move": {k: round(secs[k] / max(1, mv[k]), 3) for k in secs},
                    "mean_game_min": round(sum(r["wall"] for r in rs) / len(rs) / 60, 2)})
    seats = []
    for (base, lv), (s, n) in sorted(seat.items()):
        p, lo, hi = wilson(s, n)
        seats.append({"game": base, "load": lv, "n": n, "first_player": round(p, 3), "ci": [round(lo, 3), round(hi, 3)]})
    (EXP / "screen_summary.json").write_text(json.dumps({"pairs": out, "seats": seats}, indent=1))
    for o in out:
        print(f"{o['game']:24s} {o['A']:34s} vs {o['B']:34s} n={o['n']:2d} A={o['score_A']:.2f} "
              f"[{o['ci'][0]:.2f},{o['ci'][1]:.2f}] first={o['first_player']:.2f} dec={o['median_decisions']} "
              f"min/game={o['mean_game_min']} s/move={o['sec_per_move']}")
    for s in seats:
        print(f"seat {s['game']:20s} load {s['load']} n={s['n']} first-player {s['first_player']:.2f} {s['ci']}")


if __name__ == "__main__":
    if sys.argv[1] == "plan":
        print(write_plan(sys.argv[2:]))
    else:
        summary()
