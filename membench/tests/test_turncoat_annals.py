"""Turncoat Annals (batch-4 cand4_14): text log = knowledge, exact-enumeration check of the Gibbs sampler,
valid chains under every memory condition. Generic long-game checks are in test_long_games.py."""
import itertools
import random
import re
from collections import Counter

import pytest

import membench.games  # noqa: F401
from membench.games.turncoat_annals import NS, SCRIBES, View, ename, rel
from scbench.play import load_game


def walk(name, every=41, seed=0, enter_p=0.15):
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
        if i % every == 0:
            yield s, rng
        lg = s.legal_actions()
        a = lg[-1] if (s.stage == 0 and lg[-1] == 7 and rng.random() < enter_p) else rng.choice(lg if s.stage else lg[:7])
        s.apply_action(a)


def _known_from_text(s, p):
    """(edition, scribe, x, y, relation) of every letter content and every verdict in p's text log."""
    names = {ename(x): x for x in range(s.C.E)}
    sc = {n: i for i, n in enumerate(SCRIBES)}
    rs = {"<": 0, "=": 1, ">": 2}
    letters, verd = Counter(), []
    offer = {}
    for line in s.observation_log(p):
        m = re.match(r"E(\d+) T\d+ offer to P\d: (.*)\.$", line)
        if m:
            offer = {lab: (sc[n], names[a], names[b]) for lab, n, a, b in re.findall(r"(\w) (\w+) (\w\d)-(\w\d)", m[2])}
            continue
        m = re.match(r"E(\d+) T\d+ P\d (?:takes \w; the others say|enters; the letters say|must enter; the letters say): (.*)\.$", line)
        if m:
            for lab, a, r, b in re.findall(r"(\w) (\w\d)([<=>])(\w\d)", m[2]):
                sc_, x, y = offer[lab]
                assert (x, y) == (names[a], names[b])
                letters[(int(m[1]), sc_, x, y, rs[r])] += 1
            continue
        m = re.match(r"E(\d+) T\d+ you read (\w) \((\w+)\): (\w\d)([<=>])(\w\d)\.$", line)
        if m:
            assert offer[m[2]] == (sc[m[3]], names[m[4]], names[m[6]])
            letters[(int(m[1]), sc[m[3]], names[m[4]], names[m[6]], rs[m[5]])] += 1
            continue
        m = re.match(r"Edition (\d+) verdicts: (.*)\. Score", line)
        if m:
            for o, a, y, r in re.findall(r"P(\d) (\w\d)@(\d+) (Exact|Near|Wrong)", m[2]):
                verd.append((int(m[1]), int(o), names[a], int(y), ("Exact", "Near", "Wrong").index(r)))
    return letters, verd


