"""Bonded Relay (batch-4 memory design cand4_10), v0.2 long game.

Crates of hidden value tiles crawl down a road of S stations on a fixed clock, are glimpsed by random
customs checks and tampered with by public exchanges whose slots are secret, and are claimed by sealing
in the Yard, which opens (scores sealed crates, destroys unsealed ones) whenever new crates are about to
enter it. See rules/bonded_relay.md.

Judge's revision (the one documented revision): "make inner customs checks sign-only beyond station S/3;
make Flush automatic on intake". Applied as: the exact (value) check covers stations 1..floor(S/3) only,
the sign check covers floor(S/3)+1..S (two checks per turn, as before); the Flush action is removed and
the Yard opens automatically whenever crates are about to enter it (clock intake from station S, or a
haul from station S), plus the final flush after the last turn. The judge's prose also mentions "retrims
public in which pair was swapped but not the values" (this is already the design's exchange rule) and
"tune lookout width" (this design has no lookout; ignored).

Changes needed for the long form / the framework (not rule changes): T, S and k are recalibrated per
load for 32k / 64k / 128k Qwen tokens; the hand is kept sorted and a dispatch names a distinct value pair
(no duplicate moves); an exchange is two decisions (crate pair, then slots) so branching stays <= 25;
there is no Pass (Walk always has >= 3 legal moves); clock moves are not logged (they follow from the
public clock and the status shows where every crate is).

Design-stage change (1 Jan 2027, coordinator's decision 3): Dispatch is legal only with the courier at
station 1 (the design allowed it anywhere). In gmcts:50 self-play at load 0 (16 games each) couriers sat
in the Yard 62% of the time with dispatch anywhere and 20% with this rule; walks 21 -> 56 and hauls 2 -> 6
per game, seals 23 -> 9; seat 0 scored 0.56 and 0.38 (both within noise of 0.5). Flag DISPATCH_AT_1.

Hidden values and facts
-----------------------
Tiles get their identity when they are packed: crate c's slot-a tile is tile 2c, its slot-b tile 2c+1
(``tval`` holds value indices 0-4 for -3,-1,+1,+2,+4). Exchanges move tile ids between slots
(``slots``). Hidden: the values of the opponent's tiles (bag draws are chance; only own draws are seen),
the opponent's hand, and the slot choice of every opponent exchange (the second exchange decision, a
hidden part of the action). Facts (``F``, global table; ``seen[p]`` = (log index, fact id)):
  D  crate c was dispatched by player x (public; gives the tiles' bag; a >= b holds at packing)
  V  own packing contents of crate c (private)       E  exchange e of crates c1, c2 happened (public)
  S  own slot choice of exchange e (private)         X  exact customs check (crate, slot, value; public)
  G  sign check (public)                             O  opening of crate c, both values (public)
  I  own inspection of crate c (private)
Facts refer to (crate, slot, time); the sampler maps them to tiles through the exchanges.

Sampler (``world``): exact enumeration per component, bag coupling by importance resampling
--------------------------------------------------------------------------------------------
Crates linked by remembered exchanges form components (a crate has at most 2 exchanges, so components
are paths or cycles). Per component a DFS over the unknown slot choices (4 each, uniform prior, in time
order) applies every held fact as a domain on the tile it refers to (pruning contradictions); each leaf
is a set of independent units (a crate's two packed tiles with the a >= b factor 2/1/0 for >/=/<, the law
of the max and min of two draws). Values come from the two bags: a player's drawn tiles are a draw
without replacement, so the joint prior is prod_v (k)_(n_v) (falling factorials), which couples units.
Per world: pinned units are deducted once (cached in the view); then components most-constrained first:
a leaf is chosen with weight prod_units Z_unit(remaining counts) and its units are drawn with
remaining-count weights; unconstrained tiles and the opponent's hand are then exact draws without
replacement from what is left (they marginalise to a constant). This sequential draw is exact given the
units drawn before each step but ignores each step's effect on later normalisers; its exact importance
weight (product of the normalisers used) is computed, and a pilot of 8 draws per view decides: if the
weights are flat (effective sample size >= 98%: bags far from exhausted) one draw is used, else each
world is chosen from 8 draws by weight (sampling-importance-resampling). Tested against brute-force
enumeration on a tiny instance (k = 2, exhausted bag): plain sequential TV 0.11-0.16, with SIR <= 0.02,
i.e. at the noise level of the test. Every world satisfies every held fact and the bag limits; dead ends
restart the draw (``STATS``). Full-memory worlds are real game histories: the opponent's draw outcomes,
dispatch ids and exchange slot ids are rewritten through ``_hsub`` (draws are rebuilt by a placeholder
pass over the opponent's hand), and its private lines (draws, packings, slots, inspections) through
``_rewrite_private``. A component with more than 256 leaves (never seen so far) would use the true slot
choices (full memory) or breaks (forgetful), counted in ``STATS["bigcomp"]``.

Memory conditions
-----------------
``memory_view(p, mode)`` holds the facts of the condition (all; those stated in the remembered window; or
the streaming Belady summary's facts; see ``summary_facts``). Rules always apply (a >= b for the
packed tiles of every crate). An exchange whose E fact is not held is a "break": both slots of its
crates get fresh tiles of unknown origin (so a fact older than a forgotten exchange no longer pins
anything current; conservative, as the exchange moved only one slot). A crate whose D fact is not held
has tiles of unknown bag (uniform values, no counting). Forgetful worlds are not real histories: they set
the values of the tiles now in the crates, the opponent's hand, and both bags' compositions (drawn counts
minus the held attributed tiles, the rest drawn at random from what is left), and clear the knowledge
flags (heuristic only) as described below.

What a k0 world still knows beyond the status: nothing about values or about who knows what. Every
value now in a crate is redrawn (uniformly; crates with 0 notches keep the a >= b rule, which the status
implies), the opponent's hand from a full bag, both bag compositions at random with the right sizes, and
the knowledge flags used only by the heuristic are cleared (the player's for crates the view does not
pin, the opponent's for crates whose dispatcher the view does not hold). The clone keeps public past
structure (who dispatched, past exchanges), but a k0 world uses none of it. So the measured memory
dependence is not a lower bound on this account.

Public schedule of use (``next_use``): a crate's facts are needed when it reaches the Yard; the item of a
fact is its exchange component (crates linked by exchanges, which can resolve each other) and its next
use is the earliest Yard intake (on the unaided clock, updated on hauls) of a live crate in it; facts of
components with no live crate are needed last.

Action ids: 0-5 walk -3,-2,-1,+1,+2,+3; 6-11 dispatch hand pair (sorted hand positions (0,1),(0,2),
(0,3),(1,2),(1,3),(2,3)); 12-14 haul crate k here; 15-17 inspect crate k here; 18-20 exchange pair
(0,1),(0,2),(1,2) of crates here; 21-24 exchange slots aa, ab, ba, bb (second decision); 25-27 seal Yard
crate k. Chance: draw (value index 0-4, by bag counts); customs (2 x crate index + slot, uniform).
"""

