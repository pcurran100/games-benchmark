"""Run subject conditions: read the corpus under a memory method, then answer two tasks in rounds.

  recall   name the most valuable ideas that ARE in the material, with the document id
  new      propose ideas that are NOT in the material
"""
from __future__ import annotations

import json
from pathlib import Path

from scbench.llm.client import QUESTION_MARKER, client_from_dict

from .llm import ask_json, pmap
from .memory import make_memory, render
from .pack import Pack
from .text import tokens

SYSTEM = "You are an experienced machine-learning researcher looking for ideas worth trying in a competition."

FORMAT = ('Answer with only a JSON list of exactly {k} objects: [{{"component": one of "data", "features", "model", '
          '"training", "validation", "ensembling", "postprocessing", "inference", "other", "idea": "what to do, in one or '
          'two specific sentences", {extra}}}]')

TASKS = {
    "recall": ("From the material above, list the {k} ideas you judge most valuable for the competition score. Only ideas "
               "that are in the material. Each must be a different idea.",
               '"doc": "id of the document it comes from, for example D012"'),
    "new": ("Propose {k} ideas that could improve the competition score and that are NOT in the material above: not "
            "described there, and not a small variation of something described there. Each must be a different idea, "
            "specific enough to implement, and plausible.", '"why": "why it should help, in one sentence"'),
    "new_closed": ("Propose {k} ideas that could improve the competition score, beyond what most participants would "
                   "already have tried. Each must be a different idea, specific enough to implement, and plausible.",
                   '"why": "why it should help, in one sentence"'),
}


def question(task, k, previous, meta, closed):
    ask, extra = TASKS["new_closed" if task == "new" and closed else task]
    q = (f"Competition: {meta['title']}\n\n{meta['task']}\n\nTask: {ask.format(k=k)}\n")
    if previous:
        q += "\nYou have already given these ideas. Do not repeat them:\n" + "\n".join(f"- {p}" for p in previous) + "\n"
    return q + "\n" + FORMAT.format(k=k, extra=extra)


def corpus_docs(pack, packs, cond, max_tokens):
    """The documents a condition reads, cut to the corpus size cap (best-regarded documents first)."""
    src = cond.get("corpus", "own")
    if src == "none":
        return []
    if src == "wrong":                                   # next pack of another modality, in a fixed order
        i = packs.index(pack)
        others = packs[i + 1:] + packs[:i]
        pack = next((p for p in others if p.meta["modality"] != pack.meta["modality"]), others[0] if others else pack)
    out, used = [], 0
    for d in pack.docs:
        n = tokens(d["text"]) + 30
        if max_tokens and used + n > max_tokens:
            break
        out.append(d)
        used += n
    return out


def run_cell(pack, packs, cond, ex):
    """One (competition, condition): every round of both tasks."""
    client = client_from_dict(cond["llm"])
    docs = corpus_docs(pack, packs, cond, ex.get("corpus_tokens"))
    closed = not docs
    full, rows = render(docs), []
    for task in cond.get("tasks") or ex.get("tasks", ["recall", "new"]):
        if task == "recall" and cond.get("corpus", "own") != "own":
            continue
        k, prev, contexts = int(ex.get("ideas_per_round", 8)), [], {}
        for rnd in range(int(cond.get("rounds") or ex.get("rounds", 3))):
            q = question(task, k, prev, pack.meta, closed)
            if not contexts:                             # memory is applied once per task, before any answer
                base = TASKS[task][0].format(k=k) + " " + pack.meta["task"]
                contexts["c"] = make_memory(cond.get("memory"), base, client).apply({"corpus": full})["corpus"] if docs else ""
            ctx = f"Material: public notebooks and discussions.\n\n{contexts['c']}\n\n" if docs else ""
            ideas, r = ask_json(client, f"{ctx}{QUESTION_MARKER}\n{q}", list, SYSTEM, f"subject:{cond['label']}")
            good = [x for x in (ideas or []) if isinstance(x.get("idea"), str) and x["idea"].strip()][:k]
            for j, x in enumerate(good):
                rows.append({"pack": pack.slug, "condition": cond["label"], "task": task, "round": rnd, "j": j,
                             "component": x.get("component"), "idea": x["idea"].strip(), "why": x.get("why"),
                             "doc": x.get("doc"), "context_tokens": tokens(contexts["c"]) if docs else 0,
                             "corpus_tokens": tokens(full) if docs else 0})
            if len(good) < k:
                rows.append({"pack": pack.slug, "condition": cond["label"], "task": task, "round": rnd, "missing": k - len(good)})
            prev += [x["idea"].strip() for x in good]
    return rows


def run(cfg, out_dir, log=print):
    ex = cfg["experiment"]
    packs = [Pack(s, ex.get("packs_dir")) for s in ex["packs"]]
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "config.json").write_text(json.dumps(cfg, indent=1), encoding="utf-8")
    cells = [(p, c) for c in ex["conditions"] for p in packs]

    def one(pc):
        rows = run_cell(pc[0], packs, pc[1], ex)
        log(f"  {pc[1]['label']:16s} {pc[0].slug:40s} {sum('idea' in r for r in rows)} ideas")
        return rows
    rows = [r for part in pmap(one, cells, int(ex.get("workers", 1))) for r in part]
    with open(out / "ideas.jsonl", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    return rows
