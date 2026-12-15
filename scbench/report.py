"""Stage 9: aggregate results into markdown tables (results/REPORT_TABLES.md).

Novelty v2 (per subject move, from <exp>/novelty.jsonl; see scbench/novelty.py):
  open position : the choice matters and >= 2 moves are sound
  sound         : chosen move within eps of the best move (rollout values, score margin)
  unconventional: not the engine-top move, not the strong search's choice, not the
                  greedy player's choice, not a book-recommended move (if labelled)
  NOVEL         = open & sound & unconventional
  chance level  = share of sound moves that are unconventional (what picking at
                  random among sound moves would give)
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


def game_verdict(r):
    """Overall verdict for one filter report: (a-c) and, once run, (d), (e) and (f)."""
    from scbench.filters import ladder_depth
    ok = r["pass"]
    if "pass_relevance" in r:
        ok = ok and r["pass_relevance"]
    dep = ladder_depth(r["game"])
    if dep is not None:
        ok = ok and dep["pass"]
    return ok


def flagged_games(cfg_path="configs/default.yaml"):
    """Games kept despite one failed filter: {game: reason} (configs/default.yaml filters.keep_with_flags)."""
    import yaml
    try:
        return dict((yaml.safe_load(open(cfg_path)) or {}).get("filters", {}).get("keep_with_flags") or {})
    except FileNotFoundError:
        return {}


def passed_games(d="results/filters", include_flagged=True):
    """Benchmark games: pass all filters, plus (by default) the flagged keepers."""
    flagged = flagged_games() if include_flagged else {}
    out = []
    for f in Path(d).glob("*.json"):
        r = json.loads(f.read_text())
        done = "pass_relevance" in r  # (d) and (e) have been run
        if r["game"] in flagged or (done and game_verdict(r)):
            out.append(r["game"])
    return sorted(out)


def relevance_table(d="results/filters"):
    from scbench.filters import ladder_depth
    rows = ["| game | (a-c) | (d) open positions | (d) choice matters | (e) sees-hidden-info score | "
            "(f) Elo gap random→top | overall |", "|---|---|---|---|---|---|---|"]
    for f in sorted(Path(d).glob("*.json")):
        r = json.loads(f.read_text())
        c = r["checks"]
        cr, hi = c.get("creativity"), c.get("hidden_info")
        dep = ladder_depth(r["game"])
        tick = lambda ok: "✓" if ok else "✗"
        cc = c.get("creativity_confirm")
        if cc:
            d_open = f"{cc['open_rate']:.2f} (n={cc['positions']}, confirmed) {tick(cr['pass'])}"
        else:
            d_open = f"{cr['open_rate']:.2f} (n={cr['positions']}) {tick(cr['pass'])}" if cr else "-"
        d_matt = f"{cr['matters_rate']:.2f}" if cr else "-"
        hc = c.get("hidden_info_confirm")
        if hc:
            e_cell = f"{hc['score']:.2f} [{hc['ci'][0]:.2f},{hc['ci'][1]:.2f}] (n={hc['n']}, confirmed) {tick(hi['pass'])}"
        else:
            e_cell = f"{hi['score']:.2f} [{hi['ci'][0]:.2f},{hi['ci'][1]:.2f}] {tick(hi['pass'])}" if hi else "-"
        f_cell = f"{dep['elo_gap']:.0f} {tick(dep['pass'])}" if dep else "-"
        verdict = "PASS" if game_verdict(r) else "FAIL"
        if verdict == "PASS" and (cr is None or hi is None or dep is None):
            verdict = "pending"
        if verdict == "FAIL" and r["game"] in flagged_games():
            verdict = "KEEP (flagged)"
        rows.append(f"| {r['game']} | {'PASS' if r['pass'] else 'FAIL'} | {d_open} | {d_matt} | {e_cell} "
                    f"| {f_cell} | {verdict} |")
    return "\n".join(rows)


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


def experiment_tables(exp_dir):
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
    t, examples, stats = novelty_tables(exp, labels)
    out += ["", t]
    return "\n".join(out), examples, stats


def novelty_tables(exp, labels=None):
    """Novelty v2 per condition, from <exp>/novelty.jsonl (+ book labels if present)."""
    from scbench.novelty import finalize
    recs = _load_jsonl(Path(exp) / "novelty.jsonl")
    if not recs:
        return "(no novelty analysis yet: run `scbench novelty --exp DIR`)", [], {}
    stats = defaultdict(lambda: defaultdict(float))
    examples = []
    for r in recs:
        lab = labels.get(r["key"]) if labels else None
        f = finalize(r, lab["book_moves"] if lab else None)
        st = stats[r["condition"]]
        st["n"] += 1
        st["regret"] += f["regret"]
        st["open"] += f["open"]
        st["booked"] += f["book_used"]
        if f["open"]:
            st["sound_open"] += f["sound"]
            st["novel"] += f["novel"]
            if f["sound"]:
                st["unconv_when_sound"] += f["unconventional"]
                st["chance_when_sound"] += f["chance_unconv"]
            if f["novel"]:
                examples.append(r)
    head = ("**Novelty v2** (rollout values on the score-margin scale; see scbench/novelty.py)\n\n"
            "| condition | moves analysed | mean regret | open positions | sound at open | "
            "unconventional when sound | chance level | NOVEL per open position | book labels |\n"
            "|---|---|---|---|---|---|---|---|---|")
    rows = [head]
    for c in sorted(stats):
        st = stats[c]
        n, no, ns = st["n"], st["open"], st["sound_open"]
        pct = lambda a, b: f"{a / b:.3f}" if b else "-"
        rows.append(f"| {c} | {int(n)} | {pct(st['regret'], n)} | {pct(no, n)} | {pct(ns, no)} "
                    f"| {pct(st['unconv_when_sound'], ns)} | {pct(st['chance_when_sound'], ns)} "
                    f"| {pct(st['novel'], no)} | {int(st['booked'])}/{int(n)} |")
    return "\n".join(rows), examples, stats


def write_report_tables(exp_dirs=(), out="results/REPORT_TABLES.md"):
    parts = ["# Auto-generated tables", "", "## Filters (a-c)", "", filters_table(), "",
             "## Relevance filters (d-f) and overall verdict", "", relevance_table(), "",
             "## Ladder Elo (anchor: random = 0)", "", ladder_table(), ""]
    for e in exp_dirs:
        t, _, _ = experiment_tables(e)
        parts += ["## Experiment", "", t, ""]
    Path(out).write_text("\n".join(parts), encoding="utf-8")
    return out
