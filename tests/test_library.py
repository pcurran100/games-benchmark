"""Context setup D: library of annotated games (scbench/library.py, LLMAgent `library` option)."""

import pyspiel
import pytest

import scbench.games  # noqa: F401
from scbench.harness.llm_player import LLMAgent
from scbench.harness.memory import make_memory
from scbench.library import build_library, check_no_leak, library_seeds, load_records
from scbench.llm.client import QUESTION_MARKER

SRC = ["results/annotated"]          # the committed gmcts:1000 self-play (seeds 9000-9011)


def _llm(tmp_path):
    return {"provider": "mock", "model": "mock", "cache_dir": str(tmp_path / "c"), "ledger": str(tmp_path / "l.jsonl")}


def test_library_renders_complete_games_within_size():
    game = pyspiel.load_game("turning_point")
    lib = build_library("turning_point", game, {"size_tokens": 12000, "source": SRC})
    assert 1 <= lib["n_games"] and lib["tokens"] <= 12000
    assert lib["text"].count("### Library game") == lib["n_games"] == len(lib["seeds"])
    recs = {r["seed"]: r for r in load_records("turning_point", SRC)}
    first = lib["text"].split("### Library game")[1]
    # every decision of the game is there (complete record), both players' observations, the result
    assert first.count("plays: ") == len(recs[lib["seeds"][0]]["moves"])
    assert "P0 sees: " in first and "P1 sees: " in first and "Result: " in first
    assert "alternatives: " in first and "value " in first
    bigger = build_library("turning_point", game, {"size_tokens": 30000, "source": SRC})
    assert bigger["n_games"] > lib["n_games"] and bigger["text"].startswith(lib["text"][:2000])


def test_library_alternates_outcomes():
    game = pyspiel.load_game("lamplight_ledger")
    lib = build_library("lamplight_ledger", game, {"size_tokens": 100000, "source": SRC})
    heads = [b.split("\n", 1)[0] for b in lib["text"].split("### Library game")[1:]]
    assert "Player 0 won" in heads[0] and "Player 1 won" in heads[1]


def test_library_leak_guard():
    seeds = library_seeds("turning_point", {"source": SRC})
    assert seeds and min(seeds) >= 9000
    check_no_leak("turning_point", {"source": SRC}, range(0, 16))
    with pytest.raises(ValueError, match="evaluation deals"):
        check_no_leak("turning_point", {"source": SRC}, [seeds[0]])
    # excluded seeds are allowed to collide
    check_no_leak("turning_point", {"source": SRC, "exclude_seeds": [seeds[0]]}, [seeds[0]])


def test_experiment_refuses_leaking_library(tmp_path):
    from scbench.experiment import check_libraries, eval_seeds, run_experiment
    cond = {"label": "lib", "agent": "llm", "llm": _llm(tmp_path), "book": True,
            "library": {"size_tokens": 8000, "source": SRC}}
    ok = {"name": "x", "seed": 0, "opponents": ["random"], "n_games": 4, "conditions": [cond]}
    check_libraries(ok, ["turning_point"])
    assert eval_seeds(ok, ["turning_point", "lamplight_ledger"]) == {"turning_point": {0, 1, 2, 3},
                                                                       "lamplight_ledger": {100000, 100001, 100002, 100003}}
    bad = {**ok, "seed": 9000}
    with pytest.raises(ValueError, match="evaluation deals"):
        run_experiment(bad, ["turning_point"], out_root=str(tmp_path / "exp"))
    assert not (tmp_path / "exp").exists()       # refused before anything is written or played


def _agent(tmp_path, **cfg):
    game = pyspiel.load_game("turning_point")
    c = {"llm": _llm(tmp_path), "book": True, "library": {"size_tokens": 10000, "source": SRC}, **cfg}
    return game, LLMAgent(game, c, seed=0)


def _first_decision(game):
    import random
    s, rng = game.new_initial_state(), random.Random(3)
    while s.is_chance_node():
        o, p = zip(*s.chance_outcomes())
        s.apply_action(rng.choices(o, p)[0])
    return s


def test_library_lands_in_compressible_context(tmp_path):
    game, a = _agent(tmp_path)
    s = _first_decision(game)
    prompt = a.build_prompt(s, s.current_player())
    context, question = prompt.split(QUESTION_MARKER, 1)
    lib = a.library["text"]
    assert lib in context and "### Library game" not in question
    order = [context.index(h) for h in ("# Game rules", "# Strategy book", "# Library of annotated games",
                                        "## Everything you have observed")]
    assert order == sorted(order)
    assert a._sizes["before"] > a.library["tokens"] * 2.7 / 4 * 0.9