from __future__ import annotations

import heapq
import math
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
VALS = (-3, -1, 1, 2, 4)
NV = 5
FULLM = 31
POSM = 0b11100
NEGM = 0b00011
WALK, DISP, HAUL, INSP, XPAIR, XSLOT, SEAL = 0, 6, 12, 15, 18, 21, 25
NACT = 28
DELTAS = (-3, -2, -1, 1, 2, 3)
PAIRS4 = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
PAIRS3 = ((0, 1), (0, 2), (1, 2))
KOMI = 1.5
BIG = 10 ** 9
AB = "ab"
LEAF_CAP = 256
NODE_CAP = 20000
# Qwen2.5 tokens per fact in the aids text (measured per kind; their sum is within ~1% of the
# tokenized aids text at load 1)
COST = {"D": 8.0, "V": 7.0, "E": 8.0, "S": 9.0, "X": 5.0, "G": 3.0, "O": 6.0, "I": 7.0}
STATS = {"worlds": 0, "restarts": 0, "fallback": 0, "bigcomp": 0}
SIR_M = 8                 # proposals per world when the bag coupling matters
ESS_FLAT = 0.98           # pilot effective-sample-size share above which one proposal is used

BITS = tuple(tuple(i for i in range(NV) if (m >> i) & 1) for m in range(32))
# PAIRW[A][B]: [(x, y, f)] with x in A, y in B, x >= y, f = 2 if x > y else 1 (max/min of two draws)
PAIRW = tuple(tuple(tuple((x, y, 2 if x > y else 1) for x in BITS[A] for y in BITS[B] if x >= y)
                    for B in range(32)) for A in range(32))


def fmt(vi):
    v = VALS[vi]
    return f"+{v}" if v > 0 else str(v)


def canon_pairs(hand):
    """[(pair index, i, j)] of the distinct value pairs of a sorted hand (first occurrence)."""
    n = len(hand)
    out, seen = [], set()
    for k, (i, j) in enumerate(PAIRS4):
        if j < n:
            key = (hand[i], hand[j])
            if key not in seen:
                seen.add(key)
                out.append((k, i, j))
    return out


def canon_id(hand, x, y):
    for k, i, j in canon_pairs(hand):
        if hand[i] == x and hand[j] == y:
            return k
    raise ValueError("pair not in hand")


# ------------------------------------------------------------------ sampler helpers
def _zpair(A, B, r):
    """Weight of a pair unit (domains A, B) given remaining counts r (None = unknown bag)."""
    z = 0
    if r is None:
        for x, y, f in PAIRW[A][B]:
            z += f
        return z
    for x, y, f in PAIRW[A][B]:
        z += f * r[x] * (r[y] - (x == y))
    return z


def _zsingle(A, r):
    if r is None:
        return len(BITS[A])
    return sum(r[x] for x in BITS[A])


def _draw_pair(A, B, r, rng):
    ws, xs = [], []
    if r is None:
        for x, y, f in PAIRW[A][B]:
            ws.append(f)
            xs.append((x, y))
    else:
        for x, y, f in PAIRW[A][B]:
            w = f * r[x] * (r[y] - (x == y))
            if w > 0:
                ws.append(w)
                xs.append((x, y))
    if not ws:
        return None
    x, y = rng.choices(xs, ws)[0]
    if r is not None:
        r[x] -= 1
        r[y] -= 1
    return x, y, sum(ws)


def _draw_single(A, r, rng):
    if r is None:
        return rng.choice(BITS[A])
    xs = [x for x in BITS[A] if r[x] > 0]
    if not xs:
        return None
    x = rng.choices(xs, [r[x] for x in xs])[0]
    r[x] -= 1
    return x


def _draw_urn(r, n, rng):
    """n draws without replacement from counts r (in place); returns the values."""
    out = []
    for _ in range(n):
        tot = sum(r)
        if tot <= 0:
            break
        u = rng.randrange(tot)
        for x in range(NV):
            if u < r[x]:
                break
            u -= r[x]
        r[x] -= 1
        out.append(x)
    return out


class View:
    """What a player holds under a memory condition, prepared for fast world drawing."""

    __slots__ = ("mask", "cons", "full", "p", "static", "sh", "slive", "r0", "comps", "free", "nattr", "kmask", "M", "omask",
                 "pubmask")

    def __init__(self):
        self.cons = frozenset()


