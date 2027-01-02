"""Crossways Almanac (membench/games/crossways_almanac.py): rules, text log vs state, exact factorised gift
worlds, forgetful worlds (omen texts resampled consistently with the position), summary, token calibration.
Generic checks are in test_long_games.py."""
import random
import re
from collections import Counter

import pytest

import membench.games  # noqa: F401
from membench.games import crossways_almanac as C
from scbench.play import load_game


def walk(name, seed=0, every=41, limit=None, consult=0.3):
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
        cons = [a for a in legal if a >= C.CONS0]
        s.apply_action(rng.choice(cons) if cons and rng.random() < consult else rng.choice(legal))


def parse(s, p):
    """Passage rows and gift knowledge (known values and exclusions) from p's log only."""
    rows, known, excl = {}, {}, {}
    for line in s.observation_log(p):
        m = re.match(r"#(\d+): (?:P\d sends a|a wanderer,) (\w+),? pilgrim from (\w+) to (\w+)\.$", line) or \
            re.match(r"#(\d+): a wanderer, (\w+), from (\w+) to (\w+)\.$", line)
        if m:
            rows[int(m[1]) - 1] = (C.GUISE.index(m[2]), C.ROAD.index(m[3]), C.ROAD.index(m[4]))
        m = re.match(r"#(\d+): You send your (\w+) pilgrim from (\w+) to (\w+) \((\w+)\)\.$", line)
        if m:
            i = int(m[1]) - 1
            rows[i] = (C.GUISE.index(m[2]), C.ROAD.index(m[3]), C.ROAD.index(m[4]))
            known[i] = C.GIFT.index(m[5])
        for j, k in re.findall(r"the gift of #(\d+) is (\w+)", line) + re.findall(r"Gift of #(\d+): (\w+)", line):
            known[int(j) - 1] = C.GIFT.index(k)
        if line.startswith("Omen ") and ("KEPT" in line or "BROKEN" in line):
            for kind, road, gift, lst in re.findall(r"(Entering|Leaving) by (\w+) and bearing (\w+): ([^.]*)\.", line):
                K = C.GIFT.index(gift)
                for j in re.findall(r"#(\d+)", lst):
                    known[int(j) - 1] = K
                # exclusions need the frames: checked against the state's fact list instead
    return rows, known


def test_text_log_matches_state():
    n = 0
    for s, rng in walk("crossways_almanac_1", every=97):
        for p in (0, 1):
            rows, known = parse(s, p)
            assert rows == {i: (pa[2], pa[3], pa[4]) for i, pa in enumerate(s.pas)}
            for i, k in known.items():
                assert s.gift[i] == k
            own = {i for i, pa in enumerate(s.pas) if pa[1] == p}
            pub = {i for i in range(len(s.pas)) if (s.pubm >> i) & 1}
            assert set(known) == own | pub
            n += 1
    assert n >= 6


def test_tallies_match_recount_and_verdicts():
    """Open-omen tallies equal a recount from the rules; logged verdict counts match the stones' tallies."""
    n = 0
    for s, _ in walk("crossways_almanac_1", every=13):
        for k, om in enumerate(s.om):
            P = Q = 0
            kind, extra, Ps, Qs = om[5], om[6], om[7], om[8]
            frames = set(om[4]) | set(range(om[3], min(om[2], s.t) + 1))
            for i, pa in enumerate(s.pas):
                if pa[0] not in frames:
                    continue
                road = pa[3] if kind == 0 else pa[4]
                for spec, acc in ((Ps, 0), (Qs, 1)):
                    if road != s._resolve(spec[0], 0):
                        continue
                    if extra == 1 and pa[2] != s._resolve(spec[1], 1):
                        continue
                    if extra == 2 and s.gift[i] != s._resolve(spec[1], 2):
                        continue
                    w = 3 if pa[1] < 2 else 1
                    if acc == 0:
                        P += w
                    else:
                        Q += w
            assert [P, Q] == s.tal[2 * k:2 * k + 2]
            n += 1
    assert n > 30


