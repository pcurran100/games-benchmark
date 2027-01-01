"""Crossways Almanac (batch-5 design cand5_26), v0.2 memory track: two augurs send pilgrims through a
four-road crossing while an oracle speaks omens that compare traffic in an arbitrary old frost (plus the
next few frosts) and name long-gone pilgrims by number; each augur pledges a side and steers the traffic.

Rules as in the design, with these choices:
  * **Design-stage revision (judge, batch 5):** sworn (players') pilgrims weigh 3 (design 2); one wanderer
    after each turn (the second wanderer is dropped); a second anchor frost at loads 2-3.
  * Omen text generation (the design fixes the grammar, not all probabilities): due = min(t + d, F), d
    uniform 0-3; anchor(s) uniform over earlier frosts (the second distinct from the first, from frost 3 on);
    shape uniform over {entering, leaving} x {no extra, guise, gift}; each slot (P road, Q road, P extra,
    Q extra) is a reference with probability RHO = 0.25 while fewer than 2 references have been drawn and
    passages exist, else named; a road reference is to "the road #j entered by" or "left by" (50/50); j is
    uniform over all earlier passages; when both roads are named they differ (otherwise 1 omen in 4 of the
    plain shape would be dead on arrival by construction). v = 1 + references + 1 if gift.
  * Consult (at most once per frost per player) unveils the first not-yet-public gift reference of the
    chosen stone. A gift becomes public when unveiled (consult, verdict, toll) or listed in a verdict.
  * Loads (F frosts) are calibrated to 32k / 64k / 128k exact Qwen2.5 tokens (see LEVELS).

Hidden information: each player's hand (guise, entry, gift) and the gifts of its sent pilgrims; wanderers'
gifts are hidden from both. Every constraint on a gift is per pilgrim (listed = "is K", in scope but not
listed = "is not K", unveilings), and gifts are i.i.d. a priori, so the posterior factorises exactly:
full-memory worlds draw each unknown gift uniformly from its domain; the opponent's hand is fresh i.i.d.
The opponent's draws and private lines and the wanderers' gift outcomes are rewritten so that the world
replays identically.

Memory conditions: facts = passage rows (public attributes), own sent gifts, gift unveilings and listings,
exclusions ("not K"), open omen texts. A forgetful world keeps remembered passage rows and resamples the
others (guise, entry, exit uniform; frost and sender kind kept: a small, documented leak), draws gifts from
remembered constraints only, and resamples the text of a forgotten open omen from the oracle's distribution
conditioned on what the position shows (number, value, due frost, pledges, whether a consult is legal).
Summary (sB): open omen texts first, then the most recent other facts (dropped oldest first: anchors and
references are uniform over the past, so no fact is needed sooner than another).

Action ids: 0 KEEP, 1 BREAK, 2 + 4 * slot + exit road = send, 18 + stone = consult (open stones in number
order). Chance outcomes: pilgrim draw code guise*16 + entry*4 + gift (0-79); wanderer entry*20 + guise*4 +
exit; gift 0-3; omen parts (d, anchor frost, shape, reference flag, passage index, road sub, named value);
toll passage index.
"""

from __future__ import annotations

import math
from collections import OrderedDict
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
GUISE = ("grey", "ochre", "blue", "white", "red")
ROAD = ("North", "East", "South", "West")
GIFT = ("salt", "wine", "iron", "wool")
PNAME = ("P1", "P2")
KEEP, BREAK, SEND0, CONS0 = 0, 1, 2, 18
RHO = 0.25
SWORN = 3
NOTE_RATIO = 0.66        # measured: aids text 10.25k exact Qwen vs 15.6k chars-based estimate (load 1)


def note_cost(text: str) -> float:
    return NOTE_RATIO * (len(text) + 1)


def _sig(x):
    return 1.0 / (1.0 + math.exp(-x))


def road_text(kind, val):
    t, x = val
    verb = "entering by" if kind == 0 else "leaving by"
    if t == 0:
        return f"{verb} {ROAD[x]}"
    return f"{verb} the road #{x + 1} {'entered by' if t == 1 else 'left by'}"


def extra_text(extra, val):
    if extra == 0:
        return ""
    t, x = val
    if extra == 1:
        return f" in guise {GUISE[x]}" if t == 0 else f" in the guise of #{x + 1}"
    return f" bearing {GIFT[x]}" if t == 0 else f" bearing the gift of #{x + 1}"