def _known_from_state(s, p):
    letters, verd = Counter(), []
    for li, fid in s.seen[p]:
        if fid & 1:
            verd.append(s.verd[fid // 2])
        else:
            sc_, e, x, y = s.letters[fid // 2]
            letters[(e, sc_, x, y, s._content(sc_, e, x, y))] += 1
    return letters, verd


def test_text_log_contains_exactly_what_the_player_knows():
    n = 0
    for s, rng in walk("turncoat_annals_1", every=97):
        for p in (0, 1):
            assert _known_from_text(s, p) == _known_from_state(s, p)
            n += 1
        p = s.current_player()
        w = s.resample(p, rng)
        # the opponent's rewritten private lines state the world's contents
        lt, _ = _known_from_text(w, 1 - p)
        for (e, sc_, x, y, r), _c in lt.items():
            assert w._content(sc_, e, x, y) == r
        assert w.status_text(1 - p).count("Your deeds") == 1
        for x in w.deeds[1 - p]:
            assert f"Deed (private): {ename(x)} is year {w.t[x]}." in w.observation_log(1 - p)
    assert n >= 4


def _exact(E, Y, ED, unit, letters, scribes):
    """Exact posterior marginals by enumeration: P(t_x = y), P(x forged), P(tau_s = k)."""
    fopts = lambda t: [0] + [y for y in range(1, Y + 1) if y != t]
    pt = Counter()
    pf = Counter()
    ptau = Counter()
    Z = 0.0
    for t in itertools.product(range(1, Y + 1), repeat=E):
        if any(not (unit[x] >> t[x]) & 1 for x in range(E)):
            continue
        for f in itertools.product(*[fopts(t[x]) for x in range(E)]):
            wf = 1.0
            for x in range(E):
                wf *= 0.75 if f[x] == 0 else 0.25 / (Y - 1)
            for tau in itertools.product(range(1, ED + 2), repeat=len(scribes)):
                ts = dict(zip(scribes, tau))
                ok = True
                for s, e, x, y, r in letters:
                    if e < ts[s]:
                        ok = rel(t[x], t[y]) == r
                    else:
                        ok = rel(f[x] or t[x], f[y] or t[y]) == r
                    if not ok:
                        break
                if not ok:
                    continue
                Z += wf
                for x in range(E):
                    pt[(x, t[x])] += wf
                    pf[x] += wf * (f[x] != 0)
                for s in scribes:
                    ptau[(s, ts[s])] += wf
    return ({k: v / Z for k, v in pt.items()}, {k: v / Z for k, v in pf.items()}, {k: v / Z for k, v in ptau.items()})


@pytest.mark.parametrize("seed", [0, 1, 2, 3, 4, 5])
def test_gibbs_matches_exact_enumeration(seed):
    rng = random.Random(seed)
    E, Y, ED = 4, 3, 2
    t = [rng.randint(1, Y) for _ in range(E)]
    f = [0, rng.choice([y for y in range(1, Y + 1) if y != t[1]]), 0, rng.choice([y for y in range(1, Y + 1) if y != t[3]])]
    tau = [1, 2] + [3] * (NS - 2)
    letters = []
    for _ in range(7):
        s = rng.randrange(2)
        e = rng.randint(1, ED)
        x, y = rng.sample(range(E), 2)
        r = rel(t[x], t[y]) if e < tau[s] else rel(f[x] or t[x], f[y] or t[y])
        letters.append((s, e, x, y, r))
    full = ((1 << (Y + 1)) - 1) & ~1
    unit = [full] * E
    unit[0] = 1 << t[0]                      # one deed
    pt, pf, ptau = _exact(E, Y, ED, unit, letters, [0, 1])
    v = View(E, Y, ED, unit, letters, t, f, tau)
    ct, cf, ctau = Counter(), Counter(), Counter()
    n = 20000
    for _ in range(n):
        v.sweep(rng)
        assert v.violations() == 0
        for x in range(E):
            ct[(x, v.t[x])] += 1
            cf[x] += v.f[x] != 0
        for s in (0, 1):
            ctau[(s, v.tau[s])] += 1
    for k, p in pt.items():
        assert abs(ct[k] / n - p) < 0.03, (k, ct[k] / n, p)
    for k, p in pf.items():
        assert abs(cf[k] / n - p) < 0.03, (k, cf[k] / n, p)
    for k, p in ptau.items():
        assert abs(ctau[k] / n - p) < 0.03, (k, ctau[k] / n, p)


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 3000), ("s", 500)])
def test_chains_stay_valid_and_worlds_vary(mode):
    n = diff = 0
    for s, rng in walk("turncoat_annals_1", every=67):
        p = s.current_player()
        v = s.memory_view(p, mode)
        w1 = s.world(p, rng, v)
        assert v.violations() == 0
        w2 = s.world(p, rng, v)
        assert v.violations() == 0
        assert w1.status_text(p) == w2.status_text(p) == s.status_text(p)
        diff += (w1.t, w1.f, w1.tau) != (w2.t, w2.f, w2.tau)
        n += 1
    assert n >= 4 and diff >= n - 1


def test_summary_priority_and_budget():
    for s, _ in walk("turncoat_annals_1", every=150):
        p = s.current_player()
        held = s.summary_facts(p, 300)
        assert sum(s.fact_cost(f) for f in held) <= 300
        verd = [fid for _, fid in s.seen[p] if fid & 1]
        if len(verd) * 8 <= 300:
            assert set(verd) <= held


def test_forced_entries_are_made():
    g = load_game("turncoat_annals_0")
    rng = random.Random(4)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        lg = s.legal_actions()
        s.apply_action(rng.choice(lg[:7]) if s.stage == 0 else rng.choice(lg))    # never enter voluntarily
    log = s.observation_log(0)
    assert sum("must enter" in l for l in log) == 2 * 3 * g.ED
    assert sum(len(re.findall(r"@\d+ (?:Exact|Near|Wrong)", l)) for l in log) == 2 * 3 * g.ED
