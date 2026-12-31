"""Hearsay Hustings (v0.2 long game): facts in the text log, rewritten opponent lines, memory views,
exact samplers, status leaks. Generic checks are in test_long_games.py."""
import itertools
import random
import re
from collections import Counter

import pytest

import membench.games as MG
from membench.games import hearsay_hustings as H
from membench.tests.test_long_games import walk

NAME = "hearsay_hustings_1"
MODES = [None, ("k", 0), ("r", 2000), ("s", 300)]


def test_registered():
    assert "hearsay_hustings" not in MG.BATCH4_FAILED
    for lv in range(4):
        assert f"hearsay_hustings_{lv}" in MG.LONG_GAMES


def _contents_from_text(s, p):
    """id label -> content text, from the player's text log alone."""
    out = {}
    for line in s.observation_log(p):
        m = re.match(r"T\d+ You plant tale (\w+) \((\w+ \d)\)", line)
        if m:
            out[m[1]] = m[2]
        m = re.match(r"T\d+ You plant slur (\w+) \(naming (\w+)\)", line)
        if m:
            out[m[1]] = "naming " + m[2]
        m = re.search(r"Revealed: (.*)\.$", line)
        if m and m[1] != "none":
            for lab, mat, w in re.findall(r"(\w+) (\w+) (\d)", m[1]):
                out[lab] = f"{mat} {w}"
        m = re.search(r"Slurs revealed: (.*)\.$", line)
        if m:
            for lab, tg in re.findall(r"(\w+) named (\w+)", m[1]):
                out[lab] = "naming " + tg
        m = re.match(r"T\d+ You listen at \w+: (.*); (?:no )?grudge", line)
        if m:
            for mat, lab, w in re.findall(r"(\w+) (\w+) weight (\d)", m[1]):
                out[lab] = f"{mat} {w}"
    return out


def test_text_log_contains_exactly_the_contents_the_player_knows():
    n = 0
    for s, rng in walk(NAME, every=131):
        for q in (0, 1):
            got = _contents_from_text(s, q)
            want = {s.label(X): s.content_text(X) for X in range(len(s.cards)) if (s.known_all(q) >> X) & 1}
            assert got == want
            n += 1
        # in a full-memory world, the opponent's rewritten lines state the world's contents
        p = s.current_player()
        w = s.resample(p, rng)
        got = _contents_from_text(w, 1 - p)
        assert all(w.content_text(X) == got[w.label(X)] for X in range(len(w.cards)) if w.label(X) in got)
        # the opponent's private deal line of this season matches its hand in the world
        deal = [l for l in w.observation_log(1 - p) if l.startswith("Your deal")][-1]
        for c in w.hand_t[1 - p]:
            assert w.cell_text(w.season, c) in deal
    assert n >= 8


def _check_held(s, w, view, p):
    for X in range(len(s.cards)):
        if (view.mask >> X) & 1:
            assert w.cont[X] == s.cont[X]
    excl = s._exclusions(view.cons)
    for X, ms in excl.items():
        assert (w.cont[X] >> 2) not in ms
    # grudge reports the sampler enforces (all of this season's under full memory)
    for c in view.cons:
        if c[0] == "g" and c[4] == s.season and view.full:
            assert w._grudge_at(c[1], c[2]) == c[3]
    assert w.hand_t[p] == s.hand_t[p] and w.hand_s[p] == s.hand_s[p]


@pytest.mark.parametrize("mode", MODES)
def test_held_facts_hold_in_worlds_and_k0_varies(mode):
    n = vary = 0
    for s, rng in walk(NAME, every=89):
        p = s.current_player()
        view = s.memory_view(p, mode)
        for _ in range(3):
            w = s.world(p, rng, view)
            _check_held(s, w, view, p)
            assert w.status_text(p) == s.status_text(p)
            assert w.legal_actions() == s.legal_actions()
            vary += w.cont != s.cont
            n += 1
    assert n >= 18
    if mode == ("k", 0):
        assert vary > 0.8 * n


