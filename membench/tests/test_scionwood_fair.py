"""Scionwood Fair (membench/games/scionwood_fair.py): rules, text log vs state, exact per-row enumeration,
worlds consistent with every fruit total, forgetful worlds, summary, token calibration. Generic checks are
in test_long_games.py."""
import itertools
import random
import re
from collections import Counter

import numpy as np
import pytest

import membench.games  # noqa: F401
from membench.games import scionwood_fair as S
from scbench.play import load_game


def walk(name, seed=0, every=41, limit=None, rest=0.3):
    g = load_game(name)
    rng = random.Random(seed)
    s = g.new_initial_state()
    i = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        i += 1
        if limit and i > limit:
            return
        if i % every == 0:
            yield s, rng
        legal = s.legal_actions()
        if legal[0] == S.REST and len(legal) > 1 and rng.random() > rest:
            a = rng.choice(legal[1:])
        elif legal[-1] == S.STOP and len(legal) > 1 and rng.random() < 0.8:
            a = rng.choice(legal[:-1])
        else:
            a = rng.choice(legal)
        s.apply_action(a)


def parse(s, p):
    """Flights and the player's own current scions, from p's log only."""
    flights, own = [], {}
    for line in s.observation_log(p):
        m = re.match(r"S(\d+) Row (\w): bees (\d+)-(\d+) (east|west); fruit P1 (\d+), P2 (\d+)\.$", line)
        if m:
            flights.append((int(m[1]), S.ROWS.index(m[2]), int(m[3]) - 1, int(m[4]) - int(m[3]) + 1,
                            m[5] == "west", int(m[6]), int(m[7])))
        m = re.match(r"S\d+: You (?:plant|graft) (?:(\w+) at (\w\d)|(\w\d) with (\w+);.*)\.$", line)
        if m:
            var, cell = (m[1], m[2]) if m[1] else (m[4], m[3])
            own[cell] = S.VAR.index(var)
        m = re.match(r"Fair \d+: P(\d) crops (\w\d) ", line)
        if m:
            own.pop(m[2], None) if int(m[1]) - 1 == p else None
    return flights, own


