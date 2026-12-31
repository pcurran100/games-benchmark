"""Seedline (batch-4 design cand4_01), long form for the v0.2 memory track.

Two hybridisers cross hermaphrodite plants from a shared, growing pedigree and fill public orders that
ask for exact hidden genotypes. Every plant has L independent loci with two alleles (X dominant, x
recessive); genotype g = number of X alleles (0 = xx, 1 = Xx, 2 = XX). The first NE loci are
*exterior* (phenotype always visible); the rest are *latent*: their phenotype is shown only once, when
the plant appears (2 random latent loci, "debut"), and indirectly through deliveries (meets / fails per
locus) and private tests.

**Documented revision (judge, batch 4):** the per-season trials of the design are removed (latent
loci are shown only at debut and through deliveries), and parent x offspring crosses are forbidden.
Interpretation of "forbidden": such a cross may be declared but sets no seed (announced; the action is
lost). Making it illegal would let the legal-move list reveal the pedigree, which is history-only
information; with this reading the pedigree has no parent x offspring loops either way.

Other interpretation choices (simplest sound reading of the design):
  * Founders: 6 per bed and 4 in the Exchange (load 0: 4 / 3), announced like seedlings (no parents).
  * Chance: a plant's genotypes are drawn in blocks of 3 loci (27 outcomes; seedlings by Mendelian
    transmission from the parents' genotypes, founders XX 1/4, Xx 1/2, xx 1/4), then 2 debut latent
    loci. Orders: tier (I 50%, II 35%, III 15% -> 2/3/4 loci, value 3/6/10), loci one at a time,
    requirement per locus (pure / split / rec; rec never on an exterior locus). Orders expire after 6
    seasons and are replaced at once when filled or expired.
  * Ages: founders start at age 1; seedlings sprout at age 0; Cross needs age >= 1; plants leave when
    they would reach age 5 (at the end of the season).
  * Extinction guard (not in the design): at the start of every season, if the Exchange holds fewer than
    2 plants, new founders (drawn like setup founders, announced) are added until it holds 2. Without
    it a game where nobody crosses can run out of plants, after which every decision is forced and the
    log fills with empty seasons (filler).
  * Forced choices are applied automatically (no single-option decisions). Ties: fewer failed
    deliveries wins, then Player 1 (komi 1/2 to the second seat).

Action ids: 0 Cross, 1 Test, 2 Deliver, 3 Buy, 4 Cull, 5 Pass (action type); 6-19 own bed slot i
(plants sorted by id), 20-29 Exchange slot j; 30-45 locus; 46-48 open order k.

Determinization (per locus, loci independent): Gibbs sampling on genotypes over the pedigree the player
remembers, with exact conditionals (Mendel for parents and children, the plant's own evidence). The chain
persists per (player, memory mode) across decisions (warm start; new plants drawn forward). Starts never
use the true world (except as a counted last resort): a cold start draws genotypes forward in birth order
restricted to the arc-consistent value sets (evidence propagated over parent/child triples), then
repairs any loop dead ends locally. Per decision: a few full sweeps, then NPOOL worlds, each after a
sweep of the plants near the living ones and a validity check. Checked against exact enumeration on a
loopy pedigree, and against long chains (no pull towards the truth) in the tests and the report.
Forgetting: a forgotten seedling line cuts the plant's link to its parents (population prior);
forgotten phenotype, delivery and test lines drop their evidence; living plants' exterior phenotypes
are always known (visible).
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
CROSS, TEST, DELIVER, BUY, CULL, PASS = range(6)
SLOT0, BEDMAX, EXMAX = 6, 14, 10
LOC0 = SLOT0 + BEDMAX + EXMAX          # 30
ORD0 = LOC0 + 16                       # 46
NACT = ORD0 + 3                        # 49
SEEDS = 4                              # seedlings per cross
NORD = 3
EXPIRE = 6
GT = ("xx", "Xx", "XX")
REQ = ("rec", "split", "pure")         # requirement code = genotype required
TIERS = ((2, 3, 0.50), (3, 6, 0.35), (4, 10, 0.15))
NPOOL = 8
MINEX = 2                              # Exchange topped up with founders at season start
# Qwen2.5 tokens per fact in the compact summary (aids text), measured on a load-1 game
COST_LINE, COST_DLV, COST_TEST = 26.0, 17.0, 10.0

F = (0.25, 0.5, 0.25)


def _child(gs, gp):
    a, b = gs / 2.0, gp / 2.0
    return ((1 - a) * (1 - b), a * (1 - b) + b * (1 - a), a * b)


TT = tuple(_child(gs, gp) for gs in range(3) for gp in range(3))                 # TT[gs*3+gp][gc]


_BLOCK = {}


def block_outcomes(pvs):
    """Chance outcomes of a block of up to 3 loci; pvs = tuple of per-locus probability triples."""
    r = _BLOCK.get(pvs)
    if r is None:
        out = [(0, 1.0)]
        mul = 1
        for pv in pvs:
            out = [(a + g * mul, p * pv[g]) for a, p in out for g in range(3) if pv[g] > 0]
            mul *= 3
        r = _BLOCK[pvs] = sorted(out)
    return r


def lname(l):
    return chr(65 + l)


# ---------------------------------------------------------------------- sampler (module level, testable)
STATS = {"views": 0, "cold": 0, "warm": 0, "ac_fail": 0, "repair_sweeps": 0, "fallback": 0, "worlds": 0,
         "pool_retries": 0}
BURN, COLD_BURN, REPAIR = 3, 30, 90
CH = tuple(tuple(TT[g * 3 + gco][gc] for g in range(3)) for gco in range(3) for gc in range(3))  # CH[gco*3+gc][g]


def _relaxed(eps):
    tte = tuple(tuple(x if x > 0 else eps for x in row) for row in TT)
    che = tuple(tuple(tte[g * 3 + gco][gc] for g in range(3)) for gco in range(3) for gc in range(3))
    return tte, che, eps


# Gibbs models. MIX_M: the exact model (zeros kept; a tiny eps only guards against division by zero, and
# such moves are never recorded: worlds are checked for validity). REPAIR_M: zeros relaxed to 1e-3, used
# only locally to repair a state that new evidence made invalid.
MIX_M = _relaxed(1e-12)
REPAIR_M = _relaxed(1e-3)
MILD_M = _relaxed(1e-5)


def _support_table():
    """SUP[a*64 + b*8 + c] = (a', b', c'): the genotype sets of seed parent, pollen parent and child
    (bitmasks) reduced to values that take part in some Mendel-possible triple."""
    out = []
    for a in range(8):
        for b in range(8):
            for c in range(8):
                na = nb = nc = 0
                for ga in range(3):
                    if not (a >> ga) & 1:
                        continue
                    for gb in range(3):
                        if not (b >> gb) & 1:
                            continue
                        for gc in range(3):
                            if (c >> gc) & 1 and TT[ga * 3 + gb][gc] > 0:
                                na |= 1 << ga
                                nb |= 1 << gb
                                nc |= 1 << gc
                out.append((na, nb, nc))
    return tuple(out)


SUP = _support_table()


def arc_consistent(P, E, n, L):
    """Per locus, the evidence masks reduced by arc consistency over (seed, pollen, child) triples (to a
    fixpoint): a value is dropped when no Mendel-possible triple of allowed values uses it. Exact on
    loop-free pedigrees; on loopy ones a superset of the feasible values (used only to guide the start)."""
    out = []
    trip = [(i, P[i][0], P[i][1]) for i in range(n) if P[i] is not None]
    for l in range(L):
        A = list(E[l])
        changed = True
        while changed:
            changed = False
            for i, a, b in trip:
                na, nb, nc = SUP[A[a] * 64 + A[b] * 8 + A[i]]
                if na != A[a] or nb != A[b] or nc != A[i]:
                    A[a], A[b], A[i] = na, nb, nc
                    changed = True
        out.append(A)
    return out


def forward_fill(G, AC, P, rng, L, n, keep=False):
    """Draw genotypes in birth order from Mendel (prior for founders) restricted to the arc-consistent
    sets; with keep, values already present and still possible are kept (warm start, new plants)."""
    for l in range(L):
        Gl, Al = G[l], AC[l]
        for i in range(n):
            par = P[i]
            pr = F if par is None else TT[Gl[par[0]] * 3 + Gl[par[1]]]
            g = Gl[i]
            if keep and g >= 0 and pr[g] > 0 and (Al[i] >> g) & 1:
                continue
            a = Al[i]
            w0 = pr[0] if a & 1 else 0.0
            w1 = pr[1] if a & 2 else 0.0
            w2 = pr[2] if a & 4 else 0.0
            t = w0 + w1 + w2
            if t <= 0:                                   # dead end (loop): prior, repaired later
                w0, w1, w2 = pr
                t = 1.0
            r = rng.random() * t
            Gl[i] = 0 if r < w0 else (1 if r < w0 + w1 else 2)


def sweep(G, E, P, C, nodes, rng, L, model=MIX_M):
    """One Gibbs pass over `nodes` at every locus (exact conditionals given parents, children and their
    co-parents, and the node's own evidence)."""
    rnd = rng.random
    TTE, CHE, eps = model
    for l in range(L):
        Gl, El = G[l], E[l]
        for i in nodes:
            par = P[i]
            if par is None:
                w0, w1, w2 = F
            else:
                w0, w1, w2 = TTE[Gl[par[0]] * 3 + Gl[par[1]]]
            for c, co in C[i]:
                a = CHE[Gl[co] * 3 + Gl[c]]
                w0 *= a[0]
                w1 *= a[1]
                w2 *= a[2]
            e = El[i]
            if e != 7:
                if not e & 1:
                    w0 *= eps
                if not e & 2:
                    w1 *= eps
                if not e & 4:
                    w2 *= eps
            r = rnd() * (w0 + w1 + w2)
            Gl[i] = 0 if r < w0 else (1 if r < w0 + w1 else 2)


def violations(G, E, nodes, L, P):
    """Nodes whose genotype breaks their evidence or is impossible given their parents."""
    bad = []
    for l in range(L):
        Gl, El = G[l], E[l]
        for i in nodes:
            g = Gl[i]
            if not (El[i] >> g) & 1:
                bad.append(i)
            elif P[i] is not None and TT[Gl[P[i][0]] * 3 + Gl[P[i][1]]][g] == 0.0:
                bad.append(i)
    return bad


class View:
    """What a player holds under a memory condition, plus the sampler's chain for this decision."""

    __slots__ = ("mask", "cons", "key", "nodes", "idx", "P", "C", "E", "living", "full", "born",
                 "pool", "k", "L", "opp_tests")

    def __init__(self):
        self.cons = frozenset()
        self.pool = None
        self.k = 0


# ---------------------------------------------------------------------- state
class SeedlineState(LongState):
    _MUT = ("pinfo", "loc", "geno", "ex", "crosses", "sprout", "seeded", "orders", "score", "fails",
            "cq", "acts")
    _NEST = ("bed",)
    _DICT = ("dlv",)
    _LOGS2 = ("seen", "priv", "sstart")
    TOK_RATIO = 1.0

    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        self.L = g.LOCI
        self.NE = g.EXT
        self.NBLK = (g.LOCI + 2) // 3
        self.K = g.LOCI + 2                      # fact ids per plant: line, delivery, test per locus
        self.pinfo = [(0, 0, 0, 0, 0, 0)]        # per plant id: (seed, pollen, debut1, debut2, born, gpos)
        self.loc = [-1]                          # -1 gone, 0/1 bed of that player, 2 Exchange
        self.geno = [()]
        self.bed = [[], []]
        self.ex = []
        self.crosses = []                        # (owner, seed, pollen) declared this season
        self.sprout = []                         # crosses to sprout at the next season start
        self.seeded = []
        self.orders = []                         # (oid, loci, reqs, value, expires after season)
        self.score = [0, 0]
        self.fails = [0, 0]
        self.dlv = {}                            # plant -> (oid, loci, reqs) of its delivery
        self.acts = [0, 0]
        self.season = 0
        self.stage = "setup"
        self.to_move = -1
        self.pend = ()
        self.newp = ()
        self.nord = ()
        self.noid = 0
        self.seen = [Log(), Log()]               # (log index, fact id)
        self.priv = [Log(), Log()]               # (log index, plant, locus, tag) of own tests
        self.sstart = [Log(), Log()]
        self._cache = {}                         # shared by every clone of this game: sampler chains
        cq = []
        for p, n in ((0, g.FOUND), (1, g.FOUND), (2, g.FOUND_EX)):
            for _ in range(n):
                cq += self._plant_tokens(0, 0, p)
        cq += [("ot",)] * NORD
        self.cq = cq

    def _plant_tokens(self, s, q, owner):
        return [("g", b, s, q, owner) for b in range(self.NBLK)] + [("d", 0), ("d", 1)]

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.stage == "end":
            return pyspiel.PlayerId.TERMINAL
        return self.to_move

    def _chance(self):
        t = self.cq[0]
        k = t[0]
        if k == "g":
            b, s, q = t[1], t[2], t[3]
            ls = range(3 * b, min(3 * b + 3, self.L))
            if s == 0:
                pvs = tuple(F for _ in ls)
            else:
                gs, gq = self.geno[s], self.geno[q]
                pvs = tuple(TT[gs[l] * 3 + gq[l]] for l in ls)
            return block_outcomes(pvs)
        if k == "d":
            o = [j for j in range(self.L - self.NE) if j not in self.newp[4]]
        elif k == "ot":
            return [(i, TIERS[i][2]) for i in range(3)]
        elif k == "ol":
            o = [l for l in range(self.L) if l not in self.nord[1]]
        else:                                    # requirement of the last locus drawn
            o = range(1, 3) if self.nord[1][-1] < self.NE else range(3)
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _visible(self, actor, action):
        if actor == CHANCE and self.cq[0][0] == "g":
            return (False, False)
        return (True, True)

    def _slot_plant(self, p, a):
        i = a - SLOT0
        return self.bed[p][i] if i < BEDMAX else self.ex[i - BEDMAX]

    def _slot(self, p, v):
        if self.loc[v] == p:
            return SLOT0 + self.bed[p].index(v)
        return SLOT0 + BEDMAX + self.ex.index(v)

    def _age(self, v):
        return self.season - self.pinfo[v][4]

    def _seed_cands(self, p):
        return [v for v in self.bed[p] if self._age(v) >= 1 and v not in self.seeded
                and self._pollen_cands(p, v)]

    def _pollen_cands(self, p, s):
        return [v for v in self.bed[p] + self.ex if v != s and self._age(v) >= 1]

    def _legal(self, p):
        pe = self.pend
        if not pe:
            out = []
            if self._seed_cands(p):
                out.append(CROSS)
            if self.bed[p] or self.ex:
                out.append(TEST)
            if self.bed[p] and self.orders:
                out.append(DELIVER)
            if self.ex and len(self.bed[p]) < self.C.BED:
                out.append(BUY)
            if self.bed[p]:
                out.append(CULL)
            out.append(PASS)
            return out
        k = pe[0]
        if k == "cs":
            vs = self._seed_cands(p)
        elif k == "cp":
            vs = self._pollen_cands(p, pe[1])
        elif k == "tp":
            vs = self.bed[p] + self.ex
        elif k == "tl":
            return [LOC0 + l for l in range(self.L)]
        elif k == "do":
            return [ORD0 + i for i in range(len(self.orders))]
        elif k in ("dp", "c"):
            vs = self.bed[p]
        else:                                     # buy
            vs = self.ex
        return sorted(self._slot(p, v) for v in vs)

    # ------------------------------------------------------------ facts
    def _learn(self, p, fid, li):
        self.seen[p].append((li, fid))

    def _pheno(self, v, l):
        return "dom" if self.geno[v][l] else "rec"

    def _render(self, d):
        _, tag, v, l, g = d
        return f"{tag} You test #{v} at locus {lname(l)}: {GT[g]}."

    def _plant_line(self, v, where):
        s, q, d1, d2, born, _ = self.pinfo[v]
        ne = self.NE
        ext = ", ".join(f"{lname(l)} {self._pheno(v, l)}" for l in range(ne))
        deb = ", ".join(f"{lname(ne + d)} {self._pheno(v, ne + d)}" for d in sorted((d1, d2)))
        if s == 0:
            tag = f"S{self.season}: new" if self.season else "Setup:"
            return f"{tag} founder #{v} to {where}: {ext}; debut {deb}."
        return f"S{self.season}: seedling #{v} of #{s} x #{q} to {where}: {ext}; debut {deb}."

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            self._do_chance(a)
        else:
            self._act(actor, a)
        self._autoplay()

    def _autoplay(self):
        while not self.cq and self.stage == "act":
            leg = self._legal(self.to_move)
            if len(leg) != 1:
                return
            self._act(self.to_move, leg[0])

    def _where(self, owner):
        if owner < 2 and len(self.bed[owner]) < self.C.BED:
            return owner, f"Player {owner}'s bed"
        txt = "the Exchange" + (f" (Player {owner}'s bed is full)" if owner < 2 else "")
        return 2, txt

    def _compost_if_full(self, tag):
        if len(self.ex) >= self.C.EXCH:
            old = min(self.ex, key=lambda v: (self.pinfo[v][4], v))
            self.ex.remove(old)
            self.loc[old] = -1
            self.emit(None, f"{tag} The Exchange is full: #{old} is composted.")

    def _place(self, v, dest):
        self.loc[v] = dest
        if dest < 2:
            self.bed[dest].append(v)
            self.bed[dest].sort()
        else:
            self.ex.append(v)
            self.ex.sort()

    def _do_chance(self, a):
        t = self.cq.pop(0)
        k = t[0]
        hi = len(self._hist)
        if k == "g":
            b, s, q, owner = t[1:]
            ls = range(3 * b, min(3 * b + 3, self.L))
            dig = tuple((a // 3 ** (l - 3 * b)) % 3 for l in ls)
            if b == 0:
                self.newp = (s, q, owner, dig, (), hi)
            else:
                n = self.newp
                self.newp = (n[0], n[1], n[2], n[3] + dig, n[4], n[5])
        elif k == "d":
            n = self.newp
            # debut picks are stored as latent indices; newp[3] holds genotypes until finished
            self.newp = (n[0], n[1], n[2], n[3], n[4] + (a,), n[5])
            if t[1] == 1:
                self._finish_plant()
        elif k == "ot":
            self.nord = (a, (), ())
            n = TIERS[a][0]
            self.cq[0:0] = [("ol",), ("or",)] * n
        elif k == "ol":
            ti, ls, rs = self.nord
            self.nord = (ti, ls + (a,), rs)
        else:
            ti, ls, rs = self.nord
            rs = rs + (a,)
            self.nord = (ti, ls, rs)
            if len(rs) == TIERS[ti][0]:
                self._finish_order()
        if not self.cq:
            self._after_chance()

    def _finish_plant(self):
        s, q, owner, gs, deb, gpos = self.newp
        v = len(self.pinfo)
        self.pinfo.append((s, q, deb[0], deb[1], self.season, gpos))
        self.loc.append(-1)
        self.geno.append(gs)
        self.newp = ()
        tag = f"S{self.season}:" if s else "Setup:"
        dest, where = self._where(owner)
        if dest == 2:
            self._compost_if_full(tag)
        self._place(v, dest)
        li = (len(self._obs[0]), len(self._obs[1]))
        self.emit(None, self._plant_line(v, where))
        if not self._nolog:
            for p in (0, 1):
                self._learn(p, v * self.K, li[p])

    def _finish_order(self):
        ti, ls, rs = self.nord
        self.noid += 1
        lr = sorted(zip(ls, rs))
        o = (self.noid, tuple(l for l, _ in lr), tuple(r for _, r in lr), TIERS[ti][1], self.season + EXPIRE)
        self.orders.append(o)
        self.nord = ()
        tag = f"S{self.season}:" if self.season else "Setup:"
        self.emit(None, f"{tag} New order O{o[0]}: {self._order_req(o)}; value {o[3]}; expires after season {o[4]}.")

    def _order_req(self, o):
        return ", ".join(f"{lname(l)} {REQ[r]}" for l, r in zip(o[1], o[2]))

    def _after_chance(self):
        st = self.stage
        if st in ("setup", "upkeep"):
            self._begin_season()
        elif st == "sprout":
            self._begin_actions()
        # stage "act": an order was replaced mid-season; play continues

    def _begin_season(self):
        self.season += 1
        g = self.C
        st = (self.season - 1) % 2
        for p in (0, 1):
            self.sstart[p].append(len(self._obs[p]))
        self.emit(None, f"Season {self.season} of {g.SEASONS} begins; Player {st} acts first.")
        self.stage = "sprout"
        todo = self.sprout
        self.sprout = []
        cq = []
        for owner, s, q in todo:
            for _ in range(SEEDS):
                cq += self._plant_tokens(s, q, owner)
        for _ in range(max(0, MINEX - len(self.ex))):     # guard against extinction (see module doc)
            cq += self._plant_tokens(0, 0, 2)
        self.cq = cq
        if not cq:
            self._begin_actions()

    def _begin_actions(self):
        self.stage = "act"
        self.acts = [3, 3]
        self.to_move = (self.season - 1) % 2
        self.pend = ()
        self.seeded = []
        self.crosses = []

    def _done_action(self, p):
        self.pend = ()
        self.acts[p] -= 1
        o = 1 - p
        if self.acts[o] > 0:
            self.to_move = o
        elif self.acts[p] > 0:
            self.to_move = p
        else:
            self._upkeep()

    def _upkeep(self):
        g = self.C
        s = self.season
        tag = f"S{s}:"
        old = [v for v in self.bed[0] + self.bed[1] + self.ex if self.pinfo[v][4] <= s - 4]
        for v in sorted(old):
            lp = self.loc[v]
            (self.bed[lp] if lp < 2 else self.ex).remove(v)
            self.loc[v] = -1
        if old:
            self.emit(None, f"End of season {s}: " + ", ".join(f"#{v}" for v in sorted(old)) + " reach age 5 and leave.")
        exp = [o for o in self.orders if o[4] <= s]
        self.sprout = self.crosses
        self.crosses = []
        self.to_move = -1
        if s >= g.SEASONS:
            self.stage = "end"
            self.cq = []
            return
        if exp:
            self.orders = [o for o in self.orders if o[4] > s]
            self.emit(None, f"End of season {s}: " + ", ".join(f"order O{o[0]}" for o in exp) + " expired.")
        self.stage = "upkeep"
        self.cq += [("ot",)] * len(exp)
        if not self.cq:
            self._begin_season()

    def _act(self, p, a):
        pe = self.pend
        tag = f"S{self.season}:"
        if not pe:
            if a == PASS:
                self.emit(None, f"{tag} Player {p} passes.")
                return self._done_action(p)
            self.pend = {CROSS: ("cs",), TEST: ("tp",), DELIVER: ("do",), BUY: ("b",), CULL: ("c",)}[a]
            return
        k = pe[0]
        if k == "cs":
            self.pend = ("cp", self._slot_plant(p, a))
            return
        if k == "cp":
            s, q = pe[1], self._slot_plant(p, a)
            self.seeded.append(s)
            ps, pq = self.pinfo[s], self.pinfo[q]
            if q in (ps[0], ps[1]) or s in (pq[0], pq[1]):
                self.emit(None, f"{tag} Player {p} crosses #{s} (seed) x #{q} (pollen): parent and offspring, "
                                f"no seed is set.")
            else:
                self.crosses.append((p, s, q))
                self.emit(None, f"{tag} Player {p} crosses #{s} (seed) x #{q} (pollen).")
            return self._done_action(p)
        if k == "tp":
            self.pend = ("tl", self._slot_plant(p, a))
            return
        if k == "tl":
            v, l = pe[1], a - LOC0
            self.score[p] -= 1
            if not self._nolog:
                li = len(self._obs[p])
                self.priv[p].append((li, v, l, tag))
                self._learn(p, v * self.K + 2 + l, li)
                d = ("t", tag, v, l, self.geno[v][l])
                self.emit(p, self._render(d), d)
                self.emit(1 - p, f"{tag} Player {p} tests #{v} at locus {lname(l)} (result private; -1).")
            return self._done_action(p)
        if k == "do":
            self.pend = ("dp", a - ORD0)
            return
        if k == "dp":
            o = self.orders[pe[1]]
            v = self._slot_plant(p, a)
            gv = self.geno[v]
            res = [gv[l] == r for l, r in zip(o[1], o[2])]
            self.bed[p].remove(v)
            self.loc[v] = -1
            self.dlv[v] = (o[0], o[1], o[2])
            parts = ", ".join(f"{lname(l)} {REQ[r]} {'meets' if ok else 'fails'}" for l, r, ok in zip(o[1], o[2], res))
            if all(res):
                self.score[p] += o[3]
                self.orders = [x for x in self.orders if x[0] != o[0]]
                self.cq = [("ot",)]
                out = f"all meet: +{o[3]}, order filled."
            else:
                self.score[p] -= 2
                self.fails[p] += 1
                out = "failed: -2."
            li = (len(self._obs[0]), len(self._obs[1]))
            self.emit(None, f"{tag} Player {p} delivers #{v} to order O{o[0]}: {parts}; {out}")
            if not self._nolog:
                for q in (0, 1):
                    self._learn(q, v * self.K + 1, li[q])
            return self._done_action(p)
        v = self._slot_plant(p, a)
        if k == "b":
            self.ex.remove(v)
            self._place(v, p)
            self.score[p] -= 1
            self.emit(None, f"{tag} Player {p} buys #{v} from the Exchange (-1).")
        else:
            self.bed[p].remove(v)
            self._compost_if_full(tag)
            self._place(v, 2)
            self.emit(None, f"{tag} Player {p} culls #{v} to the Exchange.")
        return self._done_action(p)

    # ------------------------------------------------------------ scoring
    def _returns(self):
        d = self.score[0] - self.score[1]
        if d == 0:
            d = self.fails[1] - self.fails[0]
        if d == 0:
            d = -1                                 # komi 1/2 to Player 1
        return [1.0, -1.0] if d > 0 else [-1.0, 1.0]

    def heuristic(self, player):
        h = float(self.score[0] - self.score[1])
        if self.stage != "end":
            geno = self.geno
            s = self.season
            for o in self.orders:
                v = o[3]
                ls, rs = o[1], o[2]
                left = o[4] - s
                w = 0.75 if left >= 1 else 0.6
                have = [False, False]
                for p in (0, 1):
                    for x in self.bed[p]:
                        gx = geno[x]
                        if all(gx[l] == r for l, r in zip(ls, rs)):
                            have[p] = True
                            break
                exm = any(all(geno[x][l] == r for l, r in zip(ls, rs)) for x in self.ex)
                pend = [0.0, 0.0]
                for owner, a, b in self.crosses + self.sprout:
                    if have[owner]:
                        continue
                    ga, gb = geno[a], geno[b]
                    qq = 1.0
                    for l, r in zip(ls, rs):
                        qq *= TT[ga[l] * 3 + gb[l]][r]
                        if qq == 0.0:
                            break
                    if qq > 0:
                        pend[owner] = max(pend[owner], 1 - (1 - qq) ** SEEDS)
                for p, sg in ((0, 1.0), (1, -1.0)):
                    val = w * v if have[p] else (0.35 * v if exm else 0.45 * v * pend[p])
                    h += sg * val
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _plant_desc(self, v):
        ext = " ".join(f"{lname(l)} {self._pheno(v, l)}" for l in range(self.NE))
        return f"#{v} age {self._age(v)} [{ext}]"

    def _action_str(self, player, a):
        if a < SLOT0:
            return ["Cross (choose a seed parent in your bed, then a pollen parent)",
                    "Test a plant at one locus (-1 point; result private)",
                    "Deliver a plant from your bed to an order",
                    "Buy a plant from the Exchange into your bed (-1 point)",
                    "Cull a plant from your bed to the Exchange", "Pass"][a]
        if a < LOC0:
            v = self._slot_plant(player, a)
            where = "your bed" if a - SLOT0 < BEDMAX else "Exchange"
            return f"{self._plant_desc(v)} ({where})"
        if a < ORD0:
            l = a - LOC0
            return f"Locus {lname(l)} ({'exterior' if l < self.NE else 'latent'})"
        o = self.orders[a - ORD0]
        return f"Order O{o[0]} ({self._order_req(o)}; value {o[3]})"

    def _pend_text(self):
        pe = self.pend
        if not pe:
            return ""
        k = pe[0]
        if k == "cp":
            return f"Crossing: seed parent #{pe[1]} chosen; choose the pollen parent."
        if k == "tl":
            return f"Testing #{pe[1]}: choose the locus."
        if k == "dp":
            return f"Delivering to order O{self.orders[pe[1]][0]}: choose the plant."
        return {"cs": "Crossing: choose the seed parent.", "tp": "Testing: choose the plant.",
                "do": "Delivering: choose the order.", "b": "Buying: choose the Exchange plant.",
                "c": "Culling: choose the plant."}[k]

    def status_text(self, player):
        g = self.C
        opp = 1 - player
        if self.stage == "end":
            return (f"Game over. You are Player {player}. Final score: you {self.score[player]}, opponent "
                    f"{self.score[opp]} (failed deliveries: you {self.fails[player]}, opponent {self.fails[opp]}).")
        L = [f"You are Player {player}. Season {self.season} of {g.SEASONS}. Score: you {self.score[player]}, "
             f"opponent {self.score[opp]} (failed deliveries: you {self.fails[player]}, opponent {self.fails[opp]})."]
        if self.cq or self.stage != "act":
            L.append("Chance is resolving (new plants or orders).")
        else:
            L.append(f"Actions left this season: you {self.acts[player]}, opponent {self.acts[opp]}. "
                     + ("Your turn." if self.to_move == player else "Opponent's turn.") + " " + self._pend_text())
        L.append("Open orders: " + ("; ".join(f"O{o[0]} ({self._order_req(o)}) value {o[3]}, expires after season {o[4]}"
                                               for o in self.orders) or "none") + ".")
        if self.crosses:
            L.append("Crosses declared this season (sprout at the start of next season): "
                     + "; ".join(f"#{s} x #{q} (Player {w})" for w, s, q in self.crosses) + ".")
        ext = ", ".join(lname(l) for l in range(self.NE))
        L.append(f"Plants (age; exterior loci {ext} phenotypes):")
        for name, vs, cap in ((f"Your bed", self.bed[player], g.BED), ("Opponent's bed", self.bed[opp], g.BED),
                              ("Exchange", self.ex, g.EXCH)):
            L.append(f"{name} ({len(vs)}/{cap}): " + ("; ".join(self._plant_desc(v) for v in vs) or "empty") + ".")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        held = {}
        for _, fid in self.seen[player]:
            v, t = divmod(fid, self.K)
            held.setdefault(v, set()).add(t)
        rows = []
        for v in sorted(held):
            ts = held[v]
            parts = [self._fact_text(v, t) for t in sorted(ts)]
            rows.append(f"#{v} " + "; ".join(parts))
        return "Remembered facts by plant:\n" + ("\n".join(rows) or "none")

    def _fact_text(self, v, t):
        if t == 0:
            s, q, d1, d2, _, _ = self.pinfo[v]
            ne = self.NE
            ph = " ".join(f"{lname(l)}{'+' if self.geno[v][l] else '-'}" for l in
                          list(range(ne)) + [ne + d for d in sorted((d1, d2))])
            return (f"of #{s}x#{q}" if s else "founder") + f": {ph}"
        if t == 1:
            oid, ls, rs = self.dlv[v]
            return f"delivered O{oid}: " + " ".join(
                f"{lname(l)} {REQ[r]} {'ok' if self.geno[v][l] == r else 'fail'}" for l, r in zip(ls, rs))
        l = t - 2
        return f"test {lname(l)}={GT[self.geno[v][l]]}"

    # ------------------------------------------------------------ memory views
    def fact_cost(self, fid):
        t = fid % self.K
        return COST_LINE if t == 0 else (COST_DLV if t == 1 else COST_TEST)

    def facts(self, p):
        return [(li, fid, self.fact_cost(fid), fid // self.K) for li, fid in self.seen[p]]

    def known_all(self, p):
        m = 0
        for _, fid in self.seen[p]:
            m |= 1 << fid
        return m

    def summary_size(self, p):
        return sum(self.fact_cost(f) for f in {fid for _, fid in self.seen[p]})

    def starts(self, p):
        return self.sstart[p].tolist()

    def next_use(self, item, t):
        return t

    def living(self):
        return self.bed[0] + self.bed[1] + self.ex

    def kin_distance(self):
        """Pedigree distance (parent-child steps) of every plant to the nearest living plant (public)."""
        n = len(self.pinfo)
        adj = [[] for _ in range(n)]
        for v in range(1, n):
            s, q = self.pinfo[v][0], self.pinfo[v][1]
            if s:
                adj[v] += [s, q]
                adj[s].append(v)
                adj[q].append(v)
        dist = [10 ** 6] * n
        fr = self.living()
        for v in fr:
            dist[v] = 0
        while fr:
            nx = []
            for v in fr:
                d = dist[v] + 1
                for u in adj[v]:
                    if dist[u] > d:
                        dist[u] = d
                        nx.append(u)
            fr = nx
        return dist

    def summary_facts(self, p, budget):
        """A generous perfect note of at most `budget` tokens: facts about the plants that can still
        matter, nearest kin of the living plants first (pedigree distance; living plants = 0), newest
        first among equals. Computed with the current pedigree (public), which no streaming note can
        do better than; facts about plants far from every living plant are dropped first."""
        dist = self.kin_distance()
        K = self.K
        best = {}
        for li, fid in self.seen[p]:
            best[fid] = li
        order = sorted(best, key=lambda f: (dist[f // K], -best[f]))
        held, tot = set(), 0.0
        for f in order:
            c = self.fact_cost(f)
            if tot + c <= budget:
                held.add(f)
                tot += c
        return held

    def memory_view(self, p, mode):
        key = (p, mode)
        vc = self.__dict__.get("_vcache")
        stamp = (key, len(self._hist), len(self._obs[p]))
        if vc is not None and vc[0] == stamp:
            return vc[1]
        if mode is None:
            held = {fid for _, fid in self.seen[p]}
        elif mode[0] == "s":
            held = self.summary_facts(p, mode[1])
        else:
            cut = self._window_cut(p, mode)
            held = {fid for li, fid in self.seen[p] if li >= cut}
        v = self._build_view(p, held, key, mode is None)
        self.__dict__["_vcache"] = (stamp, v)
        return v

    def _build_view(self, p, held, key, full):
        K, L, NE = self.K, self.L, self.NE
        pinfo, geno = self.pinfo, self.geno
        lines, extra = set(), set()
        mask = 0
        for f in held:
            mask |= 1 << f
            v, t = divmod(f, K)
            if t == 0:
                lines.add(v)
                s, q = pinfo[v][0], pinfo[v][1]
                if s:
                    extra.add(s)
                    extra.add(q)
            else:
                extra.add(v)
        liv = self.living()
        nodes = sorted(lines | extra | set(liv))
        idx = {v: i for i, v in enumerate(nodes)}
        n = len(nodes)
        P = [None] * n
        C = [[] for _ in range(n)]
        for v in lines:
            s, q = pinfo[v][0], pinfo[v][1]
            if s:
                i, a, b = idx[v], idx[s], idx[q]
                P[i] = (a, b)
                C[a].append((i, b))
                C[b].append((i, a))
        E = [[7] * n for _ in range(L)]
        for v in liv:
            i = idx[v]
            for l in range(NE):
                E[l][i] = 6 if geno[v][l] else 1
        for v in lines:
            i = idx[v]
            s, q, d1, d2, _, _ = pinfo[v]
            for l in list(range(NE)) + [NE + d1, NE + d2]:
                E[l][i] &= 6 if geno[v][l] else 1
        for f in held:
            v, t = divmod(f, K)
            if t == 1:
                i = idx[v]
                _, ls, rs = self.dlv[v]
                for l, r in zip(ls, rs):
                    E[l][i] &= (1 << r) if geno[v][l] == r else (7 & ~(1 << r))
            elif t >= 2:
                l = t - 2
                E[l][idx[v]] &= 1 << geno[v][l]
        view = View()
        view.mask, view.key, view.nodes, view.idx = mask, key, nodes, idx
        view.P, view.C, view.E, view.L, view.full = P, C, E, L, full
        view.living = [idx[v] for v in liv]
        view.born = [pinfo[v][4] for v in nodes]
        view.opp_tests = [(li, v, l, tag) for li, v, l, tag in self.priv[1 - p] if v in idx]
        STATS["views"] += 1
        return view

    def _near(self, view, depth=2):
        """Nodes within `depth` parent/child steps of a living plant, plus plants the opponent tested."""
        P, C = view.P, view.C
        seen = set(view.living)
        fr = list(seen)
        for _ in range(depth):
            nx = []
            for i in fr:
                nb = list(P[i]) if P[i] else []
                nb += [c for c, _ in C[i]]
                for j in nb:
                    if j not in seen:
                        seen.add(j)
                        nx.append(j)
            fr = nx
        seen.update(view.idx[v] for _, v, _, _ in view.opp_tests)
        return sorted(seen)

    def _cold_start(self, view, rng):
        """A valid state drawn without the truth: forward fill guided by arc consistency, then local
        repair; retried a few times; the true genotypes only as a counted last resort."""
        nodes, n, L, P, C, E = view.nodes, len(view.nodes), view.L, view.P, view.C, view.E
        AC = arc_consistent(P, E, n, L)
        for _ in range(8):
            G = [[-1] * n for _ in range(L)]
            forward_fill(G, AC, P, rng, L, n)
            if self._repair(G, view, rng):
                return G
            STATS["ac_fail"] += 1
        STATS["fallback"] += 1
        return [[self.geno[v][l] for v in nodes] for l in range(L)]

    def _repair(self, G, view, rng):
        """Sweeps on a relaxed model around broken nodes until nothing is broken: first the broken nodes'
        parents, grandparents and children (zeros relaxed to 1e-3), then a region two steps wider with a
        milder relaxation (1e-5), then exact sweeps of the region to clean up."""
        n, L, P, C, E = len(view.nodes), view.L, view.P, view.C, view.E
        allv = range(n)
        bad = violations(G, E, allv, L, P)
        tries = 0
        while bad and tries < REPAIR:
            tries += 1
            STATS["repair_sweeps"] += 1
            loc = set(bad)
            for _ in range(2 if tries <= REPAIR // 3 else 4):
                for i in list(loc):
                    if P[i]:
                        loc.update(P[i])
                    loc.update(c for c, _ in C[i])
            model = REPAIR_M if tries <= REPAIR // 3 else (MILD_M if tries <= 2 * REPAIR // 3 else MIX_M)
            sweep(G, E, P, C, sorted(loc), rng, L, model)
            bad = violations(G, E, allv, L, P)
        return not bad

    def _build_pool(self, p, rng, view):
        """NPOOL worlds from a Gibbs chain that persists per (player, memory mode) across decisions: warm
        start from the previous decision's state (new plants drawn forward), repaired if new evidence broke
        it, else a cold start (arc-consistent forward fill, never the truth except as a counted fallback);
        BURN full sweeps (COLD_BURN after a cold start), then each world after a sweep of the plants near
        the living ones (two full sweeps every NPOOL worlds overall) and a validity check."""
        nodes, n, L = view.nodes, len(view.nodes), view.L
        P, C, E = view.P, view.C, view.E
        cache = self._cache.get(view.key)
        G = None
        if cache is not None:
            G = [[-1] * n for _ in range(L)]
            for i, v in enumerate(nodes):
                t = cache.get(v)
                if t is not None:
                    for l in range(L):
                        G[l][i] = t[l]
            AC = arc_consistent(P, E, n, L)
            forward_fill(G, AC, P, rng, L, n, keep=True)
            if self._repair(G, view, rng):
                STATS["warm"] += 1
            else:
                G = None
        cold = G is None
        if cold:
            STATS["cold"] += 1
            G = self._cold_start(view, rng)
        allv = range(n)
        for _ in range(COLD_BURN if cold else BURN):
            sweep(G, E, P, C, allv, rng, L)
        pool = []
        near = self._near(view)
        last = None
        for k in range(NPOOL):
            sweep(G, E, P, C, allv if k in (0, NPOOL // 2) else near, rng, L)
            if violations(G, E, allv, L, P):              # tiny-eps move taken (practically never)
                STATS["pool_retries"] += 1
                if not self._repair(G, view, rng):
                    G = [row[:] for row in last] if last else self._cold_start(view, rng)
            last = [row[:] for row in G]
            pool.append(self._snapshot(view, G))
        self._cache[view.key] = {v: tuple(G[l][i] for l in range(L)) for i, v in enumerate(nodes)}
        view.pool = pool

    def _snapshot(self, view, G):
        L, nodes = view.L, view.nodes
        livd = {nodes[i]: tuple(G[l][i] for l in range(L)) for i in view.living}
        idx = view.idx
        ot = {(v, l): G[l][idx[v]] for _, v, l, _ in view.opp_tests}
        full = [row[:] for row in G] if view.full else None
        return (livd, ot, full)

    def world(self, player, rng, view):
        if view.pool is None:
            self._build_pool(player, rng, view)
        livd, ot, full = view.pool[view.k % len(view.pool)]
        view.k += 1
        STATS["worlds"] += 1
        w = self.clone()
        geno = w.geno
        for v, t in livd.items():
            geno[v] = t
        o = 1 - player
        newd = {}
        for li, v, l, tag in self.priv[o]:
            g = ot.get((v, l))
            if g is not None:
                newd[li] = ("t", tag, v, l, g)
        w._rewrite_private(o, [(li, newd.get(li, d)) for li, d in self._pd[o]], {})
        if full is not None:
            w._gsamp = (view.nodes, full)
        return w

    def history_actions(self):
        h = LongState.history_actions(self)
        gs = self.__dict__.get("_gsamp")
        if gs:
            nodes, G = gs
            L, pinfo = self.L, self.pinfo
            for i, v in enumerate(nodes):
                hp = pinfo[v][5]
                for b in range(self.NBLK):
                    a, mul = 0, 1
                    for l in range(3 * b, min(3 * b + 3, L)):
                        a += G[l][i] * mul
                        mul *= 3
                    h[hp + b] = a
        return h

    def _fast_resample(self, player, rng):
        if self.stage == "setup":
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))

    def clone(self):
        c = LongState.clone(self)
        c.__dict__.pop("_vcache", None)
        return c

    def forgetting_options(self, p):
        """{action: (kind, log index)} for moves p's own log proves wrong (board-visible facts excluded):
        "cross": pollen parent that is the seed parent's parent or offspring (no seed);
        "retest": testing a (plant, locus) whose genotype p's log already states (own test or a meeting
        delivery cannot apply: delivered plants leave, so own tests only);
        "deliver": delivering a plant to an order it provably fails (own test, or a debut latent
        phenotype rec where the order needs pure / split)."""
        if self.cq or self.stage != "act" or self.to_move != p or not self.pend:
            return {}
        pe = self.pend
        K, NE = self.K, self.NE
        out = {}
        if pe[0] == "cp":
            s = pe[1]
            line = {fid // K: li for li, fid in self.seen[p] if fid % K == 0}
            ps = self.pinfo[s]
            for a in self._legal(p):
                q = self._slot_plant(p, a)
                pq = self.pinfo[q]
                if q in (ps[0], ps[1]):
                    out[a] = ("cross", line.get(s, 0))
                elif s in (pq[0], pq[1]):
                    out[a] = ("cross", line.get(q, 0))
        elif pe[0] == "tl":
            v = pe[1]
            for li, fid in self.seen[p]:
                if fid // K == v and fid % K >= 2:
                    out[LOC0 + fid % K - 2] = ("retest", li)
        elif pe[0] == "dp":
            o = self.orders[pe[1]]
            need = dict(zip(o[1], o[2]))
            for a in self._legal(p):
                v = self._slot_plant(p, a)
                for li, fid in self.seen[p]:
                    if fid // K != v:
                        continue
                    t = fid % K
                    if t >= 2 and (t - 2) in need and self.geno[v][t - 2] != need[t - 2]:
                        out[a] = ("deliver", li)
                    elif t == 0:
                        d1, d2 = self.pinfo[v][2], self.pinfo[v][3]
                        for l in (NE + d1, NE + d2):
                            if l in need and need[l] > 0 and self.geno[v][l] == 0:
                                out[a] = ("deliver", li)
        return out


_RULES = (Path(__file__).parent / "rules" / "seedline.md").read_text(encoding="utf-8")


class SeedlineGame(SCGame):
    LOCI, EXT = 8, 3
    SEASONS = 32
    BED, EXCH = 13, 8
    FOUND, FOUND_EX = 6, 4
    STATE_CLS = SeedlineState
    NUM_DISTINCT_ACTIONS = NACT
    MAX_CHANCE_OUTCOMES = 27
    TOK_RATIO_G = 1.68        # Qwen2.5 tokens per chars/4 of the log (measured, load-1 search self-play)

    @classmethod
    def finish(cls):
        cls.MAX_GAME_LENGTH = cls.SEASONS * 6 * 3
        lat = cls.LOCI - cls.EXT
        cls.RULES = _RULES.format(LOCI=cls.LOCI, EXT=cls.EXT, LAT=lat, FIRST=lname(0), LASTEXT=lname(cls.EXT - 1),
                                  FIRSTLAT=lname(cls.EXT), LAST=lname(cls.LOCI - 1), SEASONS=cls.SEASONS,
                                  BED=cls.BED, EXCH=cls.EXCH, FOUND=cls.FOUND, FOUNDEX=cls.FOUND_EX)
        return cls


def _level(lv, **kw):
    return type(f"SeedlineGame{lv}", (SeedlineGame,), {"SHORT_NAME": f"seedline_{lv}",
                                                       "LONG_NAME": f"Seedline (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, LOCI=5, EXT=2, SEASONS=8, BED=8, EXCH=5, FOUND=4, FOUND_EX=3),
    1: _level(1, LOCI=8, EXT=3, SEASONS=62, BED=13, EXCH=8),
    2: _level(2, LOCI=12, EXT=4, SEASONS=150, BED=14, EXCH=10),
    3: _level(3, LOCI=16, EXT=5, SEASONS=330, BED=14, EXCH=10),
}
