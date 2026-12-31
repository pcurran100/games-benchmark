"""Harbour Cant (membench/games/harbour_cant.py): text log = facts, worlds respect held facts, the
opponent's rewritten private lines and hand timeline are consistent, sampler vs exact enumeration on
tiny instances, revision parameters, status leaks. The generic checks are in test_long_games.py."""
import itertools
import random
import re

import pytest

import membench.games as MG
import membench.games.harbour_cant as H
from membench.games.harbour_cant import BITS, GOODS, NG, WORDS
from scbench.play import load_game

GI = {g: i for i, g in enumerate(GOODS)}
WI = {w: i for i, w in enumerate(WORDS)}


def test_module_imported():
    assert "harbour_cant" not in MG.BATCH4_FAILED
    assert all(f"harbour_cant_{k}" in MG.LONG_GAMES for k in range(4))


def walk(name, seed=0, every=97, limit=None):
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
        s.apply_action(_policy(s, rng))


def _policy(s, rng):
    """Semi-sensible random play (deliveries the true lexicon accepts are preferred), so that worlds
    contain many accepted opponent deliveries."""
    legal = s.legal_actions()
    if s.phase == 0 and rng.random() < .6:
        ok = [a for a in legal if a < H.SOUND and s._accepts(s.stalls[a % 3], a // 3)]
        if ok:
            return rng.choice(ok)
    return rng.choice(legal)


# ---------------------------------------------------------------------- an independent log reader
def read_log(lines, p, W):
    """Facts an independent reader gets from player p's text log, with variables numbered as the game
    does (word w starts with variable w; each rebirth creates the next variable). Also replays p's hand
    from its own lines (returns None for the hand if a card is spent that p did not hold)."""
    cur = list(range(W))
    nxt = W
    facts = set()
    hand = [0] * NG
    ok = True
    crates = {}
    o = 1 - p

    def take(g):
        nonlocal ok
        hand[g] -= 1
        ok = ok and hand[g] >= 0

    for ln in lines:
        m = re.match(r"Visit: (\w+) to S\d+ \((\w+)\|(\w+)\): (accepted|refused)\.", ln)
        m2 = re.match(r"Gossip: S\d+ \((\w+)\|(\w+)\) would (accept|refuse) (\w+)\.", ln)
        if m or m2:
            g, wa, wb, acc = (m[1], m[2], m[3], m[4] == "accepted") if m else (m2[4], m2[1], m2[2], m2[3] == "accept")
            a, b = cur[WI[wa]], cur[WI[wb]]
            if acc:
                facts.add(("c", a, b, GI[g]))
            else:
                facts |= {("n", a, GI[g]), ("n", b, GI[g])}
            continue
        m = re.match(r"You sound out (\w+) with (\w+): (yes|no)\.", ln)
        if m:
            facts.add(("e" if m[3] == "yes" else "n", cur[WI[m[1]]], GI[m[2]]))
            continue
        m = re.match(r"You deliver (\w+) to S\d+ \((\w+)\|(\w+)\): accepted as crate #(\d+)", ln)
        if m:
            g = GI[m[1]]
            facts.add(("c", cur[WI[m[2]]], cur[WI[m[3]]], g))
            take(g)
            crates[int(m[4]) - 1] = g
            continue
        m = re.match(r"P(\d) delivers to S\d+ \((\w+)\|(\w+)\): accepted as crate #(\d+)", ln)
        if m:
            facts.add(("k", int(m[1]), int(m[4]) - 1, cur[WI[m[2]]], cur[WI[m[3]]]))
            continue
        m = re.match(r"P(\d) delivers (\w+) to S\d+ \((\w+)\|(\w+)\): refused", ln)
        if m:
            g = GI[m[2]]
            facts |= {("n", cur[WI[m[3]]], g), ("n", cur[WI[m[4]]], g)}
            if int(m[1]) == p:
                take(g)
            continue
        m = re.match(r"Drift: (\w+) and (\w+) swap meanings\.", ln)
        if m:
            x, y = WI[m[1]], WI[m[2]]
            cur[x], cur[y] = cur[y], cur[x]
            continue
        m = re.match(r"Drift: (\w+) is reborn\.", ln)
        if m:
            cur[WI[m[1]]] = nxt
            nxt += 1
            continue
        m = re.match(r"Your starting hand: (.*)\.", ln)
        if m:
            for x in m[1].split(", "):
                hand[GI[x]] += 1
            continue
        m = re.match(r"Your blind draw: (\w+)\.", ln)
        if m:
            hand[GI[m[1]]] += 1
            continue
        m = re.match(r"P(\d) restocks: takes (\w+) from the quay", ln)
        if m and int(m[1]) == p:
            hand[GI[m[2]]] += 1
            continue
        m = re.match(r"You pick (\w+) to sound out with\.", ln)
        if m:
            ok = ok and hand[GI[m[1]]] > 0
    return facts, (hand if ok else None), crates


def holds(f, val, crates_o):
    k = f[0]
    if k == "n":
        return val[f[1]] != f[2]
    if k == "e":
        return val[f[1]] == f[2]
    if k == "c":
        return val[f[1]] == f[3] or val[f[2]] == f[3]
    return crates_o[f[2]] in (val[f[3]], val[f[4]])


def test_text_log_contains_exactly_what_the_player_knows():
    n = 0
    for s, rng in walk("harbour_cant_1", every=89):
        for q in (0, 1):
            facts, hand, crates = read_log(s.observation_log(q), q, s.C.W)
            stored = {s.fd[f] for _, f in s.seen[q]}
            assert facts == stored
            assert all(holds(f, s.val, s.crates[1 - q]) for f in facts)
            assert hand == s.hand[q]
            assert all(s.crates[q][d] == g for d, g in crates.items()) and len(crates) == len(s.crates[q])
            n += 1
        # in a full-memory world the opponent's rewritten private lines state the world's values, and
        # its hand timeline is consistent (never spends a card it does not hold; ends with its hand)
        p = s.current_player()
        o = 1 - p
        w = s.resample(p, rng)
        facts, hand, crates = read_log(w.observation_log(o), o, w.C.W)
        assert all(holds(f, w.val, w.crates[p]) for f in facts)
        assert hand == w.hand[o]
        assert all(w.crates[o][d] == g for d, g in crates.items()) and len(crates) == len(w.crates[o])
        # the opponent's own facts as the replayed world states them
        r = s.replay(w.history_actions())
        assert {r.fd[f] for _, f in r.seen[o]} == facts
    assert n >= 8


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 2000), ("s", 300)])
def test_held_facts_hold_in_worlds(mode):
    n = varied = 0
    for s, rng in walk("harbour_cant_1", seed=2, every=71):
        p = s.current_player()
        o = 1 - p
        v = s.memory_view(p, mode)
        held = [s.fd[f] for f in v.cons]
        vals, crs = set(), set()
        for _ in range(12):
            w = s.world(p, rng, v)
            assert all(holds(f, w.val, w.crates[o]) for f in held)
            assert sum(w.hand[o]) == sum(s.hand[o]) and len(w.crates[o]) == len(s.crates[o])
            assert all(w.crates[o][d] == s.crates[o][d] for d in range(len(s.crates[o])) if (s.up[o] >> d) & 1)
            assert w.hand[p] == s.hand[p] and w.crates[p] == s.crates[p]
            vals.add(w.val)
            crs.add(tuple(w.crates[o]))
        n += 1
        varied += len(vals) > 1 and (len(crs) > 1 or s.up[o].bit_count() == len(s.crates[o]))
    assert n >= 5
    if mode == ("k", 0):
        assert varied == n


