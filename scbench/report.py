"""Stage 9: aggregate results into markdown tables (results/REPORT_TABLES.md).

Novelty (first look, per subject move with engine analysis):
  regret          = max_a V(a) - V(chosen)           (engine values, mover's view)
  value_preserving: regret <= eps
  surprising:       analysis-agent policy prob of chosen move < tau
  off_book:         chosen not in judge's book_moves (requires book labels)
  novel           = value_preserving & surprising & off_book
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path

from scbench.play import wilson


def _load_jsonl(p):
    p = Path(p)
    return [json.loads(l) for l in open(p)] if p.exists() else []


def filters_table(d="results/filters"):
    rows = ["| game | (a) strong vs weak | (b) heuristics vs ismcts | (c) P0 score | draws | mean decisions | verdict |",
            "|---|---|---|---|---|---|---|"]
    for f in sorted(Path(d).glob("*.json")):
        r = json.loads(f.read_text())
        c = r["checks"]
        a = c["skill"]
        hv = c.get("heuristic_confirm") or c["heuristic"]
        tag = " (confirmed, n=60)" if "heuristic_confirm" in c else ""
        h = ", ".join(f"{k} {v['score']:.2f}" for k, v in hv.items()) + tag
        b = c["balance"]
        rows.append(f"| {r['game']} | {a['score']:.2f} [{a['ci'][0]:.2f},{a['ci'][1]:.2f}] {'✓' if a['pass'] else '✗'} "
                    f"| {h} {'✓' if all(v['pass'] for v in hv.values()) else '✗'} "
                    f"| {b['p0_score']:.2f} [{b['ci'][0]:.2f},{b['ci'][1]:.2f}] {'✓' if b['pass'] else '✗'} "
                    f"| {b['draw_rate']:.2f} | {c['random']['mean_decisions']:.0f} | {'PASS' if r['pass'] else 'FAIL'} |")
    return "\n".join(rows)


def passed_games(d="results/filters"):
    return sorted(json.loads(f.read_text())["game"] for f in Path(d).glob("*.json")
                  if json.loads(f.read_text())["pass"])


def ladder_table(d="results/ladder"):
    files = sorted(Path(d).glob("*.json"))
    if not files:
        return "(no ladder results)"
    levels = json.loads(files[0].read_text())["levels"]
    rows = ["| game | " + " | ".join(levels) + " | monotone |", "|---" * (len(levels) + 2) + "|"]
    for f in files:
        r = json.loads(f.read_text())
        rows.append(f"| {r['game']} | " + " | ".join(f"{r['elo'][l]:.0f}" for l in r["levels"]) +
                    f" | {'yes' if r['monotone_elo'] else 'no'} |")
    return "\n".join(rows)


def move_metrics(m, eps=0.1, tau=0.1, labels=None):
    # Prefer search-independent flat values (experiment option flat_value_k); fall
    # back to UCT root values, which are coupled to the visit-count surprise proxy.
    ev = m.get("flat_values") or m.get("engine_values")
    if not ev:
        return None
    vals = {int(a): v for a, v in ev.items() if v is not None}
    if not vals or m["action"] not in vals:
        return None
    best = max(vals.values())
    regret = best - vals[m["action"]]
    pol = m.get("engine_policy_chosen", 1.0)
    # Branching-normalised surprise: policy prob relative to uniform (1/|A|). The raw
    # threshold is confounded with branching factor: with ~18 legal moves and a shallow
    # analysis search, visits are near-uniform and every move has p < 0.1.
    rel = pol * len(m["legal"])
    out = {"regret": regret, "value_preserving": regret <= eps,
           "surprising": pol < tau, "surprising_rel": rel < 0.5}
    if labels is not None:
        from scbench.harness.judge_book import move_key
        lab = labels.get(move_key(m))
        if lab is not None:
            out["follows_book"] = lab["follows_book"]
            out["off_book"] = m["action"] not in lab["book_moves"]
            out["novel"] = out["value_preserving"] and out["surprising"] and out["off_book"]
    return out


def experiment_tables(exp_dir, eps=0.1, tau=0.1):
    exp = Path(exp_dir)
    games = _load_jsonl(exp / "games.jsonl")
    moves = _load_jsonl(exp / "moves.jsonl")
    labels = {r["key"]: r for r in _load_jsonl(exp / "book_labels.jsonl")} or None
    out = [f"### Experiment `{exp.name}`", ""]
    # win rates: condition x opponent (pooled over games), and per game
    agg = defaultdict(lambda: [0.0, 0])
    per_game = defaultdict(lambda: [0.0, 0])
    cost = defaultdict(float)
    for g in games:
        s = 1.0 if g["subject_return"] > 0 else (0.5 if g["subject_return"] == 0 else 0.0)
        agg[(g["condition"], g["opponent"])][0] += s
        agg[(g["condition"], g["opponent"])][1] += 1
        per_game[(g["condition"], g["opponent"], g["game"])][0] += s
        per_game[(g["condition"], g["opponent"], g["game"])][1] += 1
        cost[g["condition"]] += g.get("cost_usd", 0.0)
    conds = sorted({c for c, _ in agg})
    opps = sorted({o for _, o in agg}, key=lambda o: int(o.split(":")[1]) if ":" in o else 0)
    out += ["**Score (win=1, draw=.5) with 95% Wilson CI, pooled over games**", "",
            "| condition | " + " | ".join(f"vs {o}" for o in opps) + " | API $ |",
            "|---" * (len(opps) + 2) + "|"]
    for c in conds:
        cells = []
        for o in opps:
            s, n = agg.get((c, o), [0, 0])
            p, lo, hi = wilson(s, n)
            cells.append(f"{p:.2f} [{lo:.2f},{hi:.2f}] (n={n})" if n else "-")
        out.append(f"| {c} | " + " | ".join(cells) + f" | {cost[c]:.2f} |")
    out += ["", "**Per game**", "",
            "| game | condition | " + " | ".join(f"vs {o}" for o in opps) + " |",
            "|---" * (len(opps) + 2) + "|"]
    for gname in sorted({k[2] for k in per_game}):
        for c in conds:
            cells = []
            for o in opps:
                s, n = per_game.get((c, o, gname), [0, 0])
                cells.append(f"{s / n:.2f} ({n})" if n else "-")
            out.append(f"| {gname} | {c} | " + " | ".join(cells) + " |")
    # novelty
    stats = defaultdict(lambda: defaultdict(float))
    examples = []
    for m in moves:
        mm = move_metrics(m, eps, tau, labels)
        if mm is None:
            continue
        st = stats[m["condition"]]
        st["n"] += 1
        st["regret"] += mm["regret"]
        st["value_preserving"] += mm["value_preserving"]
        st["surprising"] += mm["surprising"]
        st["vp_and_surprising"] += mm["value_preserving"] and mm["surprising"]
        st["surprising_rel"] += mm["surprising_rel"]
        st["vp_and_surprising_rel"] += mm["value_preserving"] and mm["surprising_rel"]
        if "off_book" in mm:
            st["labelled"] += 1
            st["off_book"] += mm["off_book"]
            st["follows_yes"] += mm["follows_book"] == "yes"
            st["novel"] += mm["novel"]
            if mm["novel"]:
                examples.append((m, mm))
        st["fallback"] += m.get("parse_ok") is False
    out += ["", f"**Move quality and novelty** (eps={eps} value units on [-1,1], tau={tau} policy prob)", "",
            "| condition | moves | mean regret | value-preserving | surprising (p<tau) | VP & surprising "
            "| surprising (p·|A|<0.5) | VP & surprising-rel "
            "| labelled | follows book | off-book | NOVEL (VP & surpr. & off-book) | fallbacks |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(stats):
        st = stats[c]
        n = st["n"]
        L = st["labelled"]
        fmt = lambda k, d: f"{st[k] / d:.3f}" if d else "-"
        out.append(f"| {c} | {int(n)} | {fmt('regret', n)} | {fmt('value_preserving', n)} | {fmt('surprising', n)} "
                   f"| {fmt('vp_and_surprising', n)} | {fmt('surprising_rel', n)} | {fmt('vp_and_surprising_rel', n)} "
                   f"| {int(L)} | {fmt('follows_yes', L)} | {fmt('off_book', L)} "
                   f"| {fmt('novel', L)} | {int(st['fallback'])} |")
    return "\n".join(out), examples, stats


def write_report_tables(exp_dirs=(), out="results/REPORT_TABLES.md"):
    parts = ["# Auto-generated tables", "", "## Filters", "", filters_table(), "",
             "## Ladder Elo (anchor: random = 0)", "", ladder_table(), ""]
    for e in exp_dirs:
        t, _, _ = experiment_tables(e)
        parts += ["## Experiment", "", t, ""]
    Path(out).write_text("\n".join(parts), encoding="utf-8")
    return out