def test_kv_press_providers_receive_library_as_context(tmp_path, monkeypatch):
    """hf and python providers split at QUESTION_MARKER and hand the context to the press / adapter."""
    import scbench.llm.client as C
    seen = {}

    def gen(context, question, max_new_tokens, **kw):
        seen["context"], seen["question"] = context, question
        return '{"move": %d, "reason": "x"}' % seen["legal"]

    monkeypatch.setattr(C, "_import_target", lambda target: gen)
    game, a = _agent(tmp_path, llm={**_llm(tmp_path), "provider": "python", "callable": "x:y"})
    s = _first_decision(game)
    seen["legal"] = s.legal_actions()[0]
    assert a.step(s) == seen["legal"]
    assert a.library["text"] in seen["context"] and "Library game" not in seen["question"]


def test_text_memory_method_drops_whole_library_games(tmp_path):
    game, a = _agent(tmp_path, library={"size_tokens": 30000, "source": SRC})
    s = _first_decision(game)
    parts = a.context_parts(s, s.current_player())
    mem = make_memory({"name": "budget", "ratio": 0.5, "targets": ["rules", "book", "library", "history", "notes"],
                       "policies": {"rules": "keep", "book": "keep", "history": "keep", "notes": "keep",
                                    "library": "games"}})
    out = mem.apply(parts)
    tg = ["rules", "book", "library", "history", "notes"]
    before = sum(len(parts[t]) for t in tg) / 4
    after = sum(len(out[t]) for t in tg) / 4
    assert 0.35 * before <= after <= 0.5 * before
    for t in ("rules", "book", "history"):
        assert out[t] == parts[t]
    kept = out["library"].split("### Library game")[1:]
    full = parts["library"].split("### Library game")[1:]
    full = [f.strip() for f in full]
    assert 0 < len(kept) < len(full) and all(k.strip() in full for k in kept)      # whole games, verbatim
    assert "sections omitted" in out["library"] and out["library"].startswith(parts["library"][:200])
    # and the agent applies it when building the prompt
    game, b = _agent(tmp_path, library={"size_tokens": 30000, "source": SRC}, memory=mem.kw | {"name": "budget",
                     "targets": tg})
    b.build_prompt(s, s.current_player())
    assert b._sizes["after"] < 0.55 * b._sizes["before"]


def test_budget_keep_policy_moves_cut_to_other_parts():
    a = "\n".join(f"a{i} " + "x" * 36 for i in range(100))
    b = "\n".join(f"b{i} " + "y" * 36 for i in range(100))
    out = make_memory({"name": "budget", "ratio": 0.75, "targets": ["rules", "history"],
                       "policies": {"rules": "keep"}}).apply({"rules": a, "history": b})
    assert out["rules"] == a and 0.4 * len(b) <= len(out["history"]) <= 0.55 * len(b)


def test_estimate_counts_library(tmp_path):
    from scbench.evaluate import _prompt_tokens, seconds_per_move_t4
    base = {"label": "b", "agent": "llm", "book": True}
    lib = {**base, "library": {"size_tokens": 20000, "source": SRC}}
    d = _prompt_tokens("turning_point", lib) - _prompt_tokens("turning_point", base)
    assert 15000 < d <= 20000
    assert 5 < seconds_per_move_t4(3500) < 8 and seconds_per_move_t4(38000) > 5 * seconds_per_move_t4(3500)


def test_rope_scaling_config_for_transformers_4_and_5(monkeypatch):
    """YaRN for the long library prompts: transformers 5 keeps RoPE settings in rope_parameters."""
    import sys
    import types
    from scbench.llm.client import _config_with_rope

    class V5:
        rope_parameters = {"rope_type": "default", "rope_theta": 1e6}

    class V4:
        rope_scaling = None

    for cls, attr in ((V5, "rope_parameters"), (V4, "rope_scaling")):
        fake = types.SimpleNamespace(AutoConfig=types.SimpleNamespace(from_pretrained=lambda m, c=cls: c()))
        monkeypatch.setitem(sys.modules, "transformers", fake)
        cfg = _config_with_rope("m", {"type": "yarn", "factor": 2.0, "original_max_position_embeddings": 32768})
        r = getattr(cfg, attr)
        assert r["rope_type"] == "yarn" and r["factor"] == 2.0 and r["original_max_position_embeddings"] == 32768
        if cls is V5:
            assert r["rope_theta"] == 1e6
