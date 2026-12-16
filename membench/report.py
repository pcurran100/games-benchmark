"""Markdown table of all memory-dependence runs in membench/results/memdep/.

    ./run.sh python -m membench.report
"""

from __future__ import annotations

import json
from pathlib import Path

from membench.memdep import OUT, summarize


def rows():
    out = []
    for p in sorted(OUT.glob("*.jsonl")):
        if p.name == "summary.jsonl":
            continue
        parts = p.stem.split("__")
        game, a, b = parts[0], parts[1].replace("-", ":"), parts[2].replace("-", ":")
        aids = len(parts) > 3 and parts[3] == "aids"
        s = summarize(p, a, b)
        s["game"] = game
        s["aids"] = aids
        lines = [json.loads(l) for l in p.read_text().splitlines()]
        s["sec_per_game"] = round(sum(r["seconds"] for r in lines) / max(1, len(lines)), 1)
        out.append(s)
    return out


def main():
    print("| game | A (score reported) | B | aids | n | score A | 95% CI | draws | decisions/game | s/move A | s/move B | s/game | sampler share | MH accept |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for s in rows():
        a, b = s["A"], s["B"]
        sh = ", ".join(f"{k.split(':')[-1]} {v:.2f}" for k, v in s["sampler_share"].items())
        ac = ", ".join(f"{k.split(':')[-1]} {v:.2f}" for k, v in s["accept"].items())
        print(f"| {s['game']} | {a} | {b} | {'on' if s['aids'] else ''} | {s['n']} | {s['score_A']:.3f} | "
              f"{s['ci'][0]:.2f}–{s['ci'][1]:.2f} | {s['draws']} | {s['mean_decisions']} | "
              f"{s['sec_per_move'][a]:.2f} | {s['sec_per_move'][b]:.2f} | {s['sec_per_game']} | {sh} | {ac} |")


if __name__ == "__main__":
    main()
