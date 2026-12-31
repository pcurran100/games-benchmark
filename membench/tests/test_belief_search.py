"""Belief leaves for the guided search (gmcts:...:b, lfmcts:...:b; scbench/agents.py GuidedEvaluator.belief).

Checks: spec parsing; without :b nothing changes (no belief work is done); belief worlds are drawn from the
mover's own information (same status and legal moves, hidden facts not copied from the search's world);
the search runs on the memory games and a v0.1 game without losing sync; Weighbridge worlds keep the
opponent's lantern records consistent (needed to draw the opponent's beliefs inside a world)."""
import random

import pytest

import membench.games  # noqa: F401
from membench.agents import make_agent
from membench.longmem import enable_fast_rollouts
from scbench.play import load_game

S = ":w8:t0.08:rel"
HIDDEN = {"spurious_hands_0": "t", "turncoat_annals_0": "t", "weighbridge_night_0": "arr"}   # hidden facts


def advance(name, decisions, seed=1):
    g = load_game(name)
    s = g.new_initial_state()
    rng = random.Random(seed)
    k = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        if k >= decisions:
            break
        legal = s.legal_actions()
        s.apply_action(rng.choice(legal))
        k += 1
    return g, s, rng


def test_spec_parsing():
    g = load_game("spurious_hands_0")
    assert make_agent("gmcts:10" + S + ":b", g).bot._evaluator.belief
    assert not make_agent("gmcts:10" + S, g).bot._evaluator.belief
    a = make_agent("lfmcts:10:k0" + S + ":b", g)
    assert a.bot._evaluator.belief and a.bot._evaluator.belief_draw is not None
    a = make_agent("lfmcts:10:all" + S + ":b", g)        # full memory: the game's own sampler
    assert a.bot._evaluator.belief and a.bot._evaluator.belief_draw is None
    assert not make_agent("lfmcts:10:all" + S, g).bot._evaluator.belief


def test_no_belief_work_without_flag():
    enable_fast_rollouts()
    g, s, _ = advance("spurious_hands_0", 30)
    a = make_agent("gmcts:10" + S, g, seed=3)
    assert a.step(s) in s.legal_actions()
    assert a.bot._evaluator.bstats["leaves"] == 0


@pytest.mark.parametrize("name", ["spurious_hands_0", "turncoat_annals_0", "weighbridge_night_0"])
def test_belief_worlds_follow_the_movers_information(name):
    g, s, rng = advance(name, 40)
    a = make_agent("gmcts:10" + S + ":b", g, seed=3)
    ev = a.bot._evaluator
    p = s.current_player()
    w = s.resample(p, rng)                     # a search world
    differs = 0
    for _ in range(12):
        ev._leaf = None
        bs = ev._beliefs(w)
        for q in (0, 1):
            b = bs[q]
            assert b is not None
            assert b.legal_actions() == w.legal_actions()
            assert b.current_player() == w.current_player()
        differs += int(getattr(bs[p], HIDDEN[name]) != getattr(w, HIDDEN[name]))
    assert differs > 0                         # hidden facts are redrawn, not copied from the search world


@pytest.mark.parametrize("name,dec", [("spurious_hands_1", 80), ("turncoat_annals_1", 60),
                                      ("weighbridge_night_1", 120), ("lamplight_ledger", 12)])
def test_belief_search_runs_in_sync(name, dec):
    enable_fast_rollouts()
    g, s, rng = advance(name, dec)
    a = make_agent(("gmcts:12:w8:t0.08:rel:b" if name[-2] == "_" else "gmcts:12:w8:t0.08:b"), g, seed=5)
    for _ in range(3):
        while s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
        if s.is_terminal():
            break
        act = a.step(s)
        assert act in s.legal_actions()
        s.apply_action(act)
    st = a.bot._evaluator.bstats
    assert st["leaves"] > 0 and st["belief_moves"] > 0
    assert st["draw_fail"] == 0
    if name != "lamplight_ledger":
        assert st["desync"] == 0 and st["world_moves"] == 0


def test_forgetful_belief_search_runs():
    enable_fast_rollouts()
    g, s, rng = advance("weighbridge_night_1", 120)
    a = make_agent("lfmcts:8:k0" + S + ":b", g, seed=5)
    assert a.step(s) in s.legal_actions()
    st = a.bot._evaluator.bstats
    assert st["draw_fail"] == 0 and st["belief_moves"] > 0


def test_weighbridge_world_rewrites_opponent_lantern_records():
    from membench.games import weighbridge_night as W
    g = load_game("weighbridge_night_1")
    rng = random.Random(4)
    s = g.new_initial_state()
    k = 0
    while not s.is_terminal() and k < 300:
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        legal = s.legal_actions()
        a = W.LANTERN if (legal[0] == 0 and rng.random() < 0.3) else rng.choice(legal[:24] if legal[0] == 0 else legal)
        s.apply_action(a)
        k += 1
    while s.is_chance_node():
        o, p = zip(*s.chance_outcomes())
        s.apply_action(rng.choices(o, p)[0])
    p = s.current_player()
    o = 1 - p
    n_lant = sum(1 for r in s.street for _, ev in s.rv[o][r] if ev[0] == "o")
    assert n_lant > 0
    for _ in range(5):
        w = s.resample(p, rng)
        # every lantern record of the opponent agrees with the world's crates at that time, so the
        # opponent's exact view of the world is non-empty and a world can be drawn for it
        for r in w.street:
            P, _, _ = w._exact(o, r)
            assert len(P) > 0
        assert w._fast_resample(o, rng) is not None