def test_full_memory_gift_worlds_exact_and_replay():
    n = diff = 0
    for s, rng in walk("crossways_almanac_1", every=71):
        p = s.current_player()
        view = s.memory_view(p, None)
        excl = {}
        for fid in view.cons:
            if fid[0] == "x":
                excl.setdefault(fid[1], set()).add(fid[2])
        for _ in range(3):
            w = s.world(p, rng, view)
            for i, pa in enumerate(s.pas):
                if pa[1] == p or (s.pubm >> i) & 1:
                    assert w.gift[i] == s.gift[i]
                else:
                    assert w.gift[i] not in excl.get(i, ())
            r = s.replay(w.history_actions())
            assert r.observation_log(p) == s.observation_log(p)
            assert list(r.gift) == list(w.gift)
            diff += list(w.gift) != list(s.gift)
            n += 1
    assert n >= 9 and diff > 0.8 * n


def test_unknown_gift_distribution_uniform_over_domain():
    for s, rng in walk("crossways_almanac_1", every=151, limit=400):
        p = s.current_player()
        view = s.memory_view(p, None)
        excl = {}
        for fid in view.cons:
            if fid[0] == "x":
                excl.setdefault(fid[1], set()).add(fid[2])
        cand = [i for i, pa in enumerate(s.pas) if pa[1] != p and not (s.pubm >> i) & 1]
        if not cand:
            continue
        i = max(cand, key=lambda j: len(excl.get(j, ())))
        dom = [k for k in range(4) if k not in excl.get(i, ())]
        cnt = Counter(s.world(p, rng, view).gift[i] for _ in range(400))
        assert set(cnt) <= set(dom)
        for k in dom:
            assert abs(cnt[k] / 400 - 1 / len(dom)) < 0.1
        return
    pytest.skip("no unknown gift")


@pytest.mark.parametrize("mode", [("k", 0), ("r", 3000), ("s", 1500)])
def test_forgetful_worlds(mode):
    n = changed = 0
    for s, rng in walk("crossways_almanac_1", every=47):
        p = s.current_player()
        view = s.memory_view(p, mode)
        for _ in range(2):
            w = s.world(p, rng, view)
            assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
            for om, om2 in zip(s.om, w.om):
                assert om2[:4] == om[:4] and om2[10] == om[10]
                if ("o", om[0]) in view.cons:
                    assert om2 == om
                else:
                    changed += om2 != om
            for k, om in enumerate(w.om):
                assert list(w._tally(om)) == w.tal[2 * k:2 * k + 2]
            c = w.clone()
            c.apply_action(c.legal_actions()[0])
            n += 1
    assert n >= 10
    if mode[0] == "k":
        assert changed > 5


def test_summary_budget_and_omens_first():
    for s, _ in walk("crossways_almanac_1", every=131):
        p = s.current_player()
        for budget in (300, 2000):
            held = s.summary_facts(p, budget)
            assert sum(s.fact_cost(f) for f in held) <= budget + 1e-6
            assert held <= {f for _, f, _, _ in s.facts(p)}
        held = s.summary_facts(p, 2000)
        assert all(("o", om[0]) in held for om in s.om)


def test_replay_is_deterministic():
    for s, _ in walk("crossways_almanac_0", every=29):
        r = s.replay(s.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == s.observation_log(q)
            assert r.information_state_string(q) == s.information_state_string(q)
            assert r.status_text(q) == s.status_text(q)


def test_consult_once_per_frost_and_sworn_weight():
    g = load_game("crossways_almanac_0")
    rng = random.Random(2)
    s = g.new_initial_state()
    seen = Counter()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        legal = s.legal_actions()
        assert len(legal) >= 2
        cons = [a for a in legal if a >= C.CONS0]
        a = cons[0] if cons else rng.choice(legal)
        if a >= C.CONS0:
            seen[(s.t, s.current_player())] += 1
        s.apply_action(a)
    assert seen and max(seen.values()) == 1
    assert C.SWORN == 3


@pytest.mark.parametrize("lv,target", [(1, 32000), (2, 64000), (3, 128000)])
def test_token_length_per_load(lv, target):
    g = load_game(f"crossways_almanac_{lv}")
    rng = random.Random(11)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
        else:
            s.apply_action(rng.choice(s.legal_actions()))
    for q in (0, 1):
        est = s.history_tokens(q) * s.TOK_RATIO
        assert 0.85 * target <= est <= 1.15 * target, est