def test_k0_world_knows_nothing_hidden():
    """A k0 world redraws every meaning uniformly: the share of worlds that get a currently certain word
    right is near chance."""
    hits = tot = 0
    for s, rng in walk("harbour_cant_1", seed=4, every=113):
        p = s.current_player()
        v = s.memory_view(p, ("k", 0))
        assert not v.cons and v.mask == 0
        for _ in range(10):
            w = s.world(p, rng, v)
            for x in range(len(s.val)):
                hits += w.val[x] == s.val[x]
                tot += 1
    assert abs(hits / tot - 1 / NG) < 0.05


# ---------------------------------------------------------------------- sampler vs exact enumeration
def _tiny(seed, W=3, T=6, D=3, sweeps=2):
    G = H._level("t", W=W, T=T, V=1, D=D, I=2, B=3, SWEEPS=sweeps)
    rng = random.Random(seed)
    s = G().new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        if s.tide == T and s.step == 1:
            return s
        s.apply_action(rng.choice(s.legal_actions()))


def exact_posterior(s, p):
    """Marginals of every meaning variable and every opponent crate under the sampler's target: uniform
    prior on chance outcomes, the opponent plays a uniformly chosen card among those consistent with its
    public action; conditioned on everything player p has seen. Brute force over lexicons, a dynamic
    programme over the opponent's hand (as a multiset) for each."""
    o = 1 - p
    v = s.memory_view(p, None)
    up, cro = s.up[o], s.crates[o]
    ev = s.hev[o].tolist()
    nv = len(s.val)
    lex = [[0.0] * NG for _ in range(nv)]
    crm = {}
    tot = 0.0
    for L in itertools.product(*[BITS[d] for d in v.dom]):
        if not all(L[a] == g or L[b] == g for a, b, g in v.rest):
            continue
        dp = {((0,) * NG, ()): 1.0}
        for e in ev:
            k = e[0]
            nd = {}
            for (h, cg), wt in dp.items():
                if k == "S":
                    nd[(h, cg)] = nd.get((h, cg), 0.0) + wt
                    continue
                if k in ("I", "Q", "B"):
                    draws = (itertools.product(range(NG), repeat=H.HAND0) if k == "I"
                             else [(e[3],)] if k == "Q" else [(x,) for x in range(NG)])
                    pr = 1.0 if k == "Q" else 1.0 / NG ** (H.HAND0 if k == "I" else 1)
                    for dr in draws:
                        hh = list(h)
                        for x in dr:
                            hh[x] += 1
                        key = (tuple(hh), cg)
                        nd[key] = nd.get(key, 0.0) + wt * pr
                    continue
                if k == "R":
                    allowed = {e[3]}
                else:
                    allowed = {L[e[4]], L[e[5]]}
                    if (up >> e[3]) & 1:
                        allowed &= {cro[e[3]]}
                for x in allowed:
                    if h[x]:
                        hh = list(h)
                        hh[x] -= 1
                        key = (tuple(hh), cg + ((x,) if k == "A" else ()))
                        nd[key] = nd.get(key, 0.0) + wt * h[x]
            dp = nd
        wl = sum(dp.values())
        if not wl:
            continue
        tot += wl
        for x in range(nv):
            lex[x][L[x]] += wl
        for (h, cg), wt in dp.items():
            for d, x in enumerate(cg):
                crm.setdefault(d, [0.0] * NG)[x] += wt
    return [[a / tot for a in r] for r in lex], {d: [a / tot for a in r] for d, r in crm.items()}


