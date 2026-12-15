"""Gaffer's Frontier (design cand_16).

5x5 grid, columns A-E, rows 1-5 (cell id = (row-1)*5 + col, col A=0).
Row 1 is Player 0's home row, row 5 is Player 1's home row.  Each player owns
an identical set of 12 tiles, one of each type: type t = colour*4 + (value-1),
colours Amber/Cobalt/Verdant, values 1-4.  Each player starts with 4 tiles in
hand, the other 8 in a bag.  20 placements in Thue-Morse order (Player 0 = A):
0 1 1 0 1 0 0 1 1 0 0 1 0 1 1 0 1 0 0 1.  Each placement is two decisions.

Action ids (players):
  0-11   choose tile type t from hand (seen only by the chooser)
  12-61  place the chosen tile: 12 + cell*2 + mode, mode 0 = Blow (face-down,
         heat 2), mode 1 = Cast (face-up).  Public.
Chance outcomes: tile type 0-11 drawn from a player's bag (uniform over the
remaining types).  Setup: 4 draws for Player 0, then 4 for Player 1.  After
each placement the placer draws 1 if their bag is not empty.  Draws are seen
only by the drawer (the opponent is told that a draw happened).

Interpretation choices
  * Since each bag holds exactly one tile of each type, a hand never holds
    duplicates; "choose a tile" uses the type id.
  * Cooling: after a placement by player X, every hot tile of the other player
    loses 1 heat; at heat 0 it turns face-up (publicly announced).
  * Fallback legality: if a player has no legal Blow and no legal Cast cell,
    Cast is legal on every empty cell (cannot actually arise, kept for safety).
  * "Higher single-vessel score" tie-break: each player's best score from one
    vessel they won (0 if none).
  * Determinization: a uniformly random relabelling of the opponent's tile
    types that the resampler has not seen face-up is applied to the
    opponent's draws and tile choices, then the history is replayed.  Hand
    membership is preserved by the relabelling, so all actions stay legal, and
    everything the resampler observed is unchanged.
No rule adjustments were made.
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

COLOURS = ("Amber", "Cobalt", "Verdant")
CL = "ACV"
N = 5
NC = 25
NT = 12
ORDER = (0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1)
PLACEMENTS = 20
SETUP = 8
A_CELL = 12
FULL = (1 << NC) - 1
COL_A = sum(1 << (r * N) for r in range(N))
COL_E = COL_A << (N - 1)
HOME = (sum(1 << c for c in range(N)), sum(1 << (20 + c) for c in range(N)))
NB = []
for _i in range(NC):
    _r, _c = divmod(_i, N)
    _l = []
    if _r > 0:
        _l.append(_i - N)
    if _r < N - 1:
        _l.append(_i + N)
    if _c > 0:
        _l.append(_i - 1)
    if _c < N - 1:
        _l.append(_i + 1)
    NB.append(tuple(_l))
NB = tuple(NB)
NBM = tuple(sum(1 << j for j in NB[i]) for i in range(NC))
ROW_OF = tuple(i // N for i in range(NC))


def adj(m):
    return ((m << N) | (m >> N) | ((m & ~COL_E) << 1) | ((m & ~COL_A) >> 1)) & FULL


def tcol(t):
    return t // 4


def tval(t):
    return t % 4 + 1


TN = tuple(f"{COLOURS[t // 4]} {t % 4 + 1}" for t in range(NT))
CN = tuple(f"{'ABCDE'[i % N]}{i // N + 1}" for i in range(NC))


def tname(t):
    return TN[t]


def cellname(i):
    return CN[i]


def popcount(m):
    return m.bit_count()


class GaffersState(SCState):
    def _setup(self):
        self.owner = [-1] * NC
        self.tile = [-1] * NC     # tile type on cell
        self.heat = [0] * NC
        self.own = [0, 0]         # bitmask of each player's tiles
        self.hand = [[], []]
        self.bag = [list(range(NT)), list(range(NT))]
        self.ndraw = 0            # setup draws done
        self.placed = 0           # completed placements
        self.pending = -1         # chosen tile type awaiting a cell
        self.need_draw = -1       # player who must draw now

    # ----- structure -----
    def _cur_player(self):
        if self.ndraw < SETUP or self.need_draw >= 0:
            return pyspiel.PlayerId.CHANCE
        if self.placed >= PLACEMENTS:
            return pyspiel.PlayerId.TERMINAL
        return ORDER[self.placed]

    def _cells(self, p):
        """(blow mask, cast mask) of legal cells for player p."""
        occ = self.own[0] | self.own[1]
        empty = FULL & ~occ
        blow = empty & (HOME[p] | adj(self.own[p]))
        cast = empty & (HOME[p] | adj(occ))
        if not blow and not cast:
            cast = empty
        return blow, cast

    def _legal(self, player):
        if self.pending < 0:
            return sorted(self.hand[player])
        blow, cast = self._cells(player)
        out = []
        for i in range(NC):
            b = 1 << i
            if blow & b:
                out.append(A_CELL + 2 * i)
            if cast & b:
                out.append(A_CELL + 2 * i + 1)
        return out

    def _drawer(self):
        if self.ndraw < SETUP:
            return 0 if self.ndraw < 4 else 1
        return self.need_draw

    def _chance(self):
        bag = self.bag[self._drawer()]
        q = 1.0 / len(bag)
        return [(t, q) for t in sorted(bag)]

    def _visible(self, actor, action):
        if actor == pyspiel.PlayerId.CHANCE:
            d = self._drawer()
            return (d == 0, d == 1)
        if action < A_CELL:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            d = self._drawer()
            self.bag[d].remove(a)
            self.hand[d].append(a)
            if self.ndraw < SETUP:
                self.ndraw += 1
                self.emit(d, f"Setup: you draw {tname(a)}.")
                if self.ndraw == 4:
                    self.emit(None, "Setup: Player 0 has drawn 4 tiles.")
                elif self.ndraw == SETUP:
                    self.emit(None, "Setup: Player 1 has drawn 4 tiles.")
            else:
                self.need_draw = -1
                self.emit(d, f"You draw {tname(a)}.")
                self.emit(1 - d, f"Player {d} draws a tile from their bag ({len(self.bag[d])} left).")
            return
        if a < A_CELL:
            self.pending = a
            self.emit(actor, f"Placement {self.placed + 1}: you pick {tname(a)} from your hand.")
            return
        t = self.pending
        self.pending = -1
        self.hand[actor].remove(t)
        i, mode = divmod(a - A_CELL, 2)
        self.owner[i] = actor
        self.tile[i] = t
        self.own[actor] |= 1 << i
        k = self.placed + 1
        if mode == 1:
            self.heat[i] = 0
            self.emit(None, f"Placement {k}: Player {actor} casts {tname(t)} face-up at {cellname(i)}.")
        else:
            self.heat[i] = 2
            self.emit(actor, f"Placement {k}: you blow {tname(t)} face-down (hot, heat 2) at {cellname(i)}.")
            self.emit(1 - actor, f"Placement {k}: Player {actor} blows a hidden hot tile at {cellname(i)} (heat 2).")
        opp = 1 - actor
        m = self.own[opp]
        heat = self.heat
        for j in range(NC):
            if (m >> j) & 1 and heat[j] > 0:
                heat[j] -= 1
                if heat[j] == 0:
                    self.emit(None, f"Player {opp}'s hot tile at {cellname(j)} cools and shows {tname(self.tile[j])}.")
        self.placed = k
        if k >= PLACEMENTS:
            for j in range(NC):
                if heat[j] > 0:
                    heat[j] = 0
                    self.emit(None, f"End: Player {self.owner[j]}'s hot tile at {cellname(j)} is revealed as "
                                    f"{tname(self.tile[j])}.")
            pts, nv, best, desc = self.score()
            self.emit(None, "Final vessels: " + ("; ".join(desc) if desc else "none") + ".")
            self.emit(None, f"Final score: Player 0 {pts[0]} (vessels {nv[0]}, best {best[0]}), "
                            f"Player 1 {pts[1]} (vessels {nv[1]}, best {best[1]}).")
        elif self.bag[actor]:
            self.need_draw = actor

    # ----- scoring -----
    def _groups(self, visible_to=None):
        """List of groups (colour, cells-mask, size, sum0, sum1, libs-mask).
        visible_to: if set, ignore that player's opponent's hot tiles."""
        owner, tile, heat = self.owner, self.tile, self.heat
        occ = self.own[0] | self.own[1]
        empty = FULL & ~occ
        seen = 0
        out = []
        for i in range(NC):
            if owner[i] < 0 or (seen >> i) & 1:
                continue
            if visible_to is not None and owner[i] != visible_to and heat[i] > 0:
                continue
            c = tile[i] // 4
            stack = [i]
            seen |= 1 << i
            mask = 0
            s = [0, 0]
            n = 0
            while stack:
                j = stack.pop()
                mask |= 1 << j
                n += 1
                s[owner[j]] += tile[j] % 4 + 1
                for k in NB[j]:
                    if not (seen >> k) & 1 and owner[k] >= 0 and tile[k] // 4 == c:
                        if visible_to is not None and owner[k] != visible_to and heat[k] > 0:
                            continue
                        seen |= 1 << k
                        stack.append(k)
            out.append((c, mask, n, s[0], s[1], adj(mask) & empty))
        return out

    def score(self, visible_to=None):
        pts = [0, 0]
        nv = [0, 0]
        best = [0, 0]
        desc = []
        for c, mask, n, s0, s1, _ in self._groups(visible_to):
            if n < 2:
                continue
            cells = ",".join(cellname(j) for j in range(NC) if (mask >> j) & 1)
            if s0 == s1:
                desc.append(f"{COLOURS[c]} [{cells}] tied {s0}-{s1}, no winner")
                continue
            w = 0 if s0 > s1 else 1
            v = n + (2 if mask & HOME[1 - w] else 0)
            pts[w] += v
            nv[w] += 1
            best[w] = max(best[w], v)
            desc.append(f"{COLOURS[c]} [{cells}] {s0}-{s1} won by Player {w} for {v}")
        return pts, nv, best, desc

    def _returns(self):
        pts, nv, best, _ = self.score()
        for a, b in ((pts[0], pts[1]), (nv[0], nv[1]), (best[0], best[1])):
            if a != b:
                return [1.0, -1.0] if a > b else [-1.0, 1.0]
        return [0.0, 0.0]

    # ----- heuristic -----
    def _res(self):
        """Remaining colour resources: hand (incl. pending) + half the bag."""
        R = [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0]]
        for p in (0, 1):
            r = R[p]
            for t in self.hand[p]:
                r[t // 4] += t % 4 + 1
            for t in self.bag[p]:
                r[t // 4] += 0.5 * (t % 4 + 1)
        return R

    @staticmethod
    def _f(c, mask, n, s0, s1, libs, R, rem):
        """Value of a group from Player 0's perspective."""
        d = s0 - s1
        nl = popcount(libs) if libs else 0
        if nl == 0 or rem == 0:
            if n < 2 or d == 0:
                return 0.0
            if d > 0:
                return n + (2.0 if mask & HOME[1] else 0.0)
            return -(n + (2.0 if mask & HOME[0] else 0.0))
        ml = nl if nl < 4 else 4
        de = d + 0.3 * (R[0][c] - R[1][c]) * (1.0 if nl >= 2 else 0.5)
        u = 1.0 + 0.6 * ml * (rem / 6.0 if rem < 6 else 1.0)
        t = math.tanh(de / u)
        if n >= 2:
            base = n + 0.3 * (ml if ml < 3 else 3)
            bon = 2.0
        else:
            base = 0.4
            bon = 0.5
        v = base * t
        if t > 0 and mask & HOME[1]:
            v += bon * t
        elif t < 0 and mask & HOME[0]:
            v += bon * t
        return v

    def _h0(self):
        """Heuristic from Player 0's perspective."""
        rem = PLACEMENTS - self.placed
        R = self._res()
        groups = self._groups()
        f = self._f
        h = 0.0
        for g in groups:
            h += f(*g, R, rem)
        if self.pending < 0 or rem == 0:
            return h
        # A tile has been chosen: add the value of its best placement.
        p = ORDER[self.placed]
        t = self.pending
        c, v = t // 4, t % 4 + 1
        R2 = [R[0][:], R[1][:]]
        R2[p][c] -= v
        sgn = 1.0 if p == 0 else -1.0
        gid = [-1] * NC
        rcd = 0.0
        for k, g in enumerate(groups):
            if g[0] == c:
                rcd += f(*g, R2, rem) - f(*g, R, rem)
                m = g[1]
                for j in range(NC):
                    if (m >> j) & 1:
                        gid[j] = k
        blow, cast = self._cells(p)
        cells = blow | cast
        empty = FULL & ~(self.own[0] | self.own[1])
        rem2 = rem - 1
        best = -1e9
        single = None
        for x in range(NC):
            if not (cells >> x) & 1:
                continue
            ids = set()
            for k in NB[x]:
                if gid[k] >= 0:
                    ids.add(gid[k])
            xb = 1 << x
            if not ids:
                if single is None:
                    single = {}
                key = (NBM[x] & empty).bit_count()
                home = (1 if HOME[0] & xb else 0) + (2 if HOME[1] & xb else 0)
                sk = (key, home)
                if sk in single:
                    dv = single[sk]
                else:
                    s = [0, 0]
                    s[p] = v
                    dv = f(c, xb, 1, s[0], s[1], NBM[x] & empty, R2, rem2) * sgn
                    single[sk] = dv
            else:
                s = [0, 0]
                s[p] = v
                mask = xb
                libs = NBM[x]
                n = 1
                old = 0.0
                for k in ids:
                    g = groups[k]
                    mask |= g[1]
                    n += g[2]
                    s[0] += g[3]
                    s[1] += g[4]
                    libs |= g[5]
                    old += f(*g, R2, rem)
                libs &= empty & ~xb
                dv = (f(c, mask, n, s[0], s[1], libs, R2, rem2) - old) * sgn
            if dv > best:
                best = dv
        if best > -1e9:
            h += rcd + sgn * best
        return h

    def heuristic(self, player):
        h = self._h0()
        return h if player == 0 else -h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_CELL:
            return f"Pick {tname(a)} from your hand"
        i, mode = divmod(a - A_CELL, 2)
        if mode == 0:
            return f"Blow at {cellname(i)} (face-down, hot for 2 opponent placements)"
        return f"Cast at {cellname(i)} (face-up, public now)"

    def status_text(self, player):
        if self.ndraw < SETUP:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.placed >= PLACEMENTS:
            lines.append("Game over.")
        else:
            cp = ORDER[self.placed]
            who = "your" if cp == player else f"Player {cp}'s"
            step = "choose a tile" if self.pending < 0 else f"choose a cell for {tname(self.pending)}" \
                if cp == player else "choose a cell"
            lines.append(f"You are Player {player} (home row {1 if player == 0 else 5}). "
                         f"Placement {self.placed + 1} of {PLACEMENTS}: {who} turn, {step}.")
            nxt = " ".join(str(x) for x in ORDER[self.placed:])
            lines.append(f"Remaining placement order (by player): {nxt}")
        lines.append("Board (row 5 = Player 1 home at top, row 1 = Player 0 home at bottom). "
                     "Cell = owner digit + colour letter + value; ~h = hot with heat h; ?? = hidden face.")
        lines.append("      A     B     C     D     E")
        for r in range(N - 1, -1, -1):
            row = []
            for c in range(N):
                i = r * N + c
                o = self.owner[i]
                if o < 0:
                    row.append("  .  ")
                    continue
                t = self.tile[i]
                h = self.heat[i]
                face = f"{CL[t // 4]}{t % 4 + 1}" if (h == 0 or o == player) else "??"
                s = f"{o}{face}" + (f"~{h}" if h > 0 else "")
                row.append(s.ljust(5))
            lines.append(f"  {r + 1}  " + " ".join(row))
        hand = ", ".join(tname(t) for t in sorted(self.hand[player])) or "empty"
        lines.append(f"Your hand: {hand}. Your bag: {len(self.bag[player])} tiles.")
        known = set(self.tile[i] for i in range(NC) if self.owner[i] == opp and self.heat[i] == 0)
        unseen = [tname(t) for t in range(NT) if t not in known]
        nhot = sum(1 for i in range(NC) if self.owner[i] == opp and self.heat[i] > 0)
        lines.append(f"Opponent: {len(self.hand[opp]) + (1 if self.pending >= 0 and ORDER[self.placed] == opp else 0)}"
                     f" tiles in hand, {len(self.bag[opp])} in bag, {nhot} hot on board."
                     + (f" Their unseen tiles (hand + bag + hot): {', '.join(unseen) if unseen else 'none'}."
                        if self.memory_aids else ""))
        pts, nv, best, desc = self.score(None if self.placed >= PLACEMENTS else player)
        lines.append("Vessels now" + ("" if self.placed >= PLACEMENTS else " (ignoring opponent hot tiles)") + ": "
                     + ("; ".join(desc) if desc else "none") + ".")
        lines.append(f"Score now: you {pts[player]}, opponent {pts[opp]}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        opp = 1 - player
        known = set(self.tile[i] for i in range(NC) if self.owner[i] == opp and self.heat[i] == 0)
        unseen = [t for t in range(NT) if t not in known]
        perm = unseen[:]
        rng.shuffle(perm)
        mp = list(range(NT))
        for a, b in zip(unseen, perm):
            mp[a] = b
        CH = pyspiel.PlayerId.CHANCE
        acts = []
        for actor, a, vis in self._hist:
            if (actor == CH and vis[opp]) or (actor == opp and a < A_CELL):
                acts.append(mp[a])
            else:
                acts.append(a)
        return self.replay(acts)

    def replay(self, actions):
        # Same as SCState.replay, but skips pyspiel's per-action legality
        # check (the substituted history is legal by construction).
        st = self.get_game().new_initial_state()
        ap = st._apply_action
        for a in actions:
            ap(a)
        return st


class GaffersGame(SCGame):
    SHORT_NAME = "gaffers_frontier"
    LONG_NAME = "Gaffer's Frontier"
    NUM_DISTINCT_ACTIONS = A_CELL + 2 * NC
    MAX_CHANCE_OUTCOMES = NT
    MAX_GAME_LENGTH = 2 * PLACEMENTS
    STATE_CLS = GaffersState
    RULES = (Path(__file__).parent / "rules" / "gaffers_frontier.md").read_text(encoding="utf-8")