def omen_text(om, F):
    n, v, due, issue, anchors, kind, extra, P, Q, _np0, _h = om
    fr = f"frosts {issue}-{due}" if due > issue else f"frost {issue}"
    if anchors:
        an = ("frost " + str(anchors[0])) if len(anchors) == 1 else ("frosts " + " and ".join(map(str, anchors)))
        cnt = f"counting {an} and {fr}"
    else:
        cnt = f"counting {fr}"
    return (f"Omen {n} (value {v}, due frost {due}): {cnt}, pilgrims {road_text(kind, P[0])}{extra_text(extra, P[1])} "
            f"shall outnumber pilgrims {road_text(kind, Q[0])}{extra_text(extra, Q[1])}.")


def omen_note(om):
    n, v, due, issue, anchors, kind, extra, P, Q, _np0, _h = om

    def val(s, slot):
        t, x = s
        return f"{x}" if t == 0 else f"{'ELGK'[t - 1]}{x + 1}"
    p = val(P[0], 0) + (val(P[1], 2) if extra else "")
    q = val(Q[0], 1) + (val(Q[1], 3) if extra else "")
    return f"o{n}v{v}d{due}i{issue}a{','.join(map(str, anchors))}{'el'[kind]}{'-gk'[extra]} {p}>{q}"


class View:
    __slots__ = ("mask", "cons", "full")

    def __init__(self, cons, full):
        self.mask = 0
        self.cons = frozenset(cons)
        self.full = full


_VCACHE: "OrderedDict" = OrderedDict()