def _instance(k, W, T, D):
    """The k-th tiny position (by seed) where the opponent made an accepted delivery after a restock
    (a known quay card competes with blind cards) and a word was reborn."""
    for seed in range(500):
        s = _tiny(seed, W=W, T=T, D=D)
        if s is None or len(s.val) == W:
            continue
        kinds = "".join(e[0] for e in s.hev[1 - s.current_player()])
        if "Q" in kinds and "A" in kinds[kinds.index("Q"):]:
            if k == 0:
                return s
            k -= 1


@pytest.mark.parametrize("k,W,T,D", [(0, 3, 6, 3), (1, 3, 6, 3), (2, 3, 6, 3), (0, 4, 5, 2)])
def test_sampler_matches_exact_enumeration(k, W, T, D):
    s = _instance(k, W, T, D)
    seed = k
    p = s.current_player()
    o = 1 - p
    ex_lex, ex_cr = exact_posterior(s, p)
    n = 5000
    rng = random.Random(seed)
    v = s.memory_view(p, None)
    lex = [[0] * NG for _ in range(len(s.val))]
    cr = {}
    for _ in range(n):
        w = s.world(p, rng, v)
        for x in range(len(s.val)):
            lex[x][w.val[x]] += 1
        for d, x in enumerate(w.crates[o]):
            cr.setdefault(d, [0] * NG)[x] += 1
    diffs = [abs(a - b / n) for r1, r2 in zip(ex_lex, lex) for a, b in zip(r1, r2)]
    diffs += [abs(a - b / n) for d in ex_cr for a, b in zip(ex_cr[d], cr[d])]
    assert max(diffs) < 0.035, max(diffs)
    # support: no world has a value the exact posterior rules out
    assert all(b == 0 for r1, r2 in zip(ex_lex, lex) for a, b in zip(r1, r2) if a == 0)


# ---------------------------------------------------------------------- rules, revision, status
def test_revision_parameters_and_drift_cycle():
    for lv in range(4):
        G = H.LEVELS[lv]
        assert G.V == 2
    g = load_game("harbour_cant_1")
    rng = random.Random(0)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
        else:
            s.apply_action(rng.choice(s.legal_actions()))
    log = s.observation_log(0)
    reb = sum(1 for ln in log if ln.endswith("is reborn."))
    swp = sum(1 for ln in log if ln.endswith("swap meanings."))
    assert reb == 2 * swp or reb == 2 * swp + 1 or reb == 2 * swp + 2
    assert swp >= 10


def test_status_shows_no_memory_and_is_identical_across_worlds_load0():
    for s, rng in walk("harbour_cant_0", every=13):
        p = s.current_player()
        st = s.status_text(p)
        assert not re.search(r"accept|refus|gossip|reborn|Memory aid", st, re.I)
        for mode in (None, ("k", 0), ("s", 200)):
            v = s.memory_view(p, mode)
            for _ in range(3):
                w = s.world(p, rng, v)
                assert w.status_text(p) == st and w.legal_actions() == s.legal_actions()
        s.memory_aids = True
        assert "Memory aid" in s.status_text(p)
        s.memory_aids = False


def test_forgetting_options_are_proven_by_the_log():
    n = 0
    for s, _ in walk("harbour_cant_1", seed=5, every=7):
        p = s.current_player()
        opts = s.forgetting_options(p)
        for a, (kind, li) in opts.items():
            assert 0 <= li < len(s._obs[p])
            if kind == "refuse":
                g, k = divmod(a, 3)
                assert not s._accepts(s.stalls[k], g)
            else:
                x = s.cur[a - H.WORD]
                v = s.memory_view(p, None)
                assert not v.dom[x] & (v.dom[x] - 1) or not (v.dom[x] >> s.pend) & 1
            n += 1
    assert n > 5


def test_summary_and_aids():
    for s, _ in walk("harbour_cant_1", seed=6, every=211):
        p = s.current_player()
        held = s.summary_facts(p, 300)
        assert sum(s.fact_cost(f) for f in held) <= 300
        assert s.summary_facts(p, 10 ** 7) <= {f for _, f in s.seen[p]}
        assert s.summary_size(p) > 0
        assert s.aids_text(p).startswith("Memory aid")
