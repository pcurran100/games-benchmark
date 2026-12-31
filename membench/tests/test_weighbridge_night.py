"""Weighbridge Night (membench/games/weighbridge_night.py): text log vs state, exact sampler vs brute
force, rejection sampler, memory-mode worlds, fast rollouts. Generic checks are in test_long_games.py."""
import itertools
import random
import re

import numpy as np
import pytest

import membench.games  # noqa: F401
from membench.games import weighbridge_night as W
from scbench.play import load_game


def walk(name, seed=0, every=41, limit=None, lantern=0.15):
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
        a = W.LANTERN if (legal[0] == 0 and rng.random() < lantern) else rng.choice(legal[:24] if legal[0] == 0 else legal)
        s.apply_action(a)


def known_from_text(s, p):
    """Slips and own lantern results an independent reader gets from p's log, for rows on the street."""
    slips, lant = {}, {}
    for line in s.observation_log(p):
        m = re.match(r"Your (\w+) crates in row #(\d+): (.*)\.$", line)
        if m:
            slips[int(m[2])] = tuple((int(a) - 1, int(b)) for a, b in re.findall(r"lane (\d) weight (\d)", m[3]))
        m = re.match(r"N(\d+) #(\d+): Your lantern: lane (\d) holds (\w+) (\d)\.$", line)
        if m:
            lant.setdefault(int(m[2]), []).append((int(m[3]) - 1, W.SEAL.index(m[4]), int(m[5])))
    return slips, lant


