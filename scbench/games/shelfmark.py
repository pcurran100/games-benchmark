"""Shelfmark (design cand_50): spatial packing with secret per-tile seals.

7x7 grid, columns A-G (left to right), rows 1-7 (top to bottom); cell id = row*7 + col (0-based).
Lines: rows 0-6 are line ids 0-6, columns A-G are line ids 7-13.
Each player owns 11 tiles, index k: 0 Patch, 1-4 Domino D1-D4, 5-7 Bar B1-B3, 8-10 Hook H1-H3.

Action ids (players):
  0-8    pick a shape (tile type + orientation): 0 Patch, 1 Domino horizontal, 2 Domino vertical,
         3 Bar horizontal, 4 Bar vertical, 5-8 Hook (2x2 box missing the bottom-right, bottom-left,
         top-right, top-left corner).  The lowest-numbered unplaced tile of that type is used.
  9-18   audit the opponent's tile k = action - 8 (k = 1..10)
  19     pass (legal only when no placement is possible)
  20-26  anchor row 1-7 (row of the top-left cell of the tile's bounding box)
  27-33  anchor column A-G
  34-37  seal value 0-3 (0 = forgery) for the tile being placed (not for the Patch)
A placement is 4 consecutive decisions (shape, row, column, seal; the Patch has no seal step).
Every step only offers options that still lead to a legal placement, so branching is <= 20.
Chance outcomes: seal value 0-3.  Setup deals the 2 set-aside seals of Player 0, then of Player 1,
one at a time, each drawn from that player's 12 chits {0,0,0,1,1,1,2,2,2,3,3,3} (probability
proportional to the remaining count).  The other 10 chits form the reserve.  Only the owner sees them.

Interpretation choices
  * Tile type + orientation is one decision (9 options), then the anchor is split into row and
    column (<= 7 each), then the seal (<= 4).  Audits are top-level options (one decision).
  * Shape, row and column steps are seen only by the mover until the placement is complete; the
    public message (tile, orientation, cells) is emitted when it is (after the seal step).  They are
    marked visible to both players because the completed placement reveals them.
  * The position display shows only cell owners and audited marks (as in the design); remaining
    tiles, own seals and audit results are history-only (memory core).  Forgery bonus points are a
    public score track and are shown.
  * Removed forgeries are out of the game; their cells become empty.
  * Player 1 receives 0.5 points (the design's compensation), so there are no ties.
  * Determinization (design sampler): the opponent's exposed forgeries (0) and the values of their
    tiles the player audited are fixed; the remaining chits of the opponent's 12 are shuffled and
    dealt to their unaudited placed tiles, their 2 set-aside seals and their reserve.  The history
    is replayed with the new set-aside chance outcomes and seal actions; nothing else depends on
    the opponent's seals, so every action stays legal.
  * Length bound: at most 22 placements (86 decisions), 6 audits, and passes that never occur twice
    in a row before the end, so at most 122 decisions.
No rule adjustments were made.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N = 7
NC = 49
FULL = (1 << NC) - 1
COLA = sum(1 << (r * N) for r in range(N))
COLG = COLA << (N - 1)
NOTA = FULL & ~COLA
NOTG = FULL & ~COLG
ROWM = tuple(((1 << N) - 1) << (r * N) for r in range(N))
COLM = tuple(COLA << c for c in range(N))
LINES = ROWM + COLM
LNAME = tuple([f"row {r + 1}" for r in range(N)] + [f"column {'ABCDEFG'[c]}" for c in range(N)])
CN = tuple(f"{'ABCDEFG'[i % N]}{i // N + 1}" for i in range(NC))

A_SHAPE = 0
A_AUDIT = 9
A_PASS = 19
A_ROW = 20
A_COL = 27
A_SEAL = 34
NUM_ACTIONS = 38

# shape -> (type, offsets)
SHAPES = (
    (0, ((0, 0),)),
    (1, ((0, 0), (0, 1))),
    (1, ((0, 0), (1, 0))),
    (2, ((0, 0), (0, 1), (0, 2))),
    (2, ((0, 0), (1, 0), (2, 0))),
    (3, ((0, 0), (0, 1), (1, 0))),
    (3, ((0, 0), (0, 1), (1, 1))),
    (3, ((0, 0), (1, 0), (1, 1))),
    (3, ((0, 1), (1, 0), (1, 1))),
)
SNAME = ("Patch", "horizontal Domino", "vertical Domino", "horizontal Bar", "vertical Bar",
         "Hook missing its bottom-right corner", "Hook missing its bottom-left corner",
         "Hook missing its top-right corner", "Hook missing its top-left corner")
TYPE_TILES = ((0,), (1, 2, 3, 4), (5, 6, 7), (8, 9, 10))
TILE_TYPE = (0, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3)
TILE_CELLS = (1, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3)
TNAME = ("Patch", "Domino D1", "Domino D2", "Domino D3", "Domino D4", "Bar B1", "Bar B2", "Bar B3",
         "Hook H1", "Hook H2", "Hook H3")
FULL_SET = (3, 3, 3, 3)

# PLACE[s][anchor] = mask (0 if off the board)
PLACE = []
for _t, _offs in SHAPES:
    _row = []
    for _a in range(NC):
        _r, _c = divmod(_a, N)
        _m = 0
        for _dr, _dc in _offs:
            rr, cc = _r + _dr, _c + _dc
            if rr >= N or cc >= N:
                _m = 0
                break
            _m |= 1 << (rr * N + cc)
        _row.append(_m)
    PLACE.append(tuple(_row))
PLACE = tuple(PLACE)

# mask -> tuple of (line id, cells of the mask in that line)
LINEINFO = {}


def _lineinfo(m):
    li = LINEINFO.get(m)
    if li is None:
        li = tuple((L, (m & LINES[L]).bit_count()) for L in range(14) if m & LINES[L])
        LINEINFO[m] = li
    return li


for _s in range(9):
    for _m in PLACE[_s]:
        if _m:
            _lineinfo(_m)
CELL_LINES = tuple((i // N, N + i % N) for i in range(NC))


def E1(x):  # move every cell to its east neighbour
    return (x & NOTG) << 1


def W1(x):
    return (x & NOTA) >> 1


def S1(x):
    return (x << N) & FULL


def N1(x):
    return x >> N


def nbrs(x):
    return E1(x) | W1(x) | S1(x) | N1(x)


def anchors(s, E):
    """Bitmask of legal anchor cells of shape s in empty mask E."""
    if s == 0:
        return E
    if s == 1:
        return E & W1(E)
    if s == 2:
        return E & N1(E)
    if s == 3:
        w = W1(E)
        return E & w & W1(w)
    if s == 4:
        n = N1(E)
        return E & n & N1(n)
    a01 = W1(E)
    a10 = N1(E)
    a11 = N1(a01)
    if s == 5:
        return E & a01 & a10
    if s == 6:
        return E & a01 & a11
    if s == 7:
        return E & a10 & a11
    return a01 & a10 & a11 & NOTG & (FULL >> N)


def cover_types(E):
    """Per tile type (domino, bar, hook): mask of empty cells some placement of that type covers,
    and bitmask of types that fit at all (bit t)."""
    w = W1(E)
    n = N1(E)
    dom = E & (E1(E) | w | S1(E) | n)
    sh = E & w & W1(w)
    sv = E & n & N1(n)
    bar = sh | E1(sh) | E1(E1(sh)) | sv | S1(sv) | S1(S1(sv))
    a11 = N1(w)
    h5 = E & w & n
    h6 = E & w & a11
    h7 = E & n & a11
    h8 = w & n & a11 & NOTG
    hook = (h5 | E1(h5) | S1(h5) | h6 | E1(h6) | S1(E1(h6)) | h7 | S1(h7) | S1(E1(h7))
            | E1(h8) | S1(h8) | S1(E1(h8)))
    return dom, bar, hook


def cells_str(m):
    return ", ".join(CN[i] for i in range(NC) if (m >> i) & 1)


def bits(m):
    while m:
        low = m & -m
        yield low.bit_length() - 1
        m ^= low


# heuristic parameters
# Completion chance of a live line by its empty cells k (columns) and the number of empty cells on
# the whole grid (rows: 0-9, 10-19, ..., 40-49; linearly interpolated).  Fitted to greedy self-play.
PKT = (
    (1.0, 0.66, 0.54, 0.40, 0.26, 0.20, 0.15, 0.10),
    (1.0, 0.71, 0.60, 0.53, 0.46, 0.42, 0.38, 0.35),
    (1.0, 0.82, 0.72, 0.66, 0.62, 0.54, 0.50, 0.46),
    (1.0, 0.92, 0.88, 0.80, 0.73, 0.64, 0.58, 0.54),
    (1.0, 0.97, 0.95, 0.92, 0.88, 0.75, 0.68, 0.64),
)


def pk_row(ec):
    x = ec / 10.0 - 0.5
    if x <= 0:
        return PKT[0]
    if x >= 4:
        return PKT[4]
    i = int(x)
    f = x - i
    a, b = PKT[i], PKT[i + 1]
    return tuple(a[k] + f * (b[k] - a[k]) for k in range(8))
TOUCH = 4.0        # future multiplier per seal point = TOUCH * mean live-line chance (fitted)
AUD_Q = 0.5        # chance a forgery gets audited when audits >= candidates


class ShelfmarkState(SCState):
    def _setup(self):
        self.deal = 0
        self.reserve = [[3, 3, 3, 3], [3, 3, 3, 3]]
        self.aside = [[], []]
        self.own = [0, 0]
        self.tmask = [[0] * 11, [0] * 11]
        self.tstat = [[0] * 11, [0] * 11]   # 0 unplaced, 1 on the grid, 2 removed (forgery)
        self.seal = [[-1] * 11, [-1] * 11]
        self.aud = [[0] * 11, [0] * 11]     # 1 = audited (genuine)
        self.audits = [3, 3]
        self.exposed = [0, 0]
        self.sealorder = [[], []]            # tile indices in the order their seals were chosen
        self.cur = 0
        self.ps = -1      # pending shape
        self.ptile = -1   # pending tile index
        self.prow = -1
        self.pcol = -1
        self.passes = 0
        self.turn = 0
        self.over = False

    # ----- structure -----
    def _cur_player(self):
        if self.deal < 4:
            return pyspiel.PlayerId.CHANCE
        if self.over:
            return pyspiel.PlayerId.TERMINAL
        return self.cur

    def _empty(self):
        return FULL & ~(self.own[0] | self.own[1])

    def _has_type(self, p, t):
        st = self.tstat[p]
        for k in TYPE_TILES[t]:
            if st[k] == 0:
                return True
        return False

    def _shapes(self, p, E):
        st = self.tstat[p]
        have = [False, False, False, False]
        for k in range(11):
            if st[k] == 0:
                have[TILE_TYPE[k]] = True
        return [s for s in range(9) if have[SHAPES[s][0]] and anchors(s, E)]

    def _legal(self, player):
        if self.ps < 0:
            out = self._shapes(player, self._empty())
            can_place = bool(out)
            if self.audits[player] > 0:
                o = 1 - player
                st, au = self.tstat[o], self.aud[o]
                for k in range(1, 11):
                    if st[k] == 1 and not au[k]:
                        out.append(A_AUDIT + k - 1)
            if not can_place:
                out.append(A_PASS)
            return out
        anc = anchors(self.ps, self._empty())
        if self.prow < 0:
            return [A_ROW + r for r in range(N) if anc & ROWM[r]]
        if self.pcol < 0:
            base = self.prow * N
            return [A_COL + c for c in range(N) if (anc >> (base + c)) & 1]
        res = self.reserve[player]
        return [A_SEAL + v for v in range(4) if res[v] > 0]

    def _chance(self):
        res = self.reserve[self.deal // 2]
        tot = sum(res)
        return [(v, res[v] / tot) for v in range(4) if res[v] > 0]

    def _visible(self, actor, action):
        if actor == pyspiel.PlayerId.CHANCE:
            p = self.deal // 2
            return (p == 0, p == 1)
        if A_SEAL <= action < A_SEAL + 4:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            p = self.deal // 2
            self.reserve[p][a] -= 1
            self.aside[p].append(a)
            if len(self.aside[p]) == 1:
                self.emit(p, f"Setup: you set aside a seal of value {a}.")
            else:
                res = ",".join(str(v) for v in range(4) for _ in range(self.reserve[p][v]))
                self.emit(p, f"Setup: you set aside a second seal of value {a}. These two are never used. "
                             f"Your reserve of 10 seals: {res}.")
                self.emit(None, f"Setup: Player {p} sets aside 2 seals face-down.")
            self.deal += 1
            return
        tn = self.turn + 1
        if a < A_AUDIT:
            t = SHAPES[a][0]
            self.ps = a
            self.ptile = next(k for k in TYPE_TILES[t] if self.tstat[actor][k] == 0)
            self.emit(actor, f"Turn {tn}: you pick {TNAME[self.ptile]} as a {SNAME[a]}.")
            return
        if a < A_PASS:
            self._audit(actor, a - A_AUDIT + 1, tn)
            self._end_turn(False)
            return
        if a == A_PASS:
            self.emit(None, f"Turn {tn}: Player {actor} passes (no legal placement).")
            self._end_turn(True)
            return
        if a < A_COL:
            self.prow = a - A_ROW
            self.emit(actor, f"You choose anchor row {self.prow + 1}.")
            return
        if a < A_SEAL:
            self.pcol = a - A_COL
            m = PLACE[self.ps][self.prow * N + self.pcol]
            if self.ps == 0:
                self._place(actor, m, -1, tn)
            else:
                self.emit(actor, f"You choose anchor {CN[self.prow * N + self.pcol]}: it will cover {cells_str(m)}.")
            return
        m = PLACE[self.ps][self.prow * N + self.pcol]
        self._place(actor, m, a - A_SEAL, tn)

    def _full_lines(self):
        occ = self.own[0] | self.own[1]
        return [L for L in range(14) if occ & LINES[L] == LINES[L]]

    def _place(self, p, m, v, tn):
        before = self._full_lines()
        k = self.ptile
        self.own[p] |= m
        self.tmask[p][k] = m
        self.tstat[p][k] = 1
        desc = f"{TNAME[k]} ({SNAME[self.ps]}) on {cells_str(m)}"
        if v < 0:
            self.emit(None, f"Turn {tn}: Player {p} places their {desc}. The Patch carries no seal.")
        else:
            self.seal[p][k] = v
            self.reserve[p][v] -= 1
            self.sealorder[p].append(k)
            self.emit(p, f"Turn {tn}: you place your {desc} with seal {v}"
                         f"{' (a forgery)' if v == 0 else ''}.")
            self.emit(1 - p, f"Turn {tn}: Player {p} places their {desc}, sealed face-down.")
        new = [L for L in self._full_lines() if L not in before]
        if new:
            self.emit(None, "Now complete: " + ", ".join(LNAME[L] for L in new) + ".")
        self._end_turn(False)

    def _audit(self, p, k, tn):
        o = 1 - p
        m = self.tmask[o][k]
        v = self.seal[o][k]
        self.audits[p] -= 1
        what = f"Player {o}'s {TNAME[k]} on {cells_str(m)}"
        if v == 0:
            before = self._full_lines()
            self.tstat[o][k] = 2
            self.own[o] &= ~m
            self.exposed[p] += 1
            lost = [L for L in before if L not in self._full_lines()]
            self.emit(None, f"Turn {tn}: Player {p} audits {what}: FORGERY. The tile is removed from the game, "
                            f"its cells become empty and Player {p} scores +2."
                            + (" No longer complete: " + ", ".join(LNAME[L] for L in lost) + "." if lost else ""))
        else:
            self.aud[o][k] = 1
            self.emit(p, f"Turn {tn}: you audit {what}: genuine, its seal is {v}. Only you see the value.")
            self.emit(o, f"Turn {tn}: Player {p} audits your {TNAME[k]} on {cells_str(m)}: genuine. "
                         f"They now know its seal is {v}.")

    def _end_turn(self, passed):
        self.ps = self.ptile = self.prow = self.pcol = -1
        self.turn += 1
        self.passes = self.passes + 1 if passed else 0
        self.cur = 1 - self.cur
        if self.passes >= 2:
            self._finish()

    def _finish(self):
        self.over = True
        full = set(self._full_lines())
        self.emit(None, "Two passes in a row: the game ends. Complete lines: "
                        + (", ".join(LNAME[L] for L in sorted(full)) if full else "none") + ".")
        pts = self.points()
        for p in (0, 1):
            parts = []
            for k in range(1, 11):
                if self.tstat[p][k] == 1:
                    n = sum(1 for L, _ in _lineinfo(self.tmask[p][k]) if L in full)
                    parts.append(f"{TNAME[k]} seal {self.seal[p][k]} x {n} = {self.seal[p][k] * n}")
            self.emit(None, f"Player {p} reveals: " + ("; ".join(parts) if parts else "no sealed tiles")
                            + f"; forgery bonus {2 * self.exposed[p]}"
                            + ("; compensation 0.5" if p == 1 else "") + f". Total {pts[p]:g}.")

    # ----- scoring -----
    def points(self):
        full = set(self._full_lines())
        pts = [0.0, 0.5]
        for p in (0, 1):
            for k in range(1, 11):
                if self.tstat[p][k] == 1:
                    n = 0
                    for L, _ in _lineinfo(self.tmask[p][k]):
                        if L in full:
                            n += 1
                    pts[p] += self.seal[p][k] * n
            pts[p] += 2 * self.exposed[p]
        return pts

    def _returns(self):
        pts = self.points()
        return [1.0, -1.0] if pts[0] > pts[1] else [-1.0, 1.0]

    # ----- heuristic -----
    def _base(self):
        """Evaluation of the committed position from Player 0's view, plus per-line data used to
        evaluate a pending placement."""
        own = self.own
        E = FULL & ~(own[0] | own[1])
        tstat, tmask, seal = self.tstat, self.tmask, self.seal
        # remaining tiles
        have = [[0, 0, 0, 0], [0, 0, 0, 0]]
        cells_left = 0
        for p in (0, 1):
            st = tstat[p]
            for k in range(11):
                if st[k] == 0:
                    have[p][TILE_TYPE[k]] += 1
                    cells_left += TILE_CELLS[k]
        dom, bar, hook = cover_types(E)
        cov_np = 0
        fits = [False, bool(dom), bool(bar), bool(hook)]
        if have[0][1] or have[1][1]:
            cov_np |= dom
        if have[0][2] or have[1][2]:
            cov_np |= bar
        if have[0][3] or have[1][3]:
            cov_np |= hook
        patches = have[0][0] + have[1][0]
        singles = E & ~cov_np
        nsing = singles.bit_count()
        if patches == 0:
            dead = singles
            sfac = 1.0
        else:
            dead = 0
            sfac = patches / nsing if nsing > patches else 1.0
        # line seal differences
        PK = pk_row(E.bit_count())
        D = [0.0] * 14
        for p, sg in ((0, 1.0), (1, -1.0)):
            st, tm, se = tstat[p], tmask[p], seal[p]
            for k in range(1, 11):
                if st[k] == 1:
                    v = se[k] * sg
                    if v:
                        for L, _ in _lineinfo(tm[k]):
                            D[L] += v
        P = [0.0] * 14
        K = [0] * 14
        F = [1.0] * 14   # multiplier for a live incomplete line (0 = dead)
        h = 0.0
        live_sum = 0.0
        live_n = 0
        for L in range(14):
            lm = LINES[L]
            k = (E & lm).bit_count()
            K[L] = k
            if k == 0:
                P[L] = 1.0
                h += D[L]
                continue
            if (lm & dead) or k > cells_left:
                F[L] = 0.0
                continue
            f = sfac if (lm & singles) else 1.0
            F[L] = f
            pl = PK[k] * f
            P[L] = pl
            h += pl * D[L]
            live_sum += pl
            live_n += 1
        M = TOUCH * (live_sum / live_n) if live_n else 0.0
        # future value of the reserves, scaled by how much still fits
        ecount = E.bit_count()
        room = min(1.0, ecount / cells_left) if cells_left else 0.0
        fut = [0.0, 0.0]
        for p in (0, 1):
            nt = 0
            for t in (1, 2, 3):
                if fits[t]:
                    nt += have[p][t]
            n_fit = int(nt * room + 0.5)
            res = self.reserve[p]
            s = 0
            for v in (3, 2, 1):
                take = min(res[v], n_fit)
                s += take * v
                n_fit -= take
                if n_fit <= 0:
                    break
            fut[p] = s * M
        h += fut[0] - fut[1]
        h += 2.0 * (self.exposed[0] - self.exposed[1]) - 0.5
        # forgery risk
        Q = [0.0, 0.0]
        for p, sg in ((0, 1.0), (1, -1.0)):
            a = self.audits[1 - p]
            if a == 0:
                continue
            st, tm, se, au = tstat[p], tmask[p], seal[p], self.aud[p]
            nb = 0
            forg = []
            for k in range(1, 11):
                if st[k] == 1 and not au[k]:
                    nb += 1
                    if se[k] == 0:
                        forg.append(tm[k])
            nres = sum(self.reserve[p])
            q = AUD_Q * min(1.0, a / (nb + 1))
            Q[p] = q
            cost = 0.0
            for m in forg:
                c = 2.0
                for L, _ in _lineinfo(m):
                    c += 0.5 * P[L] * D[L] * sg
                cost += q * c
            if self.reserve[p][0] and nres:
                qf = AUD_Q * min(1.0, a / (nb + nres))
                cost += 2.0 * qf * self.reserve[p][0] * min(1.0, nres * room / max(1, nres))
            h -= sg * cost
        return h, E, K, F, P, D, M, room, patches, nsing, Q, PK

    def _pending_best(self, p, base):
        """Best value change (from p's view) of completing the pending placement."""
        h, E, K, F, P, D, M, room, patches, nsing, Q, PK = base
        sg = 1.0 if p == 0 else -1.0
        s = self.ps
        anc = anchors(s, E)
        if self.prow >= 0:
            anc &= ROWM[self.prow]
            if self.pcol >= 0:
                anc &= 1 << (self.prow * N + self.pcol)
        res = self.reserve[p]
        vals = [v for v in range(4) if res[v] > 0] if s else []
        best = -1e9
        pl = PLACE[s]
        for a in bits(anc):
            m = pl[a]
            E2 = E & ~m
            dv = 0.0
            sp = 0.0
            seen = None
            for L, c in _lineinfo(m):
                k2 = K[L] - c
                if k2 == 0:
                    p2 = 1.0
                elif F[L] == 0.0:
                    p2 = 0.0
                else:
                    p2 = PK[k2] * F[L]
                dv += (p2 - P[L]) * D[L]
                sp += p2
            # new isolated single holes next to the tile
            iso = nbrs(m) & E2 & ~nbrs(E2)
            if iso:
                seen = set(L for L, _ in _lineinfo(m))
                fac = 0.0 if patches == 0 else min(1.0, patches / (nsing + iso.bit_count()))
                for i in bits(iso):
                    for L in CELL_LINES[i]:
                        if L in seen or F[L] == 0.0:
                            continue
                        seen.add(L)
                        dv += (P[L] * fac - P[L]) * D[L]
            v = sg * dv
            if vals:
                bs = -1e9
                for sv in vals:
                    g = sv * (sp - M * room) - (2.0 * Q[p] if sv == 0 else 0.0)
                    if g > bs:
                        bs = g
                v += bs
            if v > best:
                best = v
        return best if best > -1e9 else 0.0

    def _h0(self):
        if self.over:
            pts = self.points()
            return pts[0] - pts[1]
        base = self._base()
        h = base[0]
        if self.ps >= 0:
            p = self.cur
            h += (1.0 if p == 0 else -1.0) * self._pending_best(p, base)
        return h

    def heuristic(self, player):
        h = self._h0()
        return h if player == 0 else -h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_AUDIT:
            return f"Place a {SNAME[a]}" + (" (1 cell, no seal)" if a == 0 else "")
        if a < A_PASS:
            k = a - A_AUDIT + 1
            o = 1 - player
            m = self.tmask[o][k]
            return f"Audit Player {o}'s {TNAME[k]} on {cells_str(m)}" if m else f"Audit Player {o}'s {TNAME[k]}"
        if a == A_PASS:
            return "Pass (you have no legal placement)"
        if a < A_COL:
            return f"Anchor in row {a - A_ROW + 1}"
        if a < A_SEAL:
            if self.ps >= 0 and self.prow >= 0:
                i = self.prow * N + a - A_COL
                return f"Anchor at {CN[i]}, covering {cells_str(PLACE[self.ps][i])}"
            return f"Anchor in column {'ABCDEFG'[a - A_COL]}"
        v = a - A_SEAL
        return f"Seal {v}" + (" (forgery)" if v == 0 else "")

    def status_text(self, player):
        if self.deal < 4:
            return "Setup in progress."
        o = 1 - player
        lines = []
        if self.over:
            pts = self.points()
            lines.append(f"Game over. Final score: you {pts[player]:g}, opponent {pts[o]:g}.")
        else:
            who = "your" if self.cur == player else f"Player {self.cur}'s"
            lines.append(f"You are Player {player}. Turn {self.turn + 1}: {who} turn.")
        aud = [set(), set()]
        for p in (0, 1):
            for k in range(1, 11):
                if self.tstat[p][k] == 1 and self.aud[p][k]:
                    aud[p] |= set(bits(self.tmask[p][k]))
        lines.append("Archive (0/1 = owner of the tile on that cell, * = that tile was audited genuine, . = empty):")
        lines.append("     A  B  C  D  E  F  G")
        for r in range(N):
            row = []
            for c in range(N):
                i = r * N + c
                if (self.own[0] >> i) & 1:
                    row.append("0" + ("*" if i in aud[0] else " "))
                elif (self.own[1] >> i) & 1:
                    row.append("1" + ("*" if i in aud[1] else " "))
                else:
                    row.append(". ")
            lines.append(f"  {r + 1}  " + " ".join(row))
        full = self._full_lines()
        lines.append("Complete lines: " + (", ".join(LNAME[L] for L in full) if full else "none") + ".")
        res = ",".join(str(v) for v in range(4) for _ in range(self.reserve[player][v]))
        lines.append(f"Your seal reserve: {res or 'empty'}. Audit tokens: you {self.audits[player]}, "
                     f"opponent {self.audits[o]}. Forgery bonus points: you {2 * self.exposed[player]}, "
                     f"opponent {2 * self.exposed[o]}. Player 1 gets +0.5 compensation.")
        if self.memory_aids:
            mine = [f"{TNAME[k]} on {cells_str(self.tmask[player][k])}: seal {self.seal[player][k]}"
                    for k in range(1, 11) if self.tstat[player][k] == 1]
            lines.append("[aid] Your tiles: " + ("; ".join(mine) or "none") + ".")
            seen = [f"{TNAME[k]}: {self.seal[o][k]}" for k in range(1, 11) if self.tstat[o][k] == 1 and self.aud[o][k]]
            lines.append("[aid] Opponent tiles you audited: " + ("; ".join(seen) or "none") + ".")
            for p, nm in ((player, "Your"), (o, "Opponent's")):
                left = [TNAME[k] for k in range(11) if self.tstat[p][k] == 0]
                lines.append(f"[aid] {nm} unplaced tiles: " + (", ".join(left) or "none") + ".")
        if not self.over and self.cur == player and self.ps >= 0:
            step = "choose the anchor row" if self.prow < 0 else (
                "choose the anchor column" if self.pcol < 0 else "choose the seal")
            where = ""
            if self.prow >= 0:
                where = f", anchor row {self.prow + 1}"
            if self.pcol >= 0:
                i = self.prow * N + self.pcol
                where = f", anchor {CN[i]} covering {cells_str(PLACE[self.ps][i])}"
            lines.append(f"You are placing {TNAME[self.ptile]} as a {SNAME[self.ps]}{where}: {step}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        pool = list(FULL_SET)
        unknown = []
        for k in range(1, 11):
            st = self.tstat[o][k]
            if st == 2 or (st == 1 and self.aud[o][k]):
                pool[self.seal[o][k]] -= 1
            elif st == 1:
                unknown.append(k)
        chits = [v for v in range(4) for _ in range(pool[v])]
        rng.shuffle(chits)
        newseal = {}
        for j, k in enumerate(unknown):
            newseal[k] = chits[j]
        n = len(unknown)
        aside = chits[n:n + 2]
        for k in range(1, 11):
            if k not in newseal and self.tstat[o][k] != 0:
                newseal[k] = self.seal[o][k]
        CH = pyspiel.PlayerId.CHANCE
        acts = []
        ci = 0
        si = 0
        order = self.sealorder[o]
        for actor, a, vis in self._hist:
            if actor == CH:
                if not vis[player]:
                    a = aside[ci]
                    ci += 1
            elif actor == o and A_SEAL <= a < A_SEAL + 4:
                a = A_SEAL + newseal[order[si]]
                si += 1
            acts.append(a)
        return self.replay(acts)

    def replay(self, actions):
        st = self.get_game().new_initial_state()
        ap = st._apply_action
        for a in actions:
            ap(a)
        return st


class ShelfmarkGame(SCGame):
    SHORT_NAME = "shelfmark"
    LONG_NAME = "Shelfmark"
    NUM_DISTINCT_ACTIONS = NUM_ACTIONS
    MAX_CHANCE_OUTCOMES = 4
    MAX_GAME_LENGTH = 130
    STATE_CLS = ShelfmarkState
    RULES = (Path(__file__).parent / "rules" / "shelfmark.md").read_text(encoding="utf-8")