class BondedState(LongState):
    _MUT = ("pos", "score", "warr", "kn", "loc", "notch", "seal", "slots", "tval", "owner", "eta", "dead",
            "xch", "cq")
    _NEST = ("hand", "bag")
    _LOGS = ("F", "exl")
    _LOGS2 = ("seen", "sstart", "hev")
    TOK_RATIO = 1.0

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        self.S, self.T, self.K = g.S, g.T, g.K
        self.R = g.S // 3
        self.turn = 1
        self.actor = 0
        self.phase = 0
        self.xp = None
        self.over = False
        self.clock = g.S
        self.pos = [1, 1]
        self.score = [0, 0]
        self.warr = [g.W, g.W]
        self.kn = [0, 0]
        self.pub = 0
        self.loc, self.notch, self.seal, self.slots, self.tval = [], [], [], [], []
        self.owner, self.eta, self.dead, self.xch = [], [], [], []
        self.hand = [[], []]
        self.bag = [[g.K] * NV, [g.K] * NV]
        self.stn = ((),) * (g.S + 2)
        self.F = Log()
        self.exl = Log()
        self.seen = [Log(), Log()]
        self.sstart = [Log(), Log()]
        self.hev = [Log(), Log()]
        self.seq = 0
        self.cust = ()
        self.pend = ()
        self.cq = []
        self._begin_turn()

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.over:
            return pyspiel.PlayerId.TERMINAL
        return self.actor

    def _region(self, inner):
        st = self.stn
        out = []
        for j in (range(1, self.R + 1) if inner else range(self.R + 1, self.S + 1)):
            out.extend(st[j])
        return out

    def _chance(self):
        t = self.cq[0]
        if t[0] == "dr":
            b = self.bag[t[1]]
            n = sum(b)
            return [(i, c / n) for i, c in enumerate(b) if c]
        n = 2 * len(self._region(t[0] == "ci"))
        return [(o, 1.0 / n) for o in range(n)]

    def _visible(self, actor, action):
        if actor == CHANCE:
            t = self.cq[0]
            if t[0] == "dr":
                return (t[1] == 0, t[1] == 1)
            return (True, True)
        if self.phase == 1 or DISP <= action < HAUL:
            return (actor == 0, actor == 1)
        return (True, True)

    def _late(self):
        return self.turn >= self.T - 1

    def _legal(self, p):
        if self.phase == 1:
            return [XSLOT, XSLOT + 1, XSLOT + 2, XSLOT + 3]
        S = self.S
        x = self.pos[p]
        acts = [WALK + i for i, d in enumerate(DELTAS) if 1 <= x + d <= S + 1]
        h = self.hand[p]
        if len(h) >= 2 and len(self.stn[1]) < 3 and (x == 1 or not self.C.DISPATCH_AT_1):
            acts += [DISP + k for k, _, _ in canon_pairs(h)]
        here = self.stn[x]
        if x <= S:
            room = x == S or len(self.stn[x + 1]) < 3
            if room:
                acts += [HAUL + k for k in range(len(here))]
            if self.warr[p] > 0:
                acts += [INSP + k for k in range(len(here))]
        if not self._late():
            n = self.notch
            acts += [XPAIR + k for k, (i, j) in enumerate(PAIRS3)
                     if j < len(here) and n[here[i]] < 2 and n[here[j]] < 2]
            if x == S + 1:
                acts += [SEAL + k for k, c in enumerate(here) if self.seal[c] < 0]
        return acts

    # ------------------------------------------------------------ bookkeeping
    def _nseq(self):
        self.seq += 1
        return self.seq

    def _fact(self, viewers, entry):
        fid = len(self.F)
        self.F.append(entry)
        for x in viewers:
            self.seen[x].append((len(self._obs[x]), fid))
        return fid

    def _set_stn(self, j, crates):
        st = list(self.stn)
        st[j] = tuple(crates)
        self.stn = tuple(st)

    def _eta(self, j, t):
        """Turn of the Yard intake of a crate at station j seen at turn t (unaided clock)."""
        S = self.S
        if j > S:
            return t
        t1 = t + ((S - j) - (t - 1)) % S
        return t1 + (S - 1) * (S - j)

    def _cval(self, c):
        return VALS[self.tval[self.slots[2 * c]]] + VALS[self.tval[self.slots[2 * c + 1]]]

    def _where(self, j):
        return "the Yard" if j > self.S else f"station {j}"

    def _render(self, d):
        k = d[0]
        if k == "dr":
            return "You draw " + ", ".join(fmt(v) for v in d[2]) + "."
        if k == "V":
            return f"You packed crate {d[1]}: a {fmt(d[2])}, b {fmt(d[3])}."
        if k == "S":
            return f"You swap {d[2]}{AB[d[3]]} with {d[4]}{AB[d[5]]}."
        return f"You see crate {d[1]}: a {fmt(d[2])}, b {fmt(d[3])}."

    # ------------------------------------------------------------ dynamics
    def _begin_turn(self):
        a = self.actor
        for x in (0, 1):
            self.sstart[x].append(len(self._obs[x]))
        n = min(4 - len(self.hand[a]), sum(self.bag[a]))
        self.cq += [("dr", a)] * n

    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p = actor
        S = self.S
        tag = f"T{self.turn} P{p}"
        hi = len(self._hist)
        if self.phase == 1:
            c1, c2, e = self.xp
            s1, s2 = (a - XSLOT) >> 1, (a - XSLOT) & 1
            sl = self.slots
            i1, i2 = 2 * c1 + s1, 2 * c2 + s2
            sl[i1], sl[i2] = sl[i2], sl[i1]
            self.xch[e] = a - XSLOT
            self._nseq()
            self._fact((p,), ("S", e, self.seq))
            d = ("S", e, c1, s1, c2, s2, hi)
            self.emit(p, self._render(d), d)
            self.phase = 0
            self.xp = None
            return self._end_act()
        x = self.pos[p]
        if a < DISP:
            y = x + DELTAS[a - WALK]
            self.pos[p] = y
            self.emit(None, f"{tag} walks to {self._where(y)}.")
        elif a < HAUL:
            i, j = PAIRS4[a - DISP]
            h = self.hand[p]
            va, vb = h[i], h[j]
            del h[j]
            del h[i]
            c = len(self.loc)
            self.loc.append(1)
            self.notch.append(0)
            self.seal.append(-1)
            self.slots += [2 * c, 2 * c + 1]
            self.tval += [va, vb]
            self.owner.append(p)
            self.eta.append(self._eta(1, self.turn))
            self.dead.append(BIG)
            self._set_stn(1, self.stn[1] + (c,))
            self.kn[p] |= 1 << c
            self.hev[p].append(("d", c, hi))
            seq = self._nseq()
            self._fact((0, 1), ("D", c, p, seq))
            self.emit(None, f"{tag} dispatches crate {c}.")
            self._fact((p,), ("V", c, va, vb, seq))
            d = ("V", c, va, vb)
            self.emit(p, self._render(d), d)
        elif a < INSP:
            c = self.stn[x][a - HAUL]
            if x == S:
                self._flush()
            self._set_stn(x, tuple(z for z in self.stn[x] if z != c))
            self._set_stn(x + 1, tuple(sorted(self.stn[x + 1] + (c,))))
            self.loc[c] = x + 1
            self.eta[c] = self._eta(x + 1, self.turn)
            self.emit(None, f"{tag} hauls crate {c} to {self._where(x + 1)}.")
        elif a < XPAIR:
            c = self.stn[x][a - INSP]
            self.warr[p] -= 1
            self.kn[p] |= 1 << c
            seq = self._nseq()
            va, vb = self.tval[self.slots[2 * c]], self.tval[self.slots[2 * c + 1]]
            self.emit(None, f"{tag} inspects crate {c}.")
            self._fact((p,), ("I", c, va, vb, seq))
            d = ("I", c, va, vb, seq)
            self.emit(p, self._render(d), d)
        elif a < XSLOT:
            i, j = PAIRS3[a - XPAIR]
            c1, c2 = self.stn[x][i], self.stn[x][j]
            e = len(self.xch)
            self.xch.append(-1)
            self.notch[c1] += 1
            self.notch[c2] += 1
            b = (1 << c1) | (1 << c2)
            o = 1 - p
            self.kn[o] &= ~b
            if self.kn[p] & b != b:
                self.kn[p] &= ~b
            self.pub &= ~((3 << (2 * c1)) | (3 << (2 * c2)))
            seq = self._nseq()
            self.exl.append((c1, c2, p, seq))
            self._fact((0, 1), ("E", e, seq))
            self.emit(None, f"{tag} exchanges crates {c1} and {c2}.")
            self.xp = (c1, c2, e)
            self.phase = 1
            return
        else:
            c = self.stn[x][a - SEAL]
            self.seal[c] = p
            self.emit(None, f"{tag} seals crate {c}.")
        self._end_act()

    def _end_act(self):
        if self._region(True):
            self.cq.append(("ci",))
        if self._region(False):
            self.cq.append(("co",))
        if not self.cq:
            self._clock_step()

    def _do_chance(self, a):
        t = self.cq.pop(0)
        hi = len(self._hist)
        if t[0] == "dr":
            p = t[1]
            self.bag[p][a] -= 1
            h = self.hand[p]
            h.append(a)
            h.sort(reverse=True)
            self.hev[p].append(("r", hi))
            self.pend += ((hi, a),)
            if not (self.cq and self.cq[0][0] == "dr"):
                d = ("dr", tuple(z for z, _ in self.pend), tuple(v for _, v in self.pend))
                self.emit(p, self._render(d), d)
                self.pend = ()
            return
        inner = t[0] == "ci"
        crates = self._region(inner)
        c, s = crates[a >> 1], a & 1
        self.cust += ((inner, c, s, self.tval[self.slots[2 * c + s]]),)
        if not self.cq:
            self._emit_customs()
            self._clock_step()

    def _emit_customs(self):
        parts = []
        for inner, c, s, v in self.cust:
            seq = self._nseq()
            if inner:
                self._fact((0, 1), ("X", c, s, v, seq))
                self.pub |= 1 << (2 * c + s)
                parts.append(f"crate {c}{AB[s]} at station {self.loc[c]} = {fmt(v)}")
            else:
                sg = 1 if VALS[v] > 0 else 0
                self._fact((0, 1), ("G", c, s, sg, seq))
                parts.append(f"crate {c}{AB[s]} at station {self.loc[c]} {'positive' if sg else 'negative'}")
        self.emit(None, "Customs: " + "; ".join(parts) + ".")
        self.cust = ()

    def _flush(self, final=False):
        Y = self.S + 1
        yard = self.stn[Y]
        if not yard:
            return
        parts = []
        for c in yard:
            va, vb = self.tval[self.slots[2 * c]], self.tval[self.slots[2 * c + 1]]
            tot = VALS[va] + VALS[vb]
            s = self.seal[c]
            if s >= 0:
                self.score[s] += tot
            seq = self._nseq()
            self._fact((0, 1), ("O", c, va, vb, seq))
            self.loc[c] = 0
            self.dead[c] = self.turn
            parts.append(f"crate {c} {fmt(va)} {fmt(vb)} " +
                         (f"sealed by P{s}, P{s} scores {tot:+d}" if s >= 0 else "unsealed"))
        self._set_stn(Y, ())
        self.emit(None, ("Final flush: " if final else f"T{self.turn} Yard opens: ") + "; ".join(parts) + ".")

    def _clock_step(self):
        S = self.S
        j = self.clock
        here = self.stn[j]
        if here:
            if j == S:
                self._flush()
                mv = here
            else:
                room = 3 - len(self.stn[j + 1])
                mv = here[:max(0, room)]
            if mv:
                self._set_stn(j, here[len(mv):])
                self._set_stn(j + 1, tuple(sorted(self.stn[j + 1] + mv)))
                for c in mv:
                    self.loc[c] = j + 1
        self.clock = S if j == 1 else j - 1
        self.turn += 1
        if self.turn > self.T:
            self._flush(final=True)
            self.over = True
            return
        self.actor = (self.turn - 1) % 2
        self._begin_turn()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        a, b = self.score[0], self.score[1] + KOMI
        return [1.0, -1.0] if a > b else [-1.0, 1.0]

    def heuristic(self, player):
        o = 1 - player
        d = self.score[player] - self.score[o] + (KOMI if player == 1 else -KOMI)
        if self.over:
            return d
        S = self.S
        tv, sl, st = self.tval, self.slots, self.stn
        Y = S + 1
        pp, po = self.pos[player], self.pos[o]
        atp, ato = pp == Y, po == Y
        late = self.turn >= self.T - 1
        for c in st[Y]:
            v = VALS[tv[sl[2 * c]]] + VALS[tv[sl[2 * c + 1]]]
            s = self.seal[c]
            if s == player:
                d += 0.95 * v
            elif s == o:
                d -= 0.95 * v
            elif v > 0 and not late:
                if atp and not ato:
                    d += 0.6 * v
                elif ato and not atp:
                    d -= 0.6 * v
                elif atp:
                    d += 0.25 * v if self.actor == player else -0.25 * v
        nxt = st[S]
        if nxt and self.turn < self.T - 2:
            g = 0
            for c in nxt:
                v = VALS[tv[sl[2 * c]]] + VALS[tv[sl[2 * c + 1]]]
                if v > 0:
                    g += v
            if g:
                np_ = 1.0 if atp else (0.5 if pp >= S - 2 else 0.0)
                no_ = 1.0 if ato else (0.5 if po >= S - 2 else 0.0)
                d += 0.3 * g * (np_ - no_)
        kp, ko, pub = self.kn[player], self.kn[o], self.pub
        if kp != ko:
            for j in range(1, Y + 1):
                for c in st[j]:
                    b = 1 << c
                    a1, a2 = kp & b, ko & b
                    if (a1 == 0) != (a2 == 0) and (pub >> (2 * c)) & 3 != 3:
                        v = VALS[tv[sl[2 * c]]] + VALS[tv[sl[2 * c + 1]]]
                        d += (0.2 if a1 else -0.2) * (v if v > 0 else -v)
        return d

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        S = self.S
        if self.phase == 1 and a >= XSLOT:
            c1, c2, _ = self.xp
            q = a - XSLOT
            return f"Exchange slots: swap {c1}{AB[q >> 1]} with {c2}{AB[q & 1]}"
        x = self.pos[player]
        here = self.stn[x] if 1 <= x <= S + 1 else ()
        if a < DISP:
            return f"Walk to {self._where(x + DELTAS[a])}"
        if a < HAUL:
            i, j = PAIRS4[a - DISP]
            h = self.hand[player]
            if j < len(h):
                return f"Dispatch {fmt(h[i])} and {fmt(h[j])} as crate {len(self.loc)}"
            return "Dispatch"
        if a < INSP:
            k = a - HAUL
            c = here[k] if k < len(here) else "?"
            return f"Haul crate {c} to {self._where(x + 1)}" + (" (the Yard opens first)" if x == S else "")
        if a < XPAIR:
            k = a - INSP
            return f"Inspect crate {here[k] if k < len(here) else '?'} (uses a warrant)"
        if a < XSLOT:
            i, j = PAIRS3[a - XPAIR]
            if j < len(here):
                return f"Exchange crates {here[i]} and {here[j]} (choose slots next)"
            return "Exchange"
        if a < SEAL:
            return f"Exchange slots {a - XSLOT}"
        k = a - SEAL
        return f"Seal crate {here[k] if k < len(here) else '?'}"

    def _crate_desc(self, c, player):
        s = f"{c}"
        n = self.notch[c]
        if n:
            s += "'" * n
        if self.seal[c] >= 0:
            s += " (sealed by you)" if self.seal[c] == player else " (sealed by opponent)"
        return s

    def status_text(self, player):
        S = self.S
        o = 1 - player
        komi = " (+1.5 komi)" if player == 1 else ""
        okomi = " (+1.5 komi)" if o == 1 else ""
        if self.over:
            return (f"Game over. You are Player {player}. Score: you {self.score[player]}{komi}, "
                    f"opponent {self.score[o]}{okomi}.")
        L = [f"You are Player {player}. Turn {self.turn} of {self.T} (Player {self.actor} to move). "
             f"Clock hand at station {self.clock}."]
        L.append(f"Couriers: you at {self._where(self.pos[player])}, opponent at {self._where(self.pos[o])}.")
        L.append(f"Score: you {self.score[player]}{komi}, opponent {self.score[o]}{okomi}. Warrants: you "
                 f"{self.warr[player]}, opponent {self.warr[o]}. Bags: you {sum(self.bag[player])}, opponent "
                 f"{sum(self.bag[o])} tiles; opponent hand {len(self.hand[o])} tiles.")
        L.append("Your hand: " + (", ".join(fmt(v) for v in self.hand[player]) or "empty") + ".")
        road = [f"{j}: " + ", ".join(self._crate_desc(c, player) for c in self.stn[j])
                for j in range(1, S + 1) if self.stn[j]]
        L.append("Road (station: crates; ' = notch): " + ("; ".join(road) or "empty") + ".")
        L.append("Yard: " + (", ".join(self._crate_desc(c, player) for c in self.stn[S + 1]) or "empty") + ".")
        if self._late():
            L.append("Last two turns: no exchanges or seals.")
        if self.phase == 1:
            c1, c2, _ = self.xp
            if self.actor == player:
                L.append(f"Your exchange of crates {c1} and {c2}: choose the two slots to swap.")
            else:
                L.append(f"Opponent is choosing slots for its exchange of crates {c1} and {c2}.")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        """The complete fact summary, per crate (live crates by expected Yard intake first)."""
        F = self.F
        per = {}
        for _, fid in self.seen[player]:
            e = F[fid]
            k = e[0]
            if k in ("E", "S"):
                c1, c2, actor, _ = self.exl[e[1]]
                if k == "E":
                    per.setdefault(c1, []).append((e[2], f"exch {c2} by P{actor}"))
                    per.setdefault(c2, []).append((e[2], f"exch {c1} by P{actor}"))
                else:
                    q = self.xch[e[1]]
                    per.setdefault(c1, []).append((e[2], f"you swapped {c1}{AB[q >> 1]}<->{c2}{AB[q & 1]}"))
                continue
            c = e[1]
            if k == "D":
                txt = f"by P{e[2]}"
            elif k == "V":
                txt = f"packed a{fmt(e[2])} b{fmt(e[3])}"
            elif k == "X":
                txt = f"{AB[e[2]]}={fmt(e[3])}"
            elif k == "G":
                txt = f"{AB[e[2]]}{'+' if e[3] else '-'}"
            elif k == "O":
                txt = f"opened {fmt(e[2])} {fmt(e[3])}"
            else:
                txt = f"seen a{fmt(e[2])} b{fmt(e[3])}"
            per.setdefault(c, []).append((e[-1], txt))
        order = sorted(per, key=lambda c: (self.loc[c] == 0, self.eta[c], c))
        rows = []
        for c in order:
            evs = sorted(per[c])
            rows.append(f"{c}: " + ", ".join(t for _, t in evs))
        return "Remembered facts by crate (in time order): " + (" | ".join(rows) or "none") + "."

    # ------------------------------------------------------------ memory views
    def fact_cost(self, fid):
        return COST[self.F[fid][0]]

    def _comp_of(self):
        """crate -> tuple of crates linked to it by (applied) exchanges."""
        par = list(range(len(self.loc)))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for e, (c1, c2, _, _) in enumerate(self.exl):
            if self.xch[e] >= 0:
                par[find(c1)] = find(c2)
        groups = {}
        for c in range(len(par)):
            groups.setdefault(find(c), []).append(c)
        out = {}
        for g in groups.values():
            t = tuple(g)
            for c in g:
                out[c] = t
        return out

    def _fact_crate(self, e):
        if e[0] in ("E", "S"):
            return self.exl[e[1]][0]
        return e[1]

    def facts(self, p):
        F = self.F
        comp = self._comp_of()
        out = []
        for li, fid in self.seen[p]:
            e = F[fid]
            out.append((li, fid, COST[e[0]], comp.get(self._fact_crate(e), ())))
        return out

    def known_all(self, p):
        return self._mask(fid for _, fid in self.seen[p])

    @staticmethod
    def _mask(fids):
        fids = list(fids)
        if not fids:
            return 0
        ba = bytearray((max(fids) >> 3) + 1)
        for f in fids:
            ba[f >> 3] |= 1 << (f & 7)
        return int.from_bytes(bytes(ba), "little")

    def starts(self, p):
        return self.sstart[p].tolist()

    def next_use(self, item, t):
        best = BIG
        tt = t + 1                      # schedule step t = turn t + 1
        for c in item:
            if self.dead[c] > tt:
                u = max(self.eta[c], tt)
                if u < best:
                    best = u
        return best

    def summary_size(self, p):
        return sum(COST[self.F[fid][0]] for _, fid in self.seen[p])

    def summary_facts(self, p, budget):
        """Streaming Belady summary (longbase's rule) with the bookkeeping a perfect summariser would do.
        Item of a fact = its exchange component as known at that time (crates linked by exchanges seen
        so far, which can resolve each other); its next use = the earliest expected Yard intake of a
        live crate in it (max with now), or never once no crate of the component is alive. Keys change
        only when components merge (an exchange) or a crate is opened; then that component's held facts
        are re-keyed (overdue facts keep the key of the turn they were keyed, a negligible difference).
        A check on a slot whose current value a held fact already pins (no exchange since) is skipped."""
        seen = self.seen[p]
        if self.summary_size(p) <= budget:
            return {fid for _, fid in seen}
        F, exl, eta, dead = self.F, self.exl, self.eta, self.dead
        par, members, hf = {}, {}, {}
        held, ver = {}, {}
        heap, deadpool = [], []
        total = 0.0
        pinned = set()
        t_of = self._clock(p)

        def find(c):
            if c not in par:
                par[c] = c
                members[c] = [c]
                hf[c] = set()
                return c
            while par[c] != c:
                par[c] = par[par[c]]
                c = par[c]
            return c

        def push(root, tt, fids):
            live = [eta[c] for c in members[root] if dead[c] > tt]
            for f in fids:
                ver[f] = ver.get(f, 0) + 1
                li = held[f][1]
                if live:
                    heapq.heappush(heap, (-max(min(live), tt), li, f, ver[f]))
                else:
                    heapq.heappush(deadpool, (li, f, ver[f]))

        for li, fid in seen:
            e = F[fid]
            k = e[0]
            tt = t_of(li) + 1
            if k in ("E", "S"):
                c1, c2 = exl[e[1]][:2]
                for z in ((c1, 0), (c1, 1), (c2, 0), (c2, 1)):
                    pinned.discard(z)
                r1, r2 = find(c1), find(c2)
                if r1 != r2:
                    par[r1] = r2
                    members[r2] += members.pop(r1)
                    hf[r2] |= hf.pop(r1)
                    push(r2, tt, list(hf[r2]))
                c = c1
            else:
                c = e[1]
                if k in ("X", "G"):
                    if (c, e[2]) in pinned:
                        continue
                    if k == "X":
                        pinned.add((c, e[2]))
                elif k in ("V", "O", "I"):
                    pinned.add((c, 0))
                    pinned.add((c, 1))
            root = find(c)
            cost = COST[k]
            held[fid] = (cost, li, root)
            hf[root].add(fid)
            total += cost
            push(root, tt, [fid] if k != "O" else list(hf[root]))
            while total > budget:
                if deadpool:
                    _, f, v = heapq.heappop(deadpool)
                elif heap:
                    _, _, f, v = heapq.heappop(heap)
                else:
                    break
                if f in held and ver[f] == v:
                    total -= held[f][0]
                    hf[find(held.pop(f)[2])].discard(f)
        return set(held)

    def memory_view(self, p, mode):
        if mode is None:
            fids = [fid for _, fid in self.seen[p]]
        elif mode[0] == "s":
            fids = self.summary_facts(p, mode[1])
        else:
            cut = self._window_cut(p, mode)
            fids = [fid for li, fid in self.seen[p] if li >= cut]
        return self._build_view(p, set(fids), mode is None)

    def _build_view(self, p, held, full):
        F = self.F
        ncr = len(self.loc)
        v = View()
        v.mask = self._mask(held)
        v.full = full
        v.p = p
        attr = [2] * ncr                    # bag of the packed tiles: 0 / 1, or 2 = unknown
        exh = set()
        known = {}
        cev = {}                            # crate -> [(seq, kind, data)]
        for fid in held:
            e = F[fid]
            k = e[0]
            if k == "D":
                attr[e[1]] = e[2]
            elif k == "V":
                attr[e[1]] = p
                cev.setdefault(e[1], []).append((e[4], "P", (e[1], 1 << e[2], 1 << e[3])))
            elif k == "E":
                exh.add(e[1])
            elif k == "S":
                exh.add(e[1])
                known[e[1]] = self.xch[e[1]]
            elif k == "X":
                cev.setdefault(e[1], []).append((e[4], "X", (e[1], e[2], 1 << e[3])))
            elif k == "G":
                cev.setdefault(e[1], []).append((e[4], "X", (e[1], e[2], POSM if e[3] else NEGM)))
            else:                            # O, I
                cev.setdefault(e[1], []).append((e[4], "P", (e[1], 1 << e[2], 1 << e[3])))
        # exchanges: held ones link crates, others break them (fresh tiles of unknown origin)
        par = list(range(ncr))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for e, (c1, c2, actor, seq) in enumerate(self.exl):
            q = self.xch[e]
            if q < 0:
                continue                     # pending (slots not chosen yet)
            if e in exh:
                par[find(c1)] = find(c2)
                cev.setdefault(c1, []).append((seq, "E", (e, c1, c2, known.get(e))))
            else:
                cev.setdefault(c1, []).append((seq, "B", c1))
                cev.setdefault(c2, []).append((seq, "B", c2))
        groups = {}
        for c in range(ncr):
            groups.setdefault(find(c), []).append(c)
        live = [self.loc[c] > 0 for c in range(ncr)]
        r0 = [[self.K] * NV, [self.K] * NV]
        for x in self.hand[p]:
            r0[p][x] -= 1
        nattr = [0, 0]
        nattr[p] = len(self.hand[p])
        static, sh, slive = {}, {}, {}
        comps, free = [], []
        kmask = pubmask = 0
        for g in groups.values():
            for c in g:
                if attr[c] < 2:
                    nattr[attr[c]] += 2
            evs = []
            for c in g:
                evs.extend(cev.get(c, ()))
            if not evs:                      # untouched crate: a free pair (if it matters)
                c = g[0]
                if attr[c] < 2 or live[c]:
                    free.append((2 * c, 2 * c + 1, attr[c]))
                continue
            evs.sort(key=lambda z: z[0])
            leaves = _enum(g, evs)
            if leaves is None:               # too many unknown choices: documented fallback
                STATS["bigcomp"] += 1
                ev2 = []
                for z in evs:
                    if z[1] == "E" and z[2][3] is None:
                        e, c1, c2, _ = z[2]
                        if full:
                            ev2.append((z[0], "E", (e, c1, c2, self.xch[e])))
                        else:
                            ev2 += [(z[0], "B", c1), (z[0], "B", c2)]
                    else:
                        ev2.append(z)
                leaves = _enum(g, ev2, fallback=True) or [((), {}, _smap0(g))]
            anylive = any(live[c] for c in g)
            lv = []
            for h, dom, smap in leaves:
                lt = {smap[(c, s)] for c in g if live[c] for s in (0, 1)}
                units = []
                for c in g:
                    ta, tb = 2 * c, 2 * c + 1
                    A, B = dom.get(ta, FULLM), dom.get(tb, FULLM)
                    if attr[c] < 2 or A != FULLM or B != FULLM or ta in lt or tb in lt:
                        units.append(("p", ta, tb, A, B, attr[c]))
                for t in sorted(set(dom) | lt):
                    if t < 0:
                        units.append(("s", t, dom.get(t, FULLM), 2))
                units.sort(key=_ukey)
                livemap = [((c, s), smap[(c, s)]) for c in g if live[c] for s in (0, 1)]
                lv.append((h, units, livemap, dom))
            if len(lv) == 1 and all(_ukey(u) == 1 for u in lv[0][1]):
                h, units, livemap, _ = lv[0]
                for u in units:
                    if u[0] == "p":
                        x, y = PAIRW[u[3]][u[4]][0][:2]
                        static[u[1]], static[u[2]] = x, y
                        if u[5] < 2:
                            r0[u[5]][x] -= 1
                            r0[u[5]][y] -= 1
                    else:
                        static[u[1]] = BITS[u[2]][0]
                for (c, s), t in livemap:
                    slive[(c, s)] = static[t]
                    pubmask |= 1 << (2 * c + s)
                for c in g:
                    if live[c]:
                        kmask |= 1 << c
                sh.update(h)
                continue
            if anylive:                      # live slots pinned in every leaf
                for c in g:
                    if not live[c]:
                        continue
                    both = True
                    for s in (0, 1):
                        m = 0
                        for h, units, livemap, dom in lv:
                            m |= dom.get(dict(livemap)[(c, s)], FULLM)
                        if len(BITS[m]) == 1:
                            pubmask |= 1 << (2 * c + s)
                        else:
                            both = False
                    if both:
                        kmask |= 1 << c
            ncon = len(lv) * 100 + sum(_ukey(u) for u in lv[0][1])
            comps.append((ncon, [(h, units, livemap) for h, units, livemap, _ in lv]))
        comps.sort(key=lambda z: z[0])
        v.static, v.sh, v.slive, v.r0 = static, sh, slive, r0
        v.comps = [u for _, u in comps]
        v.free, v.nattr, v.kmask, v.pubmask = free, nattr, kmask, pubmask
        v.M = None
        v.omask = sum(1 << c for c in range(ncr) if attr[c] == 1 - p)
        return v

    # ------------------------------------------------------------ determinization
    def _sample(self, view, rng):
        """One sequential draw: (tile values, hidden choices, live slot values, remaining bags, log
        importance weight). The weight is target / proposal up to a constant: the product of the
        normalisers used at every step (leaf choice and each constrained unit); free tiles and the hand
        are exact draws from what is left and contribute a constant."""
        for attempt in range(40):
            r = [view.r0[0][:], view.r0[1][:]]
            vals = dict(view.static)
            hch = dict(view.sh)
            livev = dict(view.slive)
            ok = True
            logw = 0.0
            comps = view.comps
            if attempt:
                comps = comps[:]
                rng.shuffle(comps)
            for leaves in comps:
                if len(leaves) == 1:
                    h, units, livemap = leaves[0]
                else:
                    ws = []
                    for h, units, livemap in leaves:
                        w = 1
                        for u in units:
                            if u[0] == "p":
                                w *= _zpair(u[3], u[4], r[u[5]] if u[5] < 2 else None)
                            else:
                                w *= _zsingle(u[2], None)
                            if not w:
                                break
                        ws.append(w)
                    tot = sum(ws)
                    if not tot:
                        ok = False
                        break
                    i = rng.choices(range(len(leaves)), ws)[0]
                    h, units, livemap = leaves[i]
                    logw += math.log(tot / ws[i])
                for u in units:
                    if u[0] == "p":
                        xy = _draw_pair(u[3], u[4], r[u[5]] if u[5] < 2 else None, rng)
                        if xy is None:
                            ok = False
                            break
                        vals[u[1]], vals[u[2]], z = xy
                        logw += math.log(z)
                    else:
                        vals[u[1]] = _draw_single(u[2], None, rng)
                        logw += math.log(len(BITS[u[2]]))
                if not ok:
                    break
                hch.update(h)
                for key, t in livemap:
                    livev[key] = vals[t]
            if not ok:
                STATS["restarts"] += 1
                continue
            for ta, tb, u in view.free:
                if u < 2:
                    xs = _draw_urn(r[u], 2, rng)
                    if len(xs) < 2:
                        ok = False
                        break
                    x, y = max(xs), min(xs)
                else:
                    x, y, _ = _draw_pair(FULLM, FULLM, None, rng)
                vals[ta], vals[tb] = x, y
                c = ta >> 1
                if self.loc[c] > 0 and (c, 0) not in livev:
                    livev[(c, 0)], livev[(c, 1)] = x, y
            if not ok:
                STATS["restarts"] += 1
                continue
            return vals, hch, livev, r, logw
        STATS["fallback"] += 1
        return None

    def _draw(self, view, rng):
        """A draw for one world: sampling-importance-resampling with M proposals (M chosen per view by
        a pilot of 8: M = 1 if the importance weights are flat, i.e. the bags are far from exhausted,
        else SIR_M)."""
        if view.M is None:
            pilot = [x for x in (self._sample(view, rng) for _ in range(8)) if x is not None]
            if not pilot:
                view.M = 1
                return None
            lw = [x[4] for x in pilot]
            mx = max(lw)
            ws = [math.exp(v - mx) for v in lw]
            ess = sum(ws) ** 2 / sum(w * w for w in ws)
            view.M = 1 if ess >= ESS_FLAT * len(ws) else SIR_M
            return rng.choices(pilot, ws)[0]
        if view.M == 1:
            return self._sample(view, rng)
        props = [x for x in (self._sample(view, rng) for _ in range(view.M)) if x is not None]
        if not props:
            return None
        mx = max(x[4] for x in props)
        return rng.choices(props, [math.exp(x[4] - mx) for x in props])[0]

    def world(self, player, rng, view):
        STATS["worlds"] += 1
        o = 1 - player
        res = self._draw(view, rng)
        w = self.clone()
        if res is None:                      # no consistent draw found: keep the true values
            return w
        vals, hch, livev, r, _ = res
        ho = _draw_urn(r[o], len(self.hand[o]), rng)
        if len(ho) < len(self.hand[o]):
            ho += [rng.randrange(NV) for _ in range(len(self.hand[o]) - len(ho))]
        ho.sort(reverse=True)
        w.hand[o] = ho
        if view.full:
            self._full_world(w, player, vals, hch, r, rng)
            return w
        # forgetful: values of the tiles now in the crates, hand, bags
        tv = w.tval
        sl = self.slots
        for (c, s), x in livev.items():
            tv[sl[2 * c + s]] = x
        for q in (0, 1):
            drawn = NV * self.K - sum(self.bag[q])
            un = drawn - view.nattr[q] - (len(ho) if q == o else 0)
            rq = r[q]
            if un > 0:
                _draw_urn(rq, min(un, sum(rq)), rng)
            # sizes must match the status: fix rounding by moving counts
            want = sum(self.bag[q])
            rq = [max(0, z) for z in rq]
            while sum(rq) > want:
                i = rng.choice([i for i in range(NV) if rq[i] > 0])
                rq[i] -= 1
            while sum(rq) < want:
                rq[rng.randrange(NV)] += 1
            w.bag[q] = rq
        w.kn[player] = self.kn[player] & view.kmask
        w.kn[o] = self.kn[o] & view.omask
        w.pub = self.pub & view.pubmask
        return w

    def _full_world(self, w, player, vals, hch, r, rng):
        """Full-memory world: a real game history. vals: every packed tile; hch: opponent slot choices."""
        o = 1 - player
        ncr = len(self.loc)
        tv = [vals[t] for t in range(2 * ncr)]
        w.tval = tv
        xch = w.xch
        for e, q in hch.items():
            xch[e] = q
        # slots: replay the exchanges; record the opponent's inspections on the way
        sl = list(range(2 * ncr))
        insp = {}
        pdo = list(self._pd[o])
        iq = sorted((d[4], li) for li, d in pdo if d[0] == "I")
        k = 0
        for e, (c1, c2, actor, seq) in enumerate(self.exl):
            while k < len(iq) and iq[k][0] < seq:
                c = self._pd_at(pdo, iq[k][1])[1]
                insp[iq[k][1]] = (tv[sl[2 * c]], tv[sl[2 * c + 1]])
                k += 1
            q = xch[e]
            if q < 0:
                continue
            i1, i2 = 2 * c1 + (q >> 1), 2 * c2 + (q & 1)
            sl[i1], sl[i2] = sl[i2], sl[i1]
        while k < len(iq):
            c = self._pd_at(pdo, iq[k][1])[1]
            insp[iq[k][1]] = (tv[sl[2 * c]], tv[sl[2 * c + 1]])
            k += 1
        w.slots = sl
        w.bag[o] = r[o][:]
        # opponent draws: placeholder pass over its hand
        hsub = {}
        tokens = []                          # draw history index per token
        tokval = {}
        hand = []
        for ev in self.hev[o]:
            if ev[0] == "r":
                hand.append(len(tokens))
                tokens.append(ev[1])
            else:
                c = ev[1]
                i, j = rng.sample(range(len(hand)), 2)
                tokval[hand[i]] = tv[2 * c]
                tokval[hand[j]] = tv[2 * c + 1]
                hand = [z for n, z in enumerate(hand) if n != i and n != j]
        rest = list(w.hand[o])
        rng.shuffle(rest)
        for z, x in zip(hand, rest):
            tokval[z] = x
        hv = []
        dispid = {}
        pos = 0
        for ev in self.hev[o]:
            if ev[0] == "r":
                x = tokval[pos]
                hsub[ev[1]] = x
                hv.append(x)
                hv.sort(reverse=True)
                pos += 1
            else:
                c = ev[1]
                x, y = tv[2 * c], tv[2 * c + 1]
                hsub[ev[2]] = DISP + canon_id(hv, x, y)
                hv.remove(x)
                hv.remove(y)
        newpd = []
        for li, d in pdo:
            k = d[0]
            if k == "dr":
                d = ("dr", d[1], tuple(hsub[z] for z in d[1]))
            elif k == "V":
                d = ("V", d[1], tv[2 * d[1]], tv[2 * d[1] + 1])
            elif k == "S":
                e = d[1]
                q = xch[e]
                d = ("S", e, d[2], q >> 1, d[4], q & 1, d[6])
                hsub[d[6]] = XSLOT + q
            else:
                va, vb = insp[li]
                d = ("I", d[1], va, vb, d[4])
            newpd.append((li, d))
        w._rewrite_private(o, newpd, hsub)

    @staticmethod
    def _pd_at(pd, li):
        for l2, d in pd:
            if l2 == li:
                return d
        raise KeyError(li)

    def _fast_resample(self, player, rng):
        if self.cq or self.over:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))

    def forgetting_options(self, p):
        """{action: (kind, log index)}: inspecting a crate whose contents p's own log already proves
        (own packing or inspection, no exchange since), or sealing a crate p's log proves negative."""
        if self.over or self.cq or self.phase or self.current_player() != p:
            return {}
        kp = self.kn[p]
        if not kp:
            return {}
        x = self.pos[p]
        here = self.stn[x]
        cand = {}
        for a in self.legal_actions():
            if INSP <= a < XPAIR:
                c = here[a - INSP]
                if (kp >> c) & 1:
                    cand[a] = ("inspect", c)
            elif a >= SEAL:
                c = here[a - SEAL]
                if (kp >> c) & 1 and self._cval(c) < 0:
                    cand[a] = ("seal", c)
        if not cand:
            return {}
        last = {}
        F = self.F
        want = {c for _, c in cand.values()}
        for li, fid in self.seen[p]:
            e = F[fid]
            if e[0] in ("V", "I") and e[1] in want:
                last[e[1]] = li
        return {a: (k, last[c]) for a, (k, c) in cand.items() if c in last}


