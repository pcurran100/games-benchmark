import json

import pyspiel

from scbench.evaluate import report_card
from scbench.experiment import run_experiment
from scbench.harness.llm_player import LLMAgent
from scbench.learning import analyse


def _llm(tmp):
    return {"provider": "mock", "model": "mock", "cache_dir": str(tmp / "c"), "ledger": str(tmp / "l.jsonl")}


def _run(tmp, K=4):
    cfg = {"name": "m", "opponents": ["greedy"], "n_games": 2, "match_length": K, "processes": 1, "conditions": [
        {"label": "carry", "agent": "llm", "llm": _llm(tmp), "carry_games": True},
        {"label": "nocarry", "agent": "llm", "llm": _llm(tmp)}]}
    out = run_experiment(cfg, ["turning_point"], out_root=str(tmp), processes=1)
    rd = lambda n: [json.loads(x) for x in open(out / n)]
    return out, rd("games.jsonl"), rd("moves.jsonl")


def test_match_mode_pairs_deals_and_carries_context(tmp_path):
    out, games, moves = _run(tmp_path)
    assert len(games) == 2 * 2 * 4
    k = lambda c: sorted((g["seed"], g["match"], g["game_index"], g["subject_seat"]) for g in games if g["condition"] == c)
    assert k("carry") == k("nocarry") and len(set(k("carry"))) == 8
    size = lambda c, i: max(m["context_tokens_after_memory"] for m in moves if m["condition"] == c and m["game_index"] == i)
    assert size("carry", 3) > size("carry", 0) + 500        # three game records added
    assert abs(size("nocarry", 3) - size("nocarry", 0)) < 300
    assert "Learning over a match" in report_card(str(out), "nocarry")


def test_past_games_show_only_own_observations(tmp_path):
    game = pyspiel.load_game("turning_point")
    a = LLMAgent(game, {"llm": _llm(tmp_path), "carry_games": True})
    from scbench.agents import make_agent
    from scbench.play import play_game
    end = {}
    play_game(game, [a, make_agent("random", game, 1)], 3, on_end=lambda s: (end.update(s=s), a.end_game(s, 0)))
    assert "\n".join(end["s"].observation_log(0)) in a.past_games[0]
    private = set(end["s"].observation_log(1)) - set(end["s"].observation_log(0))
    assert private and not any(x in a.past_games[0] for x in private if len(x) > 25)
    a.reset()
    s = game.new_initial_state()
    while s.is_chance_node():
        s.apply_action(s.chance_outcomes()[0][0])
    assert "Game 1 of this match" in a.build_prompt(s, s.current_player())


def test_learning_analysis_detects_improvement():
    games = []
    for m in range(10):
        for i in range(4):
            for c in ("carry", "nocarry"):
                games.append({"game": "g", "opponent": "o", "condition": c, "match": m, "game_index": i,
                              "seed": m * 4 + i, "subject_return": 1 if (c == "carry" and i >= 2) else -1})
    r = analyse(games, control="nocarry")
    assert r["carry"]["gain_score"][0] == 1 and r["nocarry"]["gain_score"][0] == 0
    assert r["carry"]["carry_score"][1] > 0.9


def test_known_opponent_search_plays_legal_moves():
    from scbench.exploit import _job
    assert _job(("turning_point", "xmcts", 20, 1))["score"] in (0.0, 0.5, 1.0)
