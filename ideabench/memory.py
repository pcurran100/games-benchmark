"""Document-level memory methods for the corpus. Everything in scbench.harness.memory also works
(`truncate`, `budget`, or your own @register-ed method); here the only context part is called "corpus"."""
from __future__ import annotations

import random
import re

from scbench.harness.memory import MemoryMethod, make_memory as _make, register

from .text import BM25, tokens

HEAD = "=== DOCUMENT "


def render(docs) -> str:
    return "\n\n".join(f"{HEAD}{d['id']} ({d['kind']}: {d['title']}) ===\n{d['text']}" for d in docs)


def split(text: str):
    return [p.strip() for p in re.split(r"(?=^=== DOCUMENT )", text, flags=re.M) if p.strip()]


def _fill(chunks, budget):
    """Indices of chunks, in the given order, that fit the token budget."""
    keep, used = [], 0
    for i, c in chunks:
        if used + tokens(c) <= budget:
            keep.append(i)
            used += tokens(c)
    return sorted(keep)


class _DocMethod(MemoryMethod):
    def budget(self, text):
        return int(self.kw.get("max_tokens") or tokens(text) * float(self.kw.get("ratio", 0.5)))


@register("doc_sample")
class DocSample(_DocMethod):
    """Keep a random subset of whole documents (control: same size, no selection)."""

    def transform(self, text, segment):
        ch = split(text)
        order = list(enumerate(ch))
        random.Random(int(self.kw.get("seed", 0))).shuffle(order)
        return "\n\n".join(ch[i] for i in _fill(order, self.budget(text)))


@register("doc_retrieve")
class DocRetrieve(_DocMethod):
    """BM25 retrieval of passages for the task question (`query` overrides it)."""

    question = ""

    def transform(self, text, segment):
        size, pas = int(self.kw.get("passage_tokens", 250)), []
        for d in split(text):
            head, _, body = d.partition("\n")
            for i in range(0, len(body), size * 4):
                pas.append(head + "\n" + body[i:i + size * 4])
        order = BM25(pas).top(self.kw.get("query") or self.question, len(pas))
        rest = [i for i in range(len(pas)) if i not in set(order)]
        return "\n\n".join(pas[i] for i in _fill([(i, pas[i]) for i in order + rest], self.budget(text)))


@register("doc_notes")
class DocNotes(_DocMethod):
    """Rolling notes: the model reads the corpus in chunks and rewrites bounded notes after each one.
    Uses the subject model itself unless `llm` is given."""

    PROMPT = ("You are reading research material about a machine-learning competition piece by piece and keep notes "
              "that replace the material later. Your notes may be at most {n} words.\n\nCurrent notes:\n{notes}\n\n"
              "Next piece:\n{chunk}\n\nRewrite the notes so that they cover both. Record each distinct technical idea "
              "with the id of its document (for example D012). Output only the notes.")
    client = None

    def transform(self, text, segment):
        if self.client is None:
            from scbench.llm.client import client_from_dict
            self.client = client_from_dict(self.kw["llm"])
        budget, size = self.budget(text), int(self.kw.get("chunk_tokens", 6000))
        chunks, cur = [], ""
        for d in split(text):
            if cur and tokens(cur) + tokens(d) > size:
                chunks.append(cur)
                cur = ""
            cur += ("\n\n" if cur else "") + d
        chunks.append(cur)
        notes = "(empty)"
        for c in chunks:
            r = self.client.complete([{"role": "user", "content": self.PROMPT.format(n=int(budget * 0.75), notes=notes, chunk=c)}],
                                     tag="memory:doc_notes", max_tokens=int(budget * 1.5))
            notes = r.text.strip()[: budget * 4] or notes
        return "Notes taken while reading the material:\n" + notes


def make_memory(spec, question="", client=None):
    if spec is None or isinstance(spec, str):
        spec = {"name": spec or "identity"}
    spec = {"targets": ["corpus"], **spec}
    m = _make(spec)
    if isinstance(m, DocRetrieve):
        m.question = question
    if isinstance(m, DocNotes) and "llm" not in m.kw:
        m.client = client
    return m
