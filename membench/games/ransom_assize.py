"""Ransom Assize (batch-5 design cand5_09), v0.2 memory track: two houses swap blocks of hooded hostages;
the receiver must unhood one (it fixes the crossing's weight and may ransom the hostage home), and random
writs later judge old crossings by who holds most of their members now.

Rules as in the design, with these choices:
  * **Design-stage revision (judge, batch 5):** rows are capped at N/2 + 6 (a hostage that would enter a
    full row enters the other row instead, at a random gap: the design names the cap, not what happens
    at it), and writs cite only crossings with at least MINR members in each row at issue time. The
    judge's "at least 3" is for B = 9; at load 0 (B = 5) two rows cannot both hold 3 of 5, so MINR =
    ceil(B / 3) (3 at B = 9, 2 at B = 5).
  * The cap also guarantees that a sender's row always holds more than B hostages (at a send nothing is
    in transit, so the row holds at least N - cap >= B + 1), so "send the whole row" never happens and
    every send has at least two choices (no forced decisions).
  * T is even, so Ash (Player 0) opens with a send and makes the final unhood (the design's seat note).
  * Insertion gaps are public (rows are visible) but not written in the log (the design's log lines do
    not name them); the information-state key carries a digest of them.
  * Rulings are logged with the holder's count; they are not used as constraints by the forgetful
    samplers (documented approximation, as in the design's partial view: memberships of forgotten
    crossings are uniform B-subsets).

Hidden information: each house knows the current ranks of its own born hostages. A rank is shown when the
hostage is unhooded and stays valid until the hostage is next ransomed and re-hooded. Full-memory worlds
are exact: every opponent-born roll not shown since it was made is uniform 1-4 (ranks are i.i.d. and
re-rolled on ransom); everything else is public. The opponent's private lines (initial ranks, re-hood
rolls) and the recorded chance outcomes are rewritten so that the world replays identically.

Memory conditions (``memory_view``): facts are crossing members (send line), witness and weight (unhood
line) and shown ranks of opponent-born hostages that are still valid. A forgotten crossing's members are
a uniform B-subset of all hostages (its witness, if remembered, included); a forgotten witness is uniform
among the members and a forgotten weight uniform 1-4; a forgotten rank is uniform. Summary (``sB``): a
streaming note with no foresight (writ citations are random): a crossing is one unit (members + witness
+ weight); when over budget the lightest unpinned crossing is dropped first, ties oldest first; a crossing
cited by a pending writ is pinned while the writ is pending (if it is still held); valid shown ranks are
cheap and dropped last; an obsolete rank (re-hooded) frees its space.

Action ids: 0..B-1 unhood member i (announced order); SEND0 + s = send the block starting at position
s + 1 (s < 25). Chance outcomes: rank 0-3, hostage id (row order at setup), gap 0..len(row), crossing id
(writ citation).
"""

from __future__ import annotations

import heapq
import math
from collections import OrderedDict
from pathlib import Path

import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
HOUSE = ("Ash", "Briar")
SEND0 = 9
MAXSTART = 25
# Qwen2.5 tokens of a fact in a compact note ("c73: 4 19 22 9 27 31 2 40 17" ; "w22 r3" ; "22=3"),
# estimated per fact from its text (Qwen splits digits: ~1 token per digit or separator); see NOTE_RATIO.
NOTE_RATIO = 0.93        # measured: aids text 9.29k exact Qwen vs 10.0k estimated (load 1)


def note_cost(text: str) -> float:
    return NOTE_RATIO * (len(text) + 1)


def _sig(x):
    return 1.0 / (1.0 + math.exp(-x))


class View:
    __slots__ = ("mask", "cons", "full")

    def __init__(self, cons, full):
        self.mask = 0
        self.cons = frozenset(cons)
        self.full = full


_VCACHE: "OrderedDict" = OrderedDict()


