"""Canker & Comb (membench/games/canker_comb.py): text log = facts, worlds satisfy held facts under every
memory condition (checked by an independent re-simulation), exact sampler vs enumeration, status leaks."""
import itertools
import math
import random
import re

import pytest

import membench.games as MG
from membench.games import canker_comb as CC
from scbench.play import load_game


def test_imported():
    assert "canker_comb" not in MG.BATCH4_FAILED
    assert all(f"canker_comb_{lv}" in MG.LONG_GAMES for lv in range(4))


def play_to(game, n_dec, seed=0, greedy=0.0):
    from scbench.agents import GreedyAgent
    rng = random.Random(seed)
    ga = GreedyAgent(seed)
    s = game.new_initial_state()
    k = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        if k >= n_dec:
            break
        a = ga.step(s) if rng.random() < greedy else rng.choice(s.legal_actions())
        s.apply_action(a)
        k += 1
    return s, rng


def positions(name, every, seed=0, greedy=0.5):
    from scbench.agents import GreedyAgent
    g = load_game(name)
    rng = random.Random(seed)
    ga = GreedyAgent(seed)
    s = g.new_initial_state()
    k = 0
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        k += 1
        if k % every == 0:
            yield s, rng
        a = ga.step(s) if rng.random() < greedy else rng.choice(s.legal_actions())
        s.apply_action(a)


# ------------------------------------------------------------------ text log = facts
def _facts_from_text(lines):
    out = []
    for li, line in enumerate(lines):
        n0 = len(out)
        _parse(line, out)
        out[n0:] = [(li, f) for f in out[n0:]]
    return out


def _parse(line, out):
    if True:
        m = re.search(r"you scout (\d+): rot (\d+)(?:, (copper|sulphur))?\.", line)
        if m:
            out.append(("s", int(m[1]) - 1, int(m[2]), CC.STRAIN.index(m[3]) if m[3] else -1))
            return
        m = re.search(r"harvests (\d+): (\d) fruit", line)
        if m:
            out.append(("h", int(m[1]) - 1, int(m[2])))
            return
        m = re.match(r"Hum of hive (\d+) \(P\d\): (\d) clean, (\d) sporing\.", line)
        if m:
            out.append(("wh", int(m[1]) - 1, int(m[2]), int(m[3])))
            return
        m = re.match(r"Gust over (\d+)-(\d+): (\d) sporing(?: \((.*)\))?\.", line)
        if m:
            names = m[4].split(", ") if m[4] else []
            out.append(("wg", int(m[3]), sum(1 for x in names if x == "copper"), len(names)))
            return
        m = re.search(r"hive (\d+) \(P\d\) makes (\d) honey", line)
        if m:
            out.append(("wy", int(m[1]) - 1, int(m[2])))
            return
        m = re.search(r"hive (\d+) \(P\d\) is dusted \((.*)\)", line)
        if m:
            sm = sum(1 << CC.STRAIN.index(x) for x in m[2].split("+"))
            out.append(("wd", int(m[1]) - 1, sm))
            return
        m = re.search(r"patrons \(private\): (.*); \+\d+ points", line)
        if m:
            for spot, cl in re.findall(r"(\d+) (clean|not clean)", m[1]):
                out.append(("p", int(spot) - 1, int(cl == "clean")))
    return out


def _facts_from_state(s, p):
    out = []
    for li, fid in s.seen[p]:
        r = s.F[fid]
        n0 = len(out)
        if r[0] == "O":
            _, k, i, _, obs, _, j, _ = r
            if k == "s":
                out.append(("s", j, obs[0], obs[1]))
            elif k == "h":
                out.append(("h", j, obs[0]))
            else:
                out.append(("p", j, obs[0]))
        else:
            _, k, c, insts, _, obs, _ = r
            oc, ons, ocu, om = obs
            if k == "h":
                out.append(("wh", c, oc, ons))
            elif k == "g":
                out.append(("wg", ons, ocu, ons))
            elif k == "y":
                out.append(("wy", c, oc))
            else:
                out.append(("wd", c, om))
        out[n0:] = [(li, f) for f in out[n0:]]
    return out


