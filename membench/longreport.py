"""Summarise the v0.2 long-game runs (results/experiments/v02_long_games/raw) into tables.

    ./run.sh python -m membench.longreport            # prints markdown tables, writes tables.md + summary.json

Thresholds are the pre-registered ones (docs/v0.2/logs/long-games.md). Token counts here are the in-game
Qwen2.5 estimates; exact Qwen2.5 counts of sample logs are added by membench/longtokens.py.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

from scbench.play import wilson

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_long_games"
M = ":w8:t0.08:rel"
JUMP = 20000   # seconds; the WSL clock jumped ~35,000 s once on 2026-12-31 (5 load-1 games affected)
BIN_NAMES = ["<1k", "1-4k", "4-16k", ">16k"]


def L(mode):
    return f"lfmcts:20:{mode}{M}"


TESTS = [  # (label, A, B, rule)
    ("(g) MD(0): full vs present only", L("all"), L("k0"), ("ge_ci", 0.65)),
    ("(h) full vs recent 8k tokens", L("all"), L("r8000"), ("ge", 0.60)),
    ("HS full vs 1k-token summary", L("all"), L("s1000"), ("ge", 0.60)),
    ("sampler control gmcts vs lfmcts:all", "gmcts:20" + M, L("all"), ("range", 0.40, 0.60)),
    ("(a) gmcts:100 vs gmcts:10", "gmcts:100" + M, "gmcts:10" + M, ("ge_ci", 0.65)),
    ("(b) greedy vs gmcts:50", "greedy", "gmcts:50" + M, ("le", 0.35)),
    ("(b) random vs gmcts:50", "random", "gmcts:50" + M, ("le", 0.35)),
]


def load_rows(game, a, b):
    p = EXP / "raw" / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text().splitlines()]


def score(rows, a):
    s = n = 0.0
    for r in rows:
        for seat, sp in enumerate(r["specs"]):
            if sp == a:
                ret = r["returns"][seat]
                s += 1.0 if ret > 0 else (0.5 if ret == 0 else 0.0)
                n += 1
    return (s, int(n)) + (wilson(s, n) if n else (float("nan"),) * 3)


def verdict(rule, p, lo, hi, n):
    if not n:
        return "not run"
    kind = rule[0]
    if kind == "ge_ci":
        ok = p >= rule[1] and lo > 0.5
        near = abs(p - rule[1]) <= 0.05
    elif kind == "ge":
        ok = p >= rule[1]
        near = abs(p - rule[1]) <= 0.05
    elif kind == "le":
        ok = p <= rule[1]
        near = abs(p - rule[1]) <= 0.05
    else:
        ok = rule[1] <= p <= rule[2]
        near = min(abs(p - rule[1]), abs(p - rule[2])) <= 0.05
    return ("pass" if ok else "FAIL") + (" (near)" if near else "")


def game_names():
    names = set()
    for p in (EXP / "raw").glob("*.jsonl"):
        names.add(p.name.split("__")[0])
    return sorted(names)


def main(argv=None):
    out = []
    summ = {}
    games = game_names()
    fams = sorted({g.rsplit("_", 1)[0] for g in games})
    for fam in fams:
        out.append(f"\n### {fam}\n")
        out.append("| load | test | score of A | 95% CI | n | rule | verdict |")
        out.append("|---|---|---|---|---|---|---|")
        for lv in (1, 2, 3):
            g = f"{fam}_{lv}"
            for label, a, b, rule in TESTS:
                rows = load_rows(g, a, b)
                if not rows:
                    continue
                s, n, p, lo, hi = score(rows, a)
                v = verdict(rule, p, lo, hi, n)
                summ.setdefault(g, {})[label] = {"score": round(p, 3), "ci": [round(lo, 3), round(hi, 3)], "n": n,
                                                 "verdict": v}
                rr = (f">= {rule[1]}, CI > 0.5" if rule[0] == "ge_ci" else f">= {rule[1]}" if rule[0] == "ge"
                      else f"<= {rule[1]}" if rule[0] == "le" else f"{rule[1]}-{rule[2]}")
                out.append(f"| {lv} | {label} | {p:.3f} | {lo:.2f}-{hi:.2f} | {n} | {rr} | {v} |")
        # length, runtime, seat balance, summary size
        out.append("")
        out.append("| load | games | decisions (median) | history tokens, Qwen est. (median, range) | complete summary, "
                   "Qwen est. (median) | summary / history | first-player score (all games) | s/move (lfmcts:20) | min/game |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for lv in (1, 2, 3):
            g = f"{fam}_{lv}"
            rows = []
            for p in (EXP / "raw").glob(f"{g}__*.jsonl"):
                rows += [json.loads(l) for l in p.read_text().splitlines()]
            if not rows:
                continue
            dec = sorted(r["num_moves"] for r in rows)
            tok = sorted(t for r in rows for t in r.get("tok_qwen_est", []))
            sm = sorted(t for r in rows for t in r.get("summary_qwen_est", []))
            fp = sum(1.0 if r["returns"][0] > 0 else (0.5 if r["returns"][0] == 0 else 0) for r in rows)
            p, lo, hi = wilson(fp, len(rows))
            secs = mv = 0.0
            mins = []
            for r in rows:
                if r["wall"] > JUMP:       # host clock jumped during this game: timing invalid, outcome fine
                    continue
                for seat, sp in enumerate(r["specs"]):
                    if sp.startswith("lfmcts:20"):
                        secs += r["agent_seconds"][seat]
                        mv += r["agent_moves"][seat]
                if all(sp.startswith("lfmcts:20") for sp in r["specs"]):
                    mins.append(r["wall"] / 60)
            med = lambda v: v[len(v) // 2]
            ratio = med(sm) / med(tok) if sm and tok else float("nan")
            summ.setdefault(g, {})["length"] = {"decisions": med(dec), "tok_qwen_est": med(tok),
                                                "tok_range": [tok[0], tok[-1]], "summary": med(sm) if sm else None,
                                                "first_player": [round(p, 3), round(lo, 3), round(hi, 3), len(rows)],
                                                "s_per_move": round(secs / max(1, mv), 3),
                                                "min_per_game": round(sum(mins) / max(1, len(mins)), 1)}
            out.append(f"| {lv} | {len(rows)} | {med(dec)} | {med(tok):,} ({tok[0]:,}-{tok[-1]:,}) | "
                       f"{med(sm) if sm else '-':,} | {ratio:.3f} | {p:.2f} ({lo:.2f}-{hi:.2f}) | "
                       f"{secs / max(1, mv):.3f} | {sum(mins) / max(1, len(mins)):.1f} |")
        # forgetting errors: memory conditions vs full memory
        out.append("")
        out.append("Forgetting errors (moves the player's own log proves wrong): errors / opportunities, by token "
                   "distance to the fact; in brackets the rate a uniformly random choice would give.")
        out.append("")
        out.append("| load | player | kind | " + " | ".join(BIN_NAMES) + " | all |")
        out.append("|---|---|---|" + "---|" * (len(BIN_NAMES) + 1))
        for lv in (1, 2, 3):
            g = f"{fam}_{lv}"
            agg = defaultdict(lambda: defaultdict(lambda: [0, 0, 0.0]))
            for p in (EXP / "raw").glob(f"{g}__lfmcts*.jsonl"):
                for line in p.read_text().splitlines():
                    r = json.loads(line)
                    for seat, sp in enumerate(r["specs"]):
                        mode = sp.split(":")[2]
                        for kind, bins in r.get("errors", [{}, {}])[seat].items():
                            for bi, (o, e, c) in bins.items():
                                for key in (bi, "all"):
                                    cell = agg[(mode, kind)][key]
                                    cell[0] += o
                                    cell[1] += e
                                    cell[2] += c
            for (mode, kind), bins in sorted(agg.items()):
                cells = []
                for key in [str(i) for i in range(len(BIN_NAMES))] + ["all"]:
                    o, e, c = bins.get(key, [0, 0, 0.0])
                    cells.append(f"{e}/{o} ({c / o:.2f})" if o else "-")
                summ.setdefault(g, {}).setdefault("errors", {})[f"{mode}/{kind}"] = {
                    k: v for k, v in bins.items()}
                out.append(f"| {lv} | {mode} | {kind} | " + " | ".join(cells) + " |")
    text = "\n".join(out)
    print(text)
    (EXP / "tables.md").write_text(text + "\n")
    (EXP / "summary.json").write_text(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
