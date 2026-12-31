"""Spurious Hands (batch-4 design cand4_24), v0.2 memory track: an auction house calls hundreds of lots
whose provenance chains (family, city, year) are judged against a hidden ledger.

Hidden world (fixed at setup, hidden from both): for every family f a turn year t_f in 1..Y or never
(P = 0.6 never, else uniform), for every city c a workshop start s_c in 1..Y or none (P = 0.5 none),
Y = 6E. An entry (f, c, y) is bad if t_f <= y or s_c <= y <= s_c + 2; a lot is forged if any entry is
bad. Each player privately holds 2 dossier cards (exact t_f of two random families).

Era e = 1..E: purses become PURSE (18) plus at most 3 carried coins; N_e lots are called, callers
alternating (Player 0 first in odd eras, Player 1 in even eras). Calling a lot: chance deals an estimate
1-3 and min(7, 3+e) entries (family among the first min(F, 4+4e), city, year 1..6e), printed in year
order; value V = estimate x e, price = estimate. The caller may Enquire an entry (1 coin, at most 2 per
lot; target public, answer private: "f turned in year t" if t <= 6e, else "f had not turned by 6e"),
then Buy (pay the price), Offer (the rival Accepts at max(1, price-1) or Declines; a rival who cannot
pay declines automatically), Strike (1 coin, verdict announced) or Pass. After every lot the Registry
(chance) names, with probability 0.8, a uniformly random archived lot called at least 10 lots earlier
whose verdict is not yet public (verdict only), otherwise announces whether a random family in play had
turned by a random year <= 6e. Era end: audit window (the era's second caller first): up to 2 audits at
2 coins each on face-down lots of the rival's vault; forged -> the auditor scores V as a bounty and the
lot is discarded, genuine -> the lot is certified (face-up). End: vaults revealed, score = V of genuine
vault lots + bounties, Player 1 adds 0.5.

Revision (judge, batch 4; the design's one documented revision): purse 12 -> 18 per era (carry <= 3
kept), lots per era cut by 20% (50/60/70/80 -> 40/48/56/64), registry past-lot share 2/3 -> 0.8.

Load (same rules; more eras = longer year range, more families/cities, bigger archive and vaults):
    load  eras  lots   families/cities  history (exact Qwen2.5 tokens, greedy self-play)  decisions
      0     2     72        12 / 4        ~6k                                               ~100
      1     6    336        20 / 6        ~33.5k                                            ~440
      2    11    656        32 / 9        ~68k                                              ~830
      3    19   1168        56 / 15       ~127k                                             ~1,380
The design's table (4 / 7 / 13 eras) used chars/4; Qwen2.5 counts this log at ~1.8 x chars/4, and the
cut lots per era of the revision were compensated by more eras at load 1 and fewer at loads 2-3.

Interpretation choices (documented):
  * The registry names only archived lots whose verdict is not yet public (struck lots and lots it has
    already named are excluded), so every announcement is informative.
  * Ledger values are drawn as two chance nodes (band: never/none or one of E blocks of 6 years;
    offset 0-5, also drawn for never/none) so the history length never depends on hidden values.
    Dossier picks: group of 8 families, then member. Uniform draws over more than 30 outcomes use two
    nodes (group, member).
  * The enquirer's private answer and the public announcement are one line each (the enquirer's line
    names the target too).
  * Vault lots show ids only; certified lots lie face-up (chain shown). Audit target choice is factored
    (group of 12, then lot); a group of one lot audits it directly.

Memory model (longbase): facts per player are lot chains ("c"), verdicts ("v"), enquiry answers ("q"),
dossier cards ("d", always visible in the status) and registry family-year clues ("y"). A verdict gives
a constraint only together with its lot's chain: genuine -> unit constraints on every entry, forged ->
a clause "some entry is bad". The current lot and certified lots are on the table (always held).
In a forgetful view, lots in either vault whose chain is not held get their chain and estimate redrawn
from the prior in the world (the player no longer knows what it or the rival bought).

Sampler (near-exact): unit facts -> per-variable allowed sets (bitmask over Y years + never/none);
clauses with unit propagation; variables in no clause are drawn exactly from their restricted prior;
the rest by single-site Gibbs whose conditional is exact (allowed set = unit set intersected with the
clause masks of every clause no other variable satisfies). The chain is built once per memory view:
prior draw, WalkSAT repair (fallback to the true world only if repair fails; counted), BURN sweeps,
then SWEEPS sweeps between worlds. Rival dossier families are redrawn, rival private lines re-rendered.

Summary (sB, generous note): one merged interval per family/city (cost UNIT_COST, holds every unit fact
of that variable the player has seen), chains at their compact cost (6 + 5 per entry; a forged verdict
turns a held chain into a residue clause). Retention when over budget: archived chains oldest first,
then residues oldest first, then vault chains oldest first, then intervals (the registry picks lots at
random, so there is no public schedule for Belady's rule).
"""

from __future__ import annotations

import bisect
import math
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
NEVER = 10 ** 4
NONE = -100
PURSE = 18
CARRY = 3
PAST_SHARE = 0.8
MIN_AGE = 10
MAXL = 7
UNIT_COST = 7.0           # Qwen tokens of one merged interval line ("Brey: 5-9 or never; ")
VERDICT_COST = 1.0
RISK = 0.3                # heuristic: share of a forged vault lot's value the rival is expected to take
COINV = 0.25              # heuristic: value of a usable coin
BURN = 8
SWEEPS = 1

A_BUY, A_OFFER, A_STRIKE, A_PASS = 0, 1, 2, 3
A_ENQ = 4                 # 4..10: enquire entry 1..7
A_ACC, A_DEC = 11, 12
A_DONE = 13
A_GRP = 14                # 14..26: audit group
A_LOT = 27                # 27..38: audit lot index (in the full list, or in the chosen group)
NACT = 39
GRP = 12
NGRP = 13

FAMILIES = ("Abel", "Aske", "Bard", "Bell", "Brey", "Cade", "Carr", "Cole", "Dale", "Doyle", "Drew", "Eads",
            "Earl", "Fane", "Finn", "Ford", "Gale", "Gill", "Hale", "Hart", "Holt", "Hume", "Ives", "Jory",
            "Kemp", "Lane", "Lark", "Lowe", "Lyle", "Marr", "Mead", "Moss", "Nash", "Neve", "Noll", "Orme",
            "Page", "Peck", "Pike", "Prew", "Quin", "Rees", "Rook", "Rudd", "Sale", "Shaw", "Tate", "Teal",
            "Thorn", "Tull", "Vane", "Varga", "Wade", "Wren", "Yeo", "Zane")