def test_text_log_contains_exactly_the_facts():
    n = 0
    for s, rng in positions("canker_comb_1", 97):
        for p in (0, 1):
            txt = _facts_from_text(s.observation_log(p))
            # patron lines about stumps carry no fact; drop them from the text side
            st = _facts_from_state(s, p)
            txt = [f for f in txt if f[1][0] != "p" or f in st]
            assert txt == st
            n += 1
        # in a full-memory world the opponent's rewritten scout lines state the world's values
        p = s.current_player()
        w = s.resample(p, rng)
        o = 1 - p
        lines = w.observation_log(o)
        cand = w._cand
        for li, k, ref in s.priv[o]:
            if k == "sc":
                r = s.F[ref]
                c = cand[r[2]]
                rot = r[7][c]
                m = re.search(r"rot (\d+)(?:, (copper|sulphur))?\.", lines[li])
                assert int(m[1]) == rot
                assert (m[2] is None) == (rot < 4)
                if m[2]:
                    assert CC.STRAIN.index(m[2]) == c & 1
            elif k == "pp":
                m = re.search(r"pick spot (\d+) as patron (\d+)", lines[li])
                assert int(m[1]) - 1 == w.pat[o][int(m[2]) - 1]
    assert n >= 6


# ------------------------------------------------------------------ independent re-simulation of held facts
def resim(s, p, view, w):
    """Re-simulate the public events after the view's cut (or from the start) for the world's drawn
    candidates and check every held fact; returns the simulated (rot, strain) of the live trees."""
    cand = w._cand
    one, win = set(), view.cons
    m, f = view.mask, 0
    while m:
        if m & 1:
            one.add(f)
        m >>= 1
        f += 1
    e0 = 0 if view.cut is None else s._pev_start(p, view.cut)
    cur = {}
    if e0 > 0:
        live = {s.ins[j] for j in range(s.C.N) if s.ins[j] >= 0}
        late = set()
        for e in s.PEV[e0:]:
            if e[2] == "E":
                late |= {x[0] for x in e[4] if x[5]}
        for i, rec in enumerate(s.INS):
            if rec[4] < e0 and (i in live or i in late):
                c = cand[i]
                cur[i] = [c // 2, c & 1]
    for e in s.PEV[e0:]:
        k = e[2]
        if k == "B":
            c = cand[e[3]]
            cur[e[3]] = [c // 2, c & 1]
        elif k == "S":
            t = cur[e[3]]
            if t[1] == e[4]:
                t[0] = max(0, t[0] - 2)
        elif k == "H":
            t = cur[e[3]]
            if e[4] in one:
                assert CC.yld(t[0]) == s.F[e[4]][4][0]
            t[0] += 1
        elif k in ("C", "P"):
            if e[3] in one:
                r = s.F[e[3]]
                t = cur[r[2]]
                if k == "C":
                    assert t[0] == r[4][0] and (r[4][1] < 0 or t[1] == r[4][1])
                else:
                    assert (t[0] <= 2) == bool(r[4][0])
        elif k == "W":
            if e[3] in win:
                r = s.F[e[3]]
                codes = [CC.code(*cur[i]) for i in r[3]]
                assert CC.obs_ok(codes, r[5]), (r, codes)
        elif k == "E":
            for i, ncu, nsu, nst, und, died in e[4]:
                t = cur[i]
                t[0] = CC.end_upd(t[0], t[1], ncu, nsu, nst, und, e[3])
                assert (t[0] >= CC.WITHER) == died
    return {s.ins[j]: tuple(cur[s.ins[j]]) for j in range(s.C.N) if s.ins[j] >= 0}


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 2000), ("s", 300)])
def test_worlds_satisfy_held_facts(mode):
    n = vary = 0
    for s, rng in positions("canker_comb_1", 41, seed=3):
        p = s.current_player()
        view = s.memory_view(p, mode)
        rots = set()
        for _ in range(4):
            w = s.world(p, rng, view)
            live = resim(s, p, view, w)
            for j in range(s.C.N):
                if s.ins[j] >= 0:
                    assert (w.rot[j], w.strn[j]) == live[s.ins[j]]
            assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
            rots.add((tuple(w.rot), tuple(w.strn)))
        vary += len(rots) > 1
        n += 1
    assert n >= 8
    if mode == ("k", 0):
        assert vary == n