class CrossState(LongState):
    _MUT = ("score", "cq", "tal", "cons_used")
    _NEST = ("hand", "hsrc")
    _DICT = ("og",)
    _PLOGS = ("pas", "gift", "psrc", "fst")
    _LOGS2 = ("tstart", "fl")
    TOK_RATIO = 1.36        # measured, greedy self-play (word-based lines)

    def clone(self):
        new = LongState.clone(self)
        nd = new.__dict__
        for k in self._PLOGS:
            nd[k] = nd[k].copy()
        return new

    # ------------------------------------------------------------ setup
    def _setup(self):
        g = type(self.get_game())
        self.F, self.NA = g.F, g.NA
        self.TOK_RATIO = g.TOKR
        self.score = [0, 0]
        self.hand = [[], []]
        self.hsrc = [[], []]
        self.pas = Log()          # passage i -> (frost, sender 0/1/2, guise, entry, exit)
        self.gift = Log()         # passage i -> gift
        self.psrc = Log()         # passage i -> hist index of the chance outcome that fixed its gift
        self.fst = Log()          # frost f -> index of its first passage (fst[f-1])
        self.pubm = 0             # bitmask of passages whose gift is public
        self.om = ()              # open omens (n, v, due, issue, anchors, kind, extra, P, Q, np0, keep holder)
        self.tal = []             # [P count, Q count] per open omen, flattened
        self.nom = 0
        self.og = {}
        self.t = 0
        self.ph = 0               # 0 oracle/chance, 1 pledges, 2 turns
        self.k = 0                # pledge index or turn index
        self.cons_used = [False, False]
        self.done = False
        self.tstart = [Log(), Log()]
        self.fl = [Log(), Log()]  # facts per player: (li, fid, cost)
        self._fcost = {}
        self.cq = [("draw", 0)] * 4 + [("draw", 1)] * 4 + [("frost",)]

    def lead(self):
        return (self.t - 1) % 2

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        L = self.lead()
        return L if self.k % 2 == 0 else 1 - L

    def _chance(self):
        e = self.cq[0]
        k = e[0]
        if k == "draw":
            o = range(80)
        elif k == "wp":
            E = e[1]
            if E >= 0:
                o = [E * 20 + g * 4 + x for g in range(5) for x in range(4) if x != E]
            else:
                o = [E2 * 20 + g * 4 + x for E2 in range(4) for g in range(5) for x in range(4) if x != E2]
        elif k == "wg":
            o = range(4)
        elif k == "toll":
            o = self._toll_eligible()
        elif k == "oir":
            return [(0, 1.0 - RHO), (1, RHO)]
        elif k == "od" or k == "osub":
            o = range(4) if k == "od" else range(2)
        elif k == "oa":
            an = self.og.get("an", ())
            o = [f for f in range(1, self.t) if f not in an]
        elif k == "osh":
            o = range(6)
        elif k == "oj":
            o = range(self.og["np"])
        else:                                     # olit
            o = self._lit_domain()
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _lit_domain(self):
        og = self.og
        k = len(og["sl"])
        if k < 2:
            if k == 1 and og["sl"][0][0] == 0:
                return [x for x in range(4) if x != og["sl"][0][1]]
            return range(4)
        return range(5) if og["ex"] == 1 else range(4)

    def _toll_eligible(self):
        t, pm = self.t, self.pubm
        out = []
        for i, pa in enumerate(self.pas):
            if pa[0] > t - 3:
                break
            if not (pm >> i) & 1:
                out.append(i)
        return out

    def _visible(self, actor, action):
        if actor == CHANCE:
            k = self.cq[0][0]
            if k == "draw":
                p = self.cq[0][1]
                return (p == 0, p == 1)
            if k == "wg":
                return (False, False)
        return (True, True)

    def _consultable(self, p):
        if self.cons_used[p]:
            return []
        out = []
        for s, om in enumerate(self.om):
            if self._gift_ref(om) is not None:
                out.append(s)
        return out

    def _gift_ref(self, om):
        if om[6] != 2:
            return None
        for spec in (om[7], om[8]):
            t, j = spec[1]
            if t == 4 and not (self.pubm >> j) & 1:
                return j
        return None

    def _legal(self, p):
        if self.ph == 1:
            return [KEEP, BREAK]
        out = []
        for slot, code in enumerate(self.hand[p]):
            E = (code >> 2) & 3
            out += [SEND0 + 4 * slot + x for x in range(4) if x != E]
        return out + [CONS0 + s for s in self._consultable(p)]

    # ------------------------------------------------------------ text
    def _render(self, d):
        if d[0] == "d":
            c = d[2]
            return f"You draw a {GUISE[c >> 4]} pilgrim from {ROAD[(c >> 2) & 3]} bearing {GIFT[c & 3]}."
        _, no, _src, c, x = d
        return f"#{no + 1}: You send your {GUISE[c >> 4]} pilgrim from {ROAD[(c >> 2) & 3]} to {ROAD[x]} ({GIFT[c & 3]})."

    def _lis(self):
        return (len(self._obs[0]), len(self._obs[1]))

    def _fact(self, li, fid, text, who=(0, 1)):
        c = note_cost(text)
        self._fcost[fid] = c
        for p in who:
            self.fl[p].append((li[p], fid, c))

    def _reveal(self, i, li, pub=True):
        if pub:
            self.pubm |= 1 << i
        if not self._nolog:
            self._fact(li, ("k", i), f"#{i + 1}={GIFT[self.gift[i]][0]}")

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            self._do_chance(a)
        elif self.ph == 1:
            self._pledge(actor, a)
        elif a >= CONS0:
            self._consult(actor, a - CONS0)
        else:
            self._send(actor, (a - SEND0) // 4, (a - SEND0) % 4)
        self._settle()

    def _pledge(self, p, a):
        i = len(self.om) - 2 + self.k
        om = self.om[i]
        holder = p if a == KEEP else 1 - p
        self.om = self.om[:i] + (om[:10] + (holder,),) + self.om[i + 1:]
        if not self._nolog:
            self.emit(None, f"{PNAME[p]} pledges {'KEEP' if a == KEEP else 'BREAK'} on omen {om[0]}.")
        self.k += 1
        if self.k == 2:
            self.ph, self.k = 2, 0

    def _consult(self, p, s):
        om = self.om[s]
        j = self._gift_ref(om)
        self.cons_used[p] = True
        self.pubm |= 1 << j
        if not self._nolog:
            li = self._lis()
            self.emit(None, f"{PNAME[p]} consults omen {om[0]}: the gift of #{j + 1} is {GIFT[self.gift[j]]}.")
            self._reveal(j, li)
        self._after_turn(-1)

    def _send(self, p, slot, x):
        code = self.hand[p].pop(slot)
        src = self.hsrc[p].pop(slot)
        g, E, K = code >> 4, (code >> 2) & 3, code & 3
        i = self._add_passage(p, g, E, x, K, src)
        if not self._nolog:
            li = self._lis()
            d = ("s", i, src, code, x)
            self.emit(p, self._render(d), d)
            self.emit(1 - p, f"#{i + 1}: {PNAME[p]} sends a {GUISE[g]} pilgrim from {ROAD[E]} to {ROAD[x]}.")
            self._fact(li, ("p", i), f"#{i + 1} {self.t} {p + 1} {GUISE[g][0]}{ROAD[E][0]}{ROAD[x][0]}")
            self._fact(li, ("g", i), f"#{i + 1}={GIFT[K][0]}", who=(p,))
        self.cq.append(("draw", p))
        self._after_turn(x)

    def _after_turn(self, x):
        self.cq += [("wp", x), ("wg",)]
        self.k += 1
        if self.k == 6:
            self.cq += [("verdict",), ("toll",), ("frost",) if self.t < self.F else ("end",)]

    def _add_passage(self, sender, g, E, x, K, src):
        i = len(self.pas)
        self.pas.append((self.t, sender, g, E, x))
        self.gift.append(K)
        self.psrc.append(src)
        # open omens all count the current frost
        om, tal = self.om, self.tal
        for k in range(len(om)):
            w = self._match2(om[k], i)
            if w:
                wt = 1 if sender == 2 else SWORN
                if w & 1:
                    tal[2 * k] += wt
                if w & 2:
                    tal[2 * k + 1] += wt
        return i

    def _resolve(self, val, attr):
        t, x = val
        if t == 0:
            return x
        if t == 4:
            return self.gift[x]
        pa = self.pas[x]
        return pa[3] if t == 1 else (pa[4] if t == 2 else pa[2])

    def _match2(self, om, i):
        """Bit 1: passage i matches P; bit 2: matches Q."""
        kind, extra, P, Q = om[5], om[6], om[7], om[8]
        pa = self.pas[i]
        ra = pa[3] if kind == 0 else pa[4]
        out = 0
        for bit, spec in ((1, P), (2, Q)):
            if ra != self._resolve(spec[0], 0):
                continue
            if extra == 1 and pa[2] != self._resolve(spec[1], 1):
                continue
            if extra == 2 and self.gift[i] != self._resolve(spec[1], 2):
                continue
            out |= bit
        return out

    def _frames(self, om, upto=None):
        issue, due, anchors = om[3], om[2], om[4]
        last = min(due, self.t if upto is None else upto)
        return tuple(anchors) + tuple(range(issue, last + 1))

    def _passages_of(self, f):
        a = self.fst[f - 1] if f - 1 < len(self.fst) else len(self.pas)
        b = self.fst[f] if f < len(self.fst) else len(self.pas)
        return range(a, b)

    def _tally(self, om):
        P = Q = 0
        for f in self._frames(om):
            for i in self._passages_of(f):
                w = self._match2(om, i)
                if w:
                    wt = 1 if self.pas[i][1] == 2 else SWORN
                    P += wt if w & 1 else 0
                    Q += wt if w & 2 else 0
        return P, Q

    def _do_chance(self, a):
        e = self.cq.pop(0)
        k = e[0]
        if k == "draw":
            p = e[1]
            self.hand[p].append(a)
            src = -1 if self._nolog else len(self._hist)
            self.hsrc[p].append(src)
            if not self._nolog:
                d = ("d", src, a)
                self.emit(p, self._render(d), d)
        elif k == "wp":
            self.og = {**self.og, "w": a}
        elif k == "wg":
            og = dict(self.og)
            c = og.pop("w")
            self.og = og
            E, g, x = c // 20, (c % 20) // 4, c % 4
            src = -1 if self._nolog else len(self._hist)
            i = self._add_passage(2, g, E, x, a, src)
            if not self._nolog:
                li = self._lis()
                self.emit(None, f"#{i + 1}: a wanderer, {GUISE[g]}, from {ROAD[E]} to {ROAD[x]}.")
                self._fact(li, ("p", i), f"#{i + 1} {self.t} w {GUISE[g][0]}{ROAD[E][0]}{ROAD[x][0]}")
        elif k == "toll":
            self.pubm |= 1 << a
            if not self._nolog:
                li = self._lis()
                self.emit(None, f"Toll: the gift of #{a + 1} is {GIFT[self.gift[a]]}.")
                self._reveal(a, li)
        else:
            self._omen_part(k, a)

    # ------------------------------------------------------------ omen generation
    def _omen_part(self, k, a):
        og = dict(self.og)
        if k == "od":
            og["due"] = min(self.t + a, self.F)
        elif k == "oa":
            og["an"] = og.get("an", ()) + (a,)
        elif k == "osh":
            og["kind"], og["ex"] = divmod(a, 3)
            og["sl"] = ()
            og["nr"] = 0
        elif k == "oir":
            og["pend"] = "ref" if a else "lit"
        elif k == "oj":
            slot = len(og["sl"])
            if slot < 2:
                og["pend"] = ("sub", a)
            else:
                og["sl"] = og["sl"] + (((3 if og["ex"] == 1 else 4), a),)
                og["nr"] += 1
                og.pop("pend", None)
        elif k == "osub":
            j = og["pend"][1]
            og["sl"] = og["sl"] + ((1 + a, j),)
            og["nr"] += 1
            og.pop("pend", None)
        elif k == "olit":
            og["sl"] = og["sl"] + ((0, a),)
            og.pop("pend", None)
        self.og = og
        self._omen_next()

    def _anchors_needed(self):
        if self.t <= 1:
            return 0
        return 2 if (self.NA == 2 and self.t >= 3) else 1

    def _omen_next(self):
        og = self.og
        if "due" not in og:
            self.cq.insert(0, ("od",))
        elif len(og.get("an", ())) < self._anchors_needed():
            self.cq.insert(0, ("oa",))
        elif "sl" not in og:
            self.cq.insert(0, ("osh",))
        else:
            nsl = 4 if og["ex"] else 2
            if len(og["sl"]) == nsl:
                self._omen_final()
                return
            pend = og.get("pend")
            if pend is None:
                if og["np"] > 0 and og["nr"] < 2:
                    self.cq.insert(0, ("oir",))
                    return
                og["pend"] = pend = "lit"
            if pend == "lit":
                self.cq.insert(0, ("olit",))
            elif pend == "ref":
                self.cq.insert(0, ("oj",))
            else:
                self.cq.insert(0, ("osub",))

    def _omen_final(self):
        og = self.og
        sl = og["sl"]
        ex = og["ex"]
        P = (sl[0], sl[2] if ex else None)
        Q = (sl[1], sl[3] if ex else None)
        v = 1 + og["nr"] + (1 if ex == 2 else 0)
        self.nom += 1
        om = (self.nom, v, og["due"], self.t, tuple(sorted(og.get("an", ()))), og["kind"], ex, P, Q, og["np"], -1)
        self.og = {}
        self.om = self.om + (om,)
        p, q = self._tally(om)
        self.tal += [p, q]
        if not self._nolog:
            li = self._lis()
            self.emit(None, omen_text(om, self.F))
            self._fact(li, ("o", om[0]), omen_note(om))

    # ------------------------------------------------------------ frost flow
    def _settle(self):
        while self.cq:
            k = self.cq[0][0]
            if k == "omen":
                self.cq.pop(0)
                self.og = {"np": len(self.pas)}
                self._omen_next()
                continue
            if k == "frost":
                self.cq.pop(0)
                self._new_frost()
                continue
            if k == "verdict":
                self.cq.pop(0)
                self._verdicts()
                continue
            if k == "toll":
                if not self._toll_eligible():
                    self.cq.pop(0)
                    continue
                return
            if k == "end":
                self.cq.pop(0)
                self.done = True
                continue
            return

    def _new_frost(self):
        self.t += 1
        self.fst.append(len(self.pas))
        self.ph, self.k = 1, 0
        self.cons_used = [False, False]
        if not self._nolog:
            for p in (0, 1):
                self.tstart[p].append(len(self._obs[p]))
            self.emit(None, f"Frost {self.t} of {self.F} (lead {PNAME[self.lead()]}).")
        self.cq = [("omen",), ("omen",)] + self.cq

    def _verdicts(self):
        keep_om, keep_tal = [], []
        for k, om in enumerate(self.om):
            P, Q = self.tal[2 * k], self.tal[2 * k + 1]
            if om[2] != self.t:
                keep_om.append(om)
                keep_tal += [P, Q]
                continue
            kept = P > Q
            holder = om[10]
            win = holder if kept else 1 - holder
            self.score[win] += om[1]
            refs = []
            for spec in (om[7], om[8]):
                for val in spec:
                    if val is not None and val[0] == 4 and val[1] not in refs:
                        refs.append(val[1])
            facts = [("k", j) for j in refs]
            lists = []
            if om[6] == 2:
                for spec in (om[7], om[8]):
                    R = self._resolve(spec[0], 0)
                    K = self._resolve(spec[1], 2)
                    listed = []
                    for f in self._frames(om):
                        for i in self._passages_of(f):
                            pa = self.pas[i]
                            if (pa[3] if om[5] == 0 else pa[4]) == R:
                                if self.gift[i] == K:
                                    listed.append(i)
                                    facts.append(("k", i))
                                else:
                                    facts.append(("x", i, K))
                    lists.append((R, K, listed))
            for fid in facts:
                if fid[0] == "k":
                    self.pubm |= 1 << fid[1]
            if self._nolog:
                continue
            li = self._lis()
            parts = [f"Omen {om[0]} {'KEPT' if kept else 'BROKEN'} ({P} to {Q}): {PNAME[win]} scores {om[1]}."]
            for j in refs:
                parts.append(f"Gift of #{j + 1}: {GIFT[self.gift[j]]}.")
            for R, K, listed in lists:
                parts.append(f"{'Entering' if om[5] == 0 else 'Leaving'} by {ROAD[R]} and bearing {GIFT[K]}: "
                             + (", ".join(f"#{i + 1}" for i in listed) if listed else "none") + ".")
            self.emit(None, " ".join(parts))
            for fid in facts:
                if fid[0] == "k":
                    self._reveal(fid[1], li)
                else:
                    self._fact(li, fid, f"#{fid[1] + 1}!{GIFT[fid[2]][0]}")
        self.om = tuple(keep_om)
        self.tal = keep_tal

    # ------------------------------------------------------------ scoring
    def _returns(self):
        return [1.0, -1.0] if self.score[0] > self.score[1] + 0.5 else [-1.0, 1.0]

    def heuristic(self, player):
        h = float(self.score[0] - self.score[1]) - 0.5
        t = self.t
        left = (6 - self.k) / 6.0 if self.ph == 2 else 1.0
        for k, om in enumerate(self.om):
            holder = om[10]
            if holder < 0:
                continue
            P, Q = self.tal[2 * k], self.tal[2 * k + 1]
            rem = left + max(0, om[2] - t)
            pm = 0.25 * (0.2 if om[6] == 1 else (0.25 if om[6] == 2 else 1.0))
            sd = 0.8 + 2.0 * math.sqrt(rem * pm * 24.0)
            pk = _sig(1.7 * (P - Q - 0.5) / sd)
            val = om[1] * (2.0 * pk - 1.0)
            h += val if holder == 0 else -val
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a == KEEP:
            return "Pledge KEEP"
        if a == BREAK:
            return "Pledge BREAK"
        if a >= CONS0:
            s = a - CONS0
            return f"Consult omen {self.om[s][0]} (unveil the gift it references)" if s < len(self.om) else "Consult"
        slot, x = divmod(a - SEND0, 4)
        if slot < len(self.hand[player]):
            c = self.hand[player][slot]
            return f"Send your {GUISE[c >> 4]} pilgrim from {ROAD[(c >> 2) & 3]} ({GIFT[c & 3]}) out by {ROAD[x]}"
        return f"Send pilgrim {slot + 1} out by {ROAD[x]}"

    def status_text(self, player):
        opp = 1 - player
        L = [f"You are {PNAME[player]} (Player {player}). Frost {max(1, self.t)} of {self.F}, lead {PNAME[self.lead()] if self.t else '-'}. "
             f"Score: you {self.score[player]}, opponent {self.score[opp]} (P2 has komi 0.5). Next passage: "
             f"#{len(self.pas) + 1}."]
        if self.done:
            L.append("Game over.")
        elif self.cq:
            L.append("Chance is acting.")
        else:
            who = "you" if self._cur_player() == player else "opponent"
            if self.ph == 1:
                L.append(f"Pledge on omen {self.om[len(self.om) - 2 + self.k][0]}: {who} to pledge.")
            else:
                L.append(f"Turn {self.k + 1} of 6: {who} to act. Consult used this frost: you "
                         f"{'yes' if self.cons_used[player] else 'no'}, opponent {'yes' if self.cons_used[opp] else 'no'}.")
        L.append("Your hand: " + "; ".join(f"{GUISE[c >> 4]} from {ROAD[(c >> 2) & 3]} bearing {GIFT[c & 3]}"
                                             for c in self.hand[player]) + ".")
        stones = []
        for om in self.om:
            h = om[10]
            hs = "KEEP not yet pledged" if h < 0 else f"KEEP held by {'you' if h == player else 'opponent'}"
            stones.append(f"omen {om[0]} (value {om[1]}, due frost {om[2]}, {hs})")
        L.append("Open omen stones: " + ("; ".join(stones) if stones else "none") + ".")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        rows = []
        for i, pa in enumerate(self.pas):
            f, snd, g, E, x = pa
            kn = ""
            if (self.pubm >> i) & 1 or snd == player:
                kn = "=" + GIFT[self.gift[i]][0]
            rows.append(f"#{i + 1} {f} {'w' if snd == 2 else snd + 1} {GUISE[g][0]}{ROAD[E][0]}{ROAD[x][0]}{kn}")
        ex = [f"#{f[1] + 1}!{GIFT[f[2]][0]}" for _, f, _ in self.fl[player] if f[0] == "x" and not (self.pubm >> f[1]) & 1]
        return ("Passage register (number, frost, sender, guise/entry/exit initials, gift if known): " + "; ".join(rows)
                + ". Gift exclusions: " + (" ".join(ex) or "none") + ". Open omens: "
                + " | ".join(omen_note(om) for om in self.om) + ".")

    # ------------------------------------------------------------ memory views
    def starts(self, p):
        return self.tstart[p].tolist()

    def next_use(self, item, t):
        return 0

    def known_all(self, p):
        return 0

    def facts(self, p):
        opn = {om[0] for om in self.om}
        return [(li, fid, c, fid[0]) for li, fid, c in self.fl[p] if fid[0] != "o" or fid[1] in opn]

    def fact_cost(self, fid):
        return self._fcost.get(fid, 0.0)

    def summary_size(self, p):
        seen = {}
        for _, fid, c, _ in self.facts(p):
            seen[fid] = c
        return sum(seen.values())

    def summary_facts(self, p, budget):
        fs = self.facts(p)
        held, room = set(), float(budget)
        for _, fid, c, _ in reversed(fs):
            if fid[0] == "o" and fid not in held and c <= room:
                held.add(fid)
                room -= c
        for _, fid, c, _ in reversed(fs):
            if fid[0] == "o" or fid in held:
                continue
            if c > room:
                break
            held.add(fid)
            room -= c
        return held

    def memory_view(self, p, mode):
        key = (self.information_state_string(p), p, mode)
        v = _VCACHE.get(key)
        if v is not None:
            return v
        if mode is None:
            v = View((f for _, f, _, _ in self.facts(p)), True)
        elif mode[0] == "s":
            v = View(self.summary_facts(p, mode[1]), False)
        else:
            cut = self._window_cut(p, mode)
            v = View((f for li, f, _, _ in self.facts(p) if li >= cut), False)
        _VCACHE[key] = v
        if len(_VCACHE) > 64:
            _VCACHE.popitem(last=False)
        return v

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        o = 1 - player
        cons = view.cons
        n = len(self.pas)
        known, excl = {}, {}
        for fid in cons:
            if fid[0] in ("k", "g"):
                known[fid[1]] = True
            elif fid[0] == "x":
                excl[fid[1]] = excl.get(fid[1], 0) | (1 << fid[2])
        pas = list(self.pas)
        gifts = list(self.gift)
        full = view.full
        for i in range(n):
            f, snd, g, E, x = pas[i]
            if not full and ("p", i) not in cons:
                E = rng.randrange(4)
                x = rng.randrange(3)
                x = x + (x >= E)
                pas[i] = (f, snd, rng.randrange(5), E, x)
            if i in known or (full and snd == player):
                continue
            dom = [K for K in range(4) if not (excl.get(i, 0) >> K) & 1]
            gifts[i] = rng.choice(dom) if dom else rng.randrange(4)
        w.gift = Log(tuple(gifts))
        newhand = [rng.randrange(80) for _ in self.hand[o]]
        w.hand[o] = newhand
        if full:
            hsub, srcval = {}, {}
            for i in range(n):
                f, snd, g, E, x = pas[i]
                if gifts[i] == self.gift[i]:
                    continue
                if snd == o:
                    srcval[self.psrc[i]] = g * 16 + E * 4 + gifts[i]
                elif snd == 2:
                    hsub[self.psrc[i]] = gifts[i]
            for src, c in zip(self.hsrc[o], newhand):
                srcval[src] = c
            hsub.update(srcval)
            newpd = []
            for li, d in self._pd[o]:
                if d[0] == "d":
                    if d[1] in srcval:
                        d = ("d", d[1], srcval[d[1]])
                elif d[2] in srcval:
                    d = ("s", d[1], d[2], srcval[d[2]], d[4])
                newpd.append((li, d))
            w._rewrite_private(o, newpd, hsub)
        else:
            w.pas = Log(tuple(pas))
            consult_ok = not self.cons_used[player] and self.ph == 2
            oms = []
            for s, om in enumerate(self.om):
                if ("o", om[0]) in cons:
                    oms.append(om)
                    continue
                oms.append(self._resample_omen(w, rng, om, consult_ok))
            w.om = tuple(oms)
        tal = []
        for om in w.om:
            tal += list(w._tally(om))
        w.tal = tal
        return w

    def _resample_omen(self, w, rng, om, consult_ok):
        """A fresh omen text from the oracle's distribution with the same number, value, due frost, issue
        frost, passages-at-issue and pledge; if a consult is legal for the player, also with the same answer
        to 'has an unrevealed gift reference' (the legal moves show it)."""
        n, v, due, issue, _an, _k, _e, _P, _Q, np0, holder = om
        want_ref = self._gift_ref(om) is not None if consult_ok else None
        for _ in range(4000):
            d = rng.randrange(4)
            if min(issue + d, self.F) != due:
                continue
            an = ()
            if issue > 1:
                a1 = rng.randrange(1, issue)
                an = (a1,)
                if self.NA == 2 and issue >= 3:
                    a2 = rng.choice([f for f in range(1, issue) if f != a1])
                    an = tuple(sorted((a1, a2)))
            kind, ex = divmod(rng.randrange(6), 3)
            sl, nr = [], 0
            for slot in range(4 if ex else 2):
                if np0 > 0 and nr < 2 and rng.random() < RHO:
                    j = rng.randrange(np0)
                    nr += 1
                    if slot < 2:
                        sl.append((1 + rng.randrange(2), j))
                    else:
                        sl.append((3 if ex == 1 else 4, j))
                else:
                    if slot == 1 and sl[0][0] == 0:
                        sl.append((0, rng.choice([x for x in range(4) if x != sl[0][1]])))
                    elif slot < 2:
                        sl.append((0, rng.randrange(4)))
                    else:
                        sl.append((0, rng.randrange(5 if ex == 1 else 4)))
            if 1 + nr + (1 if ex == 2 else 0) != v:
                continue
            P = (sl[0], sl[2] if ex else None)
            Q = (sl[1], sl[3] if ex else None)
            cand = (n, v, due, issue, an, kind, ex, P, Q, np0, holder)
            if want_ref is not None and (w._gift_ref(cand) is not None) != want_ref:
                continue
            return cand
        return om                                   # not reached in practice

    def _fast_resample(self, player, rng):
        if self.t == 0 or self.og:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "crossways_almanac.md").read_text(encoding="utf-8")


class CrossGame(SCGame):
    F, NA, TOKR = 60, 1, 1.36
    STATE_CLS = CrossState
    NUM_DISTINCT_ACTIONS = CONS0 + 8

    @classmethod
    def finish(cls):
        cls.MAX_CHANCE_OUTCOMES = max(80, 13 * cls.F + 10)
        cls.MAX_GAME_LENGTH = 8 * cls.F
        cls.RULES = _RULES.format(F=cls.F, ANCHORS="anchor frost a" if cls.NA == 1 else "anchor frosts a1 and a2",
                                  ANCHOR2="" if cls.NA == 1 else "; from frost 3 on there are two different anchors")
        return cls


def _level(lv, **kw):
    return type(f"CrossGame{lv}", (CrossGame,), {"SHORT_NAME": f"crossways_almanac_{lv}",
                                                 "LONG_NAME": f"Crossways Almanac (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, F=14, NA=1, TOKR=1.33),
    1: _level(1, F=72, NA=1, TOKR=1.36),
    2: _level(2, F=132, NA=2, TOKR=1.41),
    3: _level(3, F=256, NA=2, TOKR=1.44),
}