def _ukey(u):
    """Number of joint values of a unit (pinned = 1)."""
    if u[0] == "p":
        return len(PAIRW[u[3]][u[4]])
    return len(BITS[u[2]])


def _smap0(g):
    smap = {}
    for c in g:
        smap[(c, 0)] = 2 * c
        smap[(c, 1)] = 2 * c + 1
    return smap


def _enum(g, evs, fallback=False):
    """Leaves of the DFS over the unknown slot choices of a component, in time order:
    [(choices ((exchange, choice), ...), tile domains {tile: mask}, slot map {(crate, slot): tile})].
    Origin tiles are 2c, 2c+1; a break gives fresh tiles (negative ids). None if the component is too
    large (then the caller retries without unknown choices) or if no leaf is consistent."""
    leaves = []
    n = len(evs)
    nodes = [0]
    fresh = [0]

    def feasible(dom):
        for c in g:
            A, B = dom.get(2 * c, FULLM), dom.get(2 * c + 1, FULLM)
            if not PAIRW[A][B]:
                return False
        return True

    def rec(i, smap, dom, h):
        while i < n:
            nodes[0] += 1
            if nodes[0] > NODE_CAP or len(leaves) > LEAF_CAP:
                raise OverflowError
            _, kind, data = evs[i]
            i += 1
            if kind == "X":
                c, s, m = data
                t = smap[(c, s)]
                mm = dom.get(t, FULLM) & m
                if not mm:
                    return
                dom[t] = mm
            elif kind == "P":
                c, A, B = data
                for s, m in ((0, A), (1, B)):
                    t = smap[(c, s)]
                    mm = dom.get(t, FULLM) & m
                    if not mm:
                        return
                    dom[t] = mm
            elif kind == "B":
                for s in (0, 1):
                    fresh[0] += 1
                    smap[(data, s)] = -fresh[0]
            else:
                e, c1, c2, q = data
                if q is None:
                    for q2 in range(4):
                        sm = dict(smap)
                        k1, k2 = (c1, q2 >> 1), (c2, q2 & 1)
                        sm[k1], sm[k2] = sm[k2], sm[k1]
                        rec(i, sm, dict(dom), h + ((e, q2),))
                    return
                k1, k2 = (c1, q >> 1), (c2, q & 1)
                smap[k1], smap[k2] = smap[k2], smap[k1]
        if feasible(dom):
            leaves.append((h, dom, smap))

    try:
        rec(0, _smap0(g), {}, ())
    except OverflowError:
        if fallback:
            return None
        return None
    return leaves or None


