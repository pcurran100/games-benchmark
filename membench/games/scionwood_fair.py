"""Scionwood Fair (batch-5 design cand5_24, judged ACCEPT), v0.2 memory track: orchardists plant and graft
face-down scions in shared rows; bees fly random segments and only each grower's fruit total per flight is
public; Fairs crop or levy trees by what a random past season's flights produced.

Rules as in the design (no revision: the judge accepted it). Interpretation choices:
  * P1 = Player 0, P2 = Player 1. Komi 0.5 to P1 as in the design (ties impossible).
  * A player with no legal plot in the planting row rests automatically, and a Fair player with no target
    stops automatically (so there are no forced one-option decisions). When a chosen tile (or Fair row)
    leaves exactly one legal plot, the plot is applied at once.
  * A Fair action is a row, then a plot; Stop ends the player's Fair actions.
  * Load 0 (screening form) uses 4 rows of 6 plots, 30 seasons, maturity 6, Fairs after 12, 18, 24, 30
    (the design's table); loads 1-3 are calibrated to 32k / 64k / 128k exact Qwen2.5 tokens (see LEVELS).

Hidden information: each player's hand and the current scion of each of its trees. Every opponent epoch
(a scion on a tree between planting/grafting and its end) that has ended was shown (graft removal, crop),
and a levy shows a living one, so the unknowns are the opponent's current unrevealed scions. Fruit totals
are two sum constraints per flight over the scions in a window of <= 5 plots.

Full-memory worlds are exact: per row, the set of assignments of the unknown constrained opponent scions
consistent with every flight in that row is enumerated (numpy forward filtering plot by plot, cached and
extended incrementally as flights arrive; capped at CAP rows by uniform subsampling, counted in STATS),
one assignment is drawn uniformly; unconstrained ones (saplings) and the hand are uniform. The opponent's
draws and private lines are rewritten so the world replays identically.

Memory conditions: facts = flight lines (geometry + fruit totals), orchard events (plantings, grafts,
crops: occupancy history) and reveals (a shown tile). A forgetful world:
  * keeps true occupancy from season SC on (the first season fully remembered; summary: all, unless its
    orchard facts were dropped) and, before SC, a synthetic history: the trees mature at SC with uniformly
    drawn planting seasons and their epoch at SC throughout (older grafts and crops forgotten);
  * keeps remembered flights; a forgotten flight has a uniform geometry drawn lazily when a Fair needs it,
    with edges from the (true or synthetic) occupancy;
  * infers opponent scions only from remembered flights and reveals; forgotten tiles are uniform.
Summary (sB): orchard events and reveals are kept first (they are cheap); flights are dropped oldest first
(all past seasons are equally likely to be drawn at a Fair, so no flight is needed sooner than another).

Action ids: 0 Rest, 1-3 tile slot, 4-11 plot 1-8, 12-35 Fair row A-X, 36 Stop.
Chance outcomes: tile 0-5, flight 0-29, Fair season (number), Fair mark 0-3.
"""

from __future__ import annotations

import random
from collections import OrderedDict
from pathlib import Path

import numpy as np
import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
VAR = ("Amber", "Briar", "Codlin", "Damson", "Elder", "Fennel")
MK = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
CT = np.array([[2 - len(set(MK[a]) & set(MK[b])) for b in range(6)] for a in range(6)], dtype=np.int16)
CTL = tuple(tuple(int(x) for x in r) for r in CT)
HASM = tuple(tuple((m in MK[v]) for m in range(1, 5)) for v in range(6))
REST, TILE0, PLOT0, ROW0, STOP = 0, 1, 4, 12, 36
ROWS = "ABCDEFGHIJKLMNOPQRSTUVWX"
PNAME = ("P1", "P2")
CAP = 200000
NOTE_RATIO = 0.94        # measured: aids text 16.8k exact Qwen vs 17.8k estimated (load 1, design sizes)
STATS = {"capped": 0, "empty": 0, "rows": 0}


def note_cost(text: str) -> float:
    return NOTE_RATIO * (len(text) + 1)


def segments(P):
    return tuple((a, L) for L in (3, 4, 5) for a in range(P - L + 1))


