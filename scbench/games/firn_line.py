"""Firn Line (design cand_47).

5x5 grid of stations (r,c), r,c in 0..4, station id s = r*5 + c, row 0 drawn at
the top.  40 edges: horizontal (r,c)-(r,c+1) has edge id r*4+c (0-19);
vertical (r,c)-(r+1,c) has edge id 20 + r*5 + c (20-39).  Mirror of station
(r,c) is (4-r,4-c); each edge and its mirror form a pair.  The 16 non-corner
pairs are numbered 1-16 for players (internally 0-15, in order of their
lowest edge id); the 4 corner pairs (edges touching a corner station) are
always Firm and public.

Action ids (players):
  0-24   Rope, step 1: choose the anchor station s (camp, beacon or an
         endpoint of one of your ropes) the rope starts from
  25     Probe, step 1
  26     Pass
  27-30  Rope, step 2: direction from the chosen station: 27 up (row-1),
         28 right (col+1), 29 down (row+1), 30 left (col-1)
  31-46  Probe, step 2: non-corner pair 0-15 (shown as pair 1-16)
Chance outcomes (0-15 = non-corner pair):
  5 Hollow picks (hidden from both), then 3 survey pairs for Player 0 (seen by
  Player 0), 3 for Player 1 (seen by Player 1); before round 2, k0 survey pairs
  for Player 0 then k1 for Player 1 (k = min(2, pairs the player does not
  know)).  The counts k0, k1 are announced publicly.

Interpretation choices
  * The design's combined action (Rope on an edge / Probe a pair / Pass) is
    factored into consecutive decisions: "rope from station" then
    "direction", or "probe" then "pair".  Pass is always legal (the design's
    forced pass is the case where it is the only legal action).  Step 1 is
    logged only to the actor (the opponent sees the completed action).
  * "A pair the player already knows" for the round-2 survey = any non-corner
    pair whose grade the player has learned (own survey, own probe, or public
    reveal in round 1).
  * Status text shows only the current round's board and resources.  Round-1
    results (reveals, scores, unused rope), surveys, probe results and the
    opponent's probe targets live only in the observation log (memory test).
  * Determinization: the Hollow set is resampled uniformly among 5-subsets
    consistent with everything the player knows (public reveals of both rounds,
    own surveys, own probes); the opponent's surveys are resampled uniformly
    (round-2 survey from the opponent's pool in the new world, with the public
    count matched by rejection).  Player actions are kept; all stay legal.
  * Game length bound: 33 non-pass turns per round (28 rope + 5 probes), each
    2 decisions, plus at most 35 passes: 101 decisions per round, 202 total.
No rule adjustments were made.
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N = 5
NS = 25
CHANCE = pyspiel.PlayerId.CHANCE
A_PROBE = 25
A_PASS = 26
A_DIR = 27
A_PAIR = 31
DIRS = ("up", "right", "down", "left")
ROPE = 14
INF = 30


def sname(s):
    return f"({s // N},{s % N})"


# ----- edges -----
EA, EB, EKIND, EBIT = [], [], [], []  # endpoints, kind 0=H 1=V, mask bit (station of low end)
for _r in range(N):
    for _c in range(N - 1):
        _s = _r * N + _c
        EA.append(_s); EB.append(_s + 1); EKIND.append(0); EBIT.append(1 << _s)
for _r in range(N - 1):
    for _c in range(N):
        _s = _r * N + _c
        EA.append(_s); EB.append(_s + N); EKIND.append(1); EBIT.append(1 << _s)
NE = len(EA)


def _eid(a, b):
    a, b = min(a, b), max(a, b)
    for e in range(NE):
        if EA[e] == a and EB[e] == b:
            return e
    return -1


def _mir(s):
    return (N - 1 - s // N) * N + (N - 1 - s % N)


MIRROR = [_eid(_mir(EA[e]), _mir(EB[e])) for e in range(NE)]
EDGE_AT = []
for _s in range(NS):
    _r, _c = divmod(_s, N)
    row = []
    for _dr, _dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):
        rr, cc = _r + _dr, _c + _dc
        row.append(_eid(_s, rr * N + cc) if 0 <= rr < N and 0 <= cc < N else -1)
    EDGE_AT.append(row)
CORNERS = (0, 4, 20, 24)
PAIR_OF = [-1] * NE
PAIR_EDGES = []
_corner_pairs = []
for _e in range(NE):
    if PAIR_OF[_e] >= 0:
        continue
    _m = MIRROR[_e]
    if EA[_e] in CORNERS or EB[_e] in CORNERS:
        _corner_pairs.append((_e, _m))
        continue
    PAIR_OF[_e] = PAIR_OF[_m] = len(PAIR_EDGES)
    PAIR_EDGES.append((_e, _m))
NP = len(PAIR_EDGES)  # 16
for _i, (_e, _m) in enumerate(_corner_pairs):
    PAIR_OF[_e] = PAIR_OF[_m] = NP + _i
PH = []  # per non-corner pair: H-mask, V-mask of its two edges
PV = []
for _q in range(NP):
    h = v = 0
    for _e in PAIR_EDGES[_q]:
        if EKIND[_e] == 0:
            h |= EBIT[_e]
        else:
            v |= EBIT[_e]
    PH.append(h); PV.append(v)
ALLH = sum(EBIT[e] for e in range(NE) if EKIND[e] == 0)
ALLV = sum(EBIT[e] for e in range(NE) if EKIND[e] == 1)


def ename(e):
    return f"{sname(EA[e])}-{sname(EB[e])}"


def pname(q):
    a, b = PAIR_EDGES[q]
    return f"pair {q + 1} [{ename(a)} & {ename(b)}]"


# ----- rounds -----
CAMPS = ((0, 24), (4, 20))  # round -> (Player 0 camp, Player 1 camp)
BEACONS = (
    ((12, 5), (4, 4), (20, 4), (8, 3), (16, 3), (7, 2), (17, 2)),
    ((12, 6), (0, 4), (24, 4), (6, 3), (18, 3), (11, 2), (13, 2)),
)
BMASK = tuple(sum(1 << s for s, _ in b) for b in BEACONS)
BVAL = tuple({s: v for s, v in b} for b in BEACONS)
FIRST = (0, 1)
PROBES = ((2, 3), (3, 2))


def _block(oc):
    """H/V masks of edges touching station oc."""
    r, c = divmod(oc, N)
    h = v = 0
    if c < N - 1:
        h |= 1 << oc
    if c > 0:
        h |= 1 << (oc - 1)
    if r < N - 1:
        v |= 1 << oc
    if r > 0:
        v |= 1 << (oc - N)
    return h, v


# BLK[round][player] = edges player may not use (touching the opponent's camp)
BLK = tuple(tuple(_block(CAMPS[rd][1 - p]) for p in (0, 1)) for rd in (0, 1))


def expand(F, Hm, Vm):
    return F | ((F & Hm) << 1) | ((F >> 1) & Hm) | ((F & Vm) << N) | ((F >> N) & Vm)


def closure(F, Hm, Vm):
    while True:
        G = expand(F, Hm, Vm)
        if G == F:
            return F
        F = G


class FirnState(SCState):
    def _setup(self):
        self.cq = [0] * 5 + [1] * 3 + [2] * 3  # chance queue: 0 hollow pick, 1/2 survey for P0/P1
        self.hol = 0            # bitmask over non-corner pairs that are Hollow
        self.firmH = ALLH       # edge masks of Firm edges
        self.firmV = ALLV
        self.know = [0, 0]      # bitmask of non-corner pairs whose grade each player knows
        self.k2 = [-1, -1]      # announced round-2 survey counts
        self.pr1 = [0, 0]       # bitmask of round-1 probe targets (public)
        self.rev1 = 0           # bitmask of non-corner pairs publicly revealed in round 1
        self.rnd = 0
        self._new_round()
        self.score = [0, 0]
        self.unused = [0, 0]

    def _new_round(self):
        rd = self.rnd
        self.fH = ALLH
        self.fV = ALLV
        self.oH = [0, 0]
        self.oV = [0, 0]
        self.flag = [-1] * NS
        self.rs = [0, 0]
        self.rope = [ROPE, ROPE]
        self.probes = list(PROBES[rd])
        self.passes = 0
        self.to_move = FIRST[rd]
        self.pending = -1
        self.tn = 0

    # ----- structure -----
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.rnd >= 2:
            return pyspiel.PlayerId.TERMINAL
        return self.to_move

    def _chance(self):
        k = self.cq[0]
        if k == 0:
            rem = [q for q in range(NP) if not (self.hol >> q) & 1]
        else:
            kn = self.know[k - 1]
            rem = [q for q in range(NP) if not (kn >> q) & 1]
        return [(q, 1.0 / len(rem)) for q in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        k = self.cq[0]
        return (k == 1, k == 2)

    def _legal_masks(self, p):
        bh, bv = BLK[self.rnd][p]
        return self.fH & ~bh, self.fV & ~bv

    def _legal(self, p):
        pend = self.pending
        if pend == A_PROBE:
            fH, fV = self.fH, self.fV
            return [A_PAIR + q for q in range(NP) if fH & PH[q] == PH[q] and fV & PV[q] == PV[q]]
        if pend >= 0:
            LH, LV = self._legal_masks(p)
            out = []
            for d in range(4):
                e = EDGE_AT[pend][d]
                if e >= 0 and (LH if EKIND[e] == 0 else LV) & EBIT[e]:
                    out.append(A_DIR + d)
            return out
        out = []
        if self.rope[p] > 0:
            LH, LV = self._legal_masks(p)
            oh, ov = self.oH[p], self.oV[p]
            anchors = (1 << CAMPS[self.rnd][p]) | BMASK[self.rnd] | oh | (oh << 1) | ov | (ov << N)
            cand = anchors & (LH | (LH << 1) | LV | (LV << N))
            s = 0
            while cand:
                if cand & 1:
                    out.append(s)
                cand >>= 1
                s += 1
        if self.probes[p] > 0:
            fH, fV = self.fH, self.fV
            for q in range(NP):
                if fH & PH[q] == PH[q] and fV & PV[q] == PV[q]:
                    out.append(A_PROBE)
                    break
        out.append(A_PASS)
        return out

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == CHANCE:
            k = self.cq.pop(0)
            if k == 0:
                self.hol |= 1 << a
                for e in PAIR_EDGES[a]:
                    if EKIND[e] == 0:
                        self.firmH &= ~EBIT[e]
                    else:
                        self.firmV &= ~EBIT[e]
            else:
                p = k - 1
                g = (self.hol >> a) & 1
                self.know[p] |= 1 << a
                self.emit(p, f"Survey (private): {pname(a)} is {'Hollow' if g else 'Firm'}.")
            return
        p = actor
        opp = 1 - p
        if a < A_PROBE:
            self.pending = a
            self.emit(p, f"(You start a rope from {sname(a)}.)")
            return
        if a == A_PROBE:
            self.pending = A_PROBE
            self.emit(p, "(You choose to probe.)")
            return
        self.tn += 1
        tag = f"R{self.rnd + 1} T{self.tn}:"
        if a == A_PASS:
            self.passes += 1
            self.emit(None, f"{tag} Player {p} passes.")
            self.to_move = opp
            if self.passes >= 2:
                self._end_round("two consecutive passes")
            return
        self.passes = 0
        if a >= A_PAIR:
            q = a - A_PAIR
            g = (self.hol >> q) & 1
            self.probes[p] -= 1
            if self.rnd == 0:
                self.pr1[p] |= 1 << q
            self.know[p] |= 1 << q
            self.emit(p, f"{tag} You probe {pname(q)}: it is {'Hollow' if g else 'Firm'}.")
            self.emit(opp, f"{tag} Player {p} probes {pname(q)} (result private to them).")
            self.pending = -1
            self.to_move = opp
            return
        # rope, step 2
        e = EDGE_AT[self.pending][a - A_DIR]
        self.pending = -1
        self.rope[p] -= 1
        self.to_move = opp
        kind, bit = EKIND[e], EBIT[e]
        firm = (self.firmH if kind == 0 else self.firmV) & bit
        q = PAIR_OF[e]
        if firm:
            if kind == 0:
                self.fH &= ~bit
                self.oH[p] |= bit
            else:
                self.fV &= ~bit
                self.oV[p] |= bit
            if q < NP:
                for v in (0, 1):
                    self.know[v] |= 1 << q
                if self.rnd == 0:
                    self.rev1 |= 1 << q
            self.emit(None, f"{tag} Player {p} ropes {ename(e)}: Firm, claimed.")
            rd = self.rnd
            comp = closure(1 << CAMPS[rd][p], self.oH[p], self.oV[p]) & BMASK[rd]
            got = []
            for s, v in BEACONS[rd]:
                if (comp >> s) & 1 and self.flag[s] < 0:
                    self.flag[s] = p
                    self.rs[p] += v
                    got.append(f"{sname(s)} ({v})")
            if got:
                self.emit(None, f"{tag} Player {p} flags beacon{'s' if len(got) > 1 else ''} "
                                f"{', '.join(got)}; Player {p} now holds {self.rs[p]} beacon points this round.")
                if all(self.flag[s] >= 0 for s, _ in BEACONS[rd]):
                    self._end_round("all beacons flagged")
        else:
            m = MIRROR[e]
            for x in (e, m):
                if EKIND[x] == 0:
                    self.fH &= ~EBIT[x]
                else:
                    self.fV &= ~EBIT[x]
            for v in (0, 1):
                self.know[v] |= 1 << q
            if self.rnd == 0:
                self.rev1 |= 1 << q
            self.emit(None, f"{tag} Player {p} ropes {ename(e)}: Hollow! It and its mirror {ename(m)} "
                            f"collapse for the rest of the round.")

    def _end_round(self, why):
        rd = self.rnd
        for p in (0, 1):
            self.score[p] += self.rs[p]
            self.unused[p] += self.rope[p]
        self.emit(None, f"Round {rd + 1} ends ({why}). Round scores: Player 0 {self.rs[0]}, "
                        f"Player 1 {self.rs[1]}. Unused rope this round: Player 0 {self.rope[0]}, "
                        f"Player 1 {self.rope[1]}.")
        self.rnd += 1
        if self.rnd >= 2:
            s = self.score
            res = "a draw"
            if s[0] != s[1]:
                res = f"Player {0 if s[0] > s[1] else 1} wins on points"
            elif self.unused[0] != self.unused[1]:
                res = f"Player {0 if self.unused[0] > self.unused[1] else 1} wins on unused rope"
            self.emit(None, f"Game over. Totals: Player 0 {s[0]}, Player 1 {s[1]}; unused rope over both "
                            f"rounds: Player 0 {self.unused[0]}, Player 1 {self.unused[1]}. Result: {res}.")
            self.pending = -1
            return
        self._new_round()
        k = [min(2, NP - bin(self.know[p]).count("1")) for p in (0, 1)]
        self.k2 = k
        self.cq = [1] * k[0] + [2] * k[1]
        c0, c1 = CAMPS[1]
        self.emit(None, f"The board is cleared (ropes, collapses and flags removed; grades unchanged). "
                        f"Round 2: Player 0 camp {sname(c0)}, Player 1 camp {sname(c1)}; beacons "
                        + ", ".join(f"{sname(s)}={v}" for s, v in BEACONS[1])
                        + f". Player 1 moves first. Player 0 receives {k[0]} and Player 1 receives "
                          f"{k[1]} new private survey reports.")

    # ----- scoring -----
    def _returns(self):
        s, u = self.score, self.unused
        if s[0] != s[1]:
            return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]
        if u[0] != u[1]:
            return [1.0, -1.0] if u[0] > u[1] else [-1.0, 1.0]
        return [0.0, 0.0]

    # ----- heuristic -----
    def _dists(self, p, fH, fV, oh, ov, rope, ub):
        """Edges still needed to link each unflagged beacon (mask ub) to p's camp:
        own ropes cost 0, free Firm edges cost 1 (uses the true grades).
        Returns a per-station list (INF = unreachable within the capped depth)."""
        rd = self.rnd
        bh, bv = BLK[rd][p]
        Hm = fH & self.firmH & ~bh
        Vm = fV & self.firmV & ~bv
        own = oh | ov
        F = 1 << CAMPS[rd][p]
        if own:
            while True:
                G = F | ((F & oh) << 1) | ((F >> 1) & oh) | ((F & ov) << 5) | ((F >> 5) & ov)
                if G == F:
                    break
                F = G
        out = [INF] * NS
        hit = F & ub
        level = 0
        lim = rope if rope < 8 else 8
        while True:
            while hit:
                low = hit & -hit
                out[low.bit_length() - 1] = level
                hit ^= low
            if level >= lim or (F & ub) == ub:
                return out
            G = F | ((F & Hm) << 1) | ((F >> 1) & Hm) | ((F & Vm) << 5) | ((F >> 5) & Vm)
            if G == F:
                return out
            if own:
                while True:
                    K = G | ((G & oh) << 1) | ((G >> 1) & oh) | ((G & ov) << 5) | ((G >> 5) & ov)
                    if K == G:
                        break
                    G = K
            hit = G & ~F & ub
            F = G
            level += 1

    def _eval(self, fH, fV, oH, oV, rope, probes, nxt):
        """Estimated final point margin, Player 0's perspective."""
        h = self.score[0] - self.score[1] + self.rs[0] - self.rs[1] \
            + 0.02 * (self.unused[0] - self.unused[1])
        if self.rnd >= 2:
            return h
        ub = 0
        flag = self.flag
        for s, _ in BEACONS[self.rnd]:
            if flag[s] < 0:
                ub |= 1 << s
        d0 = self._dists(0, fH, fV, oH[0], oV[0], rope[0], ub)
        d1 = self._dists(1, fH, fV, oH[1], oV[1], rope[1], ub)
        tempo = 0.4 if nxt == 0 else -0.4
        for s, v in BEACONS[self.rnd]:
            if flag[s] >= 0:
                continue
            a = d0[s]
            b = d1[s]
            if a == 0:
                h += v
            elif b == 0:
                h -= v
            elif a < INF or b < INF:
                h += 0.9 * v * math.tanh(0.8 * (b - a) + tempo)
        h += 0.02 * (rope[0] - rope[1]) + 0.05 * (probes[0] - probes[1])
        return h

    def heuristic(self, player):
        if self.cq or self.rnd >= 2:
            h = self._eval(self.fH, self.fV, self.oH, self.oV, self.rope, self.probes, 0)
            return h if player == 0 else -h
        m = self.to_move
        pend = self.pending
        if pend < 0:
            h = self._eval(self.fH, self.fV, self.oH, self.oV, self.rope, self.probes, m)
        elif pend == A_PROBE:
            pr = self.probes[:]
            pr[m] -= 1
            h = self._eval(self.fH, self.fV, self.oH, self.oV, self.rope, pr, 1 - m)
        else:
            # value of the best completion of the chosen rope (mover's view)
            rope = self.rope[:]
            rope[m] -= 1
            sign = 1 if m == 0 else -1
            best = None
            for a in self._legal(m):
                e = EDGE_AT[pend][a - A_DIR]
                kind, bit = EKIND[e], EBIT[e]
                fH, fV = self.fH, self.fV
                oH, oV = self.oH[:], self.oV[:]
                if (self.firmH if kind == 0 else self.firmV) & bit:
                    if kind == 0:
                        fH &= ~bit
                        oH[m] |= bit
                    else:
                        fV &= ~bit
                        oV[m] |= bit
                else:
                    for x in (e, MIRROR[e]):
                        if EKIND[x] == 0:
                            fH &= ~EBIT[x]
                        else:
                            fV &= ~EBIT[x]
                v = sign * self._eval(fH, fV, oH, oV, rope, self.probes, 1 - m)
                if best is None or v > best:
                    best = v
            h = sign * best
        return h if player == 0 else -h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_PROBE:
            return f"Rope: start from station {sname(a)} (then choose a direction)"
        if a == A_PROBE:
            return "Probe: privately learn the grade of a pair (then choose the pair)"
        if a == A_PASS:
            return "Pass"
        if a < A_PAIR:
            s = self.pending
            if 0 <= s < NS:
                e = EDGE_AT[s][a - A_DIR]
                if e >= 0:
                    return f"Rope {DIRS[a - A_DIR]}: {sname(s)} to {sname(EA[e] if EB[e] == s else EB[e])}"
            return f"Rope {DIRS[a - A_DIR]}"
        return f"Probe {pname(a - A_PAIR)}"

    def _board(self):
        rd = min(self.rnd, 1)
        camps = CAMPS[rd]
        bv = BVAL[rd]

        def stok(s):
            if s == camps[0]:
                return "C0 "
            if s == camps[1]:
                return "C1 "
            if s in bv:
                f = self.flag[s]
                return f"B{bv[s]} " if f < 0 else f"{bv[s]}P{f}"
            return " + "

        def htok(s):
            b = 1 << s
            if self.fH & b:
                return "---"
            if self.oH[0] & b:
                return "=0="
            if self.oH[1] & b:
                return "=1="
            return " X "

        def vtok(s):
            b = 1 << s
            if self.fV & b:
                return "|"
            if self.oV[0] & b:
                return "0"
            if self.oV[1] & b:
                return "1"
            return "X"

        lines = ["     c0     c1     c2     c3     c4"]
        for r in range(N):
            row = f"r{r}  "
            for c in range(N):
                s = r * N + c
                row += stok(s)
                if c < N - 1:
                    row += htok(s) + " "
            lines.append(row.rstrip())
            if r < N - 1:
                vr = "     "
                for c in range(N):
                    vr += vtok(r * N + c) + "      "
                lines.append(vr.rstrip())
        return lines

    def status_text(self, player):
        if self.cq and self.rnd == 0:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.rnd >= 2:
            lines.append(f"Game over. You are Player {player}. Final totals: you {self.score[player]}, "
                         f"opponent {self.score[opp]}.")
            return "\n".join(lines)
        rd = self.rnd
        lines.append(f"You are Player {player}. Round {rd + 1} of 2. Your camp {sname(CAMPS[rd][player])}, "
                     f"opponent's camp {sname(CAMPS[rd][opp])}.")
        if self.cq:
            lines.append("Round 2 surveys are being dealt.")
        elif self.to_move == player:
            if self.pending == A_PROBE:
                step = "choose the pair to probe"
            elif self.pending >= 0:
                step = f"choose the direction of your rope from {sname(self.pending)}"
            else:
                step = "choose Rope (pick a start station), Probe or Pass"
            lines.append(f"Your turn: {step}.")
        else:
            lines.append("Opponent's turn.")
        lines.append(f"This round: you have {self.rope[player]} rope and {self.probes[player]} probes; "
                     f"opponent has {self.rope[opp]} rope and {self.probes[opp]} probes.")
        lines.append(f"Beacon points flagged this round: you {self.rs[player]}, opponent {self.rs[opp]}.")
        if self.passes:
            lines.append("The last turn was a pass (another pass ends the round).")
        lines.append("Board (row r0 at top). Stations: C0/C1 = camp of Player 0/1, Bv = unflagged beacon "
                     "worth v, vPk = beacon worth v flagged by Player k, + = plain station. Edges: ---/| "
                     "intact and unclaimed, =0=/0 or =1=/1 = rope of Player 0 or 1, X = collapsed.")
        lines += self._board()
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        cpos = [i for i, (who, _, _) in enumerate(self._hist) if who == CHANCE]
        know = self.know[player]
        hk = [q for q in range(NP) if (know >> q) & 1 and (self.hol >> q) & 1]
        unk = [q for q in range(NP) if not (know >> q) & 1]
        newH = hk + rng.sample(unk, 5 - len(hk))
        rng.shuffle(newH)
        for i in range(5):
            acts[cpos[i]] = newH[i]
        opp = 1 - player
        kk = self.k2[opp]
        base1 = 5 if opp == 0 else 8
        if self.rnd == 0 or kk < 0:
            s1 = rng.sample(range(NP), 3)
            for i in range(3):
                acts[cpos[base1 + i]] = s1[i]
        else:
            excl = self.rev1 | self.pr1[opp]
            for _ in range(30):
                s1 = rng.sample(range(NP), 3)
                pool = [q for q in range(NP) if not (excl >> q) & 1 and q not in s1]
                if min(2, len(pool)) == kk:
                    s2 = rng.sample(pool, kk)
                    for i in range(3):
                        acts[cpos[base1 + i]] = s1[i]
                    base2 = 11 if opp == 0 else 11 + self.k2[0]
                    for i in range(kk):
                        acts[cpos[base2 + i]] = s2[i]
                    break
        return self.replay(acts)


class FirnGame(SCGame):
    SHORT_NAME = "firn_line"
    LONG_NAME = "Firn Line"
    NUM_DISTINCT_ACTIONS = 47
    MAX_CHANCE_OUTCOMES = NP
    MAX_GAME_LENGTH = 202
    STATE_CLS = FirnState
    RULES = (Path(__file__).parent / "rules" / "firn_line.md").read_text(encoding="utf-8")
