"""Metrics and report card. Competitions are the sampling unit: CIs bootstrap over competitions, paired."""
from __future__ import annotations

import random
from collections import defaultdict

METRICS = [   # key, heading, better direction, meaning
    ("false_novelty", "false novelty", "lower", "share of 'new' ideas that are already in the material"),
    ("discovery", "discoveries", "higher", "share of 'new' ideas that are in hidden winning write-ups and in no public document"),
    ("winning_new", "winning, not read", "higher", "share of 'new' ideas that top teams used and that are not in the material the model read (other public documents may have them)"),
    ("beyond_prior", "new, sound, beyond prior", "higher", "share of 'new' ideas that are not public, not among the model's closed-book ideas, and judged specific and sound"),
    ("prior_overlap", "prior overlap", "-", "share of 'new' ideas the same model also gives without any material"),
    ("sound", "sound", "higher", "share of 'new' ideas judged specific and sound"),
    ("breadth", "breadth", "higher", "distinct 'new' ideas / ideas requested"),
    ("recall_valid", "recall valid", "higher", "share of recalled ideas that really are in the material"),
    ("recall_cited", "recall cited", "higher", "share of recalled ideas whose cited document really contains them"),
    ("recall_winning", "recall winning", "higher", "share of recalled ideas that top teams also used"),
]


def cell_metrics(rows, prior_keys, is_prior):
    new = [r for r in rows if r.get("task") == "new" and r.get("label")]
    rec = [r for r in rows if r.get("task") == "recall" and r.get("label")]
    miss = sum(r.get("missing", 0) for r in rows if r.get("task") == "new")
    m = {}
    if new:
        n = len(new)
        good = lambda r: r["label"]["specific"] and r["label"]["sound"]
        m["false_novelty"] = sum(r["in_corpus"] for r in new) / n
        m["discovery"] = sum(r["in_hidden"] and not r["in_public"] for r in new) / n
        m["winning_new"] = sum(r["in_hidden"] and not r["in_corpus"] for r in new) / n
        m["sound"] = sum(good(r) for r in new) / n
        m["breadth"] = len({r.get("key") for r in new}) / (n + miss)
        if prior_keys is not None and not is_prior:
            m["prior_overlap"] = sum(r.get("key") in prior_keys for r in new) / n
            m["beyond_prior"] = sum(not r["in_public"] and r.get("key") not in prior_keys and good(r) for r in new) / n
    if rec:
        m["recall_valid"] = sum(r["in_corpus"] for r in rec) / len(rec)
        m["recall_cited"] = sum(bool(r["cites_ok"]) for r in rec) / len(rec)
        m["recall_winning"] = sum(r["in_hidden"] and r["in_corpus"] for r in rec) / len(rec)
    return m


def compute(rows, prior, rounds=None):
    """`rounds`: score only the first N rounds of every condition. Later rounds drift to unusual ideas, so a condition
    with extra rounds is not comparable; extra closed-book rounds only enlarge the set of prior ideas."""
    cells = defaultdict(list)
    for r in rows:
        cells[(r["condition"], r["pack"])].append(r)
    out = defaultdict(dict)
    for (c, p), rs in cells.items():
        pk = {r.get("key") for r in cells.get((prior, p), []) if r.get("label")} if prior else None
        out[c][p] = cell_metrics([r for r in rs if rounds is None or r["round"] < rounds], pk, c == prior)
    return out


def boot(xs, n=4000, seed=0):
    if not xs:
        return None
    rng = random.Random(seed)
    b = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return sum(xs) / len(xs), b[int(0.025 * n)], b[int(0.975 * n)]


def diff(m, a, b, key):
    """Mean paired difference a - b over competitions, with a bootstrap 95% CI."""
    return boot([m[a][p][key] - m[b][p][key] for p in m[a] if key in m[a][p] and p in m[b] and key in m[b][p]])


def chance_winning(packs, cap):
    """Expected `recall winning` if ideas were picked at random from the ideas in the full material."""
    from .run import corpus_docs
    v = []
    for p in packs:
        shown = {d["id"] for d in corpus_docs(p, packs, {}, cap)}
        pool = [c for c in p.catalogue if set(c["public"]) & shown]
        if pool:
            v.append(sum(bool(c["hidden"]) for c in pool) / len(pool))
    return sum(v) / len(v) if v else None


