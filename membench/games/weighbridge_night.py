"""Weighbridge Night (batch-4 design cand4_05), v0.2 memory track: rows of identical sealed crates edge
toward a gate; porters set junctions that swap crates or weigh them (the heavier crate goes one way,
nobody is told whether it moved). Each player knows only its own crates when a row enters (slips) and
must track them through a long sequence of junctions and crier rumours until the row opens at dawn.

Rules as in the design, with these choices:
  * **Revision (judge, batch 4; the design's one documented revision):** one crier statement per action
    (kind by chance: seal comparison or weight comparison, 50/50, on two distinct random lanes), and a
    longer street at load 1 so the slip-to-exit delay of a row that crosses the whole street is >= 20k
    Qwen tokens. The judge's "about 20 rows" gives only ~17.6k (D = 20, measured); D = 24 gives a median
    of 20.9k for rows that cross the whole street (38% of all rows >= 20k; the first D rows start part
    way up the street and the street empties at the end), at the 32k-token target.

    load   D   E   decisions   history (exact Qwen2.5, greedy self-play)   full-street slip-to-exit
      0    7  18     ~106        ~6.2k                                       ~2.7k
      1   24  40     ~695        ~31.2k                                      ~20.9k (median)
      2   30  63    ~1,480       ~63.9k                                      ~36.5k
      3   40  94    ~3,016       ~127.1k                                     ~66.6k
  * **Porter on duty (interpretation):** the design says "for each occupied position, from 1 upward, the
    porter on duty takes one action on that row. Porters alternate, starting with the first porter", with
    the first porter alternating by night. Read literally (alternate per position, first porter flips
    each night), every row is worked by the same player on every night of its journey (the parity of
    night + position is constant along a row's path), which removes the contest over rows the design
    describes (spoiling, last-word fights). We use the design's other phrase: one porter is on duty per
    night and works every row once, Player 0 (Amber) on odd nights and Player 1 (Jade) on even nights.
    Every row is then worked by both players on alternate nights and the last word on the exiting row
    alternates by night, as the design intends.
  * Player 0 = Amber (stall lanes 1-3, west), Player 1 = Jade (stall lanes 7-9, east). A tie goes to
    Player 1 (komi 1/2).
  * Lantern is two decisions (Lantern, then a lane), the design's factorisation; the info-state key
    carries the pending lantern (no log line is spent on it).

Hidden state per row: 9 crates = (seal, tier) for 3 seals x 3 tiers; weights 1-9, all distinct, one per
seal in each band (Light 1-3, Middle 4-6, Heavy 7-9). Chance deals a row as 3 band assignments (6
outcomes each: which seal gets which weight of the band) and 9 lane deals (the crate in lane 1, 2, ...).

Determinization (``world``): rows are independent given the log. Full memory is **exact**: hypotheses =
initial deals consistent with the player's slips (8 weight assignments x 720 placements = 5,760),
pushed through the row's junctions and filtered by crier statements and the player's own lantern
results (numpy, cached incrementally by content); one hypothesis is drawn uniformly per row and its
initial deal is written into the recorded chance outcomes, so the world replays identically. Memory
conditions: a row whose slip line is remembered is enumerated exactly from its remembered events (all
of them); a row whose slip is forgotten starts from the uniform prior at the first remembered event
(arrangement unknown) and is filtered by vectorised rejection (pool of survivors; if none survive in
65,536 draws the oldest remembered statement is dropped, counted in ``STATS``); a row with nothing
remembered is uniform. Summary (``sB``): all-or-nothing per row, a held row is fully remembered, cost
ROW_NOTE_COST Qwen tokens per row (a compact exact per-row note), streaming Belady by exit night.

Action ids: 0-7 Cross at gap g (lanes g+1|g+2), 8-15 West-weigh, 16-23 East-weigh, 24 Lantern,
25-33 lantern lane 1-9. Chance outcomes: band assignment 0-5, crate id 0-8 (seal*3 + tier), crier kind
0-1, lanes 0-8.
"""

from __future__ import annotations

import itertools
import random
from collections import OrderedDict
from pathlib import Path

import numpy as np
import pyspiel

