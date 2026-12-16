"""Forgetting errors in Glacier March: memory failures that can be counted exactly, without search.

A player whose log proves a pair's grade makes a forgetting error when it
    ropes an edge it has already seen to be Hollow   (loses the rope and the turn), or
    probes a pair whose grade it already knows       (buys information it has).
Both are provable from the player's own observation log (with the quakes applied). A rare deliberate
collapse of a known-Hollow edge is also counted, so a full-memory searcher gives the floor, and the
share of such moves among the legal moves gives the level of a player choosing at random.

Every opportunity carries its recall distance: how many log entries (and quakes) ago the fact was last
shown. This gives the forgetting curve of a memory method: error rate by distance.

    python -m membench.errors --exp results/experiments/<name>
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

BINS = ((0, 15), (16, 63), (64, 10 ** 9))      # log entries since the fact was last shown


def options(state, p):
    """{action: (kind, log entries since the fact, quakes since)} for all legal moves that would be
    forgetting errors. Facts still visible on the board cannot be errors: those edges are not legal, and
    the mirror of a claimed edge is excluded because the board shows that its pair is Firm."""
    G, NE = state.G, state.G.NE
    obs = state._obs[p]
    last = {}
    for li, sl in state.seen[p]:
        last[sl] = li
    shown = state.remembered(p, 0)             # grades that follow from the current board alone
    out = {}
    for a in state.legal_actions():
        if a == 2 * NE:
            continue
        k = G.pos_of[a % NE]
        if k < 0:
            continue
        sl = state.slab[k]
        if not (state.know[p] >> sl) & 1 or (shown >> sl) & 1:
            continue
        kind = "probe" if a >= NE else ("rope" if (state.hol >> sl) & 1 else None)
        if kind:
            li = last[sl]
            out[a] = (kind, len(obs) - 1 - li, sum(x.startswith("Quake") for x in obs[li + 1:]))
    return out


def analyse(moves):
    """{condition: {"all"/"rope"/"probe"/bin: [errors, moves with such an option, sum of chance level]}}"""
    from scbench.novelty import _rebuild
    from scbench.play import load_game
    out = defaultdict(lambda: defaultdict(lambda: [0, 0, 0.0]))
    for m in moves:
        if not m["game"].startswith("glacier_march"):
            continue
        s = _rebuild(load_game(m["game"]), m["history_actions"])
        op = options(s, m["seat"])
        n = len(s.legal_actions())
        groups = {"all": list(op)}
        for kind in ("rope", "probe"):
            groups[kind] = [a for a, v in op.items() if v[0] == kind]
        for lo, hi in BINS:
            groups[f"{lo}+" if hi > 10 ** 6 else f"{lo}-{hi}"] = [a for a, v in op.items() if lo <= v[1] <= hi]
        groups["after a quake"] = [a for a, v in op.items() if v[2] > 0]
        for g, acts in groups.items():
            if acts:
                c = out[m["condition"]][g]
                c[0] += m["action"] in acts
                c[1] += 1
                c[2] += len(acts) / n
    return out


def table(res):
    cols = ["all", "rope", "probe"] + [f"{lo}+" if hi > 10 ** 6 else f"{lo}-{hi}" for lo, hi in BINS] + ["after a quake"]
    rows = ["**Forgetting errors** (membench/errors.py): error rate where the move was possible, relative to random "
            "choice (1.00 = random, 0 = never forgets); number of positions in brackets. Columns with numbers: log "
            "entries since the fact was last shown.", "",
            "| condition | " + " | ".join(cols) + " |", "|---" * (len(cols) + 1) + "|"]
    for c in sorted(res):
        cell = []
        for k in cols:
            e, n, ch = res[c].get(k, (0, 0, 0))
            cell.append(f"{e / ch:.2f} ({n})" if n else "-")
        rows.append(f"| {c} | " + " | ".join(cell) + " |")
    return "\n".join(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    a = ap.parse_args(argv)
    print(table(analyse(json.loads(x) for x in open(Path(a.exp) / "moves.jsonl", encoding="utf-8"))))


if __name__ == "__main__":
    main()