CITIES = ("Lyon", "Pisa", "Gent", "Bern", "Riga", "Oslo", "Ulm", "Bonn", "Metz", "Graz", "Turin", "Delft",
          "Siena", "Cadiz", "Porto")


_UNI = {}


def _uniform(n):
    """Cached uniform outcome list over range(n) (rollouts visit ~20 chance nodes per lot)."""
    u = _UNI.get(n)
    if u is None:
        u = _UNI[n] = [(i, 1.0 / n) for i in range(n)]
    return u


def chain_cost(n):
    return 6.0 + 5.0 * n


def _draw(mask, Y, ws, rng):
    """Bit index drawn from `mask` with the prior: bit Y (never/none) weight ws, each year (1-ws)/Y."""
    ym = mask & ((1 << Y) - 1)
    k = ym.bit_count()
    if k == 0:
        return Y
    if (mask >> Y) & 1 and rng.random() * (ws + k * (1.0 - ws) / Y) < ws:
        return Y
    r = rng.randrange(k)
    while True:
        low = ym & -ym
        if r == 0:
            return low.bit_length() - 1
        ym ^= low
        r -= 1


def _years(a, b):
    """Mask of years a..b (1-based, inclusive)."""
    if b < a:
        return 0
    return ((1 << b) - 1) ^ ((1 << (a - 1)) - 1)


class View:
    """What a player holds under a memory condition, prepared for world drawing (chain kept inside)."""

    __slots__ = ("mask", "cons", "dom", "cl", "occ", "held", "cvars", "fvars", "vals", "sat", "stats",
                 "Y", "NF", "truth")

    def __init__(self, mask, dom, clauses, held, Y, NF, truth):
        self.mask = mask
        self.cons = frozenset()
        self.held = held
        self.Y, self.NF = Y, NF
        self.truth = truth
        self.vals = None
        self.stats = {"fallback": 0, "clauses": 0, "walk": 0}
        # unit propagation over clauses (each clause: {var: mask})
        dom = list(dom)
        cls = [dict(c) for c in clauses]
        changed = True
        while changed:
            changed = False
            out = []
            for c in cls:
                c2 = {}
                sat_sure = False
                for v, m in c.items():
                    am = m & dom[v]
                    if not am:
                        continue
                    if dom[v] & ~m == 0:
                        sat_sure = True
                        break
                    c2[v] = m
                if sat_sure:
                    continue
                if not c2:              # inconsistent with the units (cannot happen for true facts)
                    continue
                if len(c2) == 1:
                    (v, m), = c2.items()
                    dom[v] &= m
                    changed = True
                    continue
                out.append(c2)
            cls = out
        self.dom = dom
        self.cl = [tuple(c.items()) for c in cls]
        self.stats["clauses"] = len(self.cl)
        occ = {}
        for ci, c in enumerate(self.cl):
            for v, m in c:
                occ.setdefault(v, []).append((ci, m))
        self.occ = occ
        self.cvars = sorted(occ)
        self.fvars = [v for v in range(len(dom)) if v not in occ]

    def ws(self, v):
        return 0.6 if v < self.NF else 0.5

    def _set(self, v, new, vals, sat, unsat=None):
        old = vals[v]
        if old == new:
            return
        for ci, m in self.occ.get(v, ()):
            a, b = (m >> old) & 1, (m >> new) & 1
            if a != b:
                sat[ci] += b - a
                if unsat is not None:
                    if sat[ci] == 0:
                        unsat.add(ci)
                    else:
                        unsat.discard(ci)
        vals[v] = new

    def sweep(self, rng):
        vals, sat, Y = self.vals, self.sat, self.Y
        for v in self.cvars:
            allowed = self.dom[v]
            cur = vals[v]
            for ci, m in self.occ[v]:
                if sat[ci] - ((m >> cur) & 1) == 0:
                    allowed &= m
            self._set(v, _draw(allowed, Y, self.ws(v), rng), vals, sat)

    def init(self, rng):
        Y = self.Y
        nv = len(self.dom)
        vals = [_draw(self.dom[v], Y, self.ws(v), rng) for v in range(nv)]
        sat = [sum((m >> vals[v]) & 1 for v, m in c) for c in self.cl]
        unsat = {ci for ci, s in enumerate(sat) if s == 0}
        steps, cap = 0, 200 + 30 * len(self.cl)
        while unsat and steps < cap:
            steps += 1
            ci = rng.choice(sorted(unsat)) if len(unsat) < 8 else next(iter(unsat))
            v, m = self.cl[ci][rng.randrange(len(self.cl[ci]))]
            am = self.dom[v] & m
            if am:
                self._set(v, _draw(am, Y, self.ws(v), rng), vals, sat, unsat)
        self.stats["walk"] = steps
        if unsat:
            self.stats["fallback"] += 1
            vals = list(self.truth)
            sat = [sum((m >> vals[v]) & 1 for v, m in c) for c in self.cl]
        self.vals, self.sat = vals, sat
        for _ in range(BURN):
            self.sweep(rng)

    def draw(self, rng):
        if self.vals is None:
            self.init(rng)
        else:
            for _ in range(SWEEPS):
                self.sweep(rng)
        vals = list(self.vals)
        Y = self.Y
        for v in self.fvars:
            vals[v] = _draw(self.dom[v], Y, self.ws(v), rng)
        return vals


