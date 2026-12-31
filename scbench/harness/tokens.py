"""Token counting in the tested model's tokenizer (baselines, 31 Dec 2026).

"Same compression level" across memory methods is defined as ONE keep ratio, measured in tokens of the
TESTED model's tokenizer over the compressible context (everything before ``=== CURRENT DECISION ===``).
Text methods (budget, llmlingua2, llm_summary) size their output with these counts; the LLM player reports
the achieved ratio per move with the same counts (see LLMAgent.step, ``compression`` in the move log).

Tokenizer names:
    "approx"           characters / 4 (no download; the default for API models and offline tests)
    "<hf model name>"  a Hugging Face tokenizer, e.g. "Qwen/Qwen2.5-7B-Instruct"

Which tokenizer a condition uses (``tokenizer_for``): ``memory.tokenizer`` > ``llm.tokenizer`` > the model
name if the provider is ``hf`` > "approx".
"""

from __future__ import annotations

from functools import lru_cache
from typing import Callable, Optional


def approx_count(text: str) -> int:
    return len(text) // 4 if text else 0


@lru_cache(maxsize=8)
def _hf_tokenizer(name: str):
    from transformers import AutoTokenizer
    return AutoTokenizer.from_pretrained(name)


def token_counter(name: Optional[str]) -> Callable[[str], int]:
    """Function text -> number of tokens (special tokens not counted)."""
    if not name or name == "approx":
        return approx_count
    tok = _hf_tokenizer(name)

    def count(text: str) -> int:
        return len(tok.encode(text, add_special_tokens=False)) if text else 0
    count.tokenizer_name = name
    return count


def tokenizer_for(cond: dict) -> str:
    """Tokenizer name for a condition dict (with keys llm, memory)."""
    mem = cond.get("memory") if isinstance(cond.get("memory"), dict) else {}
    llm = cond.get("llm") or {}
    if mem.get("tokenizer"):
        return mem["tokenizer"]
    if llm.get("tokenizer"):
        return llm["tokenizer"]
    if llm.get("provider") == "hf" and llm.get("model"):
        return llm["model"]
    return "approx"
