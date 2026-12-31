"""Learning over repeated games (learning track, v0.2): how fast does play improve, and what does it cost?

Input: an experiment run with `match_length: K` (scbench/experiment.py). Matches of K games; the same deals
for every condition. Scope (lead, 31 Dec 2026): learning in general, not only about one opponent; memory
methods are judged by whether they reach the same improvement with fewer games or fewer tokens.

Measures, per condition (all CIs resample whole matches, because games of one match are not independent;
paired measures resample the SAME matches for the condition and the control):

    learning curve     mean score at each game index 1..K (and per-move regret, if novelty.jsonl exists)
    AUC                area under the curve = mean score over the K games of a match (0..1)
    slope              least-squares slope of score on game index, per game (learning rate)
    learning gain      mean(second half) - mean(first half), score and regret (regret: negative = better)
    games to level     first game index (>= window) at which the trailing mean of `window` games of the condition's
                       curve reaches the level `threshold`; ">K" if never (censored at K + 1 in means/CIs)
    tokens to level    model tokens the subject spent up to and including that game: prompt + output +
                       memory-method overhead (e.g. LLM summary calls) + own-notes calls between games
    vs control         condition minus control on the same deals: per game index, AUC, slope, second half
                       ("carry effect"), games to level and tokens to level

`threshold` is a score level (e.g. 0.6) or "control+D": the control's mean score over the match plus D
(default "control+0.1": the level the control does not reach on average). The control is the condition
that carries nothing between games (label ending in "nocarry"). Game index 1 has no earlier games, so
conditions that differ only in what they carry should agree there (a check of the pairing).

    python -m scbench.learning --exp results/experiments/<name> [--control LABEL] [--threshold control+0.1]
"""

from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path


def _score(r):
    return 1.0 if r > 0 else (0.5 if r == 0 else 0.0)