def test_full_memory_worlds_hold_the_truth_possible_and_replay_load0():
    for s, rng in positions("canker_comb_0", 9, seed=4):
        p = s.current_player()
        w = s.resample(p, rng)
        r = s.replay(w.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == w.observation_log(q)
            assert r.information_state_string(q) == w.information_state_string(q)
            assert r.status_text(q) == w.status_text(q)
        assert r.legal_actions() == w.legal_actions() == s.legal_actions()


# ------------------------------------------------------------------ exactness against enumeration
TINY = CC._level(9, N=4, H=1, K=1, S=4, T=2)


def _exact(s, p, view):
    """Exact posterior over the live trees' (rot, strain) by enumerating every joint candidate
    assignment of the instances in scope (re-simulated independently)."""
    e0 = 0 if view.cut is None else s._pev_start(p, view.cut)
    if e0 == 0:
        scope = list(range(len(s.INS)))
        ncand = {i: (10 if s.INS[i][1] == 0 else 6) for i in scope}
        w8 = {i: [CC.INIT_W[c // 2] if ncand[i] == 10 else 1.0 for c in range(ncand[i])] for i in scope}
    else:
        live = {s.ins[j] for j in range(s.C.N) if s.ins[j] >= 0}
        late = set()
        for e in s.PEV[e0:]:
            if e[2] == "E":
                late |= {x[0] for x in e[4] if x[5]}
        scope = [i for i, rec in enumerate(s.INS) if (rec[4] < e0 and (i in live or i in late)) or rec[4] >= e0]
        ncand = {i: (CC.NCUT if s.INS[i][4] < e0 else 6) for i in scope}
        w8 = {i: [CC.CUT_W[c // 2] if ncand[i] == CC.NCUT else 1.0 for c in range(ncand[i])] for i in scope}

    class W:
        pass
    dist = {}
    for combo in itertools.product(*[range(ncand[i]) for i in scope]):
        w = W()
        w._cand = dict(zip(scope, combo))
        try:
            live = resim(s, p, view, w)
        except AssertionError:
            continue
        pr = math.prod(w8[i][c] for i, c in zip(scope, combo))
        key = tuple(live[s.ins[j]] if s.ins[j] >= 0 else None for j in range(s.C.N))
        dist[key] = dist.get(key, 0.0) + pr
    z = sum(dist.values())
    return {k: v / z for k, v in dist.items()}


@pytest.mark.parametrize("mode", [None, ("k", 30)])
def test_sampler_exact_against_enumeration(mode):
    g = TINY()
    checked = 0
    for seed in range(40):
        s, rng = play_to(g, 9 + seed % 5, seed=seed)
        if s.is_terminal() or len(s.INS) > 4:
            continue
        p = s.current_player()
        view = s.memory_view(p, mode)
        if mode is not None and view.cut is None:
            continue
        if not view.cons:
            continue
        ex = _exact(s, p, view)
        if len(ex) < 3:
            continue
        n = 3000
        emp = {}
        for _ in range(n):
            w = s.world(p, rng, view)
            key = tuple((w.rot[j], w.strn[j]) if s.ins[j] >= 0 else None for j in range(s.C.N))
            emp[key] = emp.get(key, 0) + 1
        assert set(emp) <= set(ex)
        tv = 0.5 * sum(abs(ex[k] - emp.get(k, 0) / n) for k in ex)
        noise = 0.5 * sum(math.sqrt(q * (1 - q) / n) for q in ex.values())
        assert tv < 2.5 * noise + 0.01, (tv, noise, len(ex))
        checked += 1
        if checked >= 3:
            break
    assert checked >= 2


# ------------------------------------------------------------------ status and aids
def test_status_identical_across_worlds_and_aids_off_load0():
    n = 0
    for s, rng in positions("canker_comb_0", 13, seed=6):
        p = s.current_player()
        for mode in (None, ("k", 0), ("r", 500), ("s", 200)):
            w = s.world(p, rng, s.memory_view(p, mode))
            assert w.status_text(p) == s.status_text(p)
        plain = s.status_text(p)
        assert "rot " not in plain and "strain" not in plain
        s.memory_aids = True
        aided = s.status_text(p)
        s.memory_aids = False
        assert plain in aided and aided != plain
        n += 1
    assert n >= 5


def test_branching_and_bounds():
    for lv in range(4):
        g = CC.LEVELS[lv]
        assert g.NUM_DISTINCT_ACTIONS == 25 + g.N and g.MAX_CHANCE_OUTCOMES == max(10, g.N)
        assert g.MAX_GAME_LENGTH == 2 * g.S * g.T + 2 * g.K and g.S % 2 == 0
    s, _ = play_to(CC.LEVELS[0](), 10 ** 6, seed=2)
    assert s.is_terminal()


def test_forgetting_options_are_wrong_sprays():
    n = 0
    for s, rng in positions("canker_comb_1", 7, seed=8, greedy=0.2):
        p = s.current_player()
        for a, (kind, li) in s.forgetting_options(p).items():
            x = s.kp[p] + a // 5 - 2
            assert kind == "spray" and s.strn[x] != a % 5 - CC.SPRAY_CU
            assert li < len(s.observation_log(p))
            n += 1
    assert n >= 1
