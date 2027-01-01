"""Batch-5 memory games, set A (branch v02-batch5-impl-a): Ransom Assize, Scionwood Fair, Crossways Almanac.
Plans (screen and filters) and summaries, played by membench.longrun --plan (unchanged).

    ./run.sh python -m membench.batch5a plan-screen ransom_assize scionwood_fair       # append to plan_screen.json
    LONGRUN_OUT=results/experiments/v02_batch5_impl_a/raw ./run.sh python -m membench.longrun \
        --plan results/experiments/v02_batch5_impl_a/plan_screen.json --processes 2
    ./run.sh python -m membench.batch5a summary                                         # tables (all raw files)

Screen (memory games A's screen, unchanged): load 0: greedy vs gmcts:50 (8), lfmcts:20 all vs k0 (12),
random vs gmcts:50 (4), gmcts:100 vs gmcts:10 (8); load 1: lfmcts:20 all vs k0 (4). Seat balance: first-player
score pooled over the games of a load.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_batch5_impl_a"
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


# Filter programme (pre-registered in docs/v0.2/logs/batch5-impl-a.md before any filter game).
L1N = {"g": 12, "h": 14, "hs": 20, "ctl": 8, "a": 24, "bg": 12, "br": 8}
LN = {2: {"g": 8, "h": 10, "hs": 16}, 3: {"g": 8, "h": 10, "hs": 12}}
SEED = {"g": 1000, "h": 2000, "hs": 3000, "ctl": 4000, "a": 5000, "bg": 6000, "br": 7000}
LF = "lfmcts:20:{}" + S


def filter_entries(base):
    """Order = priority: load-1 core and controls, (b), (a), load-3 core, load-2 core. HS entries are added
    by hs_entries once the budget is fixed from the load's (g) games."""
    g1 = f"{base}_1"
    out = [
        {"game": g1, "a": LF.format("all"), "b": LF.format("k0"), "n": L1N["g"], "seed": SEED["g"], "block": 10},
        {"game": g1, "a": LF.format("all"), "b": LF.format("r8000"), "n": L1N["h"], "seed": SEED["h"], "block": 10},
        {"game": g1, "a": "greedy", "b": "gmcts:50" + S, "n": L1N["bg"], "seed": SEED["bg"], "block": 11},
        {"game": g1, "a": "random", "b": "gmcts:50" + S, "n": L1N["br"], "seed": SEED["br"], "block": 11},
        {"game": g1, "a": "gmcts:20" + S, "b": LF.format("all"), "n": L1N["ctl"], "seed": SEED["ctl"], "block": 11},
        {"game": g1, "a": "gmcts:100" + S, "b": "gmcts:10" + S, "n": L1N["a"], "seed": SEED["a"], "block": 13},
    ]
    for lv, blk in ((3, 14), (2, 16)):
        g = f"{base}_{lv}"
        out += [
            {"game": g, "a": LF.format("all"), "b": LF.format("k0"), "n": LN[lv]["g"], "seed": SEED["g"] + 10000 * lv,
             "block": blk},
            {"game": g, "a": LF.format("all"), "b": LF.format("r8000"), "n": LN[lv]["h"], "seed": SEED["h"] + 10000 * lv,
             "block": blk},
        ]
    return out


def hs_budget(game, raw=None):
    """B = round(0.25 x L), L = median end-of-game summary_qwen_est (both seats) over the load's (g) games."""
    import statistics
    stem = f"{game}__{LF.format('all')}__{LF.format('k0')}".replace(":", "-")
    f = (raw or EXP / "raw") / f"{stem}.jsonl"
    vals = [v for line in f.read_text().splitlines() if line.strip() for v in json.loads(line)["summary_qwen_est"]]
    L = statistics.median(vals)
    return round(0.25 * L), L, len(vals)


def hs_entries(game):
    base, lv = game.rsplit("_", 1)
    lv = int(lv)
    B, L, nrec = hs_budget(game)
    n = L1N["hs"] if lv == 1 else LN[lv]["hs"]
    blk = {1: 12, 3: 15, 2: 17}[lv]
    return {"game": game, "a": LF.format("all"), "b": LF.format(f"s{B}"), "n": n, "seed": SEED["hs"] + 10000 * (lv if lv > 1 else 0),
            "block": blk}, (B, L, nrec)


