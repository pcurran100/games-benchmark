"""Novelty v2, cheat agent and replayable experiment logs."""
import random

import pytest

from scbench.agents import make_agent
from scbench.novelty import RolloutValues, evaluate_position, finalize
from scbench.play import load_game

GAMES = ["lamplight_ledger", "turning_point", "mirror_locks"]
CFG = {"budgets": [8, 16], "search_agent": "ismcts:20:h", "eps": 0.05, "delta": 0.2,
       "margin_scale": {g: 3.0 for g in GAMES}}


def _midgame(name, seed=3, plies=12):
    game = load_game(name)
    rng = random.Random(seed)
    s = game.new_initial_state()
    k = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        if k >= plies and len(s.legal_actions()) > 1:
            return s
        s.apply_action(rng.choice(s.legal_actions()))
        k += 1
    pytest.skip("game ended early")


@pytest.mark.parametrize("name", GAMES)
def test_common_random_numbers(name):
    s = _midgame(name)
    a = s.legal_actions()[0]
    rv1 = RolloutValues(s, seed=5, signal="margin", scale=3.0)
    rv2 = RolloutValues(s, seed=5, signal="margin", scale=3.0)
    rv1.extend(a, 6)
    rv2.extend(a, 6)
    assert rv1.samples[a] == rv2.samples[a]  # same worlds + same playout seeds => identical
    assert all(-1.0 <= x <= 1.0 for x in rv1.samples[a])


@pytest.mark.parametrize("name", GAMES)
def test_evaluate_position(name):
    s = _midgame(name)
    chosen = s.legal_actions()[-1]
    rec = evaluate_position(s, chosen, CFG, seed=1, game_name=name)
    assert rec["best"] in rec["sound_moves"]
    assert rec["chosen_regret"] >= 0 or rec["chosen"] == rec["best"]
    assert rec["n_rollouts"][str(rec["best"])] == CFG["budgets"][-1]
    assert rec["open"] == (rec["matters"] and len(rec["sound_moves"]) >= 2)
    f = finalize(rec, book_moves=[chosen])
    assert f["unconventional"] is False and f["novel"] is False  # a book move is conventional


def test_signal_requires_scale():
    s = _midgame("lamplight_ledger")
    with pytest.raises(ValueError):
        evaluate_position(s, s.legal_actions()[0], {**CFG, "margin_scale": {}}, seed=1, game_name="lamplight_ledger")


def test_cheat_agent_plays_legal_moves():
    game = load_game("lamplight_ledger")
    s = _midgame("lamplight_ledger")
    a = make_agent("cheat:20:h", game, seed=0).step(s)
    assert a in s.legal_actions()


def test_experiment_moves_are_replayable(tmp_path):
    from scbench.experiment import run_experiment
    import json
    cfg = {"name": "t", "games": ["lamplight_ledger"], "opponents": ["ismcts:10:h"], "n_games": 1,
           "processes": 1, "conditions": [{"label": "rnd", "agent": "random"}]}
    out = run_experiment(cfg, ["lamplight_ledger"], out_root=str(tmp_path), processes=1)
    game = load_game("lamplight_ledger")
    for line in open(out / "moves.jsonl"):
        m = json.loads(line)
        s = game.new_initial_state()
        for a in m["history_actions"]:
            s.apply_action(a)
        assert s.current_player() == m["seat"]
        assert s.observation_log(m["seat"]) == m["history"]