from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
SEAL = ("Amber", "Jade", "Grey")
TIER = ("Light", "Middle", "Heavy")
PERMS = tuple(itertools.permutations(range(3)))        # band outcome: PERMS[o][seal] = weight offset
PERM_IDX = {p: i for i, p in enumerate(PERMS)}
PERM6 = np.array(list(itertools.permutations(range(6))), dtype=np.int8)
VERB = ("crosses", "west-weighs", "east-weighs")
LANTERN = 24
LANE0 = 25
ACTS = list(range(25))
LANES = list(range(25, 34))
ROW_NOTE_COST = 57.0      # Qwen2.5 tokens of a compact per-row note (aids line), measured: median 56-59
STATS = {"drops": 0, "reject_rows": 0, "exact_rows": 0, "uniform_rows": 0}


def stall_points(arr):
    """(points for Player 0, points for Player 1) if a row with lanes `arr` (crate ids) exited now."""
    a = b = 0
    for lane in (0, 1, 2):
        s, t = divmod(arr[lane], 3)
        a += t + 1 if s == 0 else (1 if s == 1 else -1)
    for lane in (6, 7, 8):
        s, t = divmod(arr[lane], 3)
        b += t + 1 if s == 1 else (1 if s == 0 else -1)
    return a, b


# ---------------------------------------------------------------- hypothesis sets (numpy)
# A hypothesis set is (P, S, Q): P[n, lane] = weight index (0-8) in that lane now; S[n, w] = seal of the
# crate of weight index w; Q[n, lane] = the arrangement at the set's start (initial deal for exact sets).

