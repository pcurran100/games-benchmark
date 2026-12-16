"""Tests for the forgetful sampler and fmcts agent.

    ./run.sh pytest -q membench/tests/
"""

import random

import pytest

from membench.agents import make_agent
from membench.forgetful import ForgetfulSampler, _ForgetfulBot
from scbench.play import load_game

GAMES = ["lamplight_ledger", "turning_point", "mirror_locks", "saros_seals", "homing_season", "monsoon_ropewalk"]


def _positions(game, seed=0, every=7):
    rng = random.Random(seed)
    st = game.new_initial_state()
    out = []
    i = 0
    while not st.is_terminal():
        if st.is_chance_node():
            o, p = zip(*st.chance_outcomes())
            st.apply_action(rng.choices(o, p)[0])
            continue
        if len(st.legal_actions()) > 1:
            i += 1
            if i % every == 0:
                out.append(st.clone())
        st.apply_action(rng.choice(st.legal_actions()))
    return out[:6]


@pytest.mark.parametrize("name", GAMES)
@pytest.mark.parametrize("k", [None, 8, 0])
def test_worlds_consistent(name, k):
    game = load_game(name)
    for st in _positions(game):
        p = st.current_player()
        s = ForgetfulSampler(k, random.Random(1), burn=1.0, min_burn=20)
        s.begin(st, p)
        assert s.fallback is None
        for _ in range(5):
            w = s.sample()
            assert w.current_player() == p
            assert w.status_text(p) == st.status_text(p)
            assert w.legal_actions() == st.legal_actions()
            if k is None:  # full memory: identical observation log
                assert w.information_state_string(p) == st.information_state_string(p)
            elif k > 0:  # the remembered window matches
                assert w._obs[p][-k:] == st._obs[p][-k:] or len(st._obs[p]) <= k


def test_tree_key_matches_root():
    game = load_game("lamplight_ledger")
    st = _positions(game)[3]
    p = st.current_player()
    root = st.clone()
    root._mb_root = [len(root._obs[0]), len(root._obs[1])]
    bot = _ForgetfulBot.__new__(_ForgetfulBot)
    bot.me = p
    s = ForgetfulSampler(0, random.Random(2))
    s.begin(root, p)
    for _ in range(10):
        assert bot.get_state_key(s.sample()) == bot.get_state_key(root)


def test_k0_forgets_peeks():
    """In Lamplight Ledger a K=0 player must lose track of peeked face-down ring tiles."""
    game = load_game("lamplight_ledger")
    st = _positions(game, every=3)[-1]
    p = st.current_player()
    truth = st.history_actions()
    agree = {}
    for k in (None, 0):
        s = ForgetfulSampler(k, random.Random(3))
        s.begin(st, p)
        sites = [j for j in range(15)]  # the deal
        tot = 0.0
        for _ in range(60):
            w = s.sample().history_actions()
            tot += sum(w[j] == truth[j] for j in sites) / len(sites)
        agree[k] = tot / 60
    assert agree[0] < agree[None]


def test_fmcts_plays():
    game = load_game("turning_point")
    from scbench.play import play_game
    r = play_game(game, [make_agent("fmcts:20:k0", game, seed=1), make_agent("gmcts:20", game, seed=2)], seed=5)
    assert r["num_moves"] > 0
