"""Glacier March: conformance, exactness of both samplers, and no leaks."""
import random
import re

import pytest

import membench.games as MG
from membench.agents import make_agent
from membench.games.glacier_march import geo
from scbench.games.base import SCState
from scbench.play import load_game, play_game

NAMES = sorted(MG.GAMES)


def walk(name, n=3, seed=0, every=11):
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
            if i % every == 0:
                yield s, rng
            legal = s.legal_actions()
            s.apply_action(rng.choice(legal[:-1]) if rng.random() < .97 else legal[-1])


@pytest.mark.parametrize("name", NAMES)
def test_play(name):
    g = load_game(name)
    rng = random.Random(1)
    for _ in range(30):
        s = g.new_initial_state()
        k = 0
        while not s.is_terminal():
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                assert abs(sum(p) - 1) < 1e-9 and max(o) < g.max_chance_outcomes()
                s.apply_action(rng.choices(o, p)[0])
                continue
            legal = s.legal_actions()
            assert len(legal) > 1 and legal == sorted(legal)      # no forced moves
            assert legal[-1] < g.num_distinct_actions()
            s.apply_action(rng.choice(legal))
            k += 1
        assert k <= g.max_game_length()
        assert sum(s.returns()) == 0
    assert "{" not in g.RULES


@pytest.mark.parametrize("name", NAMES)
def test_resampled_world_is_a_real_game(name):
    """Replaying the rewritten history must rebuild the very same state."""
    diff = tot = 0
    for s, rng in walk(name):
        p = s.current_player()
        w = s.resample(p, rng)
        assert w.information_state_string(p) == s.information_state_string(p)
        assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
        r = s.replay(w.history_actions())
        for k, v in w.__dict__.items():
            assert r.__dict__[k] == v, k
        tot += 1
        diff += w.information_state_string(1 - p) != s.information_state_string(1 - p)
    assert diff > .5 * tot


@pytest.mark.parametrize("name", NAMES)
def test_forgetful_worlds(name):
    fewer = 0
    for s, rng in walk(name):
        p = s.current_player()
        full, none = s.remembered(p, None), s.remembered(p, 0)
        assert none & ~full == 0
        assert s.remembered(p, 10 ** 6) == full
        fewer += none != full
        w = s.resample_forgetful(p, rng, 0)
        assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
        assert bin(w.hol).count("1") == s.get_game().HOLLOW
        assert (w.hol ^ s.hol) & none == 0      # what the board shows is respected
        w.apply_action(w.legal_actions()[0])
    assert fewer


def test_memory_aids_are_true_and_off_by_default():
    n = 0
    for s, _ in walk("glacier_march_3"):
        for p in (0, 1):
            s.memory_aids = True
            line = s.status_text(p).splitlines()[-1]
            s.memory_aids = False
            assert "Hollow pairs" not in s.status_text(p)
            ho = line.split("Hollow pairs: ")[1].split(". Firm")[0]
            for k in ([] if ho == "none" else map(int, ho.split(", "))):
                assert (s.hol >> s.slab[k - 1]) & 1
                n += 1
    assert n > 20 and SCState.memory_aids is False


def test_text_log_contains_everything_the_player_knows():
    """An independent reader of the text log, applying quakes, ends up with exactly the state's knowledge."""
    G = geo(7)
    en = {G.ename(e): e for e in range(G.NE)}
    for s, _ in walk("glacier_march_3", n=2, every=25):
        for p in (0, 1):
            known = {}
            for line in s.observation_log(p):
                a = re.search(r"pair (\d+) \[.*\] is (Hollow|Firm)", line)
                b = re.search(r"ropes (\S+): (Hollow|Firm)", line)
                if line.startswith("Quake"):
                    x, y = (int(v) for v in re.findall(r"pair (\d+)", line))
                    known[x], known[y] = known.get(y), known.get(x)
                elif a:
                    known[int(a[1])] = a[2]
                elif b and G.pos_of[en[b[1]]] >= 0:
                    known[G.pos_of[en[b[1]]] + 1] = b[2]
            got = {k: v for k, v in known.items() if v}
            want = {k + 1: s._grade(s.slab[k]) for k in range(G.NP) if (s.know[p] >> s.slab[k]) & 1}
            assert got == want


@pytest.mark.parametrize("spec", ["gmcts:15", "xfmcts:15:kall", "xfmcts:15:k0", "greedy"])
def test_agents(spec):
    g = load_game("glacier_march_1")
    assert play_game(g, [make_agent(spec, g, 1), make_agent("random", g, 2)], 5)["num_moves"] > 10
