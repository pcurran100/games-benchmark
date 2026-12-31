"""Learning track (31 Dec 2026): speed/cost measures, compression at a stated level, own notes, rotation."""
import json

import pytest

from scbench.experiment import opponent_for, run_experiment
from scbench.harness.memory import AtLevel, make_memory
from scbench.learning import analyse, games_to_level, report


def _games(K=6, M=12, learner_from=2, tokens=1000):
    out = []
    for m in range(M):
        for i in range(K):
            for c in ("nocarry", "carry"):
                win = c == "carry" and i >= learner_from
                out.append({"game": "g", "opponent": "o", "condition": c, "match": m, "game_index": i,
                            "seed": m * K + i, "subject_return": 1 if win else (-1 if (m + i) % 2 else 1) * (c == "nocarry") or -1,
                            "subject_in_tokens": tokens * (i + 1) if c == "carry" else tokens, "subject_out_tokens": 0})
    return out


def test_speed_measures_detect_faster_learning():
    g = _games()
    r = analyse(g, control="nocarry", threshold=0.9, window=2, n_boot=200)
    c, n = r["carry"], r["nocarry"]
    assert c["games_to_level"][0] == 4                      # wins from index 2: trailing 2-game mean at game 4
    assert n["games_to_level"][0] == 7                      # never: censored at K + 1
    assert c["tokens_to_level"][0] == 1000 * (1 + 2 + 3 + 4)
    assert c["delta_games_to_level"][0] == -3
    assert c["delta_auc"][0] > 0 and c["slope"][0] > 0
    assert c["delta_by_game"][0][0] < 0.1 and c["delta_by_game"][5][0] > 0.4
    txt = report(g, control="nocarry", threshold=0.9, window=2)
    assert "games to level" in txt and ">6" in txt


def test_threshold_relative_to_control():
    g = _games()
    r = analyse(g, control="nocarry", n_boot=50)
    assert abs(r["carry"]["level"] - (0.5 + 0.1)) < 1e-9      # control mean score (0.5) + 0.1


def test_games_to_level_window():
    ms = [{0: {"score": 1, "tokens": 1}, 1: {"score": 0, "tokens": 1}, 2: {"score": 1, "tokens": 1}}]
    assert games_to_level(ms, 3, 0.9, window=1)[0] == 1
    assert games_to_level(ms, 3, 0.9, window=2)[0] == 4


def test_at_level_keeps_stated_share_of_compressible_context():
    m = make_memory({"name": "at_level", "level": 0.5,
                     "inner": {"name": "budget", "targets": ["past_games"], "policy": "spread"}})
    parts = {"rules": "r" * 4000, "past_games": "\n".join(["x" * 79] * 400), "history": "h" * 4000,
             "state": "s" * 400, "moves": "m"}
    out = m.apply(parts)
    comp = lambda p: sum(len(p[k]) for k in ("rules", "past_games", "history"))
    assert abs(comp(out) / comp(parts) - 0.5) < 0.03
    assert out["rules"] == parts["rules"] and out["history"] == parts["history"] and out["state"] == parts["state"]
    assert isinstance(m, AtLevel) and m.apply({"rules": "r", "history": "h"}) == {"rules": "r", "history": "h"}


def test_pending_method_has_clear_error():
    with pytest.raises(KeyError, match="separate branch"):
        make_memory({"name": "at_level", "level": 0.5, "inner": {"name": "llmlingua2", "targets": ["past_games"]}})


def test_rotation():
    assert [opponent_for("rotate:a|b", k) for k in range(3)] == ["a", "b", "a"]
    assert opponent_for("greedy", 5) == "greedy"


def _llm(tmp):
    return {"provider": "mock", "model": "mock", "cache_dir": str(tmp / "c"), "ledger": str(tmp / "l.jsonl")}


def test_notes_and_summary_conditions_run_and_count_tokens(tmp_path):
    cfg = {"name": "lt", "opponents": ["rotate:greedy|random"], "n_games": 1, "match_length": 3, "processes": 1,
           "conditions": [
               {"label": "nocarry", "agent": "llm", "llm": _llm(tmp_path)},
               {"label": "notes", "agent": "llm", "llm": _llm(tmp_path), "carry_notes": True, "notes_tokens": 200},
               {"label": "summary", "agent": "llm", "llm": _llm(tmp_path), "carry_games": True,
                "memory": {"name": "at_level", "level": 0.5,
                           "inner": {"name": "llm_summary", "targets": ["past_games"], "llm": _llm(tmp_path)}}}]}
    out = run_experiment(cfg, ["turning_point"], out_root=str(tmp_path), processes=1)
    games = [json.loads(x) for x in open(out / "games.jsonl")]
    moves = [json.loads(x) for x in open(out / "moves.jsonl")]
    by = lambda c: sorted((g for g in games if g["condition"] == c), key=lambda g: g["game_index"])
    assert [g.get("game_opponent") for g in by("nocarry")] == ["greedy", "random", "greedy"]
    assert all(g["between_game_in_tokens"] > 0 for g in by("notes"))          # notebook written after each game
    assert all(g["between_game_in_tokens"] == 0 for g in by("nocarry"))
    assert sum(g["memory_in_tokens"] for g in by("summary")[1:]) > 0          # summary calls counted
    late = [m for m in moves if m["condition"] == "summary" and m["game_index"] == 2]
    assert all(m["context_tokens_after_memory"] < m["context_tokens_before_memory"] for m in late)
    r = analyse(games, control="nocarry", n_boot=20)
    assert r["notes"]["tokens_per_game"] > 0