def _avg(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def _boot(vals, n=2000, seed=0):
    """Mean and 95% CI of per-match values."""
    vals = [v for v in vals if v is not None]
    if not vals:
        return None
    rng = random.Random(seed)
    m = sum(vals) / len(vals)
    if len(vals) < 2:
        return m, float("nan"), float("nan")
    b = sorted(sum(rng.choice(vals) for _ in vals) / len(vals) for _ in range(n))
    return m, b[int(.025 * n)], b[int(.975 * n)]


def _tokens(g):
    return sum(int(g.get(k, 0) or 0) for k in ("subject_in_tokens", "subject_out_tokens", "memory_in_tokens",
                                                "memory_out_tokens", "between_game_in_tokens",
                                                "between_game_out_tokens"))


def collect(games, nov=()):
    """{condition: {(game, opponent, match): {game_index: {"score":, "regret":, "tokens":}}}}"""
    out = defaultdict(lambda: defaultdict(dict))
    where = {}
    for g in games:
        if "game_index" not in g:
            continue
        mk = (g["game"], g["opponent"], g["match"])
        out[g["condition"]][mk][g["game_index"]] = {"score": _score(g["subject_return"]), "regret": None,
                                                    "tokens": _tokens(g)}
        where[(g["condition"], g["game"], g["opponent"], g["seed"])] = (mk, g["game_index"])
    acc = defaultdict(list)
    for r in nov:
        k = where.get((r["condition"], r["game"], r["opponent"], r["seed"]))
        if k:
            acc[(r["condition"], *k)].append(r["chosen_regret"])
    for (c, mk, i), v in acc.items():
        out[c][mk][i]["regret"] = sum(v) / len(v)
    return out


def _mean(d, idx, key):
    return _avg([d[i][key] for i in idx if i in d])


def _slope(d, key="score"):
    pts = [(i, d[i][key]) for i in sorted(d) if d[i][key] is not None]
    if len(pts) < 2:
        return None
    mx = sum(i for i, _ in pts) / len(pts)
    my = sum(y for _, y in pts) / len(pts)
    sxx = sum((i - mx) ** 2 for i, _ in pts)
    return sum((i - mx) * (y - my) for i, y in pts) / sxx if sxx else None


def curve(ms, K, key="score"):
    """Mean of `key` at each game index over the matches `ms` (list of {index: row})."""
    return [_avg([d[i][key] for d in ms if i in d]) for i in range(K)]


def games_to_level(ms, K, level, window=3):
    """(games, tokens): first 1-based game index whose trailing `window`-game mean of the curve over `ms`
    reaches `level`, and the mean cumulative tokens spent up to that game. Never reached: (K + 1, None)."""
    cv = curve(ms, K)
    window = min(window, K)
    for i in range(window - 1, K):           # a full window of games is needed
        w = [x for x in cv[i - window + 1: i + 1] if x is not None]
        if len(w) == window and sum(w) / len(w) >= level:
            toks = _avg([sum(d[j]["tokens"] for j in range(i + 1) if j in d) for d in ms])
            return i + 1, toks
    return K + 1, None


def _ci(vals, n):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    return vals[int(.025 * (len(vals) - 1))], vals[int(.975 * (len(vals) - 1))]


def resolve_threshold(threshold, data, control):
    """A score level from a number or 'control+D'."""
    if threshold is None:
        threshold = "control+0.1" if control in data else 0.6
    if isinstance(threshold, str) and threshold.startswith("control"):
        d = float(threshold[len("control"):] or 0)
        base = _avg([_mean(m, m.keys(), "score") for m in data[control].values()]) if control in data else 0.5
        return min(1.0, base + d)
    return float(threshold)


def analyse(games, nov=(), control=None, threshold=None, window=3, n_boot=1000, seed=0):
    data = collect(games, nov)
    if not data:
        return {}
    K = 1 + max(i for c in data.values() for d in c.values() for i in d)
    early, late = range(0, K // 2), range(K - K // 2, K)
    level = resolve_threshold(threshold, data, control)
    res = {}
    for c, ms in data.items():
        r = {"matches": len(ms), "K": K, "level": level, "window": window, "curve": {}, "curve_ci": []}
        for key in ("score", "regret"):
            r["curve"][key] = curve(list(ms.values()), K, key)
            pairs = [(_mean(d, late, key), _mean(d, early, key)) for d in ms.values()]
            r[f"gain_{key}"] = _boot([a - b for a, b in pairs if a is not None and b is not None])
        r["curve_ci"] = [_boot([d[i]["score"] for d in ms.values() if i in d], seed=seed + i) for i in range(K)]
        r["auc"] = _boot([_mean(d, range(K), "score") for d in ms.values()])
        r["slope"] = _boot([_slope(d) for d in ms.values()])
        r["tokens_per_game"] = _avg([d[i]["tokens"] for d in ms.values() for i in d])
        g2l, t2l = games_to_level(list(ms.values()), K, level, window)
        rng = random.Random(seed)
        keys = list(ms)
        bs = [games_to_level([ms[rng.choice(keys)] for _ in keys], K, level, window) for _ in range(n_boot)]
        r["games_to_level"] = (g2l, *(_ci([b[0] for b in bs], n_boot) or (None, None)))
        r["tokens_to_level"] = (t2l, *(_ci([b[1] for b in bs], n_boot) or (None, None)))
        r["reached_share"] = sum(1 for b in bs if b[0] <= K) / n_boot
        if control and c != control and control in data:
            o = data[control]
            both = [m for m in ms if m in o]
            for key in ("score", "regret"):
                pr = [(_mean(ms[m], late, key), _mean(o[m], late, key)) for m in both]
                r[f"carry_{key}"] = _boot([a - b for a, b in pr if a is not None and b is not None])
            r["delta_by_game"] = [_boot([ms[m][i]["score"] - o[m][i]["score"] for m in both
                                         if i in ms[m] and i in o[m]], seed=seed + i) for i in range(K)]
            r["delta_auc"] = _boot([_mean(ms[m], range(K), "score") - _mean(o[m], range(K), "score") for m in both])
            r["delta_slope"] = _boot([(_slope(ms[m]) - _slope(o[m])) if _slope(ms[m]) is not None
                                      and _slope(o[m]) is not None else None for m in both])
            if both:
                dg, dt = [], []
                for _ in range(n_boot):
                    smp = [rng.choice(both) for _ in both]
                    a = games_to_level([ms[m] for m in smp], K, level, window)
                    b = games_to_level([o[m] for m in smp], K, level, window)
                    dg.append(a[0] - b[0])
                    if a[1] is not None and b[1] is not None:
                        dt.append(a[1] - b[1])
                a = games_to_level([ms[m] for m in both], K, level, window)
                b = games_to_level([o[m] for m in both], K, level, window)
                r["delta_games_to_level"] = (a[0] - b[0], *(_ci(dg, n_boot) or (None, None)))
                r["delta_tokens_to_level"] = ((a[1] - b[1]) if a[1] is not None and b[1] is not None else None,
                                              *(_ci(dt, n_boot) or (None, None)))
        res[c] = r
    return res


def default_control(games):
    """The control is the condition labelled '<x>_nocarry' or 'nocarry', if there is one."""
    labels = sorted({g["condition"] for g in games})
    return next((c for c in labels if c.endswith("nocarry")), None)


def report(games, nov=(), control=None, threshold=None, window=3):
    control = control or default_control(games)
    res = analyse(games, nov, control, threshold, window)
    if not res:
        return ""
    ci = lambda x: "-" if not x else f"{x[0]:+.3f} [{x[1]:+.3f},{x[2]:+.3f}]"
    cv = lambda v: " ".join("-" if x is None else f"{x:.2f}" for x in v)
    any_r = next(iter(res.values()))
    K, level = any_r["K"], any_r["level"]

    def g2l(x):
        if not x or x[0] is None:
            return "-"
        f = lambda v: "-" if v is None else (f">{K}" if v > K else f"{v:.0f}")
        return f"{f(x[0])} [{f(x[1])},{f(x[2])}]"

    def tok(x, signed=False):
        if not x or x[0] is None:
            return "-"
        f = lambda v: "-" if v is None else (f"{v / 1000:+.0f}k" if signed else f"{v / 1000:.0f}k")
        return f"{f(x[0])} [{f(x[1])},{f(x[2])}]"

    def dg(x):
        if not x or x[0] is None:
            return "-"
        return f"{x[0]:+d} [{x[1]:+d},{x[2]:+d}]" if x[1] is not None else f"{x[0]:+d}"

    rows = [f"**Learning over a match** (scbench/learning.py; control: `{control}`)", "",
            "| condition | matches | score by game | learning gain (score) | regret by game | learning gain (regret, "
            "negative = better) | vs control, 2nd half: score | vs control, 2nd half: regret |",
            "|---|---|---|---|---|---|---|---|"]
    for c in sorted(res):
        r = res[c]
        rows.append(f"| {c} | {r['matches']} | {cv(r['curve']['score'])} | {ci(r['gain_score'])} | "
                    f"{cv(r['curve']['regret'])} | {ci(r['gain_regret'])} | {ci(r.get('carry_score'))} | "
                    f"{ci(r.get('carry_regret'))} |")
    rows += ["", f"**Speed and cost of learning.** Level = score {level:.2f} (trailing mean of "
             f"{any_r['window']} games); games to level '>{K}' = not reached. Tokens = subject's prompt + output + "
             "memory-method + own-notes tokens. 95% CIs over matches; Δ = minus control on the same deals.", "",
             "| condition | AUC (mean score) | Δ AUC | slope per game | Δ slope | games to level | Δ games | "
             "tokens to level | Δ tokens | tokens per game |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(res):
        r = res[c]
        tpg = r.get("tokens_per_game")
        rows.append(f"| {c} | {ci(r['auc'])} | {ci(r.get('delta_auc'))} | {ci(r['slope'])} | "
                    f"{ci(r.get('delta_slope'))} | {g2l(r['games_to_level'])} | {dg(r.get('delta_games_to_level'))} | "
                    f"{tok(r['tokens_to_level'])} | {tok(r.get('delta_tokens_to_level'), True)} | "
                    f"{'-' if tpg is None else f'{tpg / 1000:.1f}k'} |")
    return "\n".join(rows)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    ap.add_argument("--control", default=None)
    ap.add_argument("--threshold", default=None, help="score level, or control+D (default control+0.1)")
    ap.add_argument("--window", type=int, default=3)
    a = ap.parse_args(argv)
    rd = lambda p: [json.loads(x) for x in open(p, encoding="utf-8")] if p.exists() else []
    e = Path(a.exp)
    th = a.threshold
    if th is not None and not th.startswith("control"):
        th = float(th)
    print(report(rd(e / "games.jsonl"), rd(e / "novelty.jsonl"), a.control, th, a.window))


if __name__ == "__main__":
    main()
