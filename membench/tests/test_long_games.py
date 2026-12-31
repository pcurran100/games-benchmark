"""v0.2 long games: conformance, exact worlds, memory views, no status leaks.

Generic checks reuse the ideas of tests/test_games.py and tests/test_status_leak.py (the long games are
not in scbench's registry, so those files do not cover them); game-specific checks parse the text log.
"""
import random
import re

import pytest

import membench.games as MG
from membench.agents import make_agent
from scbench.games.base import SCState
from scbench.play import load_game, play_game

NAMES = sorted(MG.LONG_GAMES)
LOAD1 = [n for n in NAMES if n.endswith("_1")]


def walk(name, n=1, seed=0, every=97, limit=None):
    """Random play (passes rare); yields (state, rng) at decision points."""
    g = load_game(name)
    rng = random.Random(seed)
    for _ in range(n):
        s = g.new_initial_state()
        i = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
                continue
            i += 1
            if limit and i > limit:
                break
            if i % every == 0:
                yield s, rng
            legal = s.legal_actions()
            s.apply_action(rng.choice(legal[:-1]) if len(legal) > 1 and rng.random() < .95 else legal[-1])


@pytest.mark.parametrize("name", NAMES)
def test_play_terminates_zero_sum(name):
    g = load_game(name)
    rng = random.Random(1)
    for _ in range(2 if name.endswith("_1") else 1):
        s = g.new_initial_state()
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                assert abs(sum(p) - 1) < 1e-9 and max(o) < g.max_chance_outcomes()
                s.apply_action(rng.choices(o, p)[0])
                continue
            legal = s.legal_actions()
            assert len(legal) > 1 and legal == sorted(legal)      # no forced (filler) decisions
            assert legal[-1] < g.num_distinct_actions()
            s.apply_action(rng.choice(legal))
            k += 1
        assert k <= g.max_game_length()
        assert sum(s.returns()) == 0
    assert "{" not in g.RULES


@pytest.mark.parametrize("name", LOAD1)
def test_full_memory_world_is_a_real_game(name):
    """Replaying a full-memory world's history rebuilds the same logs, status and legal moves."""
    diff = tot = 0
    for s, rng in walk(name, every=61):
        p = s.current_player()
        w = s.resample(p, rng)
        assert w.information_state_string(p) == s.information_state_string(p)
        assert w.observation_log(p) == s.observation_log(p)
        r = s.replay(w.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == w.observation_log(q)
            assert r.information_state_string(q) == w.information_state_string(q)
            assert r.status_text(q) == w.status_text(q)
        assert r.legal_actions() == w.legal_actions() == s.legal_actions()
        assert r.returns() == w.returns()
        tot += 1
        diff += w.information_state_string(1 - p) != s.information_state_string(1 - p)
    assert tot >= 5 and diff > .5 * tot


@pytest.mark.parametrize("name", LOAD1)
@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 2000), ("s", 300)])
def test_status_reveals_nothing_and_worlds_match_present(name, mode):
    """Worlds drawn under every memory condition show the player the same status and legal moves
    (otherwise the status text would leak hidden information to an LLM)."""
    n = 0
    for s, rng in walk(name, every=37):
        p = s.current_player()
        view = s.memory_view(p, mode)
        w = s.world(p, rng, view)
        assert w.status_text(p) == s.status_text(p)
        assert w.legal_actions() == s.legal_actions()
        w.apply_action(w.legal_actions()[0])           # worlds are playable
        n += 1
    assert n >= 10


@pytest.mark.parametrize("name", LOAD1)
def test_memory_views_nest(name):
    fewer = 0
    for s, _ in walk(name, every=53):
        p = s.current_player()
        full = s.memory_view(p, None)
        k0 = s.memory_view(p, ("k", 0))
        r = s.memory_view(p, ("r", 3000))
        sm = s.memory_view(p, ("s", 400))
        assert k0 & ~full == 0 and r & ~full == 0 and sm & ~full == 0
        assert k0 & ~r == 0
        assert s.memory_view(p, ("k", 10 ** 7)) == full
        assert s.memory_view(p, ("s", 10 ** 7)) == full
        held = s.summary_facts(p, 400)
        cost = {fid: c for _, fid, c, _ in s.facts(p)}
        assert sum(cost[f] for f in held) <= 400
        fewer += k0 != full
    assert fewer > 3


@pytest.mark.parametrize("name", LOAD1)
def test_memory_aids_off_by_default(name):
    n = 0
    for s, _ in walk(name, every=71):
        for p in (0, 1):
            plain = s.status_text(p)
            s.memory_aids = True
            aided = s.status_text(p)
            s.memory_aids = False
            assert s.status_text(p) == plain and plain in aided
            n += aided != plain
    assert n > 3 and SCState.memory_aids is False


def _firn_known_from_text(s, p):
    from membench.games.firn_long import sec_name
    names = {sec_name(x): x for x in range(s.C.SECTIONS)}
    G = s.G
    en = {G.ename(e): e for e in range(G.NE)}
    known, cur = {}, None
    for line in s.observation_log(p):
        m = re.match(r"Round \d+ of \d+ begins on section (\w+)", line)
        if m:
            cur = names[m[1]]
        m = re.search(r"survey.*\(private\): section (\w+): (.*)\.$", line, re.I)
        if m:
            for k, gr in re.findall(r"pair (\d+) is (Hollow|Firm)", m[2]):
                known[(names[m[1]], int(k) - 1)] = gr
            continue
        m = re.search(r"You probe \S+: pair (\d+) .* is (Hollow|Firm)", line)
        if m:
            known[(cur, int(m[1]) - 1)] = m[2]
        m = re.search(r"ropes (\S+): (Hollow|Firm)", line)
        if m and G.pos_of[en[m[1]]] >= 0:
            known[(cur, G.pos_of[en[m[1]]])] = m[2]
    return known


def test_firn_text_log_contains_exactly_what_the_player_knows():
    n = 0
    for s, rng in walk("firn_long_1", every=211):
        for p in (0, 1):
            got = _firn_known_from_text(s, p)
            want = {(f // s.NP, f % s.NP): s._grade(f) for f in range(s.C.SECTIONS * s.NP) if (s.know[p] >> f) & 1}
            assert got == want
            n += 1
        # the same holds in a world for the opponent, whose private lines were rewritten
        p = s.current_player()
        w = s.resample(p, rng)
        got = _firn_known_from_text(w, 1 - p)
        want = {(f // w.NP, f % w.NP): w._grade(f) for f in range(w.C.SECTIONS * w.NP) if (w.know[1 - p] >> f) & 1}
        assert got == want
    assert n >= 4


class _Stop(Exception):
    pass


@pytest.mark.parametrize("spec", ["lfmcts:8:all:rel", "lfmcts:8:k0:rel", "lfmcts:8:r2000:w2:rel",
                                  "lfmcts:8:s500:t0.08:rel", "gmcts:8:w2:rel", "greedy"])
@pytest.mark.parametrize("name", LOAD1)
def test_agents_play(name, spec):
    g = load_game(name)
    cnt = [0]

    def on_move(*_):
        cnt[0] += 1
        if cnt[0] >= 40:
            raise _Stop

    with pytest.raises(_Stop):
        play_game(g, [make_agent(spec, g, 1), make_agent("random", g, 2)], 5, on_move=on_move)
