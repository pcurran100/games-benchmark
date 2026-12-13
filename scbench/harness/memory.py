"""Memory-method plug-ins applied to the LLM player's context (book / rules / history).

Interface
---------
A memory method receives the *context parts* that would be placed in the
prompt, as an ordered dict of named text segments, e.g.

    {"rules": ..., "book": ..., "history": ..., "state": ..., "moves": ...}

and returns a (possibly) transformed dict. Text-level methods (prompt
compression, truncation, retrieval) implement `apply`. Methods that act on the
model's KV cache (H2O, SnapKV, StreamingLLM ...) cannot be expressed as text
transformations; they set `requires_local_model = True` and implement
`wrap_model(model)` instead. Those are Phase 2 and only work with a local
HF-transformers provider.

Which segments a method may touch is controlled by `targets` (default: the
book only), so the experiment can isolate "memory pressure on the strategy
book" from pressure on the rules or the game history.

Register new methods with @register("name").
"""

from __future__ import annotations

from typing import Callable, Dict, List

REGISTRY: Dict[str, Callable] = {}


def register(name):
    def deco(cls):
        REGISTRY[name] = cls
        return cls
    return deco


class MemoryMethod:
    requires_local_model = False

    def __init__(self, targets: List[str] = ("book",), **kw):
        self.targets = list(targets)
        self.kw = kw

    def apply(self, parts: Dict[str, str]) -> Dict[str, str]:
        out = dict(parts)
        for t in self.targets:
            if t in out and out[t]:
                out[t] = self.transform(out[t], t)
        return out

    def transform(self, text: str, segment: str) -> str:
        return text

    def describe(self) -> str:
        return f"{type(self).__name__}({self.kw}, targets={self.targets})"


@register("identity")
class Identity(MemoryMethod):
    """No-op baseline."""


def _approx_tokens(text: str) -> int:
    return max(1, len(text) // 4)


@register("truncate")
class Truncate(MemoryMethod):
    """Keep a fraction (or fixed token budget) of the segment.

    mode = "head"   keep the beginning   (what naive context limits do)
           "tail"   keep the end         (StreamingLLM-like recency without sinks)
           "sink"   keep first `sink_tokens` + most recent rest (StreamingLLM-like)
    ratio = fraction of approximate tokens to keep (ignored if max_tokens set)
    """

    def transform(self, text, segment):
        ratio = float(self.kw.get("ratio", 0.5))
        max_tokens = self.kw.get("max_tokens")
        mode = self.kw.get("mode", "head")
        total = _approx_tokens(text)
        keep = int(max_tokens) if max_tokens else int(total * ratio)
        if keep >= total:
            return text
        keep_chars = keep * 4
        if mode == "head":
            cut = text[:keep_chars]
            return cut[: cut.rfind("\n")] if "\n" in cut else cut
        if mode == "tail":
            cut = text[-keep_chars:]
            return cut[cut.find("\n") + 1:] if "\n" in cut else cut
        if mode == "sink":
            sink = int(self.kw.get("sink_tokens", 64)) * 4
            rest = max(0, keep_chars - sink)
            return text[:sink] + "\n[...]\n" + (text[-rest:] if rest else "")
        raise ValueError(mode)


@register("drop_sections")
class DropSections(MemoryMethod):
    """Drop markdown sections of the book whose heading matches any of `drop`
    (useful for ablations: e.g. remove 'Common mistakes')."""

    def transform(self, text, segment):
        drop = [d.lower() for d in self.kw.get("drop", [])]
        out, skipping = [], False
        for line in text.splitlines():
            if line.startswith("#"):
                skipping = any(d in line.lower() for d in drop)
            if not skipping:
                out.append(line)
        return "\n".join(out)


def make_memory(spec) -> MemoryMethod:
    """spec: "identity" | {"name": "truncate", "ratio": 0.3, "targets": ["book"]}"""
    if spec is None:
        return Identity()
    if isinstance(spec, str):
        return REGISTRY[spec]()
    spec = dict(spec)
    name = spec.pop("name")
    return REGISTRY[name](**spec)
