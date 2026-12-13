"""Conformance tests run on every registered game.

    pytest tests/test_games.py            (all games)
    pytest tests/test_games.py -k fossil  (one game)
"""

import random

import pyspiel
import pytest

import scbench.games as G
from scbench.agents import make_agent
from scbench.play import play_game

GAMES = G.available_games()


def random_states(game, n_games=30, seed=0):
    """Yield (state, rng) at random decision points of random games."""
    rng = random.Random(seed)
    for _ in range(n_games):
        s = game.new_initial_state()
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
                continue
            yield s, rng
            s.apply_action(rng.choice(s.legal_actions()))


@pytest.mark.parametrize("name", GAMES)
def test_random_play_terminates_and_zero_sum(name):
    game = pyspiel.load_game(name)
    rng = random.Random(1)
    for _ in range(200):
        s = game.new_initial_state()
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                assert abs(sum(p) - 1) < 1e-6
                assert all(0 <= a < game.max_chance_outcomes() for a in o)
                s.apply_action(rng.choices(o, p)[0])
            else:
                legal = s.legal_actions()
                assert legal and legal == sorted(legal)
                assert all(0 <= a < game.num_distinct_actions() for a in legal)
                s.apply_action(rng.choice(legal))
                k += 1
            assert k <= game.max_game_length()
        r = s.returns()
        assert abs(sum(r)) < 1e-9 and all(x in (-1.0, 0.0, 1.0) for x in r)


@pytest.mark.parametrize("name", GAMES)
def test_clone_independent(name):
    game = pyspiel.load_game(name)
    for s, rng in random_states(game, 5):
        c = s.clone()
        before = s.information_state_string(0) + s.information_state_string(1)
        c.apply_action(rng.choice(c.legal_actions()))
        assert s.information_state_string(0) + s.information_state_string(1) == before
        assert c.history() != s.history()


@pytest.mark.parametrize("name", GAMES)
def test_resample_consistent(name):
    """Resampled worlds must give the resampling player an identical
    information state and identical legal actions; and must not always
    reproduce the true hidden state (i.e. hidden info is actually resampled)."""
    game = pyspiel.load_game(name)
    differing = 0
    total = 0
    for s, rng in random_states(game, 25, seed=3):
        p = s.current_player()
        for _ in range(3):
            w = s.resample(p, rng)
            assert w.information_state_string(p) == s.information_state_string(p)
            assert w.current_player() == p
            assert w.legal_actions() == s.legal_actions()
            total += 1
            if w.information_state_string(1 - p) != s.information_state_string(1 - p):
                differing += 1
    assert differing > 0.2 * total, f"resampler rarely changes hidden info ({differing}/{total})"


@pytest.mark.parametrize("name", GAMES)
def test_infostate_hides_opponent_private(name):
    """Two states with same P's infostate but different hidden info exist
    (sanity: the game really has hidden information for both players)."""
    game = pyspiel.load_game(name)
    seen = {0: False, 1: False}
    for s, rng in random_states(game, 15, seed=4):
        p = s.current_player()
        w = s.resample(p, rng)
        if w.information_state_string(1 - p) != s.information_state_string(1 - p):
            seen[p] = True
    assert seen[0] and seen[1]


@pytest.mark.parametrize("name", GAMES)
def test_presentation(name):
    game = pyspiel.load_game(name)
    assert len(game.RULES.split()) > 100
    for s, rng in random_states(game, 2):
        p = s.current_player()
        assert isinstance(s.status_text(p), str) and s.status_text(p)
        for a in s.legal_actions():
            assert s.action_to_string(p, a)
        float(s.heuristic(p))


@pytest.mark.parametrize("name", GAMES)
def test_agents_play(name):
    game = pyspiel.load_game(name)
    for spec in ["greedy", "ismcts:20"]:
        r = play_game(game, [make_agent(spec, game, 1), make_agent("random", game, 2)], seed=7)
        assert r["num_moves"] > 0
