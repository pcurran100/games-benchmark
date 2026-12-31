"""Seedline (membench/games/seedline.py): text log = knowledge, sampler exactness, revision rules, views."""
import itertools
import random
import re

import pytest

from membench.games import seedline as SL
from scbench.play import load_game


def walk(name, seed=0, every=50, limit=None):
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
            break
        if i % every == 0:
            yield s, rng
        s.apply_action(rng.choice(s.legal_actions()))


GT = {"xx": 0, "Xx": 1, "XX": 2}


def facts_from_text(s, p):
    """(fact ids, inconsistencies) an independent reader gets from player p's text log."""
    K, NE = s.K, s.NE
    fids, bad = set(), []
    for line in s.observation_log(p):
        m = re.search(r"(?:founder|seedling) #(\d+)(?: of #(\d+) x #(\d+))? to .*?: (.*); debut (.*)\.$", line)
        if m:
            v = int(m[1])
            fids.add(v * K)
            if m[2] and (int(m[2]), int(m[3])) != s.pinfo[v][:2]:
                bad.append(("parents", v))
            for loc, ph in re.findall(r"([A-Z]) (dom|rec)", m[4] + ", " + m[5]):
                l = ord(loc) - 65
                if (s.geno[v][l] > 0) != (ph == "dom"):
                    bad.append(("pheno", v, l))
            continue
        m = re.search(r"Player \d delivers #(\d+) to order O\d+: (.*); ", line)
        if m:
            v = int(m[1])
            fids.add(v * K + 1)
            for loc, req, res in re.findall(r"([A-Z]) (rec|split|pure) (meets|fails)", m[2]):
                l, r = ord(loc) - 65, SL.REQ.index(req)
                if (s.geno[v][l] == r) != (res == "meets"):
                    bad.append(("delivery", v, l))
            continue
        m = re.search(r"You test #(\d+) at locus ([A-Z]): (xx|Xx|XX)\.", line)
        if m:
            v, l = int(m[1]), ord(m[2]) - 65
            fids.add(v * K + 2 + l)
            if s.geno[v][l] != GT[m[3]]:
                bad.append(("test", v, l))
    return fids, bad


def test_text_log_contains_exactly_what_the_player_knows():
    n = 0
    for s, rng in walk("seedline_1", every=97):
        for p in (0, 1):
            fids, bad = facts_from_text(s, p)
            assert not bad
            assert fids == {f for _, f in s.seen[p]}
            n += 1
        # full-memory world: its replay is a real game whose logs state the world's genotypes
        p = s.current_player()
        w = s.resample(p, rng)
        r = s.replay(w.history_actions())
        for q in (0, 1):
            fids, bad = facts_from_text(r, q)
            assert not bad
    assert n >= 6


def _exact_marginals(P, E, n):
    """Exact posterior marginals at one locus by enumeration (prior F for founders, Mendel for kids)."""
    tot = 0.0
    marg = [[0.0] * 3 for _ in range(n)]
    for g in itertools.product(range(3), repeat=n):
        w = 1.0
        for i in range(n):
            if not (E[i] >> g[i]) & 1:
                w = 0.0
                break
            w *= SL.F[g[i]] if P[i] is None else SL.TT[g[P[i][0]] * 3 + g[P[i][1]]][g[i]]
            if w == 0.0:
                break
        if w:
            tot += w
            for i in range(n):
                marg[i][g[i]] += w
    return [[x / tot for x in m] for m in marg]


def test_gibbs_matches_exact_posterior_on_a_loopy_pedigree():
    """Tiny loopy pedigree (full-sib cross, half-sibs), evidence of every kind: the module's start
    (arc-consistent forward fill) and exact Gibbs sweeps match the exact marginals."""
    # 0,1,2 founders; 3,4 = 0x1 (full sibs); 5 = 0x2 (half sib); 6 = 3x4 (sib cross: loop); 7 = 6x5
    P = [None, None, None, (0, 1), (0, 1), (0, 2), (3, 4), (6, 5)]
    n = len(P)
    C = [[] for _ in range(n)]
    for i, par in enumerate(P):
        if par:
            C[par[0]].append((i, par[1]))
            C[par[1]].append((i, par[0]))
    E = [7, 7, 1, 7, 6, 7, 4, 3]       # 2: rec; 4: dom; 6: XX only (meets pure); 7: fails pure
    ex = _exact_marginals(P, E, n)
    AC = SL.arc_consistent(P, [E], n, 1)
    assert all(AC[0][i] & ~E[i] == 0 for i in range(n))
    assert all(any(ex[i][g] > 0 for g in range(3) if (AC[0][i] >> g) & 1) for i in range(n))
    rng = random.Random(5)
    G = [[-1] * n]
    SL.forward_fill(G, AC, P, rng, 1, n)
    cnt = [[0] * 3 for _ in range(n)]
    m = 0
    for k in range(40000):
        SL.sweep(G, [E], P, C, range(n), rng, 1)
        assert not SL.violations(G, [E], range(n), 1, P)
        m += 1
        for i in range(n):
            cnt[i][G[0][i]] += 1
    err = max(abs(cnt[i][g] / m - ex[i][g]) for i in range(n) for g in range(3))
    assert err < 0.02, (err, ex)


def test_parent_offspring_cross_sets_no_seed():
    for s, rng in walk("seedline_1", every=1, limit=600):
        p = s.current_player()
        if s.pend and s.pend[0] == "cp":
            sd = s.pend[1]
            for a in s.legal_actions():
                q = s._slot_plant(p, a)
                if q in s.pinfo[sd][:2] or sd in s.pinfo[q][:2]:
                    c = s.clone()
                    n = len(c.crosses)
                    c.apply_action(a)
                    assert len(c.crosses) == n and "no seed is set" in c.observation_log(p)[-1]
                    return
    pytest.skip("no parent x offspring cross offered in this walk")


def test_no_trials_and_debut_only_latent_lines():
    """Revision: latent phenotypes appear only at debut (2 per plant) and through deliveries/tests."""
    for s, _ in walk("seedline_1", every=400):
        for line in s.observation_log(0):
            assert "trial" not in line.lower()
            m = re.search(r"debut (.*)\.$", line)
            if m:
                assert len(re.findall(r"[A-Z] (dom|rec)", m[1])) == 2


def test_forgetting_cuts_links_and_status_never_shows_history():
    for s, rng in walk("seedline_1", every=120):
        p = s.current_player()
        k0 = s.memory_view(p, ("k", 0))
        assert all(par is None for par in k0.P) and len(k0.nodes) == len(s.living())
        full = s.memory_view(p, None)
        assert any(par is not None for par in full.P)
        st = s.status_text(p)
        assert " of #" not in st and "debut" not in st and "You test" not in st
        for mode in (None, ("k", 0), ("r", 4000), ("s", 600)):
            v = s.memory_view(p, mode)
            w = s.world(p, rng, v)
            assert w.status_text(p) == st and w.legal_actions() == s.legal_actions()


def test_summary_holds_living_kin_first():
    for s, _ in walk("seedline_1", every=300):
        p = s.current_player()
        held = s.summary_facts(p, 500)
        dist = s.kin_distance()
        dropped = {f for _, f in s.seen[p]} - held
        if held and dropped:
            assert min(dist[f // s.K] for f in dropped) >= min(dist[f // s.K] for f in held)
        assert sum(s.fact_cost(f) for f in held) <= 500
