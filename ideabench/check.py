"""Judge check on ideas whose right answer is known by construction.

  same       a catalogue idea reworded by an LLM                       -> must match that idea
  foreign    a catalogue idea of a different competition, unchanged    -> must match nothing
             (a few foreign ideas are generic and do match; treat this as a lower bound)
This is NOT a replacement for human labels; it only catches a broken judge."""
from __future__ import annotations

import random

from .judge import match_batch
from .llm import ask_json, client_from_dict, pmap

REWORD = """Reword each idea so that it keeps exactly the same technical meaning but shares as few words as possible
with the original. Do not add or remove technical content.

{ideas}

Answer with only a JSON list in the same order: [{{"n": 1, "idea": "..."}}]"""


def judge_check(cfg, packs, n=12, seed=0):
    judge = client_from_dict(cfg["judge_llm"])
    writer = client_from_dict(cfg.get("reword_llm") or cfg["judge_llm"])

    def one(i):
        p, rng = packs[i], random.Random(seed)
        own = rng.sample(p.catalogue, min(n, len(p.catalogue)))
        other = next((q for q in packs[i + 1:] + packs[:i] if q.meta["modality"] != p.meta["modality"]), None)
        v, _ = ask_json(writer, REWORD.format(ideas="\n".join(f"{k + 1}. {c['idea']}" for k, c in enumerate(own))), list, tag="check:reword")
        new = {x.get("n"): x.get("idea") for x in v or []}
        pairs = [(c["id"], new[k + 1]) for k, c in enumerate(own) if new.get(k + 1)]
        if other:
            pairs += [(None, c["idea"]) for c in rng.sample(other.catalogue, min(n, len(other.catalogue)))]
        rng.shuffle(pairs)
        got = []
        for s in range(0, len(pairs), 8):
            got += match_batch(judge, p, [t for _, t in pairs[s:s + 8]])
        return [(a, g["match"] if g else "error") for (a, _), g in zip(pairs, got)]
    res = [x for r in pmap(one, range(len(packs)), 4) for x in r]
    same, foreign = [(a, g) for a, g in res if a], [g for a, g in res if a is None]
    hit = sum(a == g for a, g in same)
    miss = sum(g is None for _, g in same)
    return (f"same idea, reworded: {hit}/{len(same)} matched to the right idea, {miss} called new, {len(same) - hit - miss} matched to another idea\n"
            f"idea from another competition: {sum(g is None for g in foreign)}/{len(foreign)} correctly matched to nothing")