def test_full_memory_worlds_reproduce_votes_and_reports():
    """Replay of full-memory worlds (generic test) plus explicit checks late in a load-1 game."""
    n = 0
    for s, rng in walk(NAME, every=200):
        if s.season < 2:
            continue
        p = s.current_player()
        w = s.resample(p, rng)
        r = s.replay(w.history_actions())
        assert r.observation_log(p) == s.observation_log(p)
        assert r.observation_log(1 - p) == w.observation_log(1 - p)
        assert r.score == s.score
        n += 1
    assert n >= 2


def test_vote_rows_reproduce_election():
    for s, _ in walk(NAME, every=400):
        for season, r0, r1 in s.elog:
            for q, (ids, rows) in ((0, r0), (1, r1)):
                wv = [s.cont[X] & 3 for X in ids]
                for c, a, sg in rows:
                    x = c + sum(ai * wi for ai, wi in zip(a, wv))
                    assert (x > 0) - (x < 0) == sg
                assert tuple(wv) in H._valid_weights(ids, rows)


def test_group_sampler_exact_against_enumeration():
    rng = random.Random(5)
    for trial in range(6):
        nu = rng.choice((2, 3, 4))
        allowed = tuple(frozenset(rng.sample(range(3), rng.choice((2, 3)))) for _ in range(nu))
        occ = frozenset(rng.sample(range(9), rng.choice((0, 1, 2))))
        # brute force: injective cells for nu tales
        sols = []
        for cells in itertools.permutations([c for c in range(9) if c not in occ], nu):
            if all(c // 3 in allowed[i] for i, c in enumerate(cells)):
                sols.append(cells)
        # a vote-like constraint on weights: total weight even
        wsets = [wv for wv in itertools.product((1, 2, 3), repeat=nu) if sum(wv) % 2 == 0]
        sols = [c for c in sols if sum(x % 3 + 1 for x in c) % 2 == 0]
        cum, ents = H._group_table(nu, allowed, occ, wsets)
        assert (cum[-1] if cum else 0) == len(sols)
        if not sols:
            continue
        cnt = Counter()
        N = 300 * len(sols)
        import bisect
        for _ in range(N):
            wv, grp = ents[bisect.bisect_right(cum, rng.random() * cum[-1])]
            cells = [None] * nu
            for x, idxs, opts in grp:
                perm = opts[rng.randrange(len(opts))]
                for j, i in enumerate(idxs):
                    cells[i] = perm[j] * 3 + x - 1
            cnt[tuple(cells)] += 1
        assert set(cnt) == set(sols)
        exp = N / len(sols)
        assert max(abs(v - exp) for v in cnt.values()) < 5 * exp ** 0.5 + 3


def test_valid_weights_against_enumeration():
    rng = random.Random(2)
    for _ in range(5):
        k = rng.choice((1, 2, 3, 4))
        rows = tuple((rng.randint(-6, 6), tuple(rng.randint(-3, 3) for _ in range(k)), rng.choice((-1, 0, 1))) for _ in range(3))
        ids = tuple(range(k))
        brute = set()
        for wv in itertools.product((1, 2, 3), repeat=k):
            if max(Counter(wv).values()) > 3:
                continue
            if all(((c + sum(a * w for a, w in zip(av, wv))) > 0) - ((c + sum(a * w for a, w in zip(av, wv))) < 0) == sg for c, av, sg in rows):
                brute.add(wv)
        assert H._valid_weights(ids, rows) == brute


def test_status_and_aids():
    n = 0
    for s, rng in walk("hearsay_hustings_0", every=23):
        p = s.current_player()
        assert s.memory_aids is False
        for mode in MODES:
            w = s.world(p, rng, s.memory_view(p, mode))
            assert w.status_text(p) == s.status_text(p)
        s.memory_aids = True
        assert "Memory aid" in s.status_text(p)
        s.memory_aids = False
        assert "Memory aid" not in s.status_text(p)
        n += 1
    assert n >= 4


def test_forgetting_options_are_repeat_listens():
    hits = 0
    for s, _ in walk(NAME, every=7, limit=700):
        p = s.current_player()
        fo = s.forgetting_options(p)
        if fo:
            assert set(fo) == {H.LISTEN}
            hits += 1
    assert hits >= 1
