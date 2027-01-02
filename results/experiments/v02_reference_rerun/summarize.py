"""Old (results/filters, results/ladder) vs repaired (this directory) reference measurements.

    ./run.sh python results/experiments/v02_reference_rerun/summarize.py

Writes summary.json and summary.md next to this file. Elo intervals: parametric bootstrap (each played
pair's score redrawn as binomial(n, observed score), Elo refitted with the same Bradley-Terry code and prior),
500 draws, 2.5-97.5 percentiles. Creativity v3 intervals: Wilson on positions (positions from the same game
are not independent, so these are optimistic).
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

from scbench.creativity import summarise
from scbench.games import BENCHMARK_SETS
from scbench.play import elo_from_pairwise, wilson

HERE = Path("results/experiments/v02_reference_rerun")
GAMES = BENCHMARK_SETS["v0.1"]
ELO_MIN = 400


def load(p):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else None


def elo_ci(lad, B=500, seed=0):
    rng = np.random.default_rng(seed)
    lv = lad["levels"]
    k = len(lv)
    pairs = []
    for key, v in lad["pairs"].items():
        a, b = key.split(" vs ")
        pairs.append((lv.index(a), lv.index(b), v["n"], v["score_a"]))
    gaps, tops = [], defaultdict(list)
    for _ in range(B):
        W = np.zeros((k, k))
        for i, j, n, p in pairs:
            s = rng.binomial(n, p)
            W[i, j] += s
            W[j, i] += n - s
        e = elo_from_pairwise(lv, W, anchor=lv[0], iters=300)
        gaps.append(e[lv[-1]] - e[lv[0]])
        for name in lv:
            tops[name].append(e[name])
    q = lambda x: [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
    return q(gaps), {n: q(v) for n, v in tops.items()}


def adjacent_only(lad):
    """An all-pairs ladder refitted on the adjacent pairs + random vs top only (the design of the re-run),
    so that old and repaired gaps come from the same pair design."""
    if lad.get("pair_design") == "adjacent":
        return lad
    lv = lad["levels"]
    k = len(lv)
    keep = {f"{lv[i]} vs {lv[i + 1]}" for i in range(k - 1)} | {f"{lv[0]} vs {lv[-1]}"}
    pairs = {key: v for key, v in lad["pairs"].items() if key in keep}
    W = np.zeros((k, k))
    for key, v in pairs.items():
        a, b = key.split(" vs ")
        i, j = lv.index(a), lv.index(b)
        W[i, j] += v["score_a"] * v["n"]
        W[j, i] += (1 - v["score_a"]) * v["n"]
    elo = elo_from_pairwise(lv, W, anchor=lv[0])
    return {**lad, "pairs": pairs, "elo": elo, "pair_design": "adjacent (refit of all-pairs run)",
            "monotone_elo": all(elo[lv[i]] < elo[lv[i + 1]] for i in range(k - 1))}


def ladder_row(lad):
    lv = lad["levels"]
    gap = lad["elo"][lv[-1]] - lad["elo"][lv[0]]
    ci, per = elo_ci(lad)
    return {"levels": lv, "elo": {n: round(lad["elo"][n]) for n in lv}, "elo_ci": per, "gap": gap, "gap_ci": ci,
            "pass_f": gap >= ELO_MIN, "monotone": lad["monotone_elo"],
            "pairs": {k: [round(v["score_a"], 2), v["n"]] for k, v in lad["pairs"].items()},
            "n_per_pair": lad["n_per_pair"], "pair_design": lad.get("pair_design", "all")}


def filt_row(rep):
    if rep is None:
        return None
    c = rep["checks"]
    sk = c.get("skill_confirm") or c["skill"]
    hv = c.get("heuristic_confirm") or c["heuristic"]
    ba = c.get("balance_confirm") or c["balance"]
    worst = max((h for h in hv if not hv[h].get("skipped")), key=lambda h: hv[h]["score"], default=None)
    return {"a": {"score": sk["score"], "ci": sk["ci"], "n": sk["n"], "pass": c["skill"]["pass"],
                  "skipped": bool(c["skill"].get("skipped"))},
            "b": {h: {"score": v["score"], "ci": v["ci"], "n": v["n"], "pass": v["pass"],
                      "skipped": bool(v.get("skipped"))} for h, v in hv.items()},
            "b_worst": worst,
            "c": {"p0": ba["p0_score"], "ci": ba["ci"], "n": ba["n"], "pass": c["balance"]["pass"],
                  "draws": c["balance"].get("draw_rate")},
            "pass_abc": rep["pass"],
            "d_pass": c.get("creativity", {}).get("pass"), "e_pass": c.get("hidden_info", {}).get("pass"),
            "reasons": rep["reasons"]}


def creativity():
    recs, games = [], []
    for g in GAMES:
        d = HERE / "creativity" / g
        if (d / "novelty.jsonl").exists():
            recs += [json.loads(x) for x in open(d / "novelty.jsonl")]
        if (d / "games.jsonl").exists():
            games += [json.loads(x) for x in open(d / "games.jsonl")]
    if not recs:
        return None
    out = {"positions": len(recs), "games_covered": sorted({r["game"] for r in recs})}
    for adv in ("greedy", "search"):
        s = summarise(recs, adv)
        for c, m in s.items():
            k = round((m["insight_rate"] or 0) * m["opportunities"])
            m["insight_ci"] = list(wilson(k, m["opportunities"])[1:]) if m["opportunities"] else None
        out[f"v3_{adv}"] = s
    sc = defaultdict(lambda: [0.0, 0])
    for r in games:
        sc[r["condition"]][0] += 1.0 if r["subject_return"] > 0 else (0.5 if r["subject_return"] == 0 else 0.0)
        sc[r["condition"]][1] += 1
    out["score_vs_opponent"] = {c: {"score": s / n, "ci": list(wilson(s, n)[1:]), "n": n} for c, (s, n) in sc.items()}
    reg = defaultdict(list)
    for r in recs:
        reg[r["condition"]].append(r["regret"][str(r["chosen"])])
    out["mean_regret"] = {c: float(np.mean(v)) for c, v in reg.items()}
    sound = defaultdict(lambda: [0, 0])
    for r in recs:
        if r["open"]:
            sound[r["condition"]][0] += int(r["sound"] if "sound" in r else r["chosen"] in r.get("sound_moves", []))
            sound[r["condition"]][1] += 1
    out["sound_at_open"] = {c: [a / b if b else None, b] for c, (a, b) in sound.items()}
    return out


def fmt_ci(ci):
    return f"[{ci[0]:.2f}, {ci[1]:.2f}]"


def main():
    res = {"games": {}}
    for g in GAMES:
        row = {}
        for tag, ld, fd in (("old", "results/ladder", "results/filters"),
                            ("new", HERE / "ladder", HERE / "filters")):
            lad = load(Path(ld, f"{g}.json"))
            row[tag] = {"ladder": ladder_row(lad) if lad else None, "filters": filt_row(load(Path(fd, f"{g}.json")))}
            if tag == "old" and lad and lad.get("pair_design") != "adjacent":
                row[tag]["ladder_adjacent_refit"] = ladder_row(adjacent_only(lad))
        res["games"][g] = row
    res["creativity"] = creativity()
    (HERE / "summary.json").write_text(json.dumps(res, indent=1))

    L = ["# Reference re-run: old vs repaired search (generated by summarize.py)", ""]
    L += ["## Ladder (Elo, random = 0; 95% bootstrap interval of the random-to-top gap)", "",
          "| game | old gap | repaired gap | old 10/50/200/1000 | repaired 10/50/200/1000 | (f) old → repaired |",
          "|---|---|---|---|---|---|"]
    for g, row in res["games"].items():
        o, n = row["old"]["ladder"], row["new"]["ladder"]
        if not o or not n:
            L.append(f"| {g} | {o and round(o['gap'])} | not run | | | |")
            continue
        el = lambda r: " / ".join(str(r["elo"][x]) for x in r["levels"][1:])
        pf = lambda r: "pass" if r["pass_f"] else "FAIL"
        ra = row["old"].get("ladder_adjacent_refit")
        og = f"{o['gap']:.0f} [{o['gap_ci'][0]:.0f}, {o['gap_ci'][1]:.0f}]" + (f" (adjacent refit {ra['gap']:.0f})" if ra else "")
        L.append(f"| {g} | {og} | {n['gap']:.0f} "
                 f"[{n['gap_ci'][0]:.0f}, {n['gap_ci'][1]:.0f}] | {el(o)} | {el(n)} | {pf(o)} → {pf(n)} |")
    L += ["", "## Filters (a)-(c) (pooled with near-miss confirmations where run)", "",
          "| game | (a) old | (a) repaired | (b) worst old | (b) worst repaired | (c) old | (c) repaired | (a-c) old → repaired |",
          "|---|---|---|---|---|---|---|---|"]
    for g, row in res["games"].items():
        o, n = row["old"]["filters"], row["new"]["filters"]
        if not n:
            L.append(f"| {g} | | not run | | | | | |")
            continue
        a = lambda f: "skipped" if f["a"]["skipped"] else f"{f['a']['score']:.2f} {fmt_ci(f['a']['ci'])} n={f['a']['n']}"
        b = lambda f: (f"{f['b_worst']} {f['b'][f['b_worst']]['score']:.2f} n={f['b'][f['b_worst']]['n']}"
                       + (" (some skipped)" if any(v["skipped"] for v in f["b"].values()) else "")) if f["b_worst"] else "skipped"
        c = lambda f: f"{f['c']['p0']:.2f} {fmt_ci(f['c']['ci'])} n={f['c']['n']}"
        v = lambda f: "PASS" if f["pass_abc"] else "FAIL"
        L.append(f"| {g} | {a(o)} | {a(n)} | {b(o)} | {b(n)} | {c(o)} | {c(n)} | {v(o)} → {v(n)} |")
    cr = res["creativity"]
    if cr:
        L += ["", f"## Creativity v3 reference ({cr['positions']} positions, games: {len(cr['games_covered'])})", ""]
        for adv in ("greedy", "search"):
            L += [f"Advisor `{adv}`:", "", "| subject | score vs gmcts:50:w8:t0.08 | opportunity rate | finds better move (insight / opportunity) | "
                  "mean gain of deviation | mean regret |", "|---|---|---|---|---|---|"]
            for c, m in sorted(cr[f"v3_{adv}"].items()):
                sv = cr["score_vs_opponent"].get(c, {})
                ins = "-" if m["insight_rate"] is None else f"{m['insight_rate']:.2f} {fmt_ci(m['insight_ci'])} (n={m['opportunities']})"
                gain = "-" if m["deviation_gain"] is None else f"{m['deviation_gain']:+.3f}"
                L.append(f"| {c} | {sv.get('score', float('nan')):.2f} (n={sv.get('n')}) | {m['opportunity_rate']:.2f} | {ins} | {gain} | "
                         f"{cr['mean_regret'][c]:.3f} |")
            L.append("")
    (HERE / "summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
