"""Idea catalogue of a pack: the ground truth ideas are scored against.

1. extract   each document -> the distinct technical ideas it describes; public documents with none are dropped
2. merge     all extracted ideas -> canonical ideas with the documents that support them
3. verify    every idea found ONLY in hidden write-ups is checked against the public documents

Result: packs/<slug>/catalogue.json, a list of
  {id, component, idea, public: [doc ids], hidden: [doc ids], best_rank, also_public}
"""
from __future__ import annotations

import json

from .llm import ask_json, pmap
from .text import BM25, passages

COMPONENTS = ["data", "features", "model", "training", "validation", "ensembling", "postprocessing", "inference", "other"]

EXTRACT = """Below is one document from the Kaggle competition "{title}".

Competition summary:
{task}

Document ({kind}, id {id}):
<document>
{text}
</document>

List the distinct technical ideas the document describes or uses that could affect the competition score.
Rules:
- Only ideas actually stated or implemented in the document. Do not add your own.
- Be specific enough to tell two approaches apart ("pseudo-label the unlabelled 2019 recordings with a 5-fold
  ensemble", not "use more data").
- An idea is something a participant could do. Leave out observations, bug reports, questions, infrastructure
  problems, competition rules and facts about the data unless the document says how to act on them.
- Skip boilerplate such as loading data, setting seeds, plotting or writing the submission file.
- At most {cap} ideas, the most important first. One or two sentences each. Return [] if there are none.

Answer with only a JSON list: [{{"component": one of {components}, "idea": "..."}}]"""

MERGE = """These are technical ideas extracted from many documents about the Kaggle competition "{title}".
All are in the component group "{component}". Each line is: number | idea.

{items}

Group them into canonical ideas. Two items belong together only if a practitioner would call them the same
idea (same mechanism applied to the same thing); different parameter values do not make a different idea,
but a different mechanism does. Every number must appear in exactly one group. Single-item groups are fine.

Answer with only a JSON list: [{{"idea": "one or two specific sentences", "items": [numbers]}}]"""

VERIFY = """An idea from the Kaggle competition "{title}":
<idea>{idea}</idea>

Excerpts from public documents:
{excerpts}

Do the excerpts already describe this idea (the same mechanism applied to the same thing)? A related but
different idea does not count.
Answer with only JSON: {{"described": true or false, "doc": "document id or null", "quote": "short quote or null"}}"""


def excerpts_for(query, index, pas, k=8):
    return [pas[i] for i in index.top(query, k)]


def described_in(client, title, idea, index, pas, k=8, tag="verify"):
    """Doc id of a public document that already describes `idea`, or None."""
    ex = excerpts_for(idea, index, pas, k)
    if not ex:
        return None
    txt = "\n\n".join(f"[{d}]\n{t}" for d, t in ex)
    v, _ = ask_json(client, VERIFY.format(title=title, idea=idea, excerpts=txt), dict, tag=tag)
    if v and v.get("described") is True:
        d = str(v.get("doc") or "").strip("[] ")
        return d if d in {x for x, _ in ex} else ex[0][0]
    return None


def extract(client, meta, doc, cap):
    v, _ = ask_json(client, EXTRACT.format(title=meta["title"], task=meta["task"][:2500], kind=doc["kind"], id=doc["id"],
                                           text=doc["text"], cap=cap, components=COMPONENTS), tag="extract")
    return [{"component": x.get("component") if x.get("component") in COMPONENTS else "other",
             "idea": str(x["idea"]).strip(), "doc": doc["id"]} for x in (v or []) if x.get("idea")][:cap]


def merge(client, meta, component, atoms):
    lines = "\n".join(f"{i} | {a['idea']}" for i, a in enumerate(atoms))
    v, _ = ask_json(client, MERGE.format(title=meta["title"], component=component, items=lines), tag="merge")
    used, out = set(), []
    for g in v or []:
        ids = [i for i in g.get("items", []) if isinstance(i, int) and 0 <= i < len(atoms) and i not in used]
        used |= set(ids)
        if ids and g.get("idea"):
            out.append({"component": component, "idea": g["idea"].strip(), "docs": sorted({atoms[i]["doc"] for i in ids})})
    for i, a in enumerate(atoms):                        # anything the merger dropped stays as its own idea
        if i not in used:
            out.append({"component": component, "idea": a["idea"], "docs": [a["doc"]]})
    return out


def build(pack, extract_client, merge_client, workers=6, log=print):
    meta, docs, hidden = pack.meta, pack.docs, pack.hidden
    rank = {h["id"]: h["rank"] for h in hidden}
    atoms = [a for part in pmap(lambda d: extract(extract_client, meta, d, 14 if d["id"] in rank else 8),
                                docs + hidden, workers) for a in part]
    useful = {a["doc"] for a in atoms}
    dropped = [d for d in docs if d["id"] not in useful]
    if dropped:                                          # announcements, complaints, team-ups: no technical idea
        docs = [d for d in docs if d["id"] in useful]
        pack.save_docs(docs)
        log(f"{meta['slug']}: dropped {len(dropped)} documents without a technical idea")
    log(f"{meta['slug']}: {len(atoms)} extracted ideas from {len(docs)} public + {len(hidden)} hidden documents")
    groups = [(c, [a for a in atoms if a["component"] == c]) for c in COMPONENTS]
    cat = [x for part in pmap(lambda g: merge(merge_client, meta, *g), [g for g in groups if g[1]], workers) for x in part]
    pas = passages(docs)
    index = BM25([t for _, t in pas])
    for i, c in enumerate(cat):
        c["id"] = f"I{i + 1:03d}"
        c["public"] = [d for d in c["docs"] if d not in rank]
        c["hidden"] = [d for d in c.pop("docs") if d in rank]
        c["best_rank"] = min((rank[d] for d in c["hidden"]), default=None)

    def check(c):
        if c["hidden"] and not c["public"]:
            d = described_in(merge_client, meta["title"], c["idea"], index, pas)
            if d:
                c["public"], c["also_public"] = [d], True
    pmap(check, cat, workers)
    pack.save_catalogue(cat)
    n_h = sum(1 for c in cat if not c["public"])
    log(f"{meta['slug']}: catalogue {len(cat)} ideas, {n_h} only in hidden write-ups")
    return cat


__all__ = ["build", "described_in", "COMPONENTS", "json"]