def flight_edges(seg, f, snap):
    """Edges (recv_tree, recv_ep, recv_owner, up_ep, up_owner) of flight f over a row snapshot (per plot
    (tree, ep, owner) for mature trees, None otherwise)."""
    a, L = seg[f // 2]
    out = []
    if f % 2 == 0:
        for i in range(a + 1, a + L):
            x, u = snap[i], snap[i - 1]
            if x is not None and u is not None:
                out.append((x[0], x[1], x[2], u[1], u[2]))
    else:
        for i in range(a, a + L - 1):
            x, u = snap[i], snap[i + 1]
            if x is not None and u is not None:
                out.append((x[0], x[1], x[2], u[1], u[2]))
    return tuple(out)


# ---------------------------------------------------------------- exact per-row enumeration
def _filter(A, c):
    _, terms, t0, t1 = c
    n = len(A)
    s = [np.zeros(n, np.int16), np.zeros(n, np.int16)]
    for own, a, b in terms:
        va = A[:, a] if a >= 0 else (-1 - a)
        vb = A[:, b] if b >= 0 else (-1 - b)
        s[own] += CT[va, vb]
    return A[(s[0] == t0) & (s[1] == t1)]


def enumerate_row(nv, cons, nrng=None):
    """All assignments (rows of an int8 array, one column per variable) satisfying every constraint.
    cons: [(close index, terms, target P1, target P2)]."""
    by = [[] for _ in range(nv)]
    for c in cons:
        by[c[0]].append(c)
    A = np.zeros((1, 0), dtype=np.int8)
    for j in range(nv):
        n = len(A)
        A = np.concatenate([np.repeat(A, 6, axis=0), np.tile(np.arange(6, dtype=np.int8), n)[:, None]], axis=1)
        for c in by[j]:
            A = _filter(A, c)
        if len(A) > CAP:
            STATS["capped"] += 1
            nrng = nrng or np.random.default_rng(len(A))
            A = A[nrng.choice(len(A), CAP, replace=False)]
    return A


_ECACHE: "OrderedDict" = OrderedDict()


def cached_enum(vars_, cons):
    """enumerate_row with an LRU cache keyed by content; a new constraint list that extends a cached one
    only filters the cached array."""
    key = (vars_, tuple(cons))
    A = _ECACHE.get(key)
    if A is not None:
        _ECACHE.move_to_end(key)
        return A
    k = len(cons)
    base = None
    while k > 0:
        k -= 1
        base = _ECACHE.get((vars_, tuple(cons[:k])))
        if base is not None:
            break
        if len(cons) - k > 6:
            break
    if base is None:
        A = enumerate_row(len(vars_), cons)
    else:
        A = base
        for c in cons[k:]:
            A = _filter(A, c)
    _ECACHE[key] = A
    if len(_ECACHE) > 600:
        _ECACHE.popitem(last=False)
    return A


class View:
    __slots__ = ("mask", "cons", "full", "rows", "unknown", "SC", "KF", "known")

    def __init__(self, cons, full):
        self.mask = 0
        self.cons = frozenset(cons)
        self.full = full


class Unk:
    """Forgetful-world spec: which flight records are kept and how forgotten seasons are rebuilt."""
    __slots__ = ("seed", "SC", "KF", "nfc", "base")

    def __init__(self, seed, SC, KF, nfc, base):
        self.seed, self.SC, self.KF, self.nfc, self.base = seed, SC, KF, nfc, base


_VCACHE: "OrderedDict" = OrderedDict()


class ScionState(LongState):
    _MUT = ("own", "ep", "tr", "mat", "ev", "score", "cq", "fleft")
    _NEST = ("hand", "hsrc")
    _PLOGS = ("fc", "eo", "oc")      # game records: copied on clone and kept in rollout clones
    _LOGS = ("rv",)
    _LOGS2 = ("tstart", "fl")
    TOK_RATIO = 2.11        # measured, greedy self-play

    def clone(self):
        new = LongState.clone(self)
        nd = new.__dict__
        for k in self._PLOGS:
            nd[k] = nd[k].copy()
        if self.fy is not None:
            nd["fy"] = dict(self.fy)
        return new

    # ------------------------------------------------------------ setup
    def _setup(self):
        g = type(self.get_game())
        self.R, self.P, self.N, self.M, self.FS, self.FE = g.R, g.P, g.N, g.M, g.FS, g.FE
        self.TOK_RATIO = g.TOKR
        self.SEG = segments(self.P)
        self.NF = 2 * len(self.SEG)
        self.FAIRS = tuple(range(self.FS, self.N + 1, self.FE))
        self._q = self._pair_probs()
        n = self.R * self.P
        self.own = [-1] * n
        self.ep = [-1] * n
        self.tr = [-1] * n
        self.mat = [0] * n
        self.ev = []
        self.eo = Log()            # epoch -> (owner, src hist index, cell, start season)
        self.hand = [[], []]
        self.hsrc = [[], []]
        self.score = [0, 0]
        self.fc = Log()            # flights: (season, row, flight, edges, fruit P1, fruit P2)
        self.oc = Log()            # row snapshot per flight (logs only)
        self.rv = Log()            # revealed epochs (logs only)
        self.tstart = [Log(), Log()]
        self.fl = [Log(), Log()]   # facts per player: (li, fid, cost)
        self.cq = [("draw", 0)] * 3 + [("draw", 1)] * 3 + [("season",)]
        self.t = 0
        self.step = 0              # orchard: 0 leader, 1 other; 2 = bees / fair
        self.ptile = -1
        self.prow = -1
        self.nt = 0
        self.done = False
        self.fair = False
        self.fno = 0
        self.fs = self.fm = 0
        self.fturn = 0
        self.fleft = [0, 0]
        self.levied = frozenset()
        self.nocrop = frozenset()
        self.fy = None
        self._unk = None
        self._lz = None
        self._fcost = {}           # fact id -> cost (a cache shared by clones; ids are log positions)

    def _pair_probs(self):
        """q[i][j]: probability that one row's flight carries pollen from plot j to the adjacent plot i."""
        P, seg = self.P, self.SEG
        q = [[0.0] * P for _ in range(P)]
        for i in range(P):
            for j in (i - 1, i + 1):
                if 0 <= j < P:
                    cnt = sum(1 for a, L in seg if a <= min(i, j) and max(i, j) < a + L)
                    q[i][j] = 0.5 * cnt / len(seg)
        return q

    def cname(self, cell):
        return f"{ROWS[cell // self.P]}{cell % self.P + 1}"

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        if self.fair:
            return self.fturn
        return self._orch_actor()

    def _orch_actor(self):
        lead = (self.t - 1) % 2
        return lead if self.step == 0 else 1 - lead

    def _plots(self, p):
        r = (self.t - 1) % self.R
        t = self.t
        out = []
        for c in range(r * self.P, (r + 1) * self.P):
            o = self.own[c]
            if o < 0 or (o == p and self.mat[c] <= t):
                out.append(c)
        return out

    def _targets(self, p, row=None):
        t = self.t
        rows = range(self.R) if row is None else (row,)
        out = []
        for r in rows:
            for c in range(r * self.P, (r + 1) * self.P):
                o = self.own[c]
                if o < 0 or self.mat[c] > t:
                    continue
                if o == p:
                    if self.tr[c] not in self.nocrop:
                        out.append(c)
                elif self.tr[c] not in self.levied:
                    out.append(c)
        return out

    def _chance(self):
        e = self.cq[0]
        k = e[0]
        if k == "draw":
            o = range(6)
        elif k == "fly":
            o = range(self.NF)
        elif k == "fs":
            o = range(self.M + 1, self.t + 1)
        else:
            o = range(4)
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _visible(self, actor, action):
        if actor == CHANCE and self.cq[0][0] == "draw":
            p = self.cq[0][1]
            return (p == 0, p == 1)
        return (True, True)

    def _legal(self, p):
        if self.fair:
            if self.prow >= 0:
                return [PLOT0 + c % self.P for c in self._targets(p, self.prow)]
            rows = sorted({c // self.P for c in self._targets(p)})
            return [ROW0 + r for r in rows] + [STOP]
        if self.ptile >= 0:
            return [PLOT0 + c % self.P for c in self._plots(p)]
        return [REST] + [TILE0 + i for i in range(len(self.hand[p]))]

    def information_state_string(self, player=None):
        if player is None:
            player = self.current_player()
        s = LongState.information_state_string(self, player)
        if not self.cq and not self.done and player == self._cur_player():
            if self.ptile >= 0:
                s += f"|T{self.ptile}"
            if self.prow >= 0:
                s += f"|R{self.prow}"
        return s

    # ------------------------------------------------------------ text
    def _render(self, d):
        if d[0] == "d":
            return f"You draw {VAR[d[3]]}."
        _, t, cell, kind, _src, v, removed = d
        if kind == "plant":
            return f"S{t}: You plant {VAR[v]} at {self.cname(cell)}."
        return f"S{t}: You graft {self.cname(cell)} with {VAR[v]}; {VAR[removed]} removed."

    def _lis(self):
        return (len(self._obs[0]), len(self._obs[1]))

    def _fact(self, li, fid, text):
        c = note_cost(text)
        self._fcost[fid] = c
        for p in (0, 1):
            self.fl[p].append((li[p], fid, c))

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            self._do_chance(a)
        elif self.fair:
            self._fair_act(actor, a)
        else:
            self._orch_act(actor, a)
        self._settle()

    def _orch_act(self, p, a):
        if self.ptile < 0:
            if a == REST:
                if not self._nolog:
                    self.emit(None, f"S{self.t}: {PNAME[p]} rests.")
                self.step += 1
                return
            self.ptile = a - TILE0
            plots = self._plots(p)
            if len(plots) == 1:
                self._plant(p, plots[0])
            return
        r = (self.t - 1) % self.R
        self._plant(p, r * self.P + a - PLOT0)

    def _plant(self, p, cell):
        slot = self.ptile
        self.ptile = -1
        v = self.hand[p].pop(slot)
        src = self.hsrc[p].pop(slot)
        e = len(self.ev)
        self.ev.append(v)
        t = self.t
        if self.own[cell] < 0:
            kind, removed = "plant", -1
            self.own[cell] = p
            self.nt += 1
            self.tr[cell] = self.nt
            self.mat[cell] = t + self.M
        else:
            kind = "graft"
            removed = self.ev[self.ep[cell]]
            old = self.ep[cell]
        self.ep[cell] = e
        if not self._nolog:
            self.eo.append((p, src, cell, t))
            li = self._lis()
            d = ("pl", t, cell, kind, src, v, removed)
            self.emit(p, self._render(d), d)
            if kind == "plant":
                self.emit(1 - p, f"S{t}: {PNAME[p]} plants at {self.cname(cell)}.")
                self._fact(li, ("o", li[0], t), f"{self.cname(cell)}+{t}{PNAME[p][1]}")
            else:
                self.emit(1 - p, f"S{t}: {PNAME[p]} grafts {self.cname(cell)}; {VAR[removed]} removed.")
                self.rv.append(old)
                self._fact(li, ("o", li[0], t), f"{self.cname(cell)}g{t}")
                self._fact(li, ("v", old), f"{old}{VAR[removed][0]}")
        self.step += 1
        self.cq.append(("draw", p))

    def _fair_act(self, p, a):
        if a == STOP:
            self._fair_log(p, f"Fair {self.t}: {PNAME[p]} stops.")
            self.fleft[p] = 0
            self._fair_next()
            return
        if self.prow < 0:
            row = a - ROW0
            tg = self._targets(p, row)
            if len(tg) == 1:
                self._fair_do(p, tg[0])
            else:
                self.prow = row
            return
        cell = self.prow * self.P + a - PLOT0
        self.prow = -1
        self._fair_do(p, cell)

    def _fair_log(self, p, text):
        if not self._nolog:
            self.emit(None, text)

    def _fair_do(self, p, cell):
        self.prow = -1
        tree, e = self.tr[cell], self.ep[cell]
        v = self.ev[e]
        y, upo = self.fy.get(tree, (0, -1))
        if self.own[cell] == p:
            g = 1 + y
            self.score[p] += g
            self.own[cell] = -1
            self.ep[cell] = -1
            self.tr[cell] = -1
            if not self._nolog:
                li = self._lis()
                self.emit(None, f"Fair {self.t}: {PNAME[p]} crops {self.cname(cell)} ({VAR[v]}), +{g}.")
                self.rv.append(e)
                self._fact(li, ("o", li[0], self.t), f"{self.cname(cell)}x{self.t}")
                self._fact(li, ("v", e), f"{e}{VAR[v][0]}")
        else:
            ok = upo == p and y > 0
            self.levied = self.levied | {tree}
            if ok:
                self.score[p] += y
                self.nocrop = self.nocrop | {tree}
            else:
                self.score[p] -= 2
            if not self._nolog:
                li = self._lis()
                res = f"succeeds, +{y}" if ok else "fails, -2"
                self.emit(None, f"Fair {self.t}: {PNAME[p]} levies {self.cname(cell)} ({VAR[v]}), {res}.")
                self.rv.append(e)
                self._fact(li, ("v", e), f"{e}{VAR[v][0]}")
        self.fleft[p] -= 1
        self._fair_next()

    def _fair_next(self):
        p = self.fturn
        for q in (1 - p, p):
            if self.fleft[q] > 0:
                if not self._targets(q):
                    self._fair_log(q, f"Fair {self.t}: {PNAME[q]} stops.")
                    self.fleft[q] = 0
                    continue
                self.fturn = q
                return
        self.fair = False
        self.fy = None
        if self.t >= self.N:
            self.done = True
        else:
            self.cq.append(("season",))

    def _do_chance(self, a):
        e = self.cq.pop(0)
        k = e[0]
        if k == "draw":
            p = e[1]
            self.hand[p].append(a)
            src = -1 if self._nolog else len(self._hist)
            self.hsrc[p].append(src)
            if not self._nolog:
                d = ("d", self.t, src, a)
                self.emit(p, self._render(d), d)
        elif k == "fly":
            self._fly(e[1], a)
        elif k == "fs":
            self.fs = a
        elif k == "fm":
            self.fm = a + 1
            self._start_fair()

    def _snap(self, r):
        t = self.t
        out = []
        for c in range(r * self.P, (r + 1) * self.P):
            o = self.own[c]
            out.append((self.tr[c], self.ep[c], o) if o >= 0 and self.mat[c] <= t else None)
        return tuple(out)

    def _fly(self, r, f):
        snap = self._snap(r)
        edges = flight_edges(self.SEG, f, snap)
        s = [0, 0]
        ev = self.ev
        for _, re_, ro, ue, _ in edges:
            s[ro] += CTL[ev[ue]][ev[re_]]
        self.fc.append((self.t, r, f, edges, s[0], s[1]))
        if not self._nolog:
            self.oc.append(snap)
            a, L = self.SEG[f // 2]
            li = self._lis()
            d = "east" if f % 2 == 0 else "west"
            self.emit(None, f"S{self.t} Row {ROWS[r]}: bees {a + 1}-{a + L} {d}; fruit P1 {s[0]}, P2 {s[1]}.")
            self._fact(li, ("f", len(self.fc) - 1), f"{ROWS[r]}{self.t}:{a + 1}{'e' if f % 2 == 0 else 'w'}{L} {s[0]}/{s[1]}")

    def _settle(self):
        while True:
            if self.cq:
                e = self.cq[0]
                if e[0] == "season":
                    self.cq.pop(0)
                    self._new_season()
                    continue
                if e[0] == "endbees":
                    self.cq.pop(0)
                    self._end_bees()
                    continue
                return
            if self.done or self.fair:
                return
            if self.step >= 2:
                self.step = 2
                if self.t > self.M:
                    self.cq += [("fly", r) for r in range(self.R)]
                self.cq.append(("endbees",))
                continue
            if self.ptile < 0:
                p = self._orch_actor()
                if not self._plots(p):
                    if not self._nolog:
                        self.emit(None, f"S{self.t}: {PNAME[p]} rests.")
                    self.step += 1
                    continue
            return

    def _new_season(self):
        self.t += 1
        self.step = 0
        if not self._nolog:
            for p in (0, 1):
                self.tstart[p].append(len(self._obs[p]))
            self.emit(None, f"Season {self.t}: planting row {ROWS[(self.t - 1) % self.R]}.")

    def _end_bees(self):
        if self.t in self.FAIRS:
            self.cq += [("fs",), ("fm",)]
        elif self.t >= self.N:
            self.done = True
        else:
            self.cq.append(("season",))

    def _start_fair(self):
        self.fno += 1
        self.fair = True
        self.levied = frozenset()
        self.nocrop = frozenset()
        self.fy = self._yields()
        lead = 1 if self.fno % 2 == 1 else 0
        self.fleft = [2, 2]
        if not self._nolog:
            self.emit(None, f"Fair {self.t}: season {self.fs}, mark {self.fm}.")
        self.fturn = 1 - lead
        self._fair_next()

    def _yields(self):
        """tree -> (Y, pollinator owner) for the Fair's season and mark."""
        ev = self.ev
        m = self.fm - 1
        out = {}
        for tree, re_, _, ue, uo in self.season_edges(self.fs):
            vu = ev[ue]
            y = CTL[vu][ev[re_]] * (2 if HASM[vu][m] else 1)
            out[tree] = (y, uo)
        return out

    def season_edges(self, s):
        R = self.R
        base = (s - self.M - 1) * R
        out = []
        unk = self._unk
        for r in range(R):
            i = base + r
            if unk is None or i >= unk.nfc or i in unk.KF:
                out.extend(self.fc[i][3])
            else:
                out.extend(self._lazy_edges(s, r, i))
        return out

    def _lazy_edges(self, s, r, i):
        key = (s, r)
        lz = self._lz
        if key in lz:
            return lz[key]
        unk = self._unk
        f = random.Random(hash((unk.seed, s, r))).randrange(self.NF)
        if s >= unk.SC:
            snap = self.oc[i]
        else:
            snap = [None] * self.P
            for plot, tree, e, o, ps in unk.base[r]:
                if ps + self.M <= s:
                    snap[plot] = (tree, e, o)
        ed = flight_edges(self.SEG, f, snap)
        lz[key] = ed
        return ed

    # ------------------------------------------------------------ scoring
    def _returns(self):
        return [1.0, -1.0] if self.score[0] + 0.5 > self.score[1] else [-1.0, 1.0]

    def fairs_left(self):
        return len(self.FAIRS) - self.fno + (1 if self.fair else 0)

    def heuristic(self, player):
        h = float(self.score[0] - self.score[1]) + 0.5
        wf = min(1.0, 0.35 * self.fairs_left())
        if wf > 0:
            own, ep, ev, mat, P, q, t = self.own, self.ep, self.ev, self.mat, self.P, self._q, self.t
            for c in range(len(own)):
                o = own[c]
                if o < 0:
                    continue
                v = ev[ep[c]]
                pl = c % P
                e = 0.0
                for nb in (c - 1, c + 1):
                    if (nb == c - 1 and pl == 0) or (nb == c + 1 and pl == P - 1):
                        continue
                    on = own[nb]
                    if on < 0:
                        continue
                    x = q[pl][nb % P] * CTL[ev[ep[nb]]][v]
                    e += x
                    if on != o:                       # the pollinator's owner may levy this tree
                        lv = 0.3 * x * wf
                        h += lv if on == 0 else -lv
                val = wf * (1.0 + 1.5 * e)
                if mat[c] > t:
                    val *= 0.6
                h += val if o == 0 else -val
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a == REST:
            return "Rest"
        if a < PLOT0:
            i = a - TILE0
            return f"Pick tile {i + 1} ({VAR[self.hand[player][i]]})" if i < len(self.hand[player]) else f"Pick tile {i + 1}"
        if a < ROW0:
            r = self.prow if self.fair and self.prow >= 0 else (self.t - 1) % self.R
            return f"Plot {ROWS[r]}{a - PLOT0 + 1}"
        if a == STOP:
            return "Stop (end your Fair actions)"
        return f"Fair action in row {ROWS[a - ROW0]} (then choose the plot)"

    def status_text(self, player):
        opp = 1 - player
        t = self.t
        L = [f"You are {PNAME[player]} (Player {player}). Season {min(max(t, 1), self.N)} of {self.N}; planting row "
             f"{ROWS[(max(t, 1) - 1) % self.R]}. Score: you {self.score[player]}, opponent {self.score[opp]} "
             f"(P1 has komi 0.5). Fairs still to come: {self.fairs_left()}."]
        if self.done:
            L.append("Game over.")
        elif self.cq:
            L.append("Chance is acting.")
        elif self.fair:
            lv = ", ".join(self.cname(c) for c in range(len(self.own)) if self.own[c] >= 0 and self.tr[c] in self.levied)
            L.append(f"Fair after season {t}: judged season {self.fs}, mark {self.fm}. Actions left: you "
                     f"{self.fleft[player]}, opponent {self.fleft[opp]}. Levied at this Fair: {lv or 'none'}. "
                     f"{'You act' if self.fturn == player else 'Opponent acts'}"
                     + (f" (row {ROWS[self.prow]} chosen, pick the plot)." if self.prow >= 0 else "."))
        else:
            who = self._orch_actor()
            L.append(f"Orchard: {'you' if who == player else 'opponent'} to act"
                     + (f" (tile {self.ptile + 1} chosen, pick the plot)." if self.ptile >= 0 and who == player else "."))
        L.append("Your hand: " + (", ".join(VAR[v] for v in self.hand[player]) or "empty") + ".")
        L.append(f"Orchard (plot: owner, s = sapling / m = mature, your scions named):")
        for r in range(self.R):
            parts = []
            for c in range(r * self.P, (r + 1) * self.P):
                o = self.own[c]
                if o < 0:
                    parts.append(f"{c % self.P + 1}:.")
                    continue
                st = "m" if self.mat[c] <= t else "s"
                nm = f"({VAR[self.ev[self.ep[c]]]})" if o == player else ""
                parts.append(f"{c % self.P + 1}:{PNAME[o]}{st}{nm}")
            L.append(f"Row {ROWS[r]}: " + " ".join(parts))
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        fl = []
        for (s, r, f, _, s0, s1) in self.fc:
            a, Ln = self.SEG[f // 2]
            fl.append(f"{ROWS[r]}{s}:{a + 1}{'e' if f % 2 == 0 else 'w'}{Ln} {s0}/{s1}")
        occ = []
        for i, (o, _src, cell, t0) in enumerate(self.eo):
            occ.append(f"{self.cname(cell)}:{PNAME[o]}@{t0}#{i}")
        rv = [f"#{e}={VAR[self.ev[e]]}" for e in self.rv]
        return ("Flights (row season: start, direction, length, fruit P1/P2): " + " ".join(fl) + ". Epochs (plot, "
                "owner, start season, id): " + " ".join(occ) + ". Shown tiles: " + " ".join(rv) + ".")

    # ------------------------------------------------------------ memory views
    def starts(self, p):
        return self.tstart[p].tolist()

    def next_use(self, item, t):
        return 0

    def known_all(self, p):
        return 0

    def facts(self, p):
        return [(li, fid, c, fid[0]) for li, fid, c in self.fl[p]]

    def fact_cost(self, fid):
        return self._fcost.get(fid, 0.0)

    def summary_size(self, p):
        seen = {}
        for _, fid, c in self.fl[p]:
            seen[fid] = c
        return sum(seen.values())

    def summary_facts(self, p, budget):
        """Orchard events and reveals first; flights dropped oldest first (module doc)."""
        fl = list(self.fl[p])
        other = sum(c for _, f, c in fl if f[0] != "f")
        held = set()
        if other <= budget:
            held = {f for _, f, _ in fl if f[0] != "f"}
            room = budget - other
            for _, f, c in reversed(fl):
                if f[0] == "f":
                    if c > room:
                        break
                    held.add(f)
                    room -= c
            return held
        room = budget
        for _, f, c in reversed(fl):
            if f[0] != "f":
                if c > room:
                    break
                held.add(f)
                room -= c
        return held

    def _season_of_li(self, p, li):
        import bisect
        st = self.tstart[p].tolist()
        return bisect.bisect_right(st, li)      # seasons are 1-based: index of the season containing li

    def memory_view(self, p, mode):
        key = (self.information_state_string(p), p, mode)
        v = _VCACHE.get(key)
        if v is not None:
            return v
        facts = list(self.fl[p])
        o = 1 - p
        revealed = set(self.rv)
        own_cur = {self.ep[c] for c in range(len(self.own)) if self.own[c] == p}
        nfc = len(self.fc)
        if mode is None:
            v = View((f for _, f, _ in facts), True)
            v.SC = 0
            v.KF = None
            known = revealed | {e for e, x in enumerate(self.eo) if x[0] == p}
        else:
            if mode[0] == "s":
                held = self.summary_facts(p, mode[1])
                dropped_o = [f[2] for _, f, _ in facts if f[0] == "o" and f not in held]
                SC = (max(dropped_o) + 1) if dropped_o else 0
            else:
                cut = self._window_cut(p, mode)
                held = {f for li, f, _ in facts if li >= cut}
                st = self.tstart[p].tolist()
                SC = next((s + 1 for s, li in enumerate(st) if li >= cut), self.t + 1)
            v = View(held, False)
            v.SC = SC
            v.KF = frozenset(f[1] for f in held if f[0] == "f" and self.fc[f[1]][0] >= SC)
            known = own_cur | {f[1] for f in held if f[0] == "v"}
        v.known = known
        # per-row inference over the unknown epochs that appear in remembered flights
        R = self.R
        rows = {}
        KF = v.KF
        ev = self.ev
        percons = [[] for _ in range(R)]
        for i in range(nfc):
            if KF is not None and i not in KF:
                continue
            s, r, f, edges, s0, s1 = self.fc[i]
            if any(e[1] not in known or e[3] not in known for e in edges):
                percons[r].append(i)
        for r in range(R):
            if not percons[r]:
                continue
            vset = []
            for i in percons[r]:
                for e in self.fc[i][3]:
                    for x in (e[3], e[1]):
                        if x not in known and x not in vset:
                            vset.append(x)
            cellof = {x: self.eo[x][2] for x in vset}
            vset.sort(key=lambda x: (cellof[x], x))
            idx = {x: j for j, x in enumerate(vset)}
            cons = []
            for i in percons[r]:
                _, _, _, edges, s0, s1 = self.fc[i]
                tg = [s0, s1]
                terms = []
                close = 0
                for _, re_, ro, ue, _ in edges:
                    a = idx.get(ue)
                    b = idx.get(re_)
                    if a is None and b is None:
                        tg[ro] -= CTL[ev[ue]][ev[re_]]
                        continue
                    terms.append((ro, a if a is not None else -1 - ev[ue], b if b is not None else -1 - ev[re_]))
                    close = max(close, a if a is not None else 0, b if b is not None else 0)
                cons.append((close, tuple(terms), tg[0], tg[1]))
            vt = tuple(vset)
            A = cached_enum(vt, cons)
            STATS["rows"] += 1
            if not len(A):
                STATS["empty"] += 1
                continue
            rows[r] = (vt, A)
        v.rows = rows
        _VCACHE[key] = v
        if len(_VCACHE) > 32:
            _VCACHE.popitem(last=False)
        return v

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        o = 1 - player
        vals = list(self.ev)
        known = view.known
        fixed = set(known)
        nrng = None
        for r, (vt, A) in view.rows.items():
            row = A[rng.randrange(len(A))]
            for x, val in zip(vt, row.tolist()):
                vals[x] = val
                fixed.add(x)
        for e in range(len(vals)):
            if e not in fixed and (not view.full or self.eo[e][0] == o):
                vals[e] = rng.randrange(6)
        # the opponent's hand
        newhand = [rng.randrange(6) for _ in self.hand[o]]
        w.hand[o] = newhand
        w.ev = vals
        if view.full:
            hsub = {}
            srcval = {}
            for e, (ow, src, _, _) in enumerate(self.eo):
                if ow == o and vals[e] != self.ev[e]:
                    srcval[src] = vals[e]
            for src, val in zip(self.hsrc[o], newhand):
                srcval[src] = val
            for src, val in srcval.items():
                hsub[src] = val
            newpd = []
            for li, d in self._pd[o]:
                if d[0] == "d":
                    if d[2] in srcval:
                        d = ("d", d[1], d[2], srcval[d[2]])
                elif d[4] in srcval:
                    d = d[:5] + (srcval[d[4]],) + d[6:]
                newpd.append((li, d))
            w._rewrite_private(o, newpd, hsub)
        else:
            w._unk = self._make_unk(rng, view)
            w._lz = {}
        if self.fair:
            w.fy = w._yields()
        return w

    def _make_unk(self, rng, view):
        SC = view.SC
        R, P, M = self.R, self.P, self.M
        base = [[] for _ in range(R)]
        if SC > M + 1:
            last = len(self.fc) // R + M          # last season with flights
            for r in range(R):
                if SC <= last:
                    snap = self.oc[(SC - M - 1) * R + r]
                    top = SC
                else:
                    snap = self._snap(r)
                    top = self.t
                for plot, x in enumerate(snap):
                    if x is not None:
                        ps = rng.randint(1, max(1, top - M))
                        base[r].append((plot, x[0], x[1], x[2], ps))
        return Unk(rng.getrandbits(32), SC, view.KF, len(self.fc), base)

    def _fast_resample(self, player, rng):
        if self.t == 0:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "scionwood_fair.md").read_text(encoding="utf-8")


class ScionGame(SCGame):
    R, P, N, M, FS, FE, TOKR = 14, 8, 110, 12, 40, 10, 2.11
    STATE_CLS = ScionState
    NUM_DISTINCT_ACTIONS = STOP + 1

    @classmethod
    def finish(cls):
        cls.MAX_CHANCE_OUTCOMES = max(cls.N + 1, 30)
        nf = len(range(cls.FS, cls.N + 1, cls.FE))
        cls.MAX_GAME_LENGTH = 4 * cls.N + 10 * nf
        fairs = list(range(cls.FS, cls.N + 1, cls.FE))
        cls.RULES = _RULES.format(R=cls.R, P=cls.P, N=cls.N, M=cls.M, M1=cls.M + 1, NF=2 * len(segments(cls.P)),
                                  FAIRS=", ".join(map(str, fairs)))
        return cls


def _level(lv, **kw):
    return type(f"ScionGame{lv}", (ScionGame,), {"SHORT_NAME": f"scionwood_fair_{lv}",
                                                 "LONG_NAME": f"Scionwood Fair (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, R=4, P=6, N=30, M=6, FS=12, FE=6, TOKR=2.0),
    1: _level(1, R=12, P=8, N=110, M=12, FS=40, FE=10, TOKR=2.09),
    2: _level(2, R=18, P=8, N=150, M=12, FS=40, FE=10, TOKR=2.14),
    3: _level(3, R=20, P=8, N=250, M=12, FS=40, FE=10, TOKR=2.15),
}
