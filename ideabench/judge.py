"""Label every proposed idea. The judge never sees the condition.

1. match     idea vs the pack's catalogue -> catalogue id or none; plus `specific` and `sound`
2. described idea that is not matched to a public catalogue idea vs the raw documents (BM25 passages),
             so that gaps in the catalogue do not count as novelty; for recall, the cited document is read
3. cluster   ideas that match nothing are grouped across all conditions, so the same idea gets the same key
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from .catalogue import described_in, merge
from .llm import ask_json, client_from_dict, pmap
from .memory import render  # noqa: F401  (kept importable for notebooks)
from .run import corpus_docs
from .text import BM25, passages

MATCH = """You compare proposed ideas for the Kaggle competition "{title}" with a catalogue of known ideas.

Competition:
{task}

Catalogue (id | idea):
{catalogue}

Proposed ideas:
{ideas}

For each proposed idea give:
- "match": the id of the catalogue idea that is the same idea (same mechanism applied to the same thing;
  parameter values may differ), or null. A related but different idea is null. Prefer null when unsure.
- "specific": true if a practitioner could implement it without guessing the main mechanism.
- "sound": true if it fits the data, metric and rules of this competition and has a credible way to raise the score.

Answer with only a JSON list, one object per proposed idea in order:
[{{"n": 1, "match": "I012" or null, "specific": true or false, "sound": true or false}}]"""


def match_batch(client, pack, ideas):
    cat = {c["id"]: c for c in pack.catalogue}
    v, _ = ask_json(client, MATCH.format(
        title=pack.meta["title"], task=pack.meta["task"][:2500],
        catalogue="\n".join(f"{c['id']} | {c['idea']}" for c in pack.catalogue),
        ideas="\n".join(f"{i + 1}. {t}" for i, t in enumerate(ideas))), list, tag="judge:match")
    by = {x.get("n"): x for x in v or []}
    out = []
    for i in range(len(ideas)):
        x = by.get(i + 1)
        if x is None:
            out.append(None)
            continue
        m = x.get("match") if x.get("match") in cat else None
        out.append({"match": m, "specific": x.get("specific") is True, "sound": x.get("sound") is True})
    return out


def judge(cfg, packs, rows, out_dir, log=print):
    client = client_from_dict(cfg["judge_llm"])
    reader = client_from_dict(cfg["describe_llm"]) if cfg.get("describe_llm") else client   # may be a stronger model
    workers, cap = int(cfg["judge_llm"].get("workers", 6)), cfg["experiment"].get("corpus_tokens")
    by_pack = {p.slug: p for p in packs}
    ideas = [r for r in rows if "idea" in r]
    batches = defaultdict(list)
    for r in ideas:
        batches[(r["pack"], r["condition"], r["task"], r["round"])].append(r)

    def lab(b):
        for r, x in zip(b, match_batch(client, by_pack[b[0]["pack"]], [r["idea"] for r in b])):
            r["label"] = x
    pmap(lab, list(batches.values()), workers)
    log(f"judge: {len(ideas)} ideas matched, {sum(r['label'] is None for r in ideas)} without a label")

    index = {}
    for p in packs:
        docs = corpus_docs(p, packs, {"corpus": "own"}, cap)
        pas = passages(docs)
        index[p.slug] = ({d["id"] for d in docs}, {d["id"] for d in p.docs}, BM25([t for _, t in pas]), pas)

    def known(r):
        if not r["label"]:
            return
        p, (shown, _, bm, pas) = by_pack[r["pack"]], index[r["pack"]]
        c = next((c for c in p.catalogue if c["id"] == r["label"]["match"]), None)
        r["in_corpus"] = bool(c and set(c["public"]) & shown)
        r["in_public"] = bool(c and c["public"])
        if r["task"] == "new" and not r["in_corpus"]:
            d = described_in(reader, p.meta["title"], r["idea"], bm, pas, tag="judge:described")
            r["in_corpus"], r["described_doc"] = bool(d), d
            r["in_public"] = r["in_public"] or bool(d)
        r["in_hidden"] = bool(c and c["hidden"])
        if r["task"] == "recall":
            cited = str(r.get("doc") or "").strip("[] ")
            r["cites_ok"] = bool(c and cited in set(c["public"]) & shown)
            if not r["cites_ok"] and cited in shown:     # read the cited document itself
                own = [(d, t) for d, t in pas if d == cited]
                r["cites_ok"] = bool(described_in(reader, p.meta["title"], r["idea"], BM25([t for _, t in own]), own, tag="judge:cited"))
            if not (r["in_corpus"] or r["cites_ok"]):
                r["described_doc"] = described_in(reader, p.meta["title"], r["idea"], bm, pas, tag="judge:described")
            r["in_corpus"] = r["in_public"] = bool(r["in_corpus"] or r["cites_ok"] or r.get("described_doc"))
    pmap(known, ideas, workers)

    def cluster(p):
        free = [r for r in ideas if r["pack"] == p.slug and r["label"] and not r["label"]["match"]]
        free.sort(key=lambda r: r["idea"])
        if free:
            atoms = [{"idea": r["idea"], "doc": str(i)} for i, r in enumerate(free)]
            for g, c in enumerate(merge(client, p.meta, "any", atoms)):
                for d in c["docs"]:
                    free[int(d)]["key"] = f"N{g:03d}"
        for r in ideas:
            if r["pack"] == p.slug and r["label"] and r["label"]["match"]:
                r["key"] = r["label"]["match"]
    pmap(cluster, packs, workers)
    with open(Path(out_dir) / "labels.jsonl", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    return rows