def test_text_log_matches_state():
    n = 0
    for s, rng in walk("scionwood_fair_1", every=97):
        for p in (0, 1):
            flights, own = parse(s, p)
            want = []
            for (t, r, f, _, s0, s1) in s.fc:
                a, L = s.SEG[f // 2]
                want.append((t, r, a, L, f % 2 == 1, s0, s1))
            assert flights == want
            cur = {s.cname(c): s.ev[s.ep[c]] for c in range(len(s.own)) if s.own[c] == p}
            assert own == cur
            n += 1
    assert n >= 4


def test_fruit_and_yields_by_independent_recount():
    """Fruit totals and Fair yields recomputed from the rules text, with plain loops over the snapshots."""
    checked = 0
    for s, _ in walk("scionwood_fair_1", every=5):
        if not s.fair or s.prow >= 0 or checked > 40:
            continue
        ev = s.ev
        for i, (t, r, f, _, s0, s1) in enumerate(s.fc):
            snap = s.oc[i]
            a, L = s.SEG[f // 2]
            plots = list(range(a, a + L))
            if f % 2:
                plots.reverse()
            got = [0, 0]
            for up, x in zip(plots, plots[1:]):
                if snap[up] is not None and snap[x] is not None:
                    got[snap[x][2]] += S.CTL[ev[snap[up][1]]][ev[snap[x][1]]]
            assert got == [s0, s1]
        # yields of the Fair in progress
        m = s.fm
        want = {}
        for i, (t, r, f, _, _, _) in enumerate(s.fc):
            if t != s.fs:
                continue
            snap = s.oc[i]
            a, L = s.SEG[f // 2]
            plots = list(range(a, a + L))
            if f % 2:
                plots.reverse()
            for up, x in zip(plots, plots[1:]):
                if snap[up] is not None and snap[x] is not None:
                    vu, vx = ev[snap[up][1]], ev[snap[x][1]]
                    want[snap[x][0]] = ((2 - len(set(S.MK[vu]) & set(S.MK[vx]))) * (2 if m in S.MK[vu] else 1), snap[up][2])
        assert s.fy == want
        checked += 1
    assert checked >= 3


def test_enumeration_matches_brute_force():
    rng = random.Random(0)
    for _ in range(30):
        nv = rng.randint(1, 4)
        truth = [rng.randrange(6) for _ in range(nv)]
        cons = []
        for _ in range(rng.randint(1, 4)):
            terms = []
            tg = [0, 0]
            for _ in range(rng.randint(1, 3)):
                own = rng.randrange(2)
                a = rng.randrange(nv) if rng.random() < 0.7 else -1 - rng.randrange(6)
                b = rng.randrange(nv)
                va = truth[a] if a >= 0 else -1 - a
                tg[own] += S.CTL[va][truth[b]]
                terms.append((own, a, b))
            close = max(max(a, b) for _, a, b in terms)
            cons.append((close, tuple(terms), tg[0], tg[1]))
        A = S.enumerate_row(nv, cons)
        got = sorted(tuple(int(x) for x in r) for r in A)
        want = []
        for asg in itertools.product(range(6), repeat=nv):
            ok = True
            for _, terms, t0, t1 in cons:
                sm = [0, 0]
                for own, a, b in terms:
                    sm[own] += S.CTL[asg[a] if a >= 0 else -1 - a][asg[b]]
                ok &= sm == [t0, t1]
            if ok:
                want.append(asg)
        assert got == want and tuple(truth) in want


def _world_fruit_ok(s, w):
    for (t, r, f, edges, s0, s1) in w.fc[:len(s.fc)]:
        got = [0, 0]
        for _, re_, ro, ue, _ in edges:
            got[ro] += S.CTL[w.ev[ue]][w.ev[re_]]
        if got != [s0, s1]:
            return False
    return True


def test_full_memory_worlds_satisfy_every_fruit_total_and_keep_known():
    n = diff = 0
    for s, rng in walk("scionwood_fair_1", every=67):
        p = s.current_player()
        view = s.memory_view(p, None)
        for _ in range(3):
            w = s.world(p, rng, view)
            assert _world_fruit_ok(s, w)
            for e, x in enumerate(s.eo):
                if x[0] == p or e in set(s.rv):
                    assert w.ev[e] == s.ev[e]
            diff += w.ev != s.ev
            n += 1
    assert n >= 9 and diff > 0.5 * n
    assert S.STATS["empty"] == 0


def test_unconstrained_opponent_scions_are_uniform():
    for s, rng in walk("scionwood_fair_1", every=131, limit=300):
        p = s.current_player()
        o = 1 - p
        view = s.memory_view(p, None)
        free = [s.ep[c] for c in range(len(s.own)) if s.own[c] == o and s.mat[c] > s.t]
        if not free:
            continue
        cnt = Counter()
        for _ in range(600):
            w = s.world(p, rng, view)
            cnt[w.ev[free[0]]] += 1
        assert all(60 <= cnt[v] <= 145 for v in range(6)), cnt
        return
    pytest.skip("no opponent sapling met")


@pytest.mark.parametrize("mode", [("k", 0), ("r", 3000), ("s", 2000)])
def test_forgetful_worlds(mode):
    n = 0
    for s, rng in walk("scionwood_fair_1", every=53):
        p = s.current_player()
        view = s.memory_view(p, mode)
        w = s.world(p, rng, view)
        assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
        # lazily rebuilt seasons are deterministic within a world
        if len(s.fc) >= s.R:
            for ss in (s.M + 1, s.M + len(s.fc) // s.R):
                assert w.season_edges(ss) == w.season_edges(ss)
        # remembered flights keep their fruit totals with the world's scions
        for i in (view.KF or ()):
            t, r, f, edges, s0, s1 = w.fc[i]
            got = [0, 0]
            for _, re_, ro, ue, _ in edges:
                got[ro] += S.CTL[w.ev[ue]][w.ev[re_]]
            assert got == [s0, s1]
        c = w.clone()
        c.apply_action(c.legal_actions()[0])
        n += 1
    assert n >= 5


def test_summary_budget():
    for s, _ in walk("scionwood_fair_1", every=131):
        p = s.current_player()
        for budget in (300, 3000):
            held = s.summary_facts(p, budget)
            assert sum(s.fact_cost(f) for f in held) <= budget + 1e-6
            assert held <= {f for _, f, _, _ in s.facts(p)}


def test_replay_is_deterministic():
    for s, _ in walk("scionwood_fair_0", every=37):
        r = s.replay(s.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == s.observation_log(q)
            assert r.information_state_string(q) == s.information_state_string(q)
            assert r.status_text(q) == s.status_text(q)


def test_fair_rules():
    """Each player takes at most 2 Fair actions per Fair; levied trees cannot be levied twice."""
    g = load_game("scionwood_fair_0")
    rng = random.Random(5)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        legal = s.legal_actions()
        assert len(legal) >= 2
        a = rng.choice(legal[:-1]) if s.fair and legal[-1] == S.STOP and rng.random() < .9 else rng.choice(legal)
        s.apply_action(a)
    per = Counter()
    lev = set()
    for line in s.observation_log(0):
        m = re.match(r"Fair (\d+): (P\d) (crops|levies) (\w\d)", line)
        if m:
            per[(m[1], m[2])] += 1
            if m[3] == "levies":
                assert (m[1], m[4]) not in lev
                lev.add((m[1], m[4]))
    assert per and max(per.values()) <= 2


@pytest.mark.parametrize("lv,target", [(1, 32000), (2, 64000), (3, 128000)])
def test_token_length_per_load(lv, target):
    g = load_game(f"scionwood_fair_{lv}")
    rng = random.Random(11)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
        else:
            legal = s.legal_actions()
            s.apply_action(rng.choice(legal[1:]) if legal[0] == S.REST and rng.random() < .7 else rng.choice(legal))
    for q in (0, 1):
        est = s.history_tokens(q) * s.TOK_RATIO
        assert 0.85 * target <= est <= 1.15 * target, est