class RansomState(LongState):
    _MUT = ("rank", "loc", "score", "cq", "c0", "c1", "mem", "cur_roll", "W")
    _NEST = ("row",)
    _PLOGS = ("cm", "cw", "rl")           # game records (not logs): copied on clone, kept in rollouts
    _LOGS2 = ("tstart", "ev")
    TOK_RATIO = 2.03        # measured, greedy self-play load 1

    def clone(self):
        new = LongState.clone(self)
        nd = new.__dict__
        for k in self._PLOGS:
            nd[k] = nd[k].copy()
        return new

    # ------------------------------------------------------------ setup
    def _setup(self):
        g = type(self.get_game())
        self.N, self.B, self.T, self.A, self.D = g.N, g.B, g.T, g.A, g.D
        self.TOK_RATIO = g.TOKR
        self.CAP = g.N // 2 + 6
        self.MINR = -(-g.B // 3)
        self.HALF = g.B // 2 + 1
        self.HN = g.N // 2
        N = self.N
        self.rank = [0] * (N + 1)
        self.loc = [-1] * (N + 1)
        self.row = [[], []]
        self.score = [0, 0]
        self.c0, self.c1 = [], []
        self.mem = [()] * (N + 1)
        self.W = [0.0] * (N + 1)
        self.cur_roll = [-1] * (N + 1)
        self.cm = Log()          # crossing k -> members (cm[k-1])
        self.cw = Log()          # crossing k -> (witness, weight), set at its unhood
        self.rl = Log()          # rolls: (hist index, hostage, rank)
        self.tstart = [Log(), Log()]
        self.ev = [Log(), Log()]  # summary events per player: ("f", li, fid, cost, item) / ("pin"|"unpin", k) / ("inv", fid)
        self.writs = ()          # pending (number, crossing, due turn)
        self.nwrit = 0
        self.t = 0
        self.phase = 1
        self.pend = ()
        self.pend_k = 0
        self.done = False
        self.revealed = frozenset()   # roll hist indices shown at an unhood (only kept with logs)
        self._xdig = 0
        self.cq = [("rk", h) for h in range(1, N + 1)]

    def born(self, h):
        return 0 if h <= self.HN else 1

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        return (self.t - 1) % 2

    def _eligible(self):
        c0, c1, m = self.c0, self.c1, self.MINR
        return [k for k in range(1, self.t - self.A + 1) if c0[k - 1] >= m and c1[k - 1] >= m]

    def _ins_target(self, house):
        return house if len(self.row[house]) < self.CAP else 1 - house

    def _chance(self):
        e = self.cq[0]
        k = e[0]
        if k in ("rk", "rh"):
            o = range(4)
        elif k == "ord":
            o = [h for h in self._own(e[1]) if self.loc[h] < 0]
        elif k == "ins":
            o = range(len(self.row[self._ins_target(e[2])]) + 1)
        else:
            o = self._eligible()
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _own(self, house):
        return range(1, self.HN + 1) if house == 0 else range(self.HN + 1, self.N + 1)

    def _visible(self, actor, action):
        if actor == CHANCE and self.cq[0][0] in ("rk", "rh"):
            b = self.born(self.cq[0][1])
            return (b == 0, b == 1)
        return (True, True)

    def _legal(self, p):
        if self.phase == 0:
            return list(range(len(self.pend)))
        return [SEND0 + s for s in range(min(MAXSTART, len(self.row[p]) - self.B + 1))]

    def information_state_string(self, player=None):
        if player is None:
            player = self.current_player()
        return LongState.information_state_string(self, player) + f"|{self._xdig}"

    # ------------------------------------------------------------ text
    def _render(self, d):
        if d[0] == "init":
            _, house, ranks = d
            own = self._own(house)
            return (f"Your {HOUSE[house]}-born hostages' ranks (private): "
                    + ", ".join(f"{h}:{r}" for h, r in zip(own, ranks)) + ".")
        _, t, h, r, _hidx = d
        return f"T{t}: {h} is re-hooded; its new rank is {r} (private)."

    def _pub(self, text):
        """Public line; returns its log index per player."""
        li = (len(self._obs[0]), len(self._obs[1]))
        self.emit(None, text)
        return li

    def _fact(self, p, li, fid, cost, item):
        self.ev[p].append(("f", li, fid, cost, item))

    # ------------------------------------------------------------ dynamics
    def _do(self, actor, a):
        if actor == CHANCE:
            self._do_chance(a)
        elif self.phase == 0:
            self._unhood(actor, a)
        else:
            self._send(actor, a - SEND0)
        self._settle()

    def _unhood(self, h, i):
        k = self.pend_k
        w = self.pend[i]
        wt = self.rank[w]
        sender = 1 - h
        b = self.born(w)
        ransomed = b == sender
        self.cw.append((w, wt))
        for m in self.cm[k - 1]:
            self.W[m] += wt
        if not self._nolog:
            self.revealed = self.revealed | {self.cur_roll[w]}
            txt = (f"T{self.t}: {HOUSE[h]} unhoods {w} ({HOUSE[b]}-born), rank {wt}, witness of crossing {k}"
                   + (f"; {w} is ransomed and re-hooded." if ransomed else "."))
            li = self._pub(txt)
            for p in (0, 1):
                self._fact(p, li[p], ("w", k), note_cost(f"w{w} r{wt}"), k)
                if b != p and not ransomed:
                    self._fact(p, li[p], ("r", self.cur_roll[w]), note_cost(f"{w}={wt}"), ("r", w))
        q = []
        if ransomed:
            q += [("rh", w), ("ins", w, sender)]
        q += [("ins", m, h) for m in self.pend if not (ransomed and m == w)]
        self.pend = ()
        self.phase = 1
        if self.t > self.T:
            q.append(("final",))
        self.cq += q

    def _send(self, h, s):
        t = self.t
        r = self.row[h]
        block = tuple(r[s:s + self.B])
        self.row[h] = r[:s] + r[s + self.B:]
        c = self.c0 if h == 0 else self.c1
        for m in block:
            self.loc[m] = 2
            for k in self.mem[m]:
                c[k - 1] -= 1
            self.mem[m] = self.mem[m] + (t,)
        self.cm.append(block)
        self.c0.append(0)
        self.c1.append(0)
        self.pend = block
        self.pend_k = t
        if not self._nolog:
            li = self._pub(f"T{t}: {HOUSE[h]} sends crossing {t} to {HOUSE[1 - h]}: {', '.join(map(str, block))}.")
            txt = f"c{t}: " + " ".join(map(str, block))
            for p in (0, 1):
                self._fact(p, li[p], ("c", t), note_cost(txt), t)
        self.cq += [("writ", t), ("writ", t), ("rule", t)]

    def _do_chance(self, a):
        e = self.cq.pop(0)
        k = e[0]
        if k == "rk" or k == "rh":
            h = e[1]
            self.rank[h] = a + 1
            if not self._nolog:
                hidx = len(self._hist)
                self.cur_roll[h] = hidx
                self.rl.append((hidx, h, a + 1))
                if k == "rh":
                    b = self.born(h)
                    d = ("rh", self.t, h, a + 1, hidx)
                    self.emit(b, self._render(d), d)
                    # the opponent's old rank fact about h is obsolete
                    for p in (0, 1):
                        self.ev[p].append(("inv", h))
            if k == "rk" and h == self.N:
                if not self._nolog:
                    for house in (0, 1):
                        d = ("init", house, tuple(self.rank[x] for x in self._own(house)))
                        self.emit(house, self._render(d), d)
                self.cq += [("ord", 0, i) for i in range(self.HN)] + [("ord", 1, i) for i in range(self.N - self.HN)]
        elif k == "ord":
            house = e[1]
            self.row[house].append(a)
            self.loc[a] = house
            self._xdig = hash((self._xdig, a))
            if house == 1 and len(self.row[1]) == self.N - self.HN:
                if not self._nolog:
                    self._pub(f"Rows laid. Ash row: {' '.join(map(str, self.row[0]))}. "
                              f"Briar row: {' '.join(map(str, self.row[1]))}.")
                self._new_turn()
        elif k == "ins":
            m, house = e[1], e[2]
            tgt = self._ins_target(house)
            self.row[tgt].insert(a, m)
            self.loc[m] = tgt
            c = self.c0 if tgt == 0 else self.c1
            for x in self.mem[m]:
                c[x - 1] += 1
            self._xdig = hash((self._xdig, m, a))
        elif k == "writ":
            t = e[1]
            self.nwrit += 1
            due = t + self.D
            self.writs = self.writs + ((self.nwrit, a, due),)
            if not self._nolog:
                self._pub(f"T{t}: Writ {self.nwrit} cites crossing {a}, due T{due}.")
                for p in (0, 1):
                    self.ev[p].append(("pin", a))

    def _settle(self):
        while self.cq:
            e = self.cq[0]
            if e[0] == "writ":
                if self.t - self.A < 1 or not self._eligible():
                    self.cq.pop(0)
                    continue
                return
            if e[0] == "rule":
                self.cq.pop(0)
                self._rule(lambda due: due == self.t)
                self._new_turn()
                continue
            if e[0] == "final":
                self.cq.pop(0)
                self._rule(lambda due: True)
                self.done = True
                continue
            return

    def _rule(self, is_due):
        keep = []
        for wr in self.writs:
            no, k, due = wr
            if not is_due(due):
                keep.append(wr)
                continue
            n0, n1 = self.c0[k - 1], self.c1[k - 1]
            w, wt = self.cw[k - 1]
            x = 0 if n0 >= self.HALF else (1 if n1 >= self.HALF else -1)
            if x >= 0:
                wit = self.loc[w] == x
                g = wt * (2 if wit else 1)
                self.score[x] += g
            if not self._nolog:
                if x >= 0:
                    txt = (f"T{self.t}: Writ {no} on crossing {k}: {HOUSE[x]} holds {(n0, n1)[x]} of {self.B}"
                           f"{' and the witness' if wit else ''}, scores {g}.")
                else:
                    txt = f"T{self.t}: Writ {no} on crossing {k}: no majority (Ash {n0}, Briar {n1})."
                self._pub(txt)
                for p in (0, 1):
                    self.ev[p].append(("unpin", k))
        self.writs = tuple(keep)

    def _new_turn(self):
        self.t += 1
        if not self._nolog:
            for p in (0, 1):
                self.tstart[p].append(len(self._obs[p]))
        if self.t > self.T:
            self.phase = 0           # final unhood of crossing T
        else:
            self.phase = 0 if self.t > 1 else 1

    # ------------------------------------------------------------ scoring
    def _returns(self):
        return [1.0, -1.0] if self.score[0] > self.score[1] else [-1.0, 1.0]

    def heuristic(self, player):
        h = float(self.score[0] - self.score[1]) - 0.5
        half = self.HALF - 0.5
        c0, c1, loc, cw = self.c0, self.c1, self.loc, self.cw
        t = self.t
        for _, k, due in self.writs:
            w, wt = cw[k - 1]
            p0 = _sig(1.5 * (c0[k - 1] - half))
            p1 = _sig(1.5 * (c1[k - 1] - half))
            lw = loc[w]
            v = wt * (p0 * (2 if lw == 0 else 1) - p1 * (2 if lw == 1 else 1))
            h += v / (1.0 + 0.05 * max(0, due - t))
        # later citations: linear custody value of every unhooded crossing (hostage weight sums)
        nold = max(t + self.D - self.A, self.D)
        cf = 2.0 * min(self.T - t + 1, 2 * self.D) / nold
        if cf > 0:
            W = self.W
            s = 0.0
            for m in range(1, self.N + 1):
                lm = loc[m]
                if lm == 0:
                    s += W[m]
                elif lm == 1:
                    s -= W[m]
            h += 0.5 * cf * s / self.B
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a < SEND0:
            return f"Unhood {self.pend[a]} as the witness of crossing {self.pend_k}" if a < len(self.pend) else f"Unhood member {a + 1}"
        s = a - SEND0
        r = self.row[player]
        return f"Send the block at positions {s + 1}-{s + self.B}: " + ", ".join(map(str, r[s:s + self.B]))

    def status_text(self, player):
        opp = 1 - player
        L = [f"You are {HOUSE[player]} (Player {player}); hostages 1-{self.HN} are Ash-born, {self.HN + 1}-{self.N} "
             f"Briar-born. Turn {min(self.t, self.T)} of {self.T}. Score: you {self.score[player]}, opponent "
             f"{self.score[opp]} (Briar has komi 0.5)."]
        if self.done:
            L.append("Game over.")
        elif self.cq:
            L.append("Chance is acting.")
        else:
            mover = (self.t - 1) % 2
            who = "You" if mover == player else HOUSE[mover]
            if self.phase == 0:
                L.append(f"{who} must unhood crossing {self.pend_k} (choose its witness).")
            else:
                L.append(f"{who} must send a block of {self.B} consecutive hostages starting at one of the first "
                         f"{min(MAXSTART, len(self.row[mover]) - self.B + 1)} positions.")
        for hs in (0, 1):
            L.append(f"{HOUSE[hs]} row ({len(self.row[hs])}): " + " ".join(map(str, self.row[hs])))
        if self.pend:
            L.append(f"Crossing {self.pend_k} in transit (members in announced order): {', '.join(map(str, self.pend))}.")
        own = self._own(player)
        L.append("Your born hostages' current ranks: " + " ".join(f"{h}:{self.rank[h]}" for h in own) + ".")
        L.append("Pending writs: " + ("; ".join(f"writ {no} cites crossing {k}, due T{due}" for no, k, due in self.writs)
                                      if self.writs else "none") + ".")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def aids_text(self, player):
        lines = []
        for k in range(1, len(self.cm) + 1):
            s = f"c{k}: " + " ".join(map(str, self.cm[k - 1]))
            if k <= len(self.cw):
                w, wt = self.cw[k - 1]
                s += f" | w{w} r{wt}"
            lines.append(s)
        kn = self._known_ranks(player, None)
        return ("Crossing ledger (members | witness and weight): " + "; ".join(lines) + ". Valid shown ranks of "
                "opponent-born hostages: " + (" ".join(f"{h}={r}" for h, r in sorted(kn.items())) or "none") + ".")

    # ------------------------------------------------------------ memory views
    def starts(self, p):
        return self.tstart[p].tolist()

    def next_use(self, item, t):
        return 0

    def known_all(self, p):
        return 0

    def facts(self, p):
        cur = self.cur_roll
        out = []
        for e in self.ev[p]:
            if e[0] != "f":
                continue
            _, li, fid, cost, item = e
            if fid[0] == "r" and cur[item[1]] != fid[1]:
                continue
            out.append((li, fid, cost, item))
        return out

    def fact_cost(self, fid):
        return self._costs().get(fid, 0.0)

    def _costs(self):
        out = {}
        for p in (0, 1):
            for e in self.ev[p]:
                if e[0] == "f":
                    out[e[2]] = e[3]
        return out

    def summary_size(self, p):
        return sum(c for _, _, c, _ in self.facts(p))

    def summary_facts(self, p, budget):
        """Streaming note without foresight (see module doc)."""
        units = {}        # item -> [cost, prio, li, fids(list), pinned count, version]
        heap = []
        total = 0.0
        pins = {}         # crossing -> number of pending writs citing it
        cur = self.cur_roll

        def push(it):
            u = units[it]
            heapq.heappush(heap, (u[1], u[2], u[5], it))

        def drop_one():
            nonlocal total
            while heap:
                pr, li, ver, it = heapq.heappop(heap)
                u = units.get(it)
                if u is None or u[5] != ver or u[4] > 0:
                    continue
                total -= u[0]
                del units[it]
                return True
            if units:                                 # only pinned units left: drop the lightest
                it = min(units, key=lambda x: (units[x][1], units[x][2]))
                total -= units.pop(it)[0]
                return True
            return False

        for e in self.ev[p]:
            kind = e[0]
            if kind == "f":
                _, li, fid, cost, item = e
                u = units.get(item)
                if fid[0] == "c":
                    units[item] = [cost, 2.5, li, [fid], pins.get(item, 0), 0]
                    total += cost
                    push(item)
                elif fid[0] == "w":
                    if u is None:
                        continue                      # crossing already dropped: the note cannot rebuild it
                    wt = float(self.cw[item - 1][1])
                    u[0] += cost
                    u[1] = wt
                    u[3].append(fid)
                    u[5] += 1
                    total += cost
                    push(item)
                else:                                 # a shown rank
                    if u is not None:
                        total -= u[0]
                    units[item] = [cost, 10.0, li, [fid], 0, 0]
                    total += cost
                    push(item)
                while total > budget + 1e-9 and drop_one():
                    pass
            elif kind == "pin":
                k = e[1]
                pins[k] = pins.get(k, 0) + 1
                if k in units:
                    units[k][4] += 1
            elif kind == "unpin":
                k = e[1]
                pins[k] = pins.get(k, 0) - 1
                u = units.get(k)
                if u is not None:
                    u[4] -= 1
                    if u[4] == 0:
                        u[5] += 1
                        push(k)
            elif kind == "inv":
                it = ("r", e[1])
                u = units.pop(it, None)
                if u is not None:
                    total -= u[0]
        held = set()
        for it, u in units.items():
            for fid in u[3]:
                if fid[0] == "r" and cur[it[1]] != fid[1]:
                    continue
                held.add(fid)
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

    def _known_ranks(self, p, view):
        """Opponent-born hostages whose current rank p holds: {hostage: rank}."""
        out = {}
        cons = None if view is None or view.full else view.cons
        for li, fid, _, item in self.facts(p):
            if fid[0] == "r" and (cons is None or fid in cons):
                out[item[1]] = self.rank[item[1]]
        return out

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        o = 1 - player
        known = self._known_ranks(player, view)
        revealed = self.revealed if view.full else frozenset()
        vals, hsub = {}, {}
        for hidx, h, r in self.rl:
            if self.born(h) != o:
                continue
            if hidx in revealed or (hidx == self.cur_roll[h] and h in known):
                v = r
            else:
                v = rng.randint(1, 4)
            vals[hidx] = v
            hsub[hidx] = v - 1
        for h in self._own(o):
            w.rank[h] = vals[self.cur_roll[h]]
        newpd = []
        for li, d in self._pd[o]:
            if d[0] == "init":
                d = ("init", o, tuple(vals[self.cur_roll_init(h)] for h in self._own(o)))
            else:
                d = ("rh", d[1], d[2], vals[d[4]], d[4])
            newpd.append((li, d))
        w._rewrite_private(o, newpd, hsub)
        if not view.full:
            self._resample_crossings(w, rng, view)
        return w

    def cur_roll_init(self, h):
        return h - 1          # setup rank rolls are the first N chance outcomes

    def _resample_crossings(self, w, rng, view):
        cons = view.cons
        N, B = self.N, self.B
        nk = len(self.cm)
        cm, cw = [], []
        for k in range(1, nk + 1):
            mem = self.cm[k - 1]
            unh = k <= len(self.cw)
            kw = unh and ("w", k) in cons
            if k == self.pend_k and self.pend:
                pass                                  # in transit: shown in the status
            elif ("c", k) not in cons:
                if kw:
                    w0 = self.cw[k - 1][0]
                    rest = rng.sample([x for x in range(1, N + 1) if x != w0], B - 1)
                    mem = tuple(rng.sample([w0] + rest, B))
                else:
                    mem = tuple(rng.sample(range(1, N + 1), B))
            cm.append(mem)
            if unh:
                cw.append(self.cw[k - 1] if kw else (rng.choice(mem), rng.randint(1, 4)))
        w.cm = Log(tuple(cm))
        w.cw = Log(tuple(cw))
        memx = [[] for _ in range(N + 1)]
        c0, c1 = [0] * nk, [0] * nk
        Wt = [0.0] * (N + 1)
        loc = w.loc
        for k, mem in enumerate(cm, 1):
            wt = cw[k - 1][1] if k <= len(cw) else 0
            for m in mem:
                memx[m].append(k)
                if loc[m] == 0:
                    c0[k - 1] += 1
                elif loc[m] == 1:
                    c1[k - 1] += 1
                Wt[m] += wt
        w.mem = [tuple(x) for x in memx]
        w.c0, w.c1, w.W = c0, c1, Wt

    def _fast_resample(self, player, rng):
        if self.t == 0:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "ransom_assize.md").read_text(encoding="utf-8")


