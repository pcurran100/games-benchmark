"""Mirror Locks (design cand_08).

Seven chambers (0-6, west to east) with water levels 0-4, four shared barges
A-D starting in chamber 3, eight directional charters (one per barge and
direction).  Each player is dealt 2 secret charters; the other 4 are unused.
Players alternate 12 actions each (Player 0 first), then charters are scored.

Action ids (players):
  0-5    Pump chamber PUMPS[k] = [0, 1, 2, 4, 5, 6][k]: raise it by 1, lower
         its mirror chamber 6-i by 1 (needs level(i) < 4, level(6-i) > 0)
  6-11   Sluice gate g = a-6 (between chambers g and g+1): higher chamber -1,
         lower +1 (needs a level difference >= 2)
  12-19  Pass barge X = (a-12)//2 West (even) / East (odd): needs the
         neighbouring chamber to exist and have exactly the same level
  20     Moor (pass), always legal
Chance outcomes (4 deal steps: Player 0 card 1, card 2, Player 1 card 1,
card 2): charter id c = barge*2 + dir (dir 0 = West, 1 = East), 0-7.

Interpretation choices
  * "P1 moves first" in the design is renumbered: Player 0 moves first.
  * The deal is four explicit sequential chance nodes, uniform over the
    remaining cards; the 4 undealt cards are never drawn (they are simply
    "the rest"), which is equivalent to dealing them.
  * Scoring: East charter on X scores V[pos(X)], West scores V[6-pos(X)],
    V = [0,1,2,4,6,8,10].  Higher total wins; tie -> higher single best
    charter wins; still tied -> draw.
  * All actions are public, legality never depends on charters, so the
    determinization simply redraws the opponent's 2 charters from the 6 cards
    the resampling player does not hold (no rejection needed).
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N_CH = 7
START_LEVELS = (2, 3, 1, 2, 3, 1, 2)
BARGES = "ABCD"
PUMPS = (0, 1, 2, 4, 5, 6)
V = (0, 1, 2, 4, 6, 8, 10)
TURNS = 24  # total player actions (12 each)
DEAL = 4    # chance steps
A_SLUICE = 6
A_PASS = 12
A_MOOR = 20
DIRS = ("West", "East")


def cname(c):
    return f"{BARGES[c // 2]}-{DIRS[c % 2]}"


def cscore(c, pos):
    p = pos[c // 2]
    return V[p] if c % 2 == 1 else V[6 - p]


def lv_str(lv):
    return "[" + ",".join(str(x) for x in lv) + "]"


class MirrorLocksState(SCState):
    def _setup(self):
        self.lv = list(START_LEVELS)
        self.pos = [3, 3, 3, 3]
        self.hand = [[], []]
        self.deal_step = 0
        self.moves = 0
        # barge passes made by each player: counts[player][barge*2+dir]
        self.passes = [[0] * 8, [0] * 8]

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL:
            return pyspiel.PlayerId.CHANCE
        if self.moves >= TURNS:
            return pyspiel.PlayerId.TERMINAL
        return self.moves & 1

    def _legal(self, player):
        lv = self.lv
        out = []
        for k, i in enumerate(PUMPS):
            if lv[i] < 4 and lv[6 - i] > 0:
                out.append(k)
        for g in range(6):
            d = lv[g] - lv[g + 1]
            if d >= 2 or d <= -2:
                out.append(A_SLUICE + g)
        for b in range(4):
            p = self.pos[b]
            if p > 0 and lv[p - 1] == lv[p]:
                out.append(A_PASS + 2 * b)
            if p < 6 and lv[p + 1] == lv[p]:
                out.append(A_PASS + 2 * b + 1)
        out.append(A_MOOR)
        return out

    def _chance(self):
        used = self.hand[0] + self.hand[1]
        rem = [c for c in range(8) if c not in used]
        pr = 1.0 / len(rem)
        return [(c, pr) for c in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        owner = self.deal_step // 2
        return (owner == 0, owner == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            owner = self.deal_step // 2
            self.hand[owner].append(a)
            self.emit(owner, f"Setup: you are dealt the secret charter {cname(a)}.")
            self.deal_step += 1
            if self.deal_step == DEAL:
                self.emit(None, f"Setup complete. Levels {lv_str(self.lv)}; all barges in chamber 3. "
                                f"Player 0 moves first.")
            return
        lv = self.lv
        if a < A_SLUICE:
            i = PUMPS[a]
            lv[i] += 1
            lv[6 - i] -= 1
            desc = f"Pump chamber {i} (chamber {i} up to {lv[i]}, chamber {6 - i} down to {lv[6 - i]}); levels now {lv_str(lv)}"
        elif a < A_PASS:
            g = a - A_SLUICE
            if lv[g] > lv[g + 1]:
                lv[g] -= 1
                lv[g + 1] += 1
            else:
                lv[g] += 1
                lv[g + 1] -= 1
            desc = f"Sluice gate {g} (chambers {g}/{g + 1} now {lv[g]}/{lv[g + 1]}); levels now {lv_str(lv)}"
        elif a < A_MOOR:
            b, d = divmod(a - A_PASS, 2)
            frm = self.pos[b]
            self.pos[b] = frm + (1 if d else -1)
            self.passes[actor][a - A_PASS] += 1
            desc = f"Pass barge {BARGES[b]} {DIRS[d]} from chamber {frm} to chamber {self.pos[b]}"
        else:
            desc = "Moor (pass)"
        self.moves += 1
        n = self.moves
        self.emit(actor, f"Action {n}/{TURNS}: You (Player {actor}) chose: {desc}.")
        self.emit(1 - actor, f"Action {n}/{TURNS}: Opponent (Player {actor}) chose: {desc}.")
        if n == TURNS:
            s = self.scores()
            for p in (0, 1):
                self.emit(p, f"Game over. Charters revealed: Player 0 holds "
                             f"{cname(self.hand[0][0])} + {cname(self.hand[0][1])} = {s[0]}; "
                             f"Player 1 holds {cname(self.hand[1][0])} + {cname(self.hand[1][1])} = {s[1]}.")

    # ----- scoring -----
    def scores(self):
        return [sum(cscore(c, self.pos) for c in self.hand[p]) for p in (0, 1)]

    def best(self, p):
        return max(cscore(c, self.pos) for c in self.hand[p])

    def _returns(self):
        s = self.scores()
        if s[0] == s[1]:
            b0, b1 = self.best(0), self.best(1)
            if b0 == b1:
                return [0.0, 0.0]
            return [1.0, -1.0] if b0 > b1 else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def heuristic(self, player):
        if len(self.hand[0]) < 2 or len(self.hand[1]) < 2:
            return 0.0
        s = self.scores()
        o = 1 - player
        return (s[player] - s[o]) + 0.1 * (self.best(player) - self.best(o))

    # ----- presentation -----
    def _action_str(self, player, a):
        if self.deal_step < DEAL:
            return f"Deal charter {cname(a)}"
        lv = self.lv
        if a < A_SLUICE:
            i = PUMPS[a]
            return (f"Pump chamber {i} (chamber {i}: {lv[i]}->{lv[i] + 1}, "
                    f"mirror chamber {6 - i}: {lv[6 - i]}->{lv[6 - i] - 1})")
        if a < A_PASS:
            g = a - A_SLUICE
            hi, lo = (g, g + 1) if lv[g] > lv[g + 1] else (g + 1, g)
            return (f"Sluice gate {g} between chambers {g} and {g + 1} "
                    f"(chamber {hi}: {lv[hi]}->{lv[hi] - 1}, chamber {lo}: {lv[lo]}->{lv[lo] + 1})")
        if a < A_MOOR:
            b, d = divmod(a - A_PASS, 2)
            p = self.pos[b]
            return f"Pass barge {BARGES[b]} {DIRS[d]} (chamber {p} -> {p + (1 if d else -1)})"
        return "Moor (pass, change nothing)"

    def status_text(self, player):
        if self.deal_step < DEAL:
            return "Setup in progress (charters are being dealt)."
        lv, pos = self.lv, self.pos
        lines = []
        if self.moves >= TURNS:
            lines.append("Game over.")
        else:
            mover = self.moves & 1
            lines.append(f"Action {self.moves + 1} of {TURNS}; Player {mover} to move "
                         f"({'you' if mover == player else 'opponent'}). You are Player {player}. "
                         f"Your actions left: {(TURNS - self.moves + (mover == player)) // 2}.")
        lines.append("Chamber levels (0..6 west->east): " + lv_str(lv))
        lines.append("Barges: " + ", ".join(f"{BARGES[b]} in chamber {pos[b]}" for b in range(4)))
        gates = []
        for g in range(6):
            if lv[g] == lv[g + 1]:
                gates.append(f"{g}({g}-{g + 1})")
        lines.append("Passable gates (equal levels): " + (", ".join(gates) if gates else "none"))
        mine = self.hand[player]
        own = ", ".join(f"{cname(c)} (now worth {cscore(c, pos)})" for c in mine)
        lines.append(f"Your charters: {own}; your total now {sum(cscore(c, pos) for c in mine)}.")
        lines.append("Charter value by chamber V = [0,1,2,4,6,8,10] (East uses V[p], West uses V[6-p]).")
        if not self.memory_aids:
            return "\n".join(lines)
        unseen = [cname(c) for c in range(8) if c not in mine]
        lines.append("Opponent holds 2 of these 6 charters (unknown which): " + ", ".join(unseen) + ".")
        for who, p in (("You have", player), ("Opponent has", 1 - player)):
            mv = [f"{BARGES[k // 2]} {DIRS[k % 2]} x{n}" for k, n in enumerate(self.passes[p]) if n]
            lines.append(f"{who} moved barges: " + (", ".join(mv) if mv else "none") + ".")
        return "\n".join(lines)

    # ----- determinization: redraw the opponent's charters -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        opp = 1 - player
        own = set(self.hand[player])
        pool = [c for c in range(8) if c not in own]
        k = len(self.hand[opp])
        if k == 0:
            return self.replay(acts)
        new_opp = rng.sample(pool, k)
        new = list(acts)
        for j in range(k):
            new[2 * opp + j] = new_opp[j]
        return self.replay(new)


class MirrorLocksGame(SCGame):
    SHORT_NAME = "mirror_locks"
    LONG_NAME = "Mirror Locks"
    NUM_DISTINCT_ACTIONS = 21
    MAX_CHANCE_OUTCOMES = 8
    MAX_GAME_LENGTH = TURNS + DEAL
    STATE_CLS = MirrorLocksState
    RULES = (Path(__file__).parent / "rules" / "mirror_locks.md").read_text(encoding="utf-8")
