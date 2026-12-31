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


def test_budget_memory():
    hist = "\n".join(f"event {i} " + "y" * 36 for i in range(200))   # ~10 tokens per line
    notes = "\n".join(f"note {i} " + "z" * 36 for i in range(50))
    parts = {"history": hist, "notes": notes, "book": "B" * 400}
    o = make_memory({"name": "budget", "max_tokens": 500, "targets": ["history", "notes"]}).apply(parts)
    tot = (len(o["history"]) + len(o["notes"])) // 4
    assert tot <= 560 and o["book"] == parts["book"]
    assert "event 199" in o["history"] and "event 0 " not in o["history"] and "omitted" in o["history"]
    o = make_memory({"name": "budget", "ratio": 0.2, "policy": "sink", "targets": ["history"]}).apply(parts)
    assert "event 0 " in o["history"] and "event 199" in o["history"] and "event 100 " not in o["history"]
    o = make_memory({"name": "budget", "max_tokens": 10_000, "targets": ["history"]}).apply(parts)
    assert o == parts


def test_llm_agent_keeps_notes(tmp_path):
    game = pyspiel.load_game("turning_point")
    cfg = {"llm": {"provider": "mock", "model": "mock", "cache_dir": str(tmp_path / "c"),
                   "ledger": str(tmp_path / "l.jsonl")}, "book": False, "keep_notes": True,
           "memory": {"name": "budget", "max_tokens": 300, "targets": ["history", "notes"]}}
    a = LLMAgent(game, cfg, seed=0)
    r = play_game(game, [a, make_agent("random", game, 1)], seed=0, log_moves=True)
    assert len(a.notes) == sum(1 for m in r["moves"] if m["player"] == 0)
    info = a.info()
    assert info["context_tokens_after_memory"] <= info["context_tokens_before_memory"]


def test_python_provider_adapter(tmp_path):
    game = pyspiel.load_game("turning_point")
    cfg = {"llm": {"provider": "python", "model": "example", "callable": "examples.my_model:generate",
                   "cache_dir": str(tmp_path / "c"), "ledger": str(tmp_path / "l.jsonl")}, "book": True}
    a = LLMAgent(game, cfg, seed=0)
    r = play_game(game, [a, make_agent("random", game, 1)], seed=0)
    assert a.info()["parse_ok"] and r["num_moves"] > 0


def test_parse_move_accepts_descriptions():
    from scbench.harness.llm_player import _parse_move
    game = pyspiel.load_game("turning_point")
    s = game.new_initial_state()
    import random as _r
    rng = _r.Random(0)
    while s.is_chance_node():
        o, p = zip(*s.chance_outcomes()); s.apply_action(rng.choices(o, p)[0])
    legal = s.legal_actions(); pl = s.current_player(); a = legal[-1]
    assert _parse_move(a, legal, s, pl) == a
    assert _parse_move(f"[{a}] something", legal, s, pl) == a
    assert _parse_move(s.action_to_string(pl, a), legal, s, pl) == a
    assert _parse_move("nonsense", legal, s, pl) is None


def test_v01_set_is_frozen_and_complete():
    import os
    import scbench.games as G
    from scbench.__main__ import resolve_games
    v = resolve_games(["v0.1"])
    assert len(v) == 11 and set(v) <= set(G.available_games())
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for g in v:
        assert os.path.exists(os.path.join(root, "books", g, "default.md")), g
        assert os.path.exists(os.path.join(root, "scbench", "games", "rules", f"{g}.md")), g


def test_budget_policy_per_part_and_spread():
    book = "\n".join(f"advice {i:03d} " + "b" * 36 for i in range(100))
    hist = "\n".join(f"event {i:03d} " + "h" * 36 for i in range(100))
    o = make_memory({"name": "budget", "ratio": 0.5, "targets": ["book", "history"], "policy": "recent",
                     "policies": {"book": "spread"}}).apply({"book": book, "history": hist})
    kept = [int(x.split()[1]) for x in o["book"].splitlines() if x.startswith("advice")]
    assert 40 <= len(kept) <= 50 and min(kept) < 5 and max(kept) > 94
    assert "event 099" in o["history"] and "event 000" not in o["history"]
    with pytest.raises(ValueError):
        make_memory({"name": "budget", "ratio": 0.5, "policy": "typo", "targets": ["book"]}).apply({"book": book})


def test_judge_uses_each_conditions_book_variant(tmp_path, monkeypatch):
    import scbench.harness.judge_book as J
    (tmp_path / "config.json").write_text(json.dumps({"conditions": [
        {"label": "a", "book": True, "book_variant": "bad"}, {"label": "b", "book": True}, {"label": "c"}]}))
    mv = lambda c: {"game": "g", "condition": c, "opponent": "o", "seed": 0, "ply": 1, "legal": {"1": "x", "2": "y"},
                    "status": "s", "action": 1, "action_str": "x"}
    (tmp_path / "moves.jsonl").write_text("\n".join(json.dumps(mv(c)) for c in "abc"))
    monkeypatch.setattr(J, "load_book", lambda g, v: f"BOOK-{v}")
    seen = []

    class C:
        def complete(self, messages, **kw):
            seen.append(messages[0]["content"])
            return type("R", (), {"text": '{"book_moves": [1], "follows_book": "yes"}', "cost_usd": 0.0})
    monkeypatch.setattr(J, "client_from_dict", lambda cfg: C())
    recs = {json.loads(l)["key"].split("|")[1]: json.loads(l) for l in open(J.judge_moves(str(tmp_path), {}, threads=1))}
    assert {k: r["book_variant"] for k, r in recs.items()} == {"a": "bad", "b": "default", "c": "default"}
    assert "BOOK-bad" in seen[0] and "BOOK-default" in seen[1]


_ACTIVE = {"now": 0, "max": 0}


def _slow_generate(context, question, max_new_tokens, **kw):
    import json as _j
    import time as _t
    _ACTIVE["now"] += 1
    _ACTIVE["max"] = max(_ACTIVE["max"], _ACTIVE["now"])
    _t.sleep(0.02)
    _ACTIVE["now"] -= 1
    return _j.dumps({"book_moves": [], "follows_book": "no_rule", "rule": ""})


def test_local_models_are_never_called_concurrently(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from scbench.llm.client import client_from_dict
    c = client_from_dict({"provider": "python", "model": "x", "callable": "tests.test_harness:_slow_generate",
                          "cache_dir": str(tmp_path / "c"), "ledger": str(tmp_path / "l.jsonl")})
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(lambda i: c.complete([{"role": "user", "content": f"q{i}"}]), range(16)))
    import importlib
    assert importlib.import_module("tests.test_harness")._ACTIVE["max"] == 1
