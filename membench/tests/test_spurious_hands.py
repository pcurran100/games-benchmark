"""Spurious Hands (membench/games/spurious_hands.py): the text log holds exactly what a player knows, the
near-exact Gibbs sampler matches exact enumeration on a tiny instance and is not pulled towards the
truth, worlds keep the status under every memory mode, forgotten vault chains are redrawn."""
import itertools
import random
import re

import pytest

import membench.games  # noqa: F401
from membench.games import spurious_hands as SH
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
        legal = s.legal_actions()
        # mostly cheap actions, some buys / strikes / enquiries so every fact kind appears
        s.apply_action(rng.choice(legal))


FAM = {n: i for i, n in enumerate(SH.FAMILIES)}
CIT = {n: i for i, n in enumerate(SH.CITIES)}


def facts_from_text(s, p):
    """Chains, verdicts, enquiry answers, clues and dossier read from p's text log only."""
    chains, verdicts, answers, clues, dossier = {}, {}, [], set(), {}
    for line in s.observation_log(p):
        m = re.match(r"Lot (\d+) \(era (\d+), estimate (\d), value \d+\), called by P(\d): (.*)\.$", line)
        if m:
            ent = tuple((FAM[f], CIT[c], int(y)) for f, c, y in re.findall(r"(\w+)/(\w+)/(\d+)", m[5]))
            chains[int(m[1]) - 1] = (int(m[2]), int(m[3]), ent, int(m[4]))
            continue
        m = re.search(r"lot (\d+) (?:in P\d's vault: )?(?:was |)(genuine|forged)", line, re.I)
        if m and ("Registry" in line or "Audit" in line):
            verdicts[int(m[1]) - 1] = m[2] == "genuine"
            continue
        m = re.match(r"Lot (\d+): P\d strikes it: (genuine|forged)", line)
        if m:
            verdicts[int(m[1]) - 1] = m[2] == "genuine"
            continue
        m = re.match(r"Lot \d+: you enquire entry \d+ \((\w+)\): \w+ (turned in year (\d+)|had not turned by year (\d+))",
                     line)
        if m:
            answers.append((FAM[m[1]], int(m[3]) if m[3] else None, int(m[4]) if m[4] else None))
            continue
        m = re.match(r"Registry: (\w+) (had turned|had not turned) by year (\d+)", line)
        if m:
            clues.add((FAM[m[1]], m[2] == "had turned", int(m[3])))
            continue
        if line.startswith("Dossier (private)"):
            for f, t in re.findall(r"(\w+) turned in year (\d+)", line):
                dossier[FAM[f]] = int(t)
            for f in re.findall(r"(\w+) never turned", line):
                dossier[FAM[f]] = SH.NEVER
    return chains, verdicts, answers, clues, dossier


def check_text(s, p):
    chains, verdicts, answers, clues, dossier = facts_from_text(s, p)
    NV = s.NV
    want_c, want_v = {}, {}
    for _, fid in s.seen[p]:
        d = s.ftab[fid - NV]
        if d[0] == "c":
            want_c[d[1]] = s.lots[d[1]]
        elif d[0] == "v":
            want_v[d[1]] = s._gen(s.lots[d[1]])
    assert chains == want_c
    assert verdicts == want_v
    for f, year, cap in answers:          # every answer is the truth of the state
        if year is not None:
            assert s.t[f] == year
        else:
            assert s.t[f] > cap
    for f, turned, y in clues:
        assert (s.t[f] <= y) == turned
    assert dossier and all(s.t[f] == t for f, t in dossier.items())
    assert len(answers) == sum(1 for _, fid in s.seen[p] if s.ftab[fid - NV][0] == "q")


def test_text_log_contains_exactly_what_the_player_knows():
    n = 0
    for s, rng in walk("spurious_hands_1", every=97):
        for p in (0, 1):
            check_text(s, p)
            n += 1
        p = s.current_player()
        w = s.resample(p, rng)              # the opponent's rewritten private lines state the world's truth
        assert w.observation_log(p) == s.observation_log(p)
        check_text(w, 1 - p)
    assert n >= 6


def _exact_marginals(view, Y):
    """Exact posterior marginals by enumeration (tiny instance)."""
    nv = len(view.dom)
    tot, marg = 0.0, [[0.0] * (Y + 1) for _ in range(nv)]
    for vals in itertools.product(range(Y + 1), repeat=nv):
        w = 1.0
        for v, b in enumerate(vals):
            if not (view.dom[v] >> b) & 1:
                w = 0.0
                break
            ws = view.ws(v)
            w *= ws if b == Y else (1 - ws) / Y
        if w == 0.0:
            continue
        if not all(any((m >> vals[v]) & 1 for v, m in c) for c in view.cl):
            continue
        tot += w
        for v, b in enumerate(vals):
            marg[v][b] += w
    return [[x / tot for x in row] for row in marg]