def test_text_log_matches_state_and_world_rewrites():
    n = 0
    for s, rng in walk("weighbridge_night_1", every=97):
        for p in (0, 1):
            slips, lant = known_from_text(s, p)
            for row in s.street:
                init, wt = s.init[row], s.wt[row]
                assert slips[row] == tuple((l, wt[c]) for l, c in enumerate(init) if c // 3 == p)
                own = [ev[1:] for _, ev in s.rv[p][row] if ev[0] == "o"]
                assert own == lant.get(row, [])
            n += 1
        # in a full-memory world the opponent's rewritten slips state the world's initial deal
        p = s.current_player()
        w = s.resample(p, rng)
        slips, _ = known_from_text(w, 1 - p)
        for row in w.street:
            init, wt = w.init[row], w.wt[row]
            assert slips[row] == tuple((l, wt[c]) for l, c in enumerate(init) if c // 3 == 1 - p)
    assert n >= 6


def _brute(seal, slips, evs):
    """All initial deals consistent with the slips, simulated one by one in pure Python."""
    own_l = {l: w for l, w in slips}
    R = [l for l in range(9) if l not in own_l]
    Wr = [w for w in range(1, 10) if w not in own_l.values()]
    others = [x for x in (0, 1, 2) if x != seal]
    out = []
    for perm in itertools.permutations(Wr):
        lanes = [0] * 9
        for l, w in own_l.items():
            lanes[l] = w
        for l, w in zip(R, perm):
            lanes[l] = w
        for c in range(8):
            sm = {w: seal for w in own_l.values()}
            for t in range(3):
                pr = [w for w in Wr if (w - 1) // 3 == t]
                a, b = (others[0], others[1]) if (c >> t) & 1 else (others[1], others[0])
                sm[pr[0]], sm[pr[1]] = a, b
            cur = lanes[:]
            ok = True
            for ev in evs:
                if ev[0] == "j":
                    _, g, typ = ev
                    x, y = cur[g], cur[g + 1]
                    if typ == 0:
                        cur[g], cur[g + 1] = y, x
                    else:
                        hi, lo = max(x, y), min(x, y)
                        cur[g], cur[g + 1] = (hi, lo) if typ == 1 else (lo, hi)
                elif ev[0] == "c":
                    ok &= (sm[cur[ev[1]]] == sm[cur[ev[2]]]) == ev[3]
                elif ev[0] == "h":
                    ok &= cur[ev[1]] > cur[ev[2]]
                elif ev[0] == "o":
                    ok &= cur[ev[1]] == ev[3] and sm[ev[3]] == ev[2]
                if not ok:
                    break
            if ok:
                out.append((tuple(cur), tuple(sm[w] for w in range(1, 10))))
    return sorted(out)


def test_exact_set_equals_brute_force():
    checked = 0
    for s, _ in walk("weighbridge_night_0", every=23, lantern=0.3):
        p = s.current_player()
        for row in s.street[:3]:
            _, slips = s.sl[p][row]
            evs = tuple(ev for _, ev in s.rv[p][row])
            P, S, Q = W.cached_exact(p, slips, evs)
            got = sorted((tuple(int(x) + 1 for x in P[i]), tuple(int(x) for x in S[i])) for i in range(len(P)))
            want = _brute(p, slips, evs)
            assert got == want and len(want) >= 1
            # the truth is among the hypotheses
            arr, wt = s.arr[row], s.wt[row]
            truth = (tuple(wt[c] for c in arr), tuple(next(c // 3 for c in range(9) if wt[c] == w) for w in range(1, 10)))
            assert truth in want
            checked += 1
    assert checked >= 6


def test_rejection_pool_satisfies_remembered_events():
    nrng = np.random.default_rng(0)
    evs = (("j", 2, 1), ("c", 0, 4, True), ("h", 4, 2), ("j", 3, 0), ("c", 1, 2, False), ("h", 7, 8))
    drops = W.STATS["drops"]
    P, S, Q = W.rejection_set(evs, nrng)
    assert len(P) >= 1 and W.STATS["drops"] == drops
    for i in range(len(P)):
        cur = [int(x) for x in Q[i]]
        sm = [int(x) for x in S[i]]
        for ev in evs:
            if ev[0] == "j":
                _, g, typ = ev
                x, y = cur[g], cur[g + 1]
                if typ == 0:
                    cur[g], cur[g + 1] = y, x
                else:
                    cur[g], cur[g + 1] = (max(x, y), min(x, y)) if typ == 1 else (min(x, y), max(x, y))
            elif ev[0] == "c":
                assert (sm[cur[ev[1]]] == sm[cur[ev[2]]]) == ev[3]
            elif ev[0] == "h":
                assert cur[ev[1]] > cur[ev[2]]
        assert cur == [int(x) for x in P[i]]


def test_full_memory_worlds_vary_and_keep_slips():
    """Worlds keep the player's own crates where its log puts them and vary the rest."""
    diff = tot = 0
    for s, rng in walk("weighbridge_night_1", every=83):
        p = s.current_player()
        view = s.memory_view(p, None)
        for _ in range(3):
            w = s.world(p, rng, view)
            for row in s.street:
                assert w.init[row] == tuple(c if c // 3 == p else w.init[row][l] for l, c in enumerate(w.init[row]))
                assert [(l, c) for l, c in enumerate(w.init[row]) if c // 3 == p] == \
                       [(l, c) for l, c in enumerate(s.init[row]) if c // 3 == p]
            diff += any(w.arr[r] != s.arr[r] for r in s.street)
            tot += 1
    assert tot >= 9 and diff > 0.8 * tot


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 3000), ("r", 8000), ("s", 500)])
def test_worlds_under_memory_modes(mode):
    n = 0
    for s, rng in walk("weighbridge_night_1", every=59):
        p = s.current_player()
        view = s.memory_view(p, mode)
        w = s.world(p, rng, view)
        assert w.status_text(p) == s.status_text(p)
        assert w.legal_actions() == s.legal_actions()
        assert w.information_state_string(p) == s.information_state_string(p)
        w.apply_action(w.legal_actions()[0])
        n += 1
    assert n >= 8


def test_summary_rows_and_costs():
    for s, _ in walk("weighbridge_night_1", every=151):
        p = s.current_player()
        held = s.summary_facts(p, 500)
        rows = {f[0] for f in held}
        assert len(rows) <= 500 // W.ROW_NOTE_COST
        assert sum(s.fact_cost(f) for f in held) <= 500
        assert held <= set(s.memory_view(p, None).cons)


def test_porter_alternates_and_every_row_worked_by_both():
    g = load_game("weighbridge_night_0")
    rng = random.Random(4)
    s = g.new_initial_state()
    who = {}
    while not s.is_terminal():
        if s.is_chance_node():
            o, pr = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, pr)[0])
            continue
        row = s.street[s.wk]
        assert s.current_player() == (s.night - 1) % 2
        who.setdefault(row, set()).add(s.current_player())
        s.apply_action(rng.choice(s.legal_actions()[:24]))
    assert sum(1 for v in who.values() if v == {0, 1}) >= len(who) - 1


def test_fast_rollouts_change_no_decision():
    from membench.agents import make_agent
    from scbench import agents as A

    def run():
        g = load_game("weighbridge_night_1")
        rng = random.Random(3)
        ag = [make_agent("lfmcts:6:r3000:w2:rel", g, seed=1), make_agent("gmcts:6:w2:rel", g, seed=2)]
        s, acts = g.new_initial_state(), []
        while len(acts) < 25:
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
                continue
            a = ag[s.current_player()].step(s)
            acts.append(a)
            s.apply_action(a)
        return acts
    if getattr(A.GuidedEvaluator, "_long_fast", False):
        pytest.skip("fast rollouts already enabled in this process")
    slow = run()
    from membench.longmem import enable_fast_rollouts
    enable_fast_rollouts()
    assert run() == slow
