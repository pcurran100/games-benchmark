"""Full long-games filter plan for the batch-4 memory games B still in (pre-registered in
docs/v0.2/logs/memgames-b.md before any result), and its summary.

    ./run.sh python -m membench.filters_b plan harbour_cant bonded_relay [hearsay_hustings]
    LONGRUN_OUT=results/experiments/v02_memgames_b/filters/raw ./run.sh python -m membench.longrun \
        --plan results/experiments/v02_memgames_b/filters/plan_full.json --processes 3
    ./run.sh python -m membench.filters_b report

The plan is the long-games re-plan for cost (docs/v0.2/logs/long-games.md, 31 Dec 2026), unchanged, with 20-simulation
players. Thresholds: (g) MD(0) >= 0.65 with 95% Wilson CI above 0.5; (h) all vs r8000 >= 0.60; HS all vs s1000 >= 0.60;
sampler control 0.40-0.60; (a) >= 0.65 with CI above 0.5; (b) <= 0.35; (c) first player 0.40-0.60 pooled over all games
of a load; (j) MD(0) and history length at load 3 >= load 1 beyond noise. Near-miss (within 0.05): double n, pool.
Fresh deals: seed base 1000 (the screen used 0).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from scbench.play import wilson

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_memgames_b" / "filters"
RAW = Path(os.environ.get("LONGRUN_OUT", EXP / "raw"))
M = ":w8:t0.08:rel"
SEED = 1000


def L(mode):
    return f"lfmcts:20:{mode}{M}"


# (label, a, b, rule, n per load {load: n}, block per load)
TESTS = [
    ("(g) MD(0): all vs k0", L("all"), L("k0"), ("ge_ci", 0.65), {1: 12, 2: 8, 3: 8}),
    ("(h) all vs r8000", L("all"), L("r8000"), ("ge", 0.60), {1: 14, 2: 10, 3: 10}),
    ("HS all vs s1000", L("all"), L("s1000"), ("ge", 0.60), {1: 14, 2: 10, 3: 10}),
    ("sampler control gmcts:20 vs lfmcts:20:all", "gmcts:20" + M, L("all"), ("range", 0.40, 0.60), {1: 8}),
    ("(a) gmcts:100 vs gmcts:10", "gmcts:100" + M, "gmcts:10" + M, ("ge_ci", 0.65), {1: 8}),
    ("(b) greedy vs gmcts:50", "greedy", "gmcts:50" + M, ("le", 0.35), {1: 12}),
    ("(b) random vs gmcts:50", "random", "gmcts:50" + M, ("le", 0.35), {1: 8}),
]
CORE = 3        # the first three tests are the core memory tests
BLOCK = {(1, True): 0, (1, False): 1, (3, True): 2, (2, True): 3}


def entries(game):
    out = []
    for i, (label, a, b, rule, ns) in enumerate(TESTS):
        for lv, n in ns.items():
            out.append({"block": BLOCK[(lv, i < CORE)], "game": f"{game}_{lv}", "a": a, "b": b, "n": n, "seed": SEED})
    return out


def rows(game, a, b):
    p = RAW / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}.jsonl"
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def verdict(rule, p, lo, n):
    if not n:
        return "not run"
    k = rule[0]
    if k == "ge_ci":
        ok, near = p >= rule[1] and lo > 0.5, abs(p - rule[1]) <= 0.05
    elif k == "ge":
        ok, near = p >= rule[1], abs(p - rule[1]) <= 0.05
    elif k == "le":
        ok, near = p <= rule[1], abs(p - rule[1]) <= 0.05
    else:
        ok, near = rule[1] <= p <= rule[2], min(abs(p - rule[1]), abs(p - rule[2])) <= 0.05
    return ("pass" if ok else "FAIL") + (" (near)" if near else "")


def report(games):
    out = []
    summ = {}
    for game in games:
        out.append(f"\n### {game}\n")
        out.append("| load | test | n | score of A | 95% CI | verdict | median decisions | median Qwen tokens (est.) | min/game |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        first = {}
        for label, a, b, rule, ns in TESTS:
            for lv in sorted(ns):
                rs = rows(f"{game}_{lv}", a, b)
                s = n = 0.0
                for r in rs:
                    for seat, sp in enumerate(r["specs"]):
                        if sp == a:
                            ret = r["returns"][seat]
                            s += 1.0 if ret > 0 else (0.5 if ret == 0 else 0.0)
                            n += 1
                    f = first.setdefault(lv, [0.0, 0])
                    f[0] += 1.0 if r["returns"][0] > 0 else (0.5 if r["returns"][0] == 0 else 0.0)
                    f[1] += 1
                if not rs:
                    out.append(f"| {lv} | {label} | 0 | | | not run | | | |")
                    continue
                p, lo, hi = wilson(s, n)
                dec = sorted(r["num_moves"] for r in rs)
                tok = sorted(t for r in rs for t in r.get("tok_qwen_est", []))
                wall = sum(r["wall"] for r in rs) / len(rs) / 60
                v = verdict(rule, p, lo, n)
                summ[f"{game}_{lv}|{label}"] = {"n": int(n), "score": round(p, 3), "ci": [round(lo, 3), round(hi, 3)], "verdict": v}
                out.append(f"| {lv} | {label} | {int(n)} | {p:.2f} | {lo:.2f}–{hi:.2f} | {v} | {dec[len(dec) // 2]} | "
                           f"{tok[len(tok) // 2] if tok else '-'} | {wall:.1f} |")
        for lv, (s, n) in sorted(first.items()):
            p, lo, hi = wilson(s, n)
            v = verdict(("range", 0.40, 0.60), p, lo, n)
            summ[f"{game}_{lv}|(c) first player"] = {"n": n, "score": round(p, 3), "ci": [round(lo, 3), round(hi, 3)], "verdict": v}
            out.append(f"\n(c) first-player score, load {lv}, all games pooled: {p:.2f} ({lo:.2f}–{hi:.2f}), n = {n}: {v}.")
    text = "\n".join(out)
    print(text)
    EXP.mkdir(parents=True, exist_ok=True)
    (EXP / "tables.md").write_text(text + "\n")
    (EXP / "summary.json").write_text(json.dumps(summ, indent=1))


def main(argv):
    if argv[0] == "plan":
        path = EXP / "plan_full.json"
        plan = json.loads(path.read_text()) if path.exists() else []
        have = {(e["game"], e["a"], e["b"]) for e in plan}
        for game in argv[1:]:
            plan += [e for e in entries(game) if (e["game"], e["a"], e["b"]) not in have]
        EXP.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(plan, indent=1))
        print(f"{len(plan)} entries in {path}")
    elif argv[0] == "report":
        report(argv[1:] or ["harbour_cant", "bonded_relay", "hearsay_hustings"])


if __name__ == "__main__":
    main(sys.argv[1:])
