"""A pack = one competition: task, public documents (the corpus), hidden winning write-ups, idea catalogue."""
from __future__ import annotations

import gzip
import json
from functools import cached_property
from pathlib import Path

from . import PACKS_DIR


def _jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if p.exists() else []


class Pack:
    def __init__(self, slug, root=None):
        self.slug, self.dir = slug, Path(root or PACKS_DIR) / slug
        if not (self.dir / "meta.json").exists():
            raise FileNotFoundError(f"no pack '{slug}' in {self.dir.parent}; available: {available(root)}")

    @cached_property
    def meta(self):
        return json.loads((self.dir / "meta.json").read_text(encoding="utf-8"))

    @cached_property
    def docs(self):
        """Public documents in reading order (best-regarded first)."""
        return _jsonl(self.dir / "docs.jsonl")

    @cached_property
    def corpus(self):
        """The uncut research corpus, shuffled (python -m ideabench.build raw)."""
        with gzip.open(self.dir / "corpus.jsonl.gz", "rt", encoding="utf-8") as f:
            return [json.loads(l) for l in f]

    @cached_property
    def hidden(self):
        return _jsonl(self.dir / "hidden.jsonl")

    @cached_property
    def catalogue(self):
        p = self.dir / "catalogue.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []

    def save_docs(self, docs):
        with open(self.dir / "docs.jsonl", "w", encoding="utf-8") as f:
            f.writelines(json.dumps(d, ensure_ascii=False) + "\n" for d in docs)
        self.__dict__["docs"] = docs

    def save_catalogue(self, cat):
        (self.dir / "catalogue.json").write_text(json.dumps(cat, indent=1, ensure_ascii=False), encoding="utf-8")
        self.__dict__["catalogue"] = cat


def available(root=None):
    return sorted(p.parent.name for p in Path(root or PACKS_DIR).glob("*/meta.json"))
