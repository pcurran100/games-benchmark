"""Bonded Relay: the text log holds exactly the player's facts, rewritten opponent lines match the world,
held facts hold in worlds under every memory condition, sampler vs exact enumeration, no status leak."""
import itertools
import random
import re
from collections import Counter

import pytest

import membench.games as MG
from membench.games import bonded_relay as BR
from scbench.play import load_game

VI = {f"+{v}" if v > 0 else str(v): i for i, v in enumerate(BR.VALS)}


def test_imported():
    assert "bonded_relay" not in MG.BATCH4_FAILED
    assert all(f"bonded_relay_{lv}" in MG.LONG_GAMES for lv in range(4))


def walk(name, every=97, seed=0, limit=None, game=None):
    g = game or load_game(name)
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
        s.apply_action(rng.choice(s.legal_actions()))


def facts_from_text(s, p):
    """Facts an independent reader gets from player p's text log, as comparable tuples."""
    out = Counter()
    ex = 0
    for line in s.observation_log(p):
        m = re.match(r"T\d+ P(\d) dispatches crate (\d+)\.", line)
        if m:
            out[("D", int(m[2]), int(m[1]))] += 1
        m = re.match(r"You packed crate (\d+): a (\S+), b (\S+)\.", line)
        if m:
            out[("V", int(m[1]), VI[m[2]], VI[m[3]])] += 1
        m = re.match(r"T\d+ P\d exchanges crates (\d+) and (\d+)\.", line)
        if m:
            out[("E", ex)] += 1
            ex += 1
        m = re.match(r"You swap (\d+)([ab]) with (\d+)([ab])\.", line)
        if m:
            out[("S", int(m[1]), "ab".index(m[2]), int(m[3]), "ab".index(m[4]))] += 1
        m = re.match(r"You see crate (\d+): a (\S+), b (\S+)\.", line)
        if m:
            out[("I", int(m[1]), VI[m[2]], VI[m[3]])] += 1
        if line.startswith("Customs: "):
            for c, sl, val in re.findall(r"crate (\d+)([ab]) at station \d+ = (\S+?)(?:;|\.$)", line):
                out[("X", int(c), "ab".index(sl), VI[val])] += 1
            for c, sl, sg in re.findall(r"crate (\d+)([ab]) at station \d+ (positive|negative)", line):
                out[("G", int(c), "ab".index(sl), int(sg == "positive"))] += 1
        if "Yard opens: " in line or line.startswith("Final flush: "):
            for c, a, b in re.findall(r"crate (\d+) (\S+) (\S+) (?:sealed|unsealed)", line):
                out[("O", int(c), VI[a], VI[b])] += 1
    return out


def facts_from_state(s, p):
    out = Counter()
    for _, fid in s.seen[p]:
        e = s.F[fid]
        k = e[0]
        if k == "D":
            out[("D", e[1], e[2])] += 1
        elif k in ("V", "I", "O"):
            out[(k, e[1], e[2], e[3])] += 1
        elif k == "E":
            out[("E", e[1])] += 1
        elif k == "S":
            c1, c2 = s.exl[e[1]][:2]
            q = s.xch[e[1]]
            out[("S", c1, q >> 1, c2, q & 1)] += 1
        else:
            out[(k, e[1], e[2], e[3])] += 1
    return out


def test_text_log_contains_exactly_the_facts():
    n = 0
    for s, rng in walk("bonded_relay_1", every=151):
        for q in (0, 1):
            assert facts_from_text(s, q) == facts_from_state(s, q)
            n += 1
    assert n >= 6


def _true_checks(s, p=None):
    """Replay the game's exchanges and check every fact (of player p, or all) against the tile values."""
    sl = list(range(2 * len(s.loc)))
    ev = []
    for e, (c1, c2, actor, seq) in enumerate(s.exl):
        if s.xch[e] >= 0:
            ev.append((seq, 1, ("E", e, c1, c2)))
    fids = range(len(s.F)) if p is None else [f for _, f in s.seen[p]]
    for fid in fids:
        e = s.F[fid]
        if e[0] in ("X", "G", "O", "I", "V"):
            ev.append((e[-1], 0, e))
    ev.sort(key=lambda z: (z[0], z[1]))
    tv = s.tval
    for _, _, e in ev:
        k = e[0]
        if k == "E":
            q = s.xch[e[1]]
            i1, i2 = 2 * e[2] + (q >> 1), 2 * e[3] + (q & 1)
            sl[i1], sl[i2] = sl[i2], sl[i1]
        elif k == "X":
            assert tv[sl[2 * e[1] + e[2]]] == e[3]
        elif k == "G":
            assert (BR.VALS[tv[sl[2 * e[1] + e[2]]]] > 0) == bool(e[3])
        elif k == "V":
            assert (tv[2 * e[1]], tv[2 * e[1] + 1]) == (e[2], e[3])
        else:
            assert (tv[sl[2 * e[1]]], tv[sl[2 * e[1] + 1]]) == (e[2], e[3])
    assert sl == s.slots