_RULES = (Path(__file__).parent / "rules" / "bonded_relay.md").read_text(encoding="utf-8")


class BondedGame(SCGame):
    STATE_CLS = BondedState
    NUM_DISTINCT_ACTIONS = NACT
    TOK_RATIO_G = 1.64       # Qwen2.5 tokens per chars/4 of the log (measured, load 1)
    DISPATCH_AT_1 = True     # design-stage change (1 Jan 2027): dispatch only with the courier at station 1
    S, T, K, W = 7, 120, 10, 2

    @classmethod
    def finish(cls):
        S = cls.S
        R = S // 3
        cls.MAX_CHANCE_OUTCOMES = max(NV, 6 * R, 6 * (S - R))
        cls.MAX_GAME_LENGTH = 2 * cls.T
        cls.RULES = _RULES.format(S=S, T=cls.T, K=cls.K, W=cls.W, R=R, R1=R + 1, Y=S + 1, T1=cls.T - 1,
                                  NT=5 * cls.K)
        return cls


def _level(lv, **kw):
    return type(f"BondedGame{lv}", (BondedGame,), {"SHORT_NAME": f"bonded_relay_{lv}",
                                                    "LONG_NAME": f"Bonded Relay (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, S=7, T=120, K=11, W=2),        # screen: ~130 decisions
    1: _level(1, S=13, T=700, K=33, W=4),       # ~32k Qwen tokens
    2: _level(2, S=19, T=1400, K=45, W=6),      # ~64k
    3: _level(3, S=27, T=2800, K=63, W=8),      # ~128k
}