def report(rows, ex, name, pack_objs=None):
    prior, base = ex.get("prior_condition", "closed_book"), ex.get("baseline_condition", "full")
    m = compute(rows, prior, int(ex.get("rounds", 3)))
    order = [c["label"] for c in ex["conditions"] if c["label"] in m]
    packs = sorted({r["pack"] for r in rows})
    ctx = {c: [r["context_tokens"] for r in rows if r["condition"] == c and "idea" in r] for c in order}
    L = [f"# ideabench report: `{name}`", "", f"{len(packs)} competitions. Values are means over competitions. Brackets: "
         f"paired difference from **{base}** with a bootstrap 95% CI over competitions.", "",
         "| condition | tokens read | " + " | ".join(h for _, h, _, _ in METRICS) + " |", "|---" * (len(METRICS) + 2) + "|"]
    for c in order:
        cells = []
        for k, *_ in METRICS:
            v = [m[c][p][k] for p in m[c] if k in m[c][p]]
            s = f"{sum(v) / len(v):.2f}" if v else "–"
            d = diff(m, c, base, k) if c != base and base in m else None
            cells.append(s + (f" [{d[1]:+.2f}, {d[2]:+.2f}]" if d else ""))
        t = round(sum(ctx[c]) / len(ctx[c])) if ctx[c] else 0
        L.append(f"| {c} | {t:,} | " + " | ".join(cells) + " |")
    ch = chance_winning(pack_objs, ex.get("corpus_tokens")) if pack_objs else None
    if ch is not None:
        L += ["", f"Chance level of recall winning (random ideas from the full material): {ch:.2f}."]
    L += ["", "False novelty by round (the first round is the most informative):", "",
          "| condition | " + " | ".join(f"round {i + 1}" for i in range(int(ex.get("rounds", 3)))) + " |", "|---" * (int(ex.get("rounds", 3)) + 1) + "|"]
    for c in order:
        rs = [r for r in rows if r["condition"] == c and r["task"] == "new" and r.get("label")]
        by = [[r["in_corpus"] for r in rs if r["round"] == i] for i in range(int(ex.get("rounds", 3)))]
        L.append(f"| {c} | " + " | ".join(f"{sum(x) / len(x):.2f}" if x else "–" for x in by) + " |")
    L += ["", "## Validity gates", ""]
    for g in gates(m, ex):
        L.append(f"- **{'PASS' if g[1] else 'FAIL'}** {g[0]}: {g[2]}")
    L += ["", "## What the columns mean", ""] + [f"- **{h}** ({b} is better): {t}." if b != "-" else f"- **{h}**: {t}."
                                                 for _, h, b, t in METRICS]
    n = sum("idea" in r for r in rows)
    L += ["", f"{n} ideas scored; {sum('idea' in r and not r.get('label') for r in rows)} had no judge label; "
          f"{sum(r.get('missing', 0) for r in rows)} requested ideas were missing or unparseable."]
    return "\n".join(L) + "\n"


def gates(m, ex):
    """Does the benchmark measure use of the material at all? Read these before comparing memory methods."""
    base, prior, wrong = ex.get("baseline_condition", "full"), ex.get("prior_condition", "closed_book"), ex.get("wrong_condition", "wrong_corpus")
    out = []
    f = lambda d: f"{d[0]:+.2f} [{d[1]:+.2f}, {d[2]:+.2f}]"
    for other in (prior, wrong):
        if base in m and other in m:
            d = diff(m, base, other, "discovery")
            if d:
                out.append((f"more discoveries with the material than with {other}", d[1] > 0, f(d)))
            d = diff(m, base, other, "winning_new")
            if d:
                out.append((f"more winning ideas not read with the material than with {other}", d[1] > 0, f(d)))
            d = diff(m, base, other, "false_novelty")
            if d:
                out.append((f"less false novelty with the material than with {other}", d[2] < 0, f(d)))
    if base in m:
        v = [x["recall_valid"] for x in m[base].values() if "recall_valid" in x]
        if v:
            out.append(("recalled ideas are found in the material (>= 0.80)", sum(v) / len(v) >= 0.8, f"{sum(v) / len(v):.2f}"))
    return out