def test_gibbs_matches_exact_enumeration_on_tiny_instance():
    Y, NF = 5, 2                       # vars 0,1 families, 2,3 cities
    full = (1 << (Y + 1)) - 1
    dom = [full & ~SH._years(1, 2), full, full, full & ~(1 << Y)]   # t0 > 2; s3 not none
    clauses = [{0: SH._years(1, 4), 2: SH._years(2, 4)},            # forged lot: t0 <= 4 or s2 in 2..4
               {1: SH._years(1, 3), 3: SH._years(1, 2)},            # forged lot: t1 <= 3 or s3 in 1..2
               {0: SH._years(1, 5), 1: SH._years(1, 2), 3: SH._years(3, 5)}]
    view = SH.View(0, dom, clauses, frozenset(), Y, NF, [Y, Y, Y, 0])
    exact = _exact_marginals(view, Y)
    rng = random.Random(5)
    cnt = [[0] * (Y + 1) for _ in range(4)]
    N = 20000
    for _ in range(N):
        vals = view.draw(rng)
        for v, b in enumerate(vals):
            cnt[v][b] += 1
    for v in range(4):
        tv = 0.5 * sum(abs(cnt[v][b] / N - exact[v][b]) for b in range(Y + 1))
        assert tv < 0.03, (v, tv)
    assert view.stats["fallback"] == 0


def _late_state(name="spurious_hands_1", decisions=330, seed=2):
    g = load_game(name)
    rng = random.Random(seed)
    s = g.new_initial_state()
    n = 0
    while not s.is_terminal() and n < decisions:
        if s.is_chance_node():
            o, p = zip(*s.chance_outcomes())
            s.apply_action(rng.choices(o, p)[0])
            continue
        legal = s.legal_actions()
        s.apply_action(rng.choice(legal))
        n += 1
    return s


def test_full_memory_chain_not_pulled_towards_truth():
    """Agreement with the true ledger on clause variables: chain from the usual start (prior draw +
    repair) vs a chain started at the truth, same burn-in; and no fallback to the truth."""
    s = _late_state(decisions=150, seed=3)
    p = s.current_player()

    def agree(start_truth, seed):
        v = s.memory_view(p, None)
        rng = random.Random(seed)
        if start_truth:
            v.vals = list(v.truth)
            v.sat = [sum((m >> v.vals[x]) & 1 for x, m in c) for c in v.cl]
            for _ in range(SH.BURN):
                v.sweep(rng)
        tr, a, k = v.truth, 0, 0
        for _ in range(300):
            vals = v.draw(rng)
            for x in v.cvars:
                a += vals[x] == tr[x]
                k += 1
        return a / max(1, k), v
    a0, v0 = agree(False, 1)
    a1, _ = agree(True, 1)
    assert v0.stats["clauses"] >= 1 and v0.stats["fallback"] == 0
    assert abs(a0 - a1) < 0.06, (a0, a1)


@pytest.mark.parametrize("mode", [None, ("k", 0), ("r", 3000), ("s", 500)])
def test_worlds_keep_status_and_legal_moves_load0(mode):
    n = 0
    for s, rng in walk("spurious_hands_0", every=7):
        p = s.current_player()
        v = s.memory_view(p, mode)
        for _ in range(2):
            w = s.world(p, rng, v)
            assert w.status_text(p) == s.status_text(p)
            assert w.legal_actions() == s.legal_actions()
            assert w.cert == s.cert
        n += 1
    assert n >= 8


def test_forgotten_vault_chains_are_redrawn_and_held_ones_kept():
    s = _late_state(decisions=300, seed=4)
    p = s.current_player()
    vault = [L for q in (0, 1) for L in s.vault[q] if L not in s.cert]
    assert vault
    rng = random.Random(0)
    k0 = s.memory_view(p, ("k", 0))
    full = s.memory_view(p, None)
    changed = 0
    for _ in range(5):
        w = s.world(p, rng, k0)
        changed += sum(w.lots[L] != s.lots[L] for L in vault if L not in k0.held)
        wf = s.world(p, rng, full)
        assert all(wf.lots[L] == s.lots[L] for L in vault)
    assert changed > 0


def test_summary_respects_budget_and_prefers_units():
    s = _late_state(decisions=360, seed=6)
    p = 0
    for B in (200, 1000, 3000):
        held = s.summary_facts(p, B)
        assert sum(s.fact_cost(f) for f in held) <= B
    small = s.summary_facts(p, 300)
    units = [f for f in small if f < s.NV]
    assert units                                  # intervals are kept before chains
    assert s.summary_size(p) > 3000               # the complete note does not fit a 1k-token summary


def test_registry_names_only_old_archived_lots_without_public_verdict():
    g = load_game("spurious_hands_0")
    rng = random.Random(9)
    s = g.new_initial_state()
    while not s.is_terminal():
        if s.is_chance_node():
            k = s.cq[0]
            o, pr = zip(*s.chance_outcomes())
            a = rng.choices(o, pr)[0]
            if k[0] == "u" and k[1] == "rl" and k[2] <= 30:
                L = s.arch[a]
                assert s.cur - L >= SH.MIN_AGE
            s.apply_action(a)
            continue
        s.apply_action(rng.choice(s.legal_actions()))
    log = s.observation_log(0)
    named = [int(m[1]) for l in log for m in [re.match(r"Registry: lot (\d+) was", l)] if m]
    struck = [int(m[1]) for l in log for m in [re.match(r"Lot (\d+): P\d strikes", l)] if m]
    assert len(named) == len(set(named)) and not set(named) & set(struck)