def exact_set(seal, slips):
    own_l = [l for l, _ in slips]
    own_w = [w - 1 for _, w in slips]
    R = [l for l in range(9) if l not in own_l]
    W = np.array([w for w in range(9) if w not in own_w], dtype=np.int8)
    P = np.empty((720, 9), dtype=np.int8)
    P[:, own_l] = own_w
    P[:, R] = W[PERM6]
    others = [s for s in (0, 1, 2) if s != seal]
    S8 = np.empty((8, 9), dtype=np.int8)
    for c in range(8):
        S = [0] * 9
        for w in own_w:
            S[w] = seal
        for t in range(3):
            pair = [int(w) for w in W if w // 3 == t]
            x, y = (others[0], others[1]) if (c >> t) & 1 else (others[1], others[0])
            S[pair[0]], S[pair[1]] = x, y
        S8[c] = S
    P = np.tile(P, (8, 1))
    S = np.repeat(S8, 720, axis=0)
    return P, S, P.copy()


def apply_event(H, ev):
    P, S, Q = H
    k = ev[0]
    if k == "j":
        _, g, typ = ev
        a = P[:, g]
        b = P[:, g + 1]
        P = P.copy()
        if typ == 0:
            P[:, g], P[:, g + 1] = b, a
        elif typ == 1:
            P[:, g], P[:, g + 1] = np.maximum(a, b), np.minimum(a, b)
        else:
            P[:, g], P[:, g + 1] = np.minimum(a, b), np.maximum(a, b)
        return P, S, Q
    n = len(P)
    if k == "c":
        _, i, j, same = ev
        ar = np.arange(n)
        m = (S[ar, P[:, i]] == S[ar, P[:, j]]) == same
    elif k == "h":
        m = P[:, ev[1]] > P[:, ev[2]]
    elif k == "o":
        _, lane, seal, w = ev
        m = (P[:, lane] == w - 1) & (S[np.arange(n), w - 1] == seal)
    else:
        return H
    return P[m], S[m], Q[m]


_CACHE: "OrderedDict" = OrderedDict()
CACHE_MAX = 400


def cached_exact(seal, slips, evs):
    """Exact hypothesis set for a row from the player's slips and its events (incremental, by content)."""
    key = (seal, slips, evs)
    H = _CACHE.get(key)
    if H is not None:
        _CACHE.move_to_end(key)
        return H
    k = len(evs)
    base = None
    while k > 0:
        k -= 1
        base = _CACHE.get((seal, slips, evs[:k]))
        if base is not None:
            break
    if base is None:
        k = 0
        base = exact_set(seal, slips)
    H = base
    for ev in evs[k:]:
        H = apply_event(H, ev)
    _CACHE[key] = H
    if len(_CACHE) > CACHE_MAX:
        _CACHE.popitem(last=False)
    return H


def uniform_set(n, nrng):
    P = np.argsort(nrng.random((n, 9)), axis=1).astype(np.int8)
    S = np.empty((n, 9), dtype=np.int8)
    for t in range(3):
        S[:, 3 * t:3 * t + 3] = np.argsort(nrng.random((n, 3)), axis=1)
    return P, S, P.copy()


def rejection_set(evs, nrng, want=24):
    """Survivors of the uniform prior pushed through `evs`; drops the oldest statement if none survive."""
    evs = list(evs)
    while True:
        n = 4096
        while n <= 65536:
            H = uniform_set(n, nrng)
            for ev in evs:
                H = apply_event(H, ev)
                if not len(H[0]):
                    break
            if len(H[0]) >= want or (n == 65536 and len(H[0])):
                return H
            n *= 4
        for i, ev in enumerate(evs):
            if ev[0] != "j":
                del evs[i]
                STATS["drops"] += 1
                break
        else:
            return uniform_set(64, nrng)


class View:
    __slots__ = ("mask", "cons", "pools")

    def __init__(self, cons, pools):
        self.mask = 0
        self.cons = frozenset(cons)
        self.pools = pools        # row -> (P, S, Q, js, exact) or None (uniform)


class WeighbridgeState(LongState):
    _MUT = ("street", "score", "cq")
    _DICT = ("arr", "wt", "init", "rmar", "jl", "hpos")
    _DICT2 = ("sl", "rv")
    _LOGS2 = ("nstart",)
    TOK_RATIO = 1.75

    def clone(self):
        new = LongState.clone(self)
        nd = new.__dict__
        for k in self._DICT2:
            a, b = nd[k]
            nd[k] = [dict(a), dict(b)]
        return new

    # ------------------------------------------------------------ setup
    def _setup(self):
        g = self.C = type(self.get_game())
        self.D, self.E = g.D, g.E
        self.street = []
        self.score = [0, 0]
        self.arr, self.wt, self.init, self.rmar, self.jl, self.hpos = {}, {}, {}, {}, {}, {}
        self.sl = [{}, {}]          # row -> (log index of the slip line, ((lane, weight), ...))
        self.rv = [{}, {}]          # row -> ((log index, event), ...) as seen by the player
        self.nstart = [Log(), Log()]
        self.night = 0
        self.porter = 0
        self.wk = 0
        self.phase = 0
        self.dealt = 0
        self.done = False
        self.bp = ()                # band assignments of the row being dealt
        self.dl = ()                # crates dealt so far (lanes 1..)
        self.cr = ()                # crier draw in progress
        self.cq = []
        self._queue_deal()

    def _queue_deal(self):
        r = self.dealt + 1
        self.cq += [("b", r, t) for t in range(3)] + [("d", r, l) for l in range(9)]

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.done:
            return pyspiel.PlayerId.TERMINAL
        return self.porter

    def _chance(self):
        t = self.cq[0]
        k = t[0]
        if k == "b":
            o = range(6)
        elif k == "d":
            o = [c for c in range(9) if c not in self.dl]
        elif k == "ck":
            o = (0, 1)
        elif k == "ci":
            o = range(9)
        else:
            o = [l for l in range(9) if l != self.cr[1]]
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _visible(self, actor, action):
        if actor == CHANCE and self.cq[0][0] in ("b", "d"):
            return (False, False)
        return (True, True)

    def _legal(self, p):
        return list(LANES) if self.phase == 1 else list(ACTS)

    def information_state_string(self, player=None):
        if player is None:
            player = self.current_player()
        s = LongState.information_state_string(self, player)
        return s + "|L" if self.phase == 1 and player == self.porter and not self.cq else s

    # ------------------------------------------------------------ text
    def _render(self, d):
        if d[0] == "s":
            _, row, seal, slips = d
            parts = ", ".join(f"lane {l + 1} weight {w}" for l, w in slips)
            return f"Your {SEAL[seal]} crates in row #{row}: {parts}."
        _, tag, row, lane, seal, w, _nj = d
        return f"{tag} Your lantern: lane {lane + 1} holds {SEAL[seal]} {w}."

    def _tag(self, row):
        return f"N{self.night} #{row}:"

    # ------------------------------------------------------------ dynamics
    def _rec(self, p, row, li, ev):
        self.rv[p][row] = self.rv[p][row] + ((li, ev),)

    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p = actor
        row = self.street[self.wk]
        tag = self._tag(row)
        if self.phase == 1:
            lane = a - LANE0
            self.phase = 0
            c = self.arr[row][lane]
            seal = c // 3
            w = self.wt[row][c]
            if not self._nolog:
                d = ("l", tag, row, lane, seal, w, len(self.jl[row]))
                self._rec(p, row, len(self._obs[p]), ("o", lane, seal, w))
                self.emit(p, self._render(d), d)
                self.emit(1 - p, f"{tag} Player {p} lanterns lane {lane + 1}.")
            self._queue_crier(row)
            return
        if a == LANTERN:
            self.phase = 1
            return
        typ, g = divmod(a, 8)
        arr = list(self.arr[row])
        x, y = arr[g], arr[g + 1]
        if typ == 0:
            arr[g], arr[g + 1] = y, x
        else:
            wt = self.wt[row]
            hi, lo = (x, y) if wt[x] > wt[y] else (y, x)
            arr[g], arr[g + 1] = (hi, lo) if typ == 1 else (lo, hi)
        arr = tuple(arr)
        self.arr[row] = arr
        a0, a1 = stall_points(arr)
        self.rmar[row] = a0 - a1
        if not self._nolog:
            self.jl[row] = self.jl[row] + ((g, typ),)
            for q in (0, 1):
                self._rec(q, row, len(self._obs[q]), ("j", g, typ))
            self.emit(None, f"{tag} Player {p} {VERB[typ]} lanes {g + 1}|{g + 2}.")
        self._queue_crier(row)

    def _queue_crier(self, row):
        self.cq += [("ck", row), ("ci", row), ("cj", row)]

    def _do_chance(self, a):
        t = self.cq.pop(0)
        k = t[0]
        if k == "b":
            if t[2] == 0 and not self._nolog:
                self.hpos[t[1]] = len(self._hist)
            self.bp = self.bp + (a,)
        elif k == "d":
            self.dl = self.dl + (a,)
            if len(self.dl) == 9:
                self._place_row(t[1])
        elif k == "ck":
            self.cr = (a,)
        elif k == "ci":
            self.cr = (self.cr[0], a)
        else:
            kind, i = self.cr
            j = a
            row = t[1]
            arr = self.arr[row]
            self.cr = ()
            if not self._nolog:
                tag = self._tag(row)
                if kind == 0:
                    i, j = min(i, j), max(i, j)
                    same = arr[i] // 3 == arr[j] // 3
                    ev = ("c", i, j, same)
                    txt = f"{tag} crier: lanes {i + 1} and {j + 1} hold {'the same seal' if same else 'different seals'}."
                else:
                    wt = self.wt[row]
                    hl, ll = (i, j) if wt[arr[i]] > wt[arr[j]] else (j, i)
                    ev = ("h", hl, ll)
                    txt = f"{tag} crier: lane {hl + 1} is heavier than lane {ll + 1}."
                for q in (0, 1):
                    self._rec(q, row, len(self._obs[q]), ev)
                self.emit(None, txt)
            self._advance()

    def _place_row(self, row):
        wt = [0] * 9
        for tier, o in enumerate(self.bp):
            ps = PERMS[o]
            for s in range(3):
                wt[s * 3 + tier] = 3 * tier + ps[s] + 1
        arr = self.dl
        self.bp, self.dl = (), ()
        self.dealt = row
        self.arr[row] = arr
        self.wt[row] = tuple(wt)
        self.init[row] = arr
        a0, a1 = stall_points(arr)
        self.rmar[row] = a0 - a1
        self.street.append(row)
        if not self._nolog:
            self.jl[row] = ()
            for p in (0, 1):
                slips = tuple((l, wt[c]) for l, c in enumerate(arr) if c // 3 == p)
                d = ("s", row, p, slips)
                self.sl[p][row] = (len(self._obs[p]), slips)
                self.rv[p][row] = ()
                self.emit(p, self._render(d), d)
        if self.night == 0 and self.dealt < self.D:
            self._queue_deal()
        else:
            self._start_night()

    def _start_night(self):
        self.night += 1
        self.porter = (self.night - 1) % 2
        self.wk = 0
        self.phase = 0
        if not self._nolog:
            for p in (0, 1):
                self.nstart[p].append(len(self._obs[p]))
            st = self.street
            self.emit(None, f"Night {self.night} of {self.E}: Player {self.porter} on duty; rows #{st[0]}-#{st[-1]}, "
                            f"#{st[0]} at the gate.")

    def _advance(self):
        self.wk += 1
        if self.wk >= len(self.street):
            self._dawn()

    def _dawn(self):
        row = self.street.pop(0)
        arr = self.arr.pop(row)
        wt = self.wt.pop(row)
        a0, a1 = stall_points(arr)
        self.score[0] += a0
        self.score[1] += a1
        self.rmar.pop(row)
        self.init.pop(row, None)
        if not self._nolog:
            def lane(l):
                c = arr[l]
                return f"{SEAL[c // 3]} {wt[c]}"
            self.emit(None, f"Dawn {self.night}: row #{row} opens: {', '.join(lane(l) for l in range(3))} (Player 0 "
                            f"{a0:+d}) | {', '.join(lane(l) for l in range(3, 6))} | "
                            f"{', '.join(lane(l) for l in range(6, 9))} (Player 1 {a1:+d}). "
                            f"Total {self.score[0]}-{self.score[1]}.")
            for k in ("jl", "hpos"):
                getattr(self, k).pop(row, None)
            for p in (0, 1):
                self.sl[p].pop(row, None)
                self.rv[p].pop(row, None)
        if self.dealt < self.E:
            self._queue_deal()
        elif not self.street:
            self.done = True
        else:
            self._start_night()

    # ------------------------------------------------------------ scoring
    def _returns(self):
        return [1.0, -1.0] if self.score[0] > self.score[1] else [-1.0, 1.0]

    def heuristic(self, player):
        h = float(self.score[0] - self.score[1]) - 0.5
        rm = self.rmar
        for i, row in enumerate(self.street):
            h += rm[row] / (1.0 + 0.08 * i)
        return h if player == 0 else -h

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        if a >= LANE0:
            return f"Lantern on lane {a - LANE0 + 1} (see its seal and weight privately)"
        if a == LANTERN:
            return "Lantern (then choose a lane to look at)"
        typ, g = divmod(a, 8)
        if typ == 0:
            return f"Cross lanes {g + 1}|{g + 2} (the two crates swap)"
        side = g + 1 if typ == 1 else g + 2
        return f"{'West' if typ == 1 else 'East'}-weigh lanes {g + 1}|{g + 2} (the heavier crate ends in lane {side})"

    def status_text(self, player):
        opp = 1 - player
        L = [f"You are Player {player} ({SEAL[player]} seal; your stall is lanes "
             f"{'1-3, west' if player == 0 else '7-9, east'}). Night {min(self.night, self.E)} of {self.E}. "
             f"Score: you {self.score[player]}, opponent {self.score[opp]}."]
        if self.done:
            L.append("Game over.")
            return "\n".join(L)
        if self.cq or not self.street:
            L.append("Rows are being dealt or the crier is speaking.")
        else:
            row = self.street[self.wk]
            L.append(f"Player {self.porter} is on duty ({'you' if self.porter == player else 'opponent'}), working "
                     f"position {self.wk + 1}: row #{row} (it opens at dawn in {self.wk + 1} night"
                     f"{'s' if self.wk else ''}).")
            if self.phase == 1:
                L.append("A lantern is raised: choose the lane to look at.")
        L.append("Street from the gate (position:row): " + " ".join(f"{i + 1}:#{r}" for i, r in enumerate(self.street))
                 + f". Rows still in stock: {self.E - self.dealt}. All crates look alike (no seal or weight visible).")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    def row_note(self, player, row):
        P, S, _ = self._exact(player, row)
        n = len(P)
        ar = np.arange(n)
        parts = []
        for l in range(9):
            w = P[:, l]
            s = S[ar, w]
            if n and (w == w[0]).all():
                parts.append(f"{l + 1}:{SEAL[int(s[0])][0]}{int(w[0]) + 1}")
                continue
            cnt = np.bincount(s, minlength=3) / max(1, n)
            parts.append(f"{l + 1}:" + "".join(f"{SEAL[k][0]}{int(round(cnt[k] * 10))}" for k in range(3)
                                               if cnt[k] >= 0.05))
        return f"#{row} " + " ".join(parts)

    def aids_text(self, player):
        return ("Your exact knowledge of each row (lane:seal initial and weight if certain, else seal chances in "
                "tenths): " + "; ".join(self.row_note(player, r) for r in self.street) + ".")

    # ------------------------------------------------------------ memory views
    def _exact(self, p, row, evs=None):
        _, slips = self.sl[p][row]
        if evs is None:
            evs = tuple(ev for _, ev in self.rv[p][row])
        return cached_exact(p, slips, evs)

    def facts(self, p):
        out = []
        for row in self.street:
            li, _ = self.sl[p][row]
            out.append((li, (row, -1), ROW_NOTE_COST, row))
            for k, (li2, _) in enumerate(self.rv[p][row]):
                out.append((li2, (row, k), 0.0, row))
        return out

    def fact_cost(self, fid):
        return ROW_NOTE_COST if fid[1] == -1 else 0.0

    def known_all(self, p):
        return 0

    def starts(self, p):
        return self.nstart[p].tolist()

    def next_use(self, item, t):
        return item                      # a row is needed until it opens, at night = its number

    def summary_size(self, p):
        return ROW_NOTE_COST * len(self.street)

    def _summary_rows(self, budget):
        """Streaming Belady on whole rows: rows entering when the note has room are held until they open
        (the soonest-opening rows are kept; a row once dropped cannot be rebuilt: its slips are gone)."""
        cap = int(budget // ROW_NOTE_COST)
        D = self.D
        held = set(range(1, min(cap, D) + 1))
        for r in range(D + 1, self.dealt + 1):
            if sum(1 for h in held if r - D < h < r) < cap:
                held.add(r)
        return held

    def summary_facts(self, p, budget):
        held = self._summary_rows(budget)
        out = set()
        for row in self.street:
            if row in held:
                out.add((row, -1))
                out.update((row, k) for k in range(len(self.rv[p][row])))
        return out

    def memory_view(self, p, mode):
        pools, cons = {}, []
        L = len(self._obs[p])
        held = None
        cut = 0
        if mode is not None:
            if mode[0] == "s":
                held = self._summary_rows(mode[1])
            else:
                cut = self._window_cut(p, mode)
        nrng = None
        for row in self.street:
            sli, slips = self.sl[p][row]
            evs = self.rv[p][row]
            if (held is not None and row in held) or (held is None and sli >= cut):
                P, S, Q = self._exact(p, row)
                pools[row] = (P, S, Q, 0, True)
                cons.append((row, -1))
                cons.extend((row, k) for k in range(len(evs)))
                STATS["exact_rows"] += 1
                continue
            rem = [] if held is not None else [(k, ev) for k, (li, ev) in enumerate(evs) if li >= cut]
            if not rem:
                pools[row] = None
                STATS["uniform_rows"] += 1
                continue
            if nrng is None:
                nrng = np.random.default_rng(hash((p, L, mode)) & 0xFFFFFFFF)
            js = sum(1 for _, ev in evs[:rem[0][0]] if ev[0] == "j")
            P, S, Q = rejection_set(tuple(ev for _, ev in rem), nrng)
            pools[row] = (P, S, Q, js, False)
            cons.extend((row, k) for k, _ in rem)
            STATS["reject_rows"] += 1
        return View(cons, pools)

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        o = 1 - player
        hsub = {}
        starts = {}
        for row in self.street:
            pool = view.pools.get(row)
            if pool is None:
                pw = list(range(9))
                rng.shuffle(pw)
                sm = [0] * 9
                for t in range(3):
                    ps = [0, 1, 2]
                    rng.shuffle(ps)
                    sm[3 * t:3 * t + 3] = ps
                q, js = pw, len(self.jl[row])
            else:
                P, S, Q, js, _ = pool
                i = rng.randrange(len(P))
                pw, sm, q = P[i].tolist(), S[i].tolist(), Q[i].tolist()
            arr = tuple(sm[x] * 3 + x // 3 for x in pw)
            wt = [0] * 9
            for x in range(9):
                wt[sm[x] * 3 + x // 3] = x + 1
            w.arr[row] = arr
            w.wt[row] = tuple(wt)
            a0, a1 = stall_points(arr)
            w.rmar[row] = a0 - a1
            start = tuple(sm[x] * 3 + x // 3 for x in q)
            starts[row] = (start, js)
            if pool is not None and pool[4]:
                w.init[row] = start
                h0 = self.hpos.get(row)
                if h0 is not None:
                    for t in range(3):
                        ps = [0, 0, 0]
                        for s in range(3):
                            ps[s] = wt[s * 3 + t] - 3 * t - 1
                        hsub[h0 + t] = PERM_IDX[tuple(ps)]
                    for l in range(9):
                        hsub[h0 + 3 + l] = start[l]
        # the opponent's private lines (slips, lantern results) about rows on the street, from the world
        newpd = []
        relant = {}
        for li, d in self._pd[o]:
            row = d[1] if d[0] == "s" else d[2]
            st = starts.get(row)
            if st is None:
                newpd.append((li, d))
                continue
            start, js = st
            wt = w.wt[row]
            if d[0] == "s":
                slips = tuple((l, wt[c]) for l, c in enumerate(start) if c // 3 == o)
                nd = ("s", row, o, slips)
                w.sl[o][row] = (li, slips)
            else:
                _, tag, _, lane, _, _, nj = d
                arr = list(start)
                if nj > js:
                    for g, typ in self.jl[row][js:nj]:
                        x, y = arr[g], arr[g + 1]
                        if typ == 0:
                            arr[g], arr[g + 1] = y, x
                        else:
                            hi, lo = (x, y) if wt[x] > wt[y] else (y, x)
                            arr[g], arr[g + 1] = (hi, lo) if typ == 1 else (lo, hi)
                c = arr[lane]
                nd = ("l", tag, row, lane, c // 3, wt[c], nj)
                relant.setdefault(row, {})[li] = ("o", lane, c // 3, wt[c])
            newpd.append((li, nd))
        # the opponent's per-row event records hold its lantern results too; keep them equal to the rewritten
        # lines, so that the opponent's own view of this world is consistent (used when a search draws the
        # opponent's beliefs from inside a world, gmcts:...:b). Nothing else reads them in a world.
        for row, rew in relant.items():
            w.rv[o][row] = tuple((li, rew.get(li, ev)) for li, ev in w.rv[o][row])
        w._rewrite_private(o, newpd, hsub)
        return w

    def _fast_resample(self, player, rng):
        if self.cq and self.night == 0:
            return None
        if self.bp or self.dl:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "weighbridge_night.md").read_text(encoding="utf-8")


class WeighbridgeGame(SCGame):
    D = 20
    E = 34
    STATE_CLS = WeighbridgeState
    NUM_DISTINCT_ACTIONS = 34
    MAX_CHANCE_OUTCOMES = 9

    @classmethod
    def finish(cls):
        cls.MAX_GAME_LENGTH = 2 * cls.E * cls.D
        cls.RULES = _RULES.format(D=cls.D, E=cls.E)
        return cls


def _level(lv, **kw):
    return type(f"WeighbridgeGame{lv}", (WeighbridgeGame,), {"SHORT_NAME": f"weighbridge_night_{lv}",
                                                              "LONG_NAME": f"Weighbridge Night (load {lv})",
                                                              **kw}).finish()


LEVELS = {
    0: _level(0, D=7, E=18),
    1: _level(1, D=24, E=40),
    2: _level(2, D=30, E=63),
    3: _level(3, D=40, E=94),
}