class RansomGame(SCGame):
    N, B, T, A, D, TOKR = 48, 9, 250, 24, 12, 2.03
    STATE_CLS = RansomState
    NUM_DISTINCT_ACTIONS = SEND0 + MAXSTART

    @classmethod
    def finish(cls):
        cls.MAX_CHANCE_OUTCOMES = max(cls.T, cls.N, cls.N // 2 + 7) + 1
        cls.MAX_GAME_LENGTH = 2 * cls.T + 1
        cls.RULES = _RULES.format(N=cls.N, B=cls.B, T=cls.T, A=cls.A, D=cls.D, CAP=cls.N // 2 + 6,
                                  HN=cls.N // 2, HN1=cls.N // 2 + 1, MINR=-(-cls.B // 3), HALF=cls.B // 2 + 1)
        return cls


def _level(lv, **kw):
    return type(f"RansomGame{lv}", (RansomGame,), {"SHORT_NAME": f"ransom_assize_{lv}",
                                                   "LONG_NAME": f"Ransom Assize (load {lv})", **kw}).finish()


LEVELS = {
    0: _level(0, N=32, B=5, T=40, A=6, D=5, TOKR=1.88),
    1: _level(1, N=48, B=9, T=190, A=18, D=12, TOKR=2.02),
    2: _level(2, N=56, B=9, T=366, A=36, D=16, TOKR=2.04),
    3: _level(3, N=64, B=9, T=730, A=70, D=20, TOKR=2.06),
}
