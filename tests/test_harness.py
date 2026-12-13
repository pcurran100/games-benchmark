import json

import pyspiel
import pytest

import scbench.games  # noqa: F401
from scbench.harness.memory import make_memory
from scbench.harness.llm_player import LLMAgent
from scbench.llm.client import BudgetExceeded, LLMConfig, LLMClient, extract_json
from scbench.play import play_game, elo_from_pairwise, wilson
from scbench.agents import make_agent
import numpy as np


def test_extract_json():
    assert extract_json('blah\n```json\n{"move": 3, "reason": "x"}\n```') == {"move": 3, "reason": "x"}
    assert extract_json('think... {"a": 1} then {"move": 5}') == {"move": 5}
    assert extract_json("no json") is None


def test_memory_methods():
    text = "\n".join(f"line {i} " + "x" * 30 for i in range(100))
    parts = {"book": text, "rules": text}
    out = make_memory({"name": "truncate", "ratio": 0.25})
    o = out.apply(parts)
    assert len(o["book"]) < 0.3 * len(text) and o["rules"] == text
    o = make_memory({"name": "truncate", "ratio": 0.25, "mode": "tail"}).apply(parts)
    assert o["book"].endswith(text[-20:])
    o = make_memory({"name": "drop_sections", "drop": ["mistakes"]}).apply(
        {"book": "## A\nkeep\n## Common mistakes\ndrop\n## B\nkeep2"})
    assert "drop" not in o["book"] and "keep2" in o["book"]
    assert make_memory("identity").apply(parts) == parts


def test_llm_agent_mock_plays(tmp_path):
    game = pyspiel.load_game("lamplight_ledger")
    cfg = {"llm": {"provider": "mock", "model": "mock", "cache_dir": str(tmp_path / "c"),
                   "ledger": str(tmp_path / "l.jsonl")}, "book": False, "cot": True}
    a = LLMAgent(game, cfg, seed=0)
    r = play_game(game, [a, make_agent("random", game, 1)], seed=0, log_moves=True)
    p0 = [m for m in r["moves"] if m["player"] == 0]
    assert p0 and all(m["parse_ok"] for m in p0)


def test_cache_and_budget(tmp_path):
    c = LLMClient(LLMConfig(provider="mock", model="mock", cache_dir=str(tmp_path / "c"),
                            ledger=str(tmp_path / "l.jsonl")))
    r1 = c.complete([{"role": "user", "content": "[1] a\n[2] b"}])
    r2 = c.complete([{"role": "user", "content": "[1] a\n[2] b"}])
    assert not r1.cached and r2.cached and r1.text == r2.text
    paid = LLMClient(LLMConfig(provider="anthropic", model="claude-opus-5-5", budget_usd=0.0,
                               cache_dir=str(tmp_path / "c2"), ledger=str(tmp_path / "l2.jsonl")))
    with pytest.raises(BudgetExceeded):
        paid.complete([{"role": "user", "content": "hi"}])


def test_elo_and_wilson():
    W = np.array([[0, 10, 20], [30, 0, 15], [40, 25, 0]], float)
    e = elo_from_pairwise(["a", "b", "c"], W, anchor="a")
    assert e["a"] == 0 and e["c"] > e["b"] > 0
    p, lo, hi = wilson(30, 40)
    assert lo < 0.75 < hi