def add_entries(path, entries):
    EXP.mkdir(parents=True, exist_ok=True)
    old = json.loads(path.read_text()) if path.exists() else []
    have = {(e["game"], e["a"], e["b"]) for e in old}
    for e in entries:
        if (e["game"], e["a"], e["b"]) not in have:
            old.append(e)
    path.write_text(json.dumps(old, indent=1))
    return path


def wilson(s, n, z=1.96):
    from scbench.play import wilson as w
    return w(s, n, z)


def rows_by_pair(raw=None):
    rows = defaultdict(list)
    for f in sorted((raw or EXP / "raw").glob("*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                rows[(r["game"], f.stem)].append(r)
    return rows


def summary(raw=None, out_name="summary.json"):
    rows = rows_by_pair(raw)
    out, seat = [], defaultdict(lambda: [0.0, 0])
    for (game, stem), rs in sorted(rows.items()):
        a, b = stem.split("__")[1:]
        sA = n = first = 0.0
        secs, mv = defaultdict(float), defaultdict(int)
        for r in rs:
            ret = r["returns"]
            fp = 1.0 if ret[0] > 0 else (0.5 if ret[0] == 0 else 0.0)
            first += fp
            base, lv = game.rsplit("_", 1)
            seat[base, lv][0] += fp
            seat[base, lv][1] += 1
            for i, sp in enumerate(r["specs"]):
                secs[sp] += r["agent_seconds"][i]
                mv[sp] += r["agent_moves"][i]
                if sp.replace(":", "-") == a:
                    sA += 1.0 if ret[i] > 0 else (0.5 if ret[i] == 0 else 0.0)
                    n += 1
        p, lo, hi = wilson(sA, n) if n else (float("nan"),) * 3
        dec = sorted(r["num_moves"] for r in rs)
        tok = sorted(t for r in rs for t in r.get("tok_qwen_est", []))
        summ = sorted(t for r in rs for t in r.get("summary_qwen_est", []))
        out.append({"game": game, "A": a, "B": b, "n": int(n), "score_A": round(p, 3), "ci": [round(lo, 3), round(hi, 3)],
                    "first_player": round(first / len(rs), 3), "median_decisions": dec[len(dec) // 2],
                    "median_tok_qwen_est": tok[len(tok) // 2] if tok else None,
                    "median_summary_qwen_est": summ[len(summ) // 2] if summ else None,
                    "sec_per_move": {k: round(secs[k] / max(1, mv[k]), 3) for k in secs},
                    "mean_game_min": round(sum(r["wall"] for r in rs) / len(rs) / 60, 2),
                    "process_min": round(sum(r["wall"] for r in rs) / 60, 1)})
    seats = []
    for (base, lv), (s, n) in sorted(seat.items()):
        p, lo, hi = wilson(s, n)
        seats.append({"game": base, "load": lv, "n": n, "first_player": round(p, 3), "ci": [round(lo, 3), round(hi, 3)]})
    (EXP / out_name).write_text(json.dumps({"pairs": out, "seats": seats}, indent=1))
    for o in out:
        print(f"{o['game']:22s} {o['A']:30s} vs {o['B']:30s} n={o['n']:2d} A={o['score_A']:.2f} "
              f"[{o['ci'][0]:.2f},{o['ci'][1]:.2f}] first={o['first_player']:.2f} dec={o['median_decisions']} "
              f"tok={o['median_tok_qwen_est']} min/game={o['mean_game_min']} s/move={o['sec_per_move']}")
    for s in seats:
        print(f"seat {s['game']:20s} load {s['load']} n={s['n']} first-player {s['first_player']:.2f} {s['ci']}")
    return out, seats


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "plan-screen":
        ents = [e for b in sys.argv[2:] for e in screen_entries(b)]
        print(add_entries(EXP / "plan_screen.json", ents))
    elif cmd == "plan-filters":
        ents = [e for b in sys.argv[2:] for e in filter_entries(b)]
        print(add_entries(EXP / "plan_filters.json", ents))
    elif cmd == "plan-hs":
        for g in sys.argv[2:]:
            e, info = hs_entries(g)
            add_entries(EXP / "plan_filters.json", [e])
            print(g, "B, L, records =", info, e)
    elif cmd == "summary":
        summary()
    else:
        raise SystemExit(f"unknown command {cmd}")