def test_facts_are_true():
    for s, _ in walk("bonded_relay_1", every=233):
        _true_checks(s)


def test_world_rewrites_opponent_lines():
    n = 0
    for s, rng in walk("bonded_relay_1", every=173):
        p = s.current_player()
        o = 1 - p
        w = s.resample(p, rng)
        # the opponent's packing and swap lines state the world's values and choices
        packs = swaps = 0
        sw = iter(e for e, x in enumerate(s.exl) if x[2] == o and s.xch[e] >= 0)
        for line in w.observation_log(o):
            m = re.match(r"You packed crate (\d+): a (\S+), b (\S+)\.", line)
            if m:
                c = int(m[1])
                assert (w.tval[2 * c], w.tval[2 * c + 1]) == (VI[m[2]], VI[m[3]])
                packs += 1
            m = re.match(r"You swap (\d+)([ab]) with (\d+)([ab])\.", line)
            if m:
                e = next(sw)
                q = w.xch[e]
                assert ("ab"[q >> 1], "ab"[q & 1]) == (m[2], m[4])
                swaps += 1
        _true_checks(w, p)
        # every fact (public or the player's own) still holds in the world, and the world is consistent
        _world_facts_hold(s, w, p, None)
        n += packs > 0
    assert n >= 3


def _cur_tiles_unexchanged_since(s, c, seq):
    return all(not (c in (c1, c2) and sq > seq) for c1, c2, _, sq in s.exl)


def _world_facts_hold(s, w, p, view):
    """Held facts that pin current contents (crate alive, no exchange of it since) hold in the world."""
    held = None if view is None else {f for f in range(len(s.F)) if (view.mask >> f) & 1}
    for _, fid in s.seen[p]:
        if held is not None and fid not in held:
            continue
        e = s.F[fid]
        k = e[0]
        if k not in ("X", "G", "V", "I"):
            continue
        c = e[1]
        if s.loc[c] == 0 or not _cur_tiles_unexchanged_since(s, c, e[-1]):
            continue
        va, vb = w.tval[w.slots[2 * c]], w.tval[w.slots[2 * c + 1]]
        if k == "X":
            assert (va, vb)[e[2]] == e[3]
        elif k == "G":
            assert (BR.VALS[(va, vb)[e[2]]] > 0) == bool(e[3])
        else:
            assert (va, vb) == (e[2], e[3])


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 2000), ("s", 300)])
def test_held_facts_hold_and_k0_varies(mode):
    n = varied = 0
    for s, rng in walk("bonded_relay_1", every=89):
        p = s.current_player()
        view = s.memory_view(p, mode)
        cur = []
        for _ in range(6):
            w = s.world(p, rng, view)
            _world_facts_hold(s, w, p, view)
            assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
            live = [c for c in range(len(s.loc)) if s.loc[c] > 0]
            cur.append(tuple(w.tval[w.slots[2 * c + x]] for c in live for x in (0, 1)) + tuple(w.hand[1 - p]))
            assert sum(w.bag[1 - p]) == sum(s.bag[1 - p]) and min(w.bag[1 - p]) >= 0
        n += 1
        varied += len(set(cur)) > 1
    assert n >= 5
    assert varied >= n - 1