class SpuriousState(LongState):
    _MUT = ("cq", "lots", "owner", "arch", "purse", "bounty", "vg", "vf", "enq", "carry")
    _NEST = ("vault",)
    _LOGS = ("ftab", "lotfid")
    _LOGS2 = ("seen", "priv", "estart")
    TOK_RATIO = 1.0

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.G = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        self.Y = g.Y
        self.NV = g.NF + g.NC
        self.t = ()
        self.s = ()
        self.htf = ()
        self.hsc = ()
        self.tmpb = 0
        self.dos = ((), ())
        self.dsh = ((), ())
        self.dpick = ()
        self.dhid = ()
        self.lots = []
        self.owner = []
        self.cert = frozenset()
        self.arch = []
        self.vault = [[], []]
        self.purse = [0, 0]
        self.carry = [0, 0]
        self.bounty = [0, 0]
        self.vg = [0, 0]
        self.vf = [0, 0]
        self.enq = []
        self.era = 0
        self.k = 0
        self.cur = -1
        self.phase = 0
        self.to_move = -1
        self.hi = -1
        self.bld = ()
        self.rf = -1
        self.aud = ()
        self.aud_i = 0
        self.aud_left = 0
        self.aud_grp = -1
        self.over = False
        self.final = (0, 0)
        self.ftab = Log()
        self.lotfid = Log()
        self.seen = [Log(), Log()]
        self.priv = [Log(), Log()]
        self.estart = [Log(), Log()]
        cq = []
        for f in range(g.NF):
            cq += [("tb", f), ("to", f)]
        for c in range(g.NC):
            cq += [("sb", c), ("so", c)]
        for p in (0, 1):
            cq += [("dg", p), ("dm", p), ("dg", p), ("dm", p)]
        self.cq = cq

    # ------------------------------------------------------------ helpers
    def fname(self, f):
        return FAMILIES[f]

    def cname(self, c):
        return CITIES[c]

    def nfam(self, e=None):
        e = self.era if e is None else e
        return min(self.G.NF, 4 + 4 * e)

    def _gen(self, lot):
        t, s = self.t, self.s
        for f, c, y in lot[2]:
            if t[f] <= y:
                return False
            sc = s[c]
            if sc <= y <= sc + 2:
                return False
        return True

    @staticmethod
    def _V(lot):
        return lot[0] * lot[1]

    def _chain_txt(self, lot):
        return ", ".join(f"{FAMILIES[f]}/{CITIES[c]}/{y}" for f, c, y in lot[2])

    def _tword(self, f, t=None):
        t = self.t[f] if t is None else t
        return f"{FAMILIES[f]} never turned" if t >= NEVER else f"{FAMILIES[f]} turned in year {t}"

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.over:
            return pyspiel.PlayerId.TERMINAL
        return self.to_move

    def _n_elig(self):
        return bisect.bisect_right(self.arch, self.cur - MIN_AGE)

    def _chance(self):
        k = self.cq[0]
        kind = k[0]
        g = self.G
        if kind == "tb" or kind == "sb":
            ws = 0.6 if kind == "tb" else 0.5
            w = (1.0 - ws) / g.ERAS
            return [(0, ws)] + [(b, w) for b in range(1, g.ERAS + 1)]
        if kind == "to" or kind == "so":
            return _uniform(6)
        if kind == "dg":
            cnt = {}
            for f in range(g.NF):
                if f not in self.dpick:
                    cnt[f // 8] = cnt.get(f // 8, 0) + 1
            n = sum(cnt.values())
            return [(i, c / n) for i, c in sorted(cnt.items())]
        if kind == "dm":
            o = [m for m in range(8) if self.hi * 8 + m < g.NF and self.hi * 8 + m not in self.dpick]
            return [(m, 1.0 / len(o)) for m in o]
        if kind == "reg":
            return [(0, PAST_SHARE), (1, 1.0 - PAST_SHARE)] if self._n_elig() else [(1, 1.0)]
        n, gs = k[2], k[3]
        if n <= 30:
            return _uniform(n)
        if self.hi < 0:
            ng = (n + gs - 1) // gs
            return [(i, min(gs, n - i * gs) / n) for i in range(ng)]
        return _uniform(min(gs, n - self.hi * gs))

    def _visible(self, actor, action):
        if actor != CHANCE:
            return (True, True)
        kind = self.cq[0][0]
        if kind in ("tb", "to", "sb", "so"):
            return (False, False)
        if kind in ("dg", "dm"):
            p = self.cq[0][1]
            return (p == 0, p == 1)
        return (True, True)

    def _can_enq(self, p):
        return self.purse[p] >= 1 and len(self.enq) < 2

    def _auditable(self, p):
        cert = self.cert
        return [L for L in self.vault[1 - p] if L not in cert]

    def _groups(self, n):
        return [(i, min(n, i + GRP)) for i in range(0, min(n, GRP * NGRP), GRP)]

    def _legal(self, p):
        if self.phase == 1:
            lot = self.lots[self.cur]
            out = []
            if self.purse[p] >= lot[1]:
                out.append(A_BUY)
            out.append(A_OFFER)
            if self.purse[p] >= 1:
                out.append(A_STRIKE)
            out.append(A_PASS)
            if self._can_enq(p):
                out += [A_ENQ + i for i in range(len(lot[2])) if i not in self.enq]
            return out
        if self.phase == 2:
            return [A_ACC, A_DEC]
        # audit
        aud = self._auditable(p)
        if self.aud_grp >= 0:
            lo, hi = self._groups(len(aud))[self.aud_grp]
            return [A_LOT + i for i in range(hi - lo)]
        if len(aud) <= GRP:
            return [A_DONE] + [A_LOT + i for i in range(len(aud))]
        return [A_DONE] + [A_GRP + i for i in range(len(self._groups(len(aud))))]

    # ------------------------------------------------------------ facts
    def _fact(self, viewers, desc):
        if self._nolog:
            return -1
        fid = self.NV + len(self.ftab)
        self.ftab.append(desc)
        for q in viewers:
            self.seen[q].append((len(self._obs[q]), fid))
        return fid

    def _render(self, d):
        if d[0] == "d":
            _, f1, t1, f2, t2 = d
            return f"Dossier (private): {self._tword(f1, t1)}; {self._tword(f2, t2)}."
        _, N, i, f, cap, val = d
        nm = FAMILIES[f]
        ans = f"{nm} turned in year {val}" if val else f"{nm} had not turned by year {cap}"
        return f"Lot {N}: you enquire entry {i + 1} ({nm}): {ans}."

    # ------------------------------------------------------------ dynamics
    def _do_chance(self, a):
        k = self.cq[0]
        kind = k[0]
        g = self.G
        if kind == "tb" or kind == "sb":
            self.tmpb = a
            self.cq.pop(0)
            return
        if kind == "to" or kind == "so":
            hb = len(self._hist) - 1
            self.cq.pop(0)
            if kind == "to":
                self.t = self.t + ((NEVER if self.tmpb == 0 else (self.tmpb - 1) * 6 + a + 1),)
                self.htf = self.htf + (hb,)
            else:
                self.s = self.s + ((NONE if self.tmpb == 0 else (self.tmpb - 1) * 6 + a + 1),)
                self.hsc = self.hsc + (hb,)
            return
        if kind == "dg":
            self.hi = a
            self.dhid = self.dhid + (len(self._hist),)
            self.cq.pop(0)
            return
        if kind == "dm":
            p = k[1]
            f = self.hi * 8 + a
            self.hi = -1
            self.dpick = self.dpick + (f,)
            self.dhid = self.dhid + (len(self._hist),)
            self.cq.pop(0)
            if len(self.dpick) == 2:
                f1, f2 = self.dpick
                dos = list(self.dos)
                dos[p] = (f1, f2)
                self.dos = tuple(dos)
                dsh = list(self.dsh)
                dsh[p] = self.dhid
                self.dsh = tuple(dsh)
                li = len(self._obs[p])
                self._fact((p,), ("d", f1))
                self._fact((p,), ("d", f2))
                if not self._nolog:
                    self.priv[p].append((li, self.dhid, "d", (f1, f2)))
                    d = ("d", f1, self.t[f1], f2, self.t[f2])
                    self.emit(p, self._render(d), d)
                self.dpick, self.dhid = (), ()
                if p == 1:
                    self._start_era(1)
            return
        if kind == "reg":
            self.cq.pop(0)
            if a == 0:
                n = self._n_elig()
                self.cq.append(("u", "rl", n, max(8, math.isqrt(n - 1) + 1)))
            else:
                self.cq += [("u", "rf", self.nfam(), 8), ("u", "ry", 6 * self.era, 6)]
            return
        # uniform draw
        n, gs = k[2], k[3]
        if n > 30 and self.hi < 0:
            self.hi = a
            return
        v = self.hi * gs + a if n > 30 else a
        self.hi = -1
        self.cq.pop(0)
        tag = k[1]
        if tag == "est":
            self.bld = (v,)
        elif tag in ("fam", "city", "yr"):
            self.bld = self.bld + ((v + 1) if tag == "yr" else v,)
            if tag == "yr" and not self.cq:
                self._finish_lot()
        elif tag == "rl":
            L = self.arch.pop(v)
            lot = self.lots[L]
            gen = self._gen(lot)
            self._fact((0, 1), ("v", L))
            if not self._nolog:
                self.emit(None, f"Registry: lot {L + 1} was {'genuine' if gen else 'forged'}.")
            self._next_lot()
        elif tag == "rf":
            self.rf = v
        elif tag == "ry":
            f = self.rf
            self._fact((0, 1), ("y", f, v + 1))
            if not self._nolog:
                y = v + 1
                w = "had turned" if self.t[f] <= y else "had not turned"
                self.emit(None, f"Registry: {FAMILIES[f]} {w} by year {y}.")
            self._next_lot()

    def _push_lot(self):
        e = self.era
        nl = min(MAXL, 3 + e)
        nf = self.nfam()
        cq = [("u", "est", 3, 3)]
        for _ in range(nl):
            cq += [("u", "fam", nf, 8), ("u", "city", self.G.NC, 8), ("u", "yr", 6 * e, 6)]
        self.cq = cq

    def _caller(self):
        return ((self.era - 1) % 2 + self.k) % 2

    def _finish_lot(self):
        b = self.bld
        est = b[0] + 1
        ent = [(b[i], b[i + 1], b[i + 2]) for i in range(1, len(b), 3)]
        ent.sort(key=lambda x: x[2])
        c = self._caller()
        lot = (self.era, est, tuple(ent), c)
        L = len(self.lots)
        self.lots.append(lot)
        self.owner.append(-1)
        self.cur = L
        self.enq = []
        self.phase = 1
        self.to_move = c
        fid = self._fact((0, 1), ("c", L))
        if not self._nolog:
            self.lotfid.append(fid)
            self.emit(None, f"Lot {L + 1} (era {self.era}, estimate {est}, value {self._V(lot)}), called by "
                            f"P{c}: {self._chain_txt(lot)}.")

    def _start_era(self, e):
        self.era = e
        self.k = 0
        g = self.G
        for p in (0, 1):
            self.purse[p] = PURSE + self.carry[p]
            if not self._nolog:
                self.estart[p].append(len(self._obs[p]))
        if not self._nolog:
            first = (e - 1) % 2
            nf = self.nfam()
            self.emit(None, f"Era {e} of {g.ERAS} begins (years 1-{6 * e}; families in play: {FAMILIES[0]} to "
                            f"{FAMILIES[nf - 1]}): P0 has {self.purse[0]} coins, P1 has {self.purse[1]}. "
                            f"P{first} calls first.")
        self._push_lot()

    def _after_lot(self):
        self.phase = 0
        self.to_move = -1
        self.cq = [("reg",)]

    def _next_lot(self):
        self.k += 1
        if self.k < self.G.NE[self.era - 1]:
            self._push_lot()
        else:
            self._start_audits()

    def _start_audits(self):
        first = (self.era - 1) % 2
        self.aud = (1 - first, first)
        self.aud_i = -1
        self._next_auditor()

    def _can_audit(self, p):
        return self.purse[p] >= 2 and bool(self._auditable(p))

    def _next_auditor(self):
        self.aud_grp = -1
        while True:
            self.aud_i += 1
            if self.aud_i >= 2:
                return self._end_era()
            p = self.aud[self.aud_i]
            self.aud_left = 2
            if self._can_audit(p):
                self.phase = 3
                self.to_move = p
                return

    def _end_era(self):
        self.phase = 0
        self.to_move = -1
        for p in (0, 1):
            self.carry[p] = min(CARRY, self.purse[p])
        if not self._nolog:
            self.emit(None, f"Era {self.era} ends: P0 carries {self.carry[0]} coins, P1 carries {self.carry[1]}.")
        if self.era >= self.G.ERAS:
            return self._finish()
        self._start_era(self.era + 1)

    def _finish(self):
        sc = []
        for p in (0, 1):
            tot = 0
            parts = []
            for L in self.vault[p]:
                lot = self.lots[L]
                gen = L in self.cert or self._gen(lot)
                if gen:
                    tot += self._V(lot)
                parts.append(f"lot {L + 1} {'genuine (' + str(self._V(lot)) + ')' if gen else 'forged'}")
            s = tot + self.bounty[p]
            sc.append(s)
            if not self._nolog:
                self.emit(None, f"Final reveal of P{p}'s vault: {', '.join(parts) or 'empty'}. P{p} scores {s} "
                                f"(vault {tot} + bounties {self.bounty[p]}).")
        self.final = (sc[0], sc[1])
        self.over = True

    def _add_vault(self, p, L):
        self.vault[p].append(L)
        self.owner[L] = p
        lot = self.lots[L]
        if self._gen(lot):
            self.vg[p] += self._V(lot)
        else:
            self.vf[p] += self._V(lot)

    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p, o = actor, 1 - actor
        nl = self._nolog
        if self.phase == 1:
            L = self.cur
            lot = self.lots[L]
            N = L + 1
            if a >= A_ENQ:
                i = a - A_ENQ
                self.purse[p] -= 1
                self.enq.append(i)
                f = lot[2][i][0]
                cap = 6 * self.era
                li = len(self._obs[p])
                self._fact((p,), ("q", f, cap))
                if not nl:
                    tf = self.t[f]
                    d = ("q", N, i, f, cap, tf if tf <= cap else 0)
                    self.priv[p].append((li, (), "q", (N, i, f, cap)))
                    self.emit(p, self._render(d), d)
                    self.emit(o, f"Lot {N}: P{p} enquires entry {i + 1} ({FAMILIES[f]}).")
                return
            if a == A_BUY:
                self.purse[p] -= lot[1]
                self._add_vault(p, L)
                if not nl:
                    self.emit(None, f"Lot {N}: P{p} buys it for {lot[1]}.")
                return self._after_lot()
            if a == A_OFFER:
                price = max(1, lot[1] - 1)
                if self.purse[o] < price:
                    self.arch.append(L)
                    if not nl:
                        self.emit(None, f"Lot {N}: P{p} offers it to P{o} for {price}; P{o} cannot pay, so it is "
                                        f"archived.")
                    return self._after_lot()
                self.phase = 2
                self.to_move = o
                if not nl:
                    self.emit(None, f"Lot {N}: P{p} offers it to P{o} for {price}.")
                return
            if a == A_STRIKE:
                self.purse[p] -= 1
                gen = self._gen(lot)
                self._fact((0, 1), ("v", L))
                if not nl:
                    self.emit(None, f"Lot {N}: P{p} strikes it: {'genuine' if gen else 'forged'}. Archived.")
                return self._after_lot()
            self.arch.append(L)                    # pass
            if not nl:
                self.emit(None, f"Lot {N}: P{p} passes; archived.")
            return self._after_lot()
        if self.phase == 2:
            L = self.cur
            lot = self.lots[L]
            if a == A_ACC:
                price = max(1, lot[1] - 1)
                self.purse[p] -= price
                self._add_vault(p, L)
                if not nl:
                    self.emit(None, f"Lot {L + 1}: P{p} accepts for {price}.")
            else:
                self.arch.append(L)
                if not nl:
                    self.emit(None, f"Lot {L + 1}: P{p} declines; archived.")
            return self._after_lot()
        # audit window
        if a == A_DONE:
            if not nl:
                self.emit(None, f"P{p} makes no more audits this era.")
            return self._next_auditor()
        aud = self._auditable(p)
        if a >= A_LOT:
            lo = self._groups(len(aud))[self.aud_grp][0] if self.aud_grp >= 0 else 0
            L = aud[lo + a - A_LOT]
        else:
            lo, hi = self._groups(len(aud))[a - A_GRP]
            if hi - lo > 1:
                self.aud_grp = a - A_GRP
                return
            L = aud[lo]
        self.aud_grp = -1
        self.purse[p] -= 2
        self.aud_left -= 1
        lot = self.lots[L]
        V = self._V(lot)
        self._fact((0, 1), ("v", L))
        if self._gen(lot):
            self.cert = self.cert | {L}
            if not nl:
                self.emit(None, f"Audit: P{p} audits lot {L + 1} in P{o}'s vault: genuine; certified.")
        else:
            self.bounty[p] += V
            self.vault[o].remove(L)
            self.owner[L] = -2
            self.vf[o] -= V
            if not nl:
                self.emit(None, f"Audit: P{p} audits lot {L + 1} in P{o}'s vault: forged; P{p} scores a bounty "
                                f"of {V}.")
        if self.aud_left > 0 and self._can_audit(p):
            return
        self._next_auditor()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        d = self.final[0] - (self.final[1] + 0.5)
        return [1.0, -1.0] if d > 0 else [-1.0, 1.0]

    def _eff(self, p):
        if self.era <= 0:
            return 0
        if self.phase == 3 or self.k >= self.G.NE[self.era - 1]:
            return min(self.purse[p], 2 * self.aud_left if self.to_move == p else 4)
        left = (self.G.NE[self.era - 1] - self.k) // 2 + 1
        return min(self.purse[p], CARRY + 2 * left)

    def heuristic(self, player):
        if self.over:
            d = self.final[0] - self.final[1] - 0.5
        else:
            d = (self.bounty[0] + self.vg[0]) - (self.bounty[1] + self.vg[1]) - 0.5
            d += RISK * (self.vf[1] - self.vf[0])
            d += COINV * (self._eff(0) - self._eff(1))
        return d if player == 0 else -d

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a >= A_LOT or (A_GRP <= a < A_LOT) or a == A_DONE:
            if a == A_DONE:
                return "Make no more audits this era"
            aud = self._auditable(player)
            if a >= A_LOT:
                lo = self._groups(len(aud))[self.aud_grp][0] if self.aud_grp >= 0 else 0
                return f"Audit lot {aud[lo + a - A_LOT] + 1} (2 coins)"
            lo, hi = self._groups(len(aud))[a - A_GRP]
            if hi - lo == 1:
                return f"Audit lot {aud[lo] + 1} (2 coins)"
            return f"Audit one of lots {aud[lo] + 1}-{aud[hi - 1] + 1} (choose the lot next)"
        if a in (A_ACC, A_DEC):
            lot = self.lots[self.cur]
            return (f"Accept lot {self.cur + 1} for {max(1, lot[1] - 1)}" if a == A_ACC
                    else f"Decline lot {self.cur + 1} (archived)")
        lot = self.lots[self.cur]
        N = self.cur + 1
        if a >= A_ENQ:
            f, c, y = lot[2][a - A_ENQ]
            return (f"Enquire entry {a - A_ENQ + 1} ({FAMILIES[f]}/{CITIES[c]}/{y}) for 1 coin: you hear when "
                    f"{FAMILIES[f]} turned, up to year {6 * self.era}")
        return {A_BUY: f"Buy lot {N} for {lot[1]}", A_OFFER: f"Offer lot {N} to the opponent for {max(1, lot[1] - 1)}",
                A_STRIKE: f"Strike lot {N} (1 coin; its verdict is announced, then archived)",
                A_PASS: f"Pass lot {N} (archived)"}[a]

    def status_text(self, player):
        g = self.G
        p, o = player, 1 - player
        if self.over:
            return (f"Game over. You are Player {p}. Final score: you {self.final[p]}, opponent {self.final[o]} "
                    f"(Player 1 adds 0.5).")
        if self.era == 0:
            return f"You are Player {p}. The game is being set up."
        L = [f"You are Player {p}. Era {self.era} of {g.ERAS} (years 1-{6 * self.era}; families in play: "
             f"{FAMILIES[0]} to {FAMILIES[self.nfam() - 1]}), lot {min(self.k + 1, g.NE[self.era - 1])} of "
             f"{g.NE[self.era - 1]} this era. Coins: you {self.purse[p]}, opponent {self.purse[o]}. Bounties: you "
             f"{self.bounty[p]}, opponent {self.bounty[o]}."]
        if self.dos[p]:
            f1, f2 = self.dos[p]
            L.append(f"Your dossier: {self._tword(f1)}; {self._tword(f2)}.")
        for q, who in ((p, "Your"), (o, "Opponent's")):
            down = [str(x + 1) for x in self.vault[q] if x not in self.cert]
            cert = [f"lot {x + 1} (value {self._V(self.lots[x])}: {self._chain_txt(self.lots[x])})"
                    for x in self.vault[q] if x in self.cert]
            L.append(f"{who} vault: face-down lots {', '.join(down) or 'none'}; certified: {'; '.join(cert) or 'none'}.")
        if self.phase in (1, 2):
            lot = self.lots[self.cur]
            c = lot[3]
            L.append(f"Lot {self.cur + 1} (era {lot[0]}, estimate {lot[1]}, value {self._V(lot)}, price {lot[1]}), "
                     f"called by {'you' if c == p else 'the opponent'}: {self._chain_txt(lot)}.")
            if self.enq:
                L.append("Entries enquired on this lot: " + ", ".join(
                    f"{i + 1} ({FAMILIES[lot[2][i][0]]})" for i in self.enq) + ".")
            if self.phase == 1:
                L.append("Your decision on this lot." if self.to_move == p else "The opponent decides on this lot.")
            else:
                L.append(f"Offered to {'you' if self.to_move == p else 'the opponent'} for {max(1, lot[1] - 1)}.")
        elif self.phase == 3:
            who = "You audit" if self.to_move == p else "The opponent audits"
            L.append(f"Audit window of era {self.era}: {who} now ({self.aud_left} audits left, 2 coins each).")
            if self.aud_grp >= 0:
                aud = self._auditable(self.to_move)
                lo, hi = self._groups(len(aud))[self.aud_grp]
                L.append(f"Chosen group: lots {', '.join(str(x + 1) for x in aud[lo:hi])}.")
        if self.memory_aids:
            L.append(self.aids_text(p))
        return "\n".join(L)

    # ------------------------------------------------------------ memory: facts and units
    def _board_lots(self):
        b = set(self.cert)
        if self.phase in (1, 2) and self.cur >= 0:
            b.add(self.cur)
        return b

    def _unit_of(self, d, umask):
        """Unit constraints of a dossier / enquiry / clue fact (true answers) into umask {var: mask}."""
        Y = self.Y
        SP = 1 << Y
        f = d[1]
        tf = self.t[f]
        bit = SP if tf >= NEVER else 1 << (tf - 1)
        if d[0] == "d":
            m = bit
        elif d[0] == "q":
            cap = d[2]
            m = bit if tf <= cap else (_years(cap + 1, Y) | SP)
        else:
            y = d[2]
            m = _years(1, y) if tf <= y else (_years(y + 1, Y) | SP)
        umask[f] = umask.get(f, (1 << (Y + 1)) - 1) & m

    def _gen_units(self, lot, umask):
        Y = self.Y
        full = (1 << (Y + 1)) - 1
        NF = self.G.NF
        for f, c, y in lot[2]:
            umask[f] = umask.get(f, full) & ~_years(1, y) & full
            v = NF + c
            umask[v] = umask.get(v, full) & ~_years(max(1, y - 2), y) & full

    def _forged_clause(self, lot):
        Y = self.Y
        NF = self.G.NF
        cl = {}
        for f, c, y in lot[2]:
            cl[f] = cl.get(f, 0) | _years(1, y)
            v = NF + c
            cl[v] = cl.get(v, 0) | _years(max(1, y - 2), y)
        return cl

    def _unit_info(self, p):
        """{var: mask} from every unit-type fact p has seen (dossier, enquiries, clues, genuine verdicts)."""
        um = {}
        NV = self.NV
        for _, fid in self.seen[p]:
            d = self.ftab[fid - NV]
            if d[0] in ("d", "q", "y"):
                self._unit_of(d, um)
            elif d[0] == "v":
                lot = self.lots[d[1]]
                if self._gen(lot):
                    self._gen_units(lot, um)
        for L in self.cert:
            self._gen_units(self.lots[L], um)
        return um

    def _truth_bits(self):
        Y = self.Y
        return [Y if t >= NEVER else t - 1 for t in self.t] + [Y if s < 0 else s - 1 for s in self.s]

    def _build_view(self, p, fids):
        NV, Y = self.NV, self.Y
        full = (1 << (Y + 1)) - 1
        mask = 0
        held = set()
        verd = []
        um = {}
        pseudo = []
        for fid in fids:
            mask |= 1 << fid
            if fid < NV:
                pseudo.append(fid)
                continue
            d = self.ftab[fid - NV]
            k = d[0]
            if k == "c":
                held.add(d[1])
            elif k == "v":
                verd.append(d[1])
            else:
                self._unit_of(d, um)
        board = self._board_lots()
        held |= board
        lf = self.lotfid
        for L in board:
            mask |= 1 << lf[L]
        if self.cert:
            for _, fid in self.seen[p]:
                d = self.ftab[fid - NV]
                if d[0] == "v" and d[1] in self.cert:
                    mask |= 1 << fid
        for li, fid in self.seen[p]:          # own dossier: shown in the status
            d = self.ftab[fid - NV]
            if d[0] == "d":
                mask |= 1 << fid
                self._unit_of(d, um)
            elif d[0] == "c":
                break
        if pseudo:
            allu = self._unit_info(p)
            for v in pseudo:
                if v in allu:
                    um[v] = um.get(v, full) & allu[v]
        clauses = []
        for L in set(verd):
            if L not in held:
                continue
            lot = self.lots[L]
            if self._gen(lot):
                self._gen_units(lot, um)
            else:
                clauses.append(self._forged_clause(lot))
        for L in self.cert:
            self._gen_units(self.lots[L], um)
        dom = [um.get(v, full) for v in range(NV)]
        return View(mask, dom, clauses, frozenset(held), Y, self.G.NF, self._truth_bits())

    def memory_view(self, p, mode):
        if mode is None:
            fids = [fid for _, fid in self.seen[p]]
        elif mode[0] == "s":
            fids = list(self.summary_facts(p, mode[1]))
        else:
            cut = self._window_cut(p, mode)
            fids = [fid for li, fid in self.seen[p] if li >= cut]
        return self._build_view(p, fids)

    def facts(self, p):
        out = []
        for li, fid in self.seen[p]:
            out.append((li, fid, self.fact_cost(fid), 0))
        return out

    def fact_cost(self, fid):
        if fid < self.NV:
            return UNIT_COST
        d = self.ftab[fid - self.NV]
        if d[0] == "c":
            return chain_cost(len(self.lots[d[1]][2]))
        if d[0] == "v":
            return VERDICT_COST
        return UNIT_COST

    def known_all(self, p):
        m = self.memory_view(p, None).mask
        for v in self._unit_info(p):
            m |= 1 << v
        return m

    def starts(self, p):
        return self.estart[p].tolist()

    def next_use(self, item, t):
        return t

    def summary_facts(self, p, budget):
        """Generous streaming note (see module doc): intervals > vault chains > residues > archived chains."""
        NV = self.NV
        held = {}                       # fid -> [cost, cls]
        order = ([], [], [], [])        # per class: fids in order added (lazy deletion)
        resv = {}                       # residue chain fid -> verdict fid
        chain_of = {}
        tot = [0.0]

        def add(fid, cost, cls):
            held[fid] = [cost, cls]
            order[cls].append(fid)
            tot[0] += cost

        def drop(fid):
            if fid in held:
                tot[0] -= held.pop(fid)[0]
            v = resv.pop(fid, None)
            if v is not None and v in held:
                tot[0] -= held.pop(v)[0]

        def unit(v):
            if v not in held:
                add(v, UNIT_COST, 3)

        NF = self.G.NF
        pos = [0, 0, 0, 0]
        for li, fid in self.seen[p]:
            d = self.ftab[fid - NV]
            k = d[0]
            if k == "c":
                L = d[1]
                chain_of[L] = fid
                add(fid, chain_cost(len(self.lots[L][2])), 2 if self.owner[L] != -1 else 0)
            elif k == "v":
                cf = chain_of.get(d[1])
                if cf is None or cf not in held:
                    continue
                lot = self.lots[d[1]]
                if self._gen(lot):
                    drop(cf)
                    for f, c, y in lot[2]:
                        unit(f)
                        unit(NF + c)
                else:
                    held[cf][1] = 1
                    order[1].append(cf)
                    resv[cf] = fid
                    add(fid, VERDICT_COST, 1)
                    order[1].pop()          # the verdict is evicted with its chain
            else:
                unit(d[1])
            while tot[0] > budget:
                for cls in range(4):
                    lst = order[cls]
                    while pos[cls] < len(lst):
                        f = lst[pos[cls]]
                        pos[cls] += 1
                        if f in held and held[f][1] == cls:
                            drop(f)
                            break
                    else:
                        continue
                    break
                else:
                    break
        return set(held)

    def summary_size(self, p):
        return sum(self.fact_cost(f) for f in self.summary_facts(p, 1e18))

    def _mask_txt(self, m, special):
        Y = self.Y
        parts = []
        y = 1
        while y <= Y:
            if (m >> (y - 1)) & 1:
                z = y
                while z + 1 <= Y and (m >> z) & 1:
                    z += 1
                parts.append(str(y) if z == y else f"{y}-{z}")
                y = z + 1
            else:
                y += 1
        if (m >> Y) & 1:
            parts.append(special)
        return " or ".join(parts) or "impossible"

    def aids_text(self, player):
        """The complete note: intervals per family (turn year) and city (workshop start), forged lots still
        unresolved (their chains), vault chains, archived chains whose verdict is not public."""
        held = self.summary_facts(player, 1e18)
        um = self._unit_info(player)
        NF, NV = self.G.NF, self.NV
        full = (1 << (self.Y + 1)) - 1
        fam = [f"{FAMILIES[v]} {self._mask_txt(um[v], 'never')}" for v in sorted(um) if v < NF and um[v] != full]
        cit = [f"{CITIES[v - NF]} {self._mask_txt(um[v], 'none')}" for v in sorted(um) if v >= NF and um[v] != full]
        vault, res, arch = [], [], []
        resl = {self.ftab[f - NV][1] for f in held if f >= NV and self.ftab[f - NV][0] == "v"}
        for f in sorted(held):
            if f < NV:
                continue
            d = self.ftab[f - NV]
            if d[0] != "c":
                continue
            L = d[1]
            lot = self.lots[L]
            txt = f"lot {L + 1} (value {self._V(lot)}): {self._chain_txt(lot)}"
            if L in resl:
                res.append(txt)
            elif self.owner[L] in (0, 1):
                vault.append(f"P{self.owner[L]} " + txt)
            else:
                arch.append(txt)
        return ("Memory aids. Turn years: " + ("; ".join(fam) or "nothing known") + ". Workshop starts: "
                + ("; ".join(cit) or "nothing known") + ". Forged lots: " + ("; ".join(res) or "none")
                + ". Vault lots: " + ("; ".join(vault) or "none") + ". Archived lots without a public verdict: "
                + ("; ".join(arch) or "none") + ".")

    def forgetting_options(self, p):
        """{enquiry action: ("enquire", log index)} for enquiries whose answer p's own log already gives:
        an earlier enquiry that heard the exact year, or one in this era (same cap) that heard 'not turned'.
        (The dossier is in the status and excluded.)"""
        if self.phase != 1 or self.to_move != p or not self._can_enq(p):
            return {}
        lot = self.lots[self.cur]
        fams = {lot[2][i][0]: i for i in range(len(lot[2])) if i not in self.enq}
        cap = 6 * self.era
        last = {}
        NV = self.NV
        for li, fid in self.seen[p]:
            d = self.ftab[fid - NV]
            if d[0] == "q" and d[1] in fams:
                if self.t[d[1]] <= d[2] or d[2] == cap:
                    last[d[1]] = li
        out = {}
        for i in range(len(lot[2])):
            f = lot[2][i][0]
            if i not in self.enq and f in last:
                out[A_ENQ + i] = ("enquire", last[f])
        return out

    # ------------------------------------------------------------ determinization
    def _chance_lot(self, lot, rng):
        e = lot[0]
        nf = min(self.G.NF, 4 + 4 * e)
        ent = sorted(((rng.randrange(nf), rng.randrange(self.G.NC), rng.randrange(6 * e) + 1)
                      for _ in range(min(MAXL, 3 + e))), key=lambda x: x[2])
        return (e, rng.randrange(3) + 1, tuple(ent), lot[3])

    def world(self, player, rng, view):
        g = self.G
        Y, NF = self.Y, g.NF
        vals = view.draw(rng)
        t = tuple(NEVER if b == Y else b + 1 for b in vals[:NF])
        s = tuple(NONE if b == Y else b + 1 for b in vals[NF:])
        w = self.clone()
        w.__dict__.pop("_rsv", None)
        w.t, w.s = t, s
        hsub = {}
        for f, hb in enumerate(self.htf):
            v = t[f]
            hsub[hb], hsub[hb + 1] = (0, 0) if v >= NEVER else ((v - 1) // 6 + 1, (v - 1) % 6)
        for c, hb in enumerate(self.hsc):
            v = s[c]
            hsub[hb], hsub[hb + 1] = (0, 0) if v < 0 else ((v - 1) // 6 + 1, (v - 1) % 6)
        held, cert = view.held, self.cert
        for q in (0, 1):
            for L in self.vault[q]:
                if L not in held and L not in cert:
                    w.lots[L] = self._chance_lot(self.lots[L], rng)
        vg, vf = [0, 0], [0, 0]
        for q in (0, 1):
            for L in w.vault[q]:
                lot = w.lots[L]
                if L in cert or w._gen(lot):
                    vg[q] += self._V(lot)
                else:
                    vf[q] += self._V(lot)
        w.vg, w.vf = vg, vf
        o = 1 - player
        pd = []
        if self.dos[o]:
            f1, f2 = rng.sample(range(NF), 2)
            dh = self.dsh[o]
            hsub[dh[0]], hsub[dh[1]], hsub[dh[2]], hsub[dh[3]] = f1 // 8, f1 % 8, f2 // 8, f2 % 8
            dos = list(self.dos)
            dos[o] = (f1, f2)
            w.dos = tuple(dos)
            newd = {}
            for li, hidx, kind, data in self.priv[o]:
                if kind == "d":
                    newd[li] = ("d", f1, t[f1], f2, t[f2])
                else:
                    N, i, f, cap = data
                    newd[li] = ("q", N, i, f, cap, t[f] if t[f] <= cap else 0)
            pd = [(li, newd.get(li, d)) for li, d in self._pd[o]]
            w._rewrite_private(o, pd, hsub)
        else:
            w._hsub = {**self._hsub, **hsub}
        return w

    def _fast_resample(self, player, rng):
        if self.era == 0 or len(self.t) < self.G.NF:
            return None
        key = self.information_state_string(player)
        c = self.__dict__.get("_rsv")
        if c is None or c[0] != key:
            c = (key, self.memory_view(player, None))
            self.__dict__["_rsv"] = c
        return self.world(player, rng, c[1])

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "spurious_hands.md").read_text(encoding="utf-8")


class SpuriousHandsGame(SCGame):
    ERAS = 4
    NE = (40, 48, 56, 64)
    NF = 20
    NC = 6
    STATE_CLS = SpuriousState
    NUM_DISTINCT_ACTIONS = NACT
    MAX_CHANCE_OUTCOMES = 40       # registry lot pick at load 3: up to ~37 groups / members
    TOK_RATIO_G = 1.6

    @classmethod
    def finish(cls):
        cls.Y = 6 * cls.ERAS
        cls.LOTS = sum(cls.NE)
        cls.MAX_GAME_LENGTH = 4 * cls.LOTS + 12 * cls.ERAS
        cls.RULES = _RULES.format(E=cls.ERAS, Y=cls.Y, F=cls.NF, C=cls.NC, LOTS=cls.LOTS,
                                  NE=", ".join(map(str, cls.NE)), PURSE=PURSE, LASTF=FAMILIES[cls.NF - 1],
                                  CITIES=", ".join(CITIES[:cls.NC]))
        return cls


def _level(lv, **kw):
    return type(f"SpuriousHandsGame{lv}", (SpuriousHandsGame,),
                {"SHORT_NAME": f"spurious_hands_{lv}", "LONG_NAME": f"Spurious Hands (load {lv})", **kw}).finish()


LEVELS = {     # lengths: exact Qwen2.5 tokens of each player's log at the end, greedy self-play (seed 0)
    0: _level(0, ERAS=2, NE=(36, 36), NF=12, NC=4, TOK_RATIO_G=1.67),                       # ~6k, ~100 decisions
    1: _level(1, ERAS=6, NE=(40, 48, 56) + (64,) * 3, NF=20, NC=6, TOK_RATIO_G=1.78),        # ~33k, ~420
    2: _level(2, ERAS=11, NE=(40, 48, 56) + (64,) * 8, NF=32, NC=9, TOK_RATIO_G=1.82),       # ~68k, ~800
    3: _level(3, ERAS=19, NE=(40, 48, 56) + (64,) * 16, NF=56, NC=15, TOK_RATIO_G=1.86),     # ~128k, ~1,400
}
