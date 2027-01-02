"""Ransom Assize (membench/games/ransom_assize.py): rules, text log vs state, exact worlds, memory views,
summary, token calibration. Generic checks are in test_long_games.py."""
import random
import re
from collections import Counter

import pytest

import membench.games  # noqa: F401
from membench.games import ransom_assize as R
from scbench.play import load_game


def walk(name, seed=0, every=41, limit=None):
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
        s.apply_action(rng.choice(s.legal_actions()))


def parse(s, p):
    """What an independent reader gets from p's log: crossings, witnesses, own ranks, valid shown ranks."""
    cm, cw, own, shown = {}, {}, {}, {}
    for line in s.observation_log(p):
        m = re.match(r"T\d+: \w+ sends crossing (\d+) to \w+: (.*)\.$", line)
        if m:
            cm[int(m[1])] = tuple(int(x) for x in m[2].split(", "))
        m = re.match(r"T\d+: \w+ unhoods (\d+) \((\w+)-born\), rank (\d), witness of crossing (\d+)(;.*)?\.$", line)
        if m:
            h, b, r, k = int(m[1]), R.HOUSE.index(m[2]), int(m[3]), int(m[4])
            cw[k] = (h, r)
            if b != p:
                if m[5]:
                    shown.pop(h, None)
                else:
                    shown[h] = r
        m = re.match(r"Your \w+-born hostages' ranks \(private\): (.*)\.$", line)
        if m:
            own.update({int(a): int(b) for a, b in re.findall(r"(\d+):(\d)", m[1])})
        m = re.match(r"T\d+: (\d+) is re-hooded; its new rank is (\d) \(private\)\.$", line)
        if m:
            own[int(m[1])] = int(m[2])
        m = re.search(r"; (\d+) is ransomed and re-hooded\.$", line)
        if m:
            shown.pop(int(m[1]), None)
    return cm, cw, own, shown


def test_text_log_matches_state():
    n = 0
    for s, rng in walk("ransom_assize_1", every=97):
        for p in (0, 1):
            cm, cw, own, shown = parse(s, p)
            assert cm == {k: s.cm[k - 1] for k in range(1, len(s.cm) + 1)}
            assert cw == {k: s.cw[k - 1] for k in range(1, len(s.cw) + 1)}
            assert own == {h: s.rank[h] for h in s._own(p)}
            assert shown == s._known_ranks(p, None)
            assert all(s.rank[h] == r for h, r in shown.items())
            n += 1
        # in a world, the opponent's rewritten private lines state the world's ranks
        p = s.current_player()
        w = s.resample(p, rng)
        _, _, own, _ = parse(w, 1 - p)
        assert own == {h: w.rank[h] for h in w._own(1 - p)}
    assert n >= 6


def test_rules_invariants():
    g = load_game("ransom_assize_1")
    rng = random.Random(7)
    for _ in range(2):
        s = g.new_initial_state()
        while not s.is_terminal():
            if s.is_chance_node():
                e = s.cq[0]
                o, pr = zip(*s.chance_outcomes())
                if e[0] == "writ":
                    # only crossings at least A turns old with >= MINR members in each row
                    for k in o:
                        assert k <= s.t - s.A
                        mem = s.cm[k - 1]
                        assert sum(s.loc[m] == 0 for m in mem) >= s.MINR
                        assert sum(s.loc[m] == 1 for m in mem) >= s.MINR
                s.apply_action(rng.choices(o, pr)[0])
                continue
            assert max(len(s.row[0]), len(s.row[1])) <= s.CAP
            # conservation: every hostage is in exactly one row or in transit
            assert sorted(s.row[0] + s.row[1] + list(s.pend)) == list(range(1, s.N + 1))
            for k in range(1, len(s.cm) + 1):
                mem = s.cm[k - 1]
                assert s.c0[k - 1] == sum(s.loc[m] == 0 for m in mem)
                assert s.c1[k - 1] == sum(s.loc[m] == 1 for m in mem)
            legal = s.legal_actions()
            assert len(legal) >= 2
            s.apply_action(rng.choice(legal))
        assert sum(s.returns()) == 0


def test_rulings_score_as_logged():
    g = load_game("ransom_assize_0")
    rng = random.Random(3)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
        else:
            s.apply_action(rng.choice(s.legal_actions()))
    tot = [0, 0]
    for line in s.observation_log(0):
        m = re.search(r"Writ \d+ on crossing \d+: (\w+) holds (\d+) of \d+( and the witness)?, scores (\d+)\.", line)
        if m:
            tot[R.HOUSE.index(m[1])] += int(m[4])
            assert int(m[2]) >= s.HALF
    assert tot == s.score


def test_unknown_opponent_ranks_uniform_known_kept():
    for s, rng in walk("ransom_assize_1", every=151, limit=300):
        p = s.current_player()
        o = 1 - p
        view = s.memory_view(p, None)
        known = s._known_ranks(p, None)
        cnt = {h: Counter() for h in s._own(o)}
        for _ in range(300):
            w = s.world(p, rng, view)
            for h in s._own(o):
                cnt[h][w.rank[h]] += 1
            assert all(w.rank[h] == s.rank[h] for h in s._own(p))
        for h, c in cnt.items():
            if h in known:
                assert c == Counter({s.rank[h]: 300})
            else:
                assert all(40 <= c[r] <= 110 for r in (1, 2, 3, 4)), (h, c)


@pytest.mark.parametrize("mode", [("k", 0), ("r", 3000), ("s", 1500)])
def test_forgetful_worlds(mode):
    n = diff = kept = 0
    for s, rng in walk("ransom_assize_1", every=59):
        p = s.current_player()
        view = s.memory_view(p, mode)
        w = s.world(p, rng, view)
        assert w.status_text(p) == s.status_text(p) and w.legal_actions() == s.legal_actions()
        for k in range(1, len(s.cm) + 1):
            if ("c", k) in view.cons or (s.pend and k == s.pend_k):
                assert w.cm[k - 1] == s.cm[k - 1]
                kept += 1
            else:
                diff += w.cm[k - 1] != s.cm[k - 1]
            mem = w.cm[k - 1]
            assert len(set(mem)) == s.B
            assert w.c0[k - 1] == sum(w.loc[m] == 0 for m in mem)
        w.apply_action(w.legal_actions()[0])
        n += 1
    assert n >= 5 and diff > 10
    if mode[0] != "k":
        assert kept > 5


def test_summary_budget_pins_and_validity():
    for s, _ in walk("ransom_assize_1", every=131):
        p = s.current_player()
        for budget in (300, 1500):
            held = s.summary_facts(p, budget)
            assert sum(s.fact_cost(f) for f in held) <= budget + 1e-6
            valid = {f for _, f, _, _ in s.facts(p)}
            assert held <= valid
        big = s.summary_facts(p, 10 ** 7)
        assert big == {f for _, f, _, _ in s.facts(p)}


def test_replay_is_deterministic():
    for s, _ in walk("ransom_assize_0", every=53):
        r = s.replay(s.history_actions())
        for q in (0, 1):
            assert r.observation_log(q) == s.observation_log(q)
            assert r.information_state_string(q) == s.information_state_string(q)
            assert r.status_text(q) == s.status_text(q)


@pytest.mark.parametrize("lv,target", [(1, 32000), (2, 64000), (3, 128000)])
def test_token_length_per_load(lv, target):
    """History at the end of a game (in-game Qwen2.5 estimate; exact counts in the report) near the target."""
    g = load_game(f"ransom_assize_{lv}")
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