def test_full_memory_world_is_a_real_game_load0():
    for s, rng in walk("bonded_relay_0", every=7):
        p = s.current_player()
        w = s.resample(p, rng)
        r = s.replay(w.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == w.observation_log(q)
        assert r.tval == w.tval and r.slots == w.slots and r.hand == w.hand and r.bag == w.bag
        assert r.status_text(p) == s.status_text(p)


def test_status_has_no_leak_and_aids_off():
    for s, rng in walk("bonded_relay_0", every=11):
        p = s.current_player()
        assert not s.memory_aids
        for mode in (None, ("k", 0)):
            v = s.memory_view(p, mode)
            assert s.world(p, rng, v).status_text(p) == s.status_text(p)
        plain = s.status_text(p)
        s.memory_aids = True
        aided = s.status_text(p)
        s.memory_aids = False
        assert plain in aided and aided != plain and s.status_text(p) == plain


# ------------------------------------------------------------------ exactness on a tiny instance
TINY = BR._level(9, S=7, T=60, K=2, W=2)


def _exact_posterior(s, p):
    """Exact posterior of (live slot values, opponent hand-free) by enumeration: opponent exchange
    choices x opponent packed values, prior prod_v (K)_(n_v) x a>=b factor, every fact of p checked by
    replaying the exchanges (independent of the sampler's DFS)."""
    o = 1 - p
    ncr = len(s.loc)
    oc = [c for c in range(ncr) if s.owner[c] == o]
    hid = [e for e, x in enumerate(s.exl) if x[2] == o and s.xch[e] >= 0]
    facts = [s.F[f] for _, f in s.seen[p]]
    evs = []
    for e, (c1, c2, actor, seq) in enumerate(s.exl):
        if s.xch[e] >= 0:
            evs.append((seq, 1, e))
    for e in facts:
        if e[0] in ("X", "G", "O", "I", "V"):
            evs.append((e[-1], 0, e))
    evs.sort(key=lambda z: (z[0], z[1]))
    live = [c for c in range(ncr) if s.loc[c] > 0]
    pairs = [(x, y, 2 if x > y else 1) for x in range(5) for y in range(5) if x >= y]
    post = Counter()
    for choice in itertools.product(range(4), repeat=len(hid)):
        ch = dict(zip(hid, choice))
        xs = [ch.get(e, s.xch[e]) for e in range(len(s.xch))]
        # slot paths for these choices: per fact the tile it refers to
        sl = list(range(2 * ncr))
        cons = []
        for _, kind, e in evs:
            if kind == 1:
                q = xs[e]
                c1, c2 = s.exl[e][:2]
                i1, i2 = 2 * c1 + (q >> 1), 2 * c2 + (q & 1)
                sl[i1], sl[i2] = sl[i2], sl[i1]
            elif e[0] == "X":
                cons.append((sl[2 * e[1] + e[2]], {e[3]}))
            elif e[0] == "G":
                cons.append((sl[2 * e[1] + e[2]], {i for i in range(5) if (BR.VALS[i] > 0) == bool(e[3])}))
            elif e[0] == "V":
                cons += [(2 * e[1], {e[2]}), (2 * e[1] + 1, {e[3]})]
            else:
                cons += [(sl[2 * e[1]], {e[2]}), (sl[2 * e[1] + 1], {e[3]})]
        dom = {}
        for t, d in cons:
            dom[t] = dom.get(t, set(range(5))) & d
        if any(not d for d in dom.values()):
            continue
        # own tiles are fixed (full memory); they must satisfy their domains
        if any(s.owner[t >> 1] == p and s.tval[t] not in dom.get(t, set(range(5))) for t in range(2 * ncr)):
            continue
        opts = []
        for c in oc:
            A, B = dom.get(2 * c, set(range(5))), dom.get(2 * c + 1, set(range(5)))
            opts.append([(x, y, f) for x, y, f in pairs if x in A and y in B])
        for combo in itertools.product(*opts):
            cnt = [0] * 5
            w = 1
            for x, y, f in combo:
                w *= f
                cnt[x] += 1
                cnt[y] += 1
            for v in range(5):
                k = s.K
                for j in range(cnt[v]):
                    w *= (k - j)
            if not w:
                continue
            tv = list(s.tval)
            for c, (x, y, _) in zip(oc, combo):
                tv[2 * c], tv[2 * c + 1] = x, y
            key = tuple(tv[sl[2 * c + z]] for c in live for z in (0, 1))
            post[key] += w
    z = sum(post.values())
    return {k: v / z for k, v in post.items()}


@pytest.mark.parametrize("seed", [0, 1, 11])
def test_sampler_matches_enumeration_tiny(seed):
    """k = 2: the bags bind hard (seeds 1 and 11 have an exhausted or nearly exhausted opponent bag, where
    the plain sequential draw is off by TV 0.11-0.16; the importance-weight resampling fixes it)."""
    g = TINY()
    best = None
    # walk seeds seed, seed + 1000, ... until a position with an opponent exchange and >= 3 live crates
    # appears (dispatch only at station 1 makes such positions rarer in random play)
    for ws in range(seed, seed + 10000, 1000):
        for s, rng in walk(None, every=1, seed=ws, game=g):
            if s.phase:
                continue
            p = s.current_player()
            o = 1 - p
            if any(x[2] == o and s.xch[e] >= 0 for e, x in enumerate(s.exl)) and sum(s.loc[c] > 0 for c in range(len(s.loc))) >= 3:
                ex = _exact_posterior(s, p)
                if len(ex) >= 3:
                    best = (s.clone(), p, ex)
                    break
        if best is not None:
            break
    assert best is not None
    s, p, ex = best
    rng = random.Random(7)
    view = s.memory_view(p, None)
    live = [c for c in range(len(s.loc)) if s.loc[c] > 0]
    n = 4000
    got = Counter()
    for _ in range(n):
        w = s.world(p, rng, view)
        got[tuple(w.tval[w.slots[2 * c + z]] for c in live for z in (0, 1))] += 1
    assert set(got) <= set(ex)
    tv = 0.5 * sum(abs(got[k] / n - ex.get(k, 0)) for k in set(ex) | set(got))
    assert tv < 0.05, (tv, len(ex))
