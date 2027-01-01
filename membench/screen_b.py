"""Cheap screen for the batch-4 memory games B (Harbour Cant, Canker & Comb, Bonded Relay, Hearsay Hustings).

    LONGRUN_OUT=results/experiments/v02_memgames_b/raw ./run.sh python -m membench.screen_b plan <game> [...]
    LONGRUN_OUT=... ./run.sh python -m membench.longrun --plan results/experiments/v02_memgames_b/plan.json --processes 1
    ./run.sh python -m membench.screen_b report

One process only (the machine is shared). Games use membench.longrun (mirrored pairs, full action lists and seeds,
history tokens, forgetting errors), so every game is replayable and the long-games filter plan can reuse the files.

Screen per game (small n, a first look, not a filter):
  load 0: greedy vs gmcts:50 (b), random vs gmcts:50 (b), gmcts:100 vs gmcts:10 (a, rough),
          lfmcts:20:all vs lfmcts:20:k0 (memory dependence at load 0)
  load 1: lfmcts:20:all vs k0 (n 10); first looks at (h) all vs r8000 and HS all vs s1000 (n 10 each)
Seat balance: first-player score pooled over all load-0 games of the game.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

from scbench.play import wilson

ROOT = Path(__file__).resolve().parent.parent
EXP = ROOT / "results" / "experiments" / "v02_memgames_b"
RAW = Path(os.environ.get("LONGRUN_OUT", EXP / "raw"))
M = ":w8:t0.08:rel"


def L(mode, sims=20):
    return f"lfmcts:{sims}:{mode}{M}"


def screen_entries(game, n0=None, n1=10):
    n0 = n0 or {"b_greedy": 10, "b_random": 6, "a": 8, "md0": 12}
    g0, g1 = f"{game}_0", f"{game}_1"
    return [
        {"block": 0, "game": g0, "a": "greedy", "b": "gmcts:50" + M, "n": n0["b_greedy"], "label": "(b) greedy vs gmcts:50"},
        {"block": 0, "game": g0, "a": "random", "b": "gmcts:50" + M, "n": n0["b_random"], "label": "(b) random vs gmcts:50"},
        {"block": 0, "game": g0, "a": L("all"), "b": L("k0"), "n": n0["md0"], "label": "MD load 0: all vs k0"},
        {"block": 1, "game": g0, "a": "gmcts:100" + M, "b": "gmcts:10" + M, "n": n0["a"], "label": "(a) gmcts:100 vs gmcts:10"},
        {"block": 2, "game": g1, "a": L("all"), "b": L("k0"), "n": n1, "label": "MD load 1: all vs k0"},
        {"block": 3, "game": g1, "a": L("all"), "b": L("r8000"), "n": 10, "label": "(h) look, load 1: all vs r8000"},
        {"block": 3, "game": g1, "a": L("all"), "b": L("s1000"), "n": 10, "label": "HS look, load 1: all vs s1000"},
    ]


def rows(game, a, b):
    p = RAW / f"{game}__{a.replace(':', '-')}__{b.replace(':', '-')}.jsonl"
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def score(rs, a):
    s = n = 0.0
    for r in rs:
        for seat, sp in enumerate(r["specs"]):
            if sp == a:
                ret = r["returns"][seat]
                s += 1.0 if ret > 0 else (0.5 if ret == 0 else 0.0)
                n += 1
    return s, int(n)


def report(games):
    out = []
    for game in games:
        first = nf = 0.0
        out.append(f"\n### {game}\n")
        out.append("| test | n | score of A | 95% CI | median decisions | median Qwen tokens (est.) | s/move A | s/move B | min/game |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for e in screen_entries(game):
            rs = rows(e["game"], e["a"], e["b"])
            if not rs:
                out.append(f"| {e['label']} | 0 | not run | | | | | | |")
                continue
            s, n = score(rs, e["a"])
            p, lo, hi = wilson(s, n)
            dec = sorted(r["num_moves"] for r in rs)
            tok = sorted(t for r in rs for t in r.get("tok_qwen_est", []))
            sec = {e["a"]: [0.0, 0], e["b"]: [0.0, 0]}
            for r in rs:
                for seat, sp in enumerate(r["specs"]):
                    sec[sp][0] += r["agent_seconds"][seat]
                    sec[sp][1] += r["agent_moves"][seat]
                if e["game"].endswith("_0"):
                    first += 1.0 if r["returns"][0] > 0 else (0.5 if r["returns"][0] == 0 else 0.0)
                    nf += 1
            spm = [sec[k][0] / max(1, sec[k][1]) for k in (e["a"], e["b"])]
            wall = sum(r["wall"] for r in rs) / len(rs) / 60
            out.append(f"| {e['label']} | {n} | {p:.2f} | {lo:.2f}–{hi:.2f} | {dec[len(dec) // 2]} | "
                       f"{tok[len(tok) // 2] if tok else '-'} | {spm[0]:.3f} | {spm[1]:.3f} | {wall:.1f} |")
        if nf:
            p, lo, hi = wilson(first, nf)
            out.append(f"\nFirst-player score, all load-0 games pooled: {p:.2f} ({lo:.2f}–{hi:.2f}), n = {int(nf)}.")
    text = "\n".join(out)
    print(text)
    (EXP / "screen_tables.md").write_text(text + "\n")


def main(argv):
    if argv[0] == "plan":
        plan_path = EXP / "plan.json"
        plan = json.loads(plan_path.read_text()) if plan_path.exists() else []
        have = {(e["game"], e["a"], e["b"]) for e in plan}
        for game in argv[1:]:
            for e in screen_entries(game):
                if (e["game"], e["a"], e["b"]) not in have:
                    plan.append({k: v for k, v in e.items() if k != "label"})
        EXP.mkdir(parents=True, exist_ok=True)
        plan_path.write_text(json.dumps(plan, indent=1))
        print(f"{len(plan)} entries in {plan_path}")
    elif argv[0] == "report":
        report(argv[1:] or ["harbour_cant", "canker_comb", "bonded_relay", "hearsay_hustings"])


if __name__ == "__main__":
    main(sys.argv[1:])
