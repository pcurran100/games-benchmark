"""Turning Point (design cand_09).

A pendulum swings across seven grounds W3 W2 W1 C E1 E2 E3 (signed -3..+3).
Each of 6 swings: both players land a face-down Flock on the destination side,
then both secretly choose a Gust (Pass / +1 / -1), then the pendulum turns at
side * A and only that ground is scored.

Interpretation choices (see rules/turning_point.md, which matches the code):
* Players are numbered Player 0 (starts swings 1, 3, 5) and Player 1
  (starts swings 2, 4, 6).
* Nest doubling is NOT applied when a ground is scored (that would publicly
  reveal the Nest, contradicting "Nests are never revealed during play").
  Instead, ground values are scored publicly during play and at the end each
  player adds a Nest bonus equal to the value of every ground they won that is
  their own Nest (i.e. those wins count double). Final score = public score +
  Nest bonus.
* Tie-break on equal final scores: the winner of the most recent won ground;
  if no ground was ever won, draw.
* Simultaneous Gusts are sequential: the start player chooses first, the other
  player chooses without seeing it, then both are revealed together.
* When a ground is scored, each player's revealed Flock values on it are
  shown (as a sorted list); these Flocks are then discarded.

Action ids (players):
  0-41   Land: value*7 + ground index (ground index 0..6 = W3,W2,W1,C,E1,E2,E3)
  42     Gust: Pass
  43     Gust: +1
  44     Gust: -1
Chance outcomes: ground index 0..6 of the Nest dealt to Player 0, then
Player 1 (different from Player 0's).
History layout: [nest0, nest1] + per swing [land(start), land(other),
gust(start), gust(other)]  -> 24 player decisions.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

GROUNDS = ["W3", "W2", "W1", "C", "E1", "E2", "E3"]
GVAL = [5, 3, 2, 1, 2, 3, 5]
SWINGS = 6
PASS, PLUS, MINUS = 42, 43, 44
GUST_DELTA = {PASS: 0, PLUS: 1, MINUS: -1}
GUST_NAME = {PASS: "Pass", PLUS: "Gust +1", MINUS: "Gust -1"}
EAST_IDX = [3, 4, 5, 6]
WEST_IDX = [0, 1, 2, 3]
FULL_HAND = 0b111111


def side_of(swing):  # swing is 0-based; swing 1 (index 0) heads East
    return 1 if swing % 2 == 0 else -1


def clamp(x):
    return 0 if x < 0 else (3 if x > 3 else x)


def vals_of(mask):
    return [v for v in range(6) if mask >> v & 1]


class TurningPointState(SCState):
    def _setup(self):
        self.nest = [None, None]
        self.deal = 0
        self.hand = [FULL_HAND, FULL_HAND]
        self.board = [[] for _ in range(7)]   # per ground: list of (owner, value) face-down
        self.gusts = [[2, 2], [2, 2]]         # [plus, minus] remaining
        self.amp = 3
        self.pos = -3
        self.swing = 0
        self.step = 0                         # 0,1 land; 2,3 gust
        self.pending = None                   # first mover's gust this swing
        self.score = [0, 0]                   # public scores (without Nest bonus)
        self.bonus = [0, 0]                   # hidden Nest bonus
        self.last_winner = None
        self.revealed = [0, 0]                # bitmask of revealed values per owner
        self.last_event = ""

    # ----- structure -----
    def _cur_player(self):
        if self.deal < 2:
            return pyspiel.PlayerId.CHANCE
        if self.swing >= SWINGS:
            return pyspiel.PlayerId.TERMINAL
        st = self.swing % 2
        return st if self.step in (0, 2) else 1 - st

    def _legal(self, player):
        if self.step < 2:
            idx = EAST_IDX if side_of(self.swing) > 0 else WEST_IDX
            h = self.hand[player]
            return [v * 7 + g for v in range(6) if h >> v & 1 for g in idx]
        p, m = self.gusts[player]
        out = [PASS]
        if p:
            out.append(PLUS)
        if m:
            out.append(MINUS)
        return out

    def _chance(self):
        if self.deal == 0:
            return [(g, 1.0 / 7) for g in range(7)]
        return [(g, 1.0 / 6) for g in range(7) if g != self.nest[0]]

    def _visible(self, actor, action):
        if actor < 0:
            return (self.deal == 0, self.deal == 1)
        if action < 42 or self.step == 2:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            p = self.deal
            self.nest[p] = a
            self.emit(p, f"Setup: you are Player {p}. Your secret Nest is {GROUNDS[a]}.")
            self.deal += 1
            return
        opp = 1 - actor
        sw = self.swing + 1
        if self.step < 2:
            v, g = divmod(a, 7)
            self.hand[actor] &= ~(1 << v)
            self.board[g].append((actor, v))
            head = ""
            if self.step == 0:
                head = f"Swing {sw} ({'East' if side_of(self.swing) > 0 else 'West'}): "
            else:
                head = f"Swing {sw}: "
            self.emit(actor, head + f"You land your Flock {v} face-down on {GROUNDS[g]}.")
            self.emit(opp, head + f"Opponent lands a face-down Flock on {GROUNDS[g]}.")
            self.step += 1
            return
        if a == PLUS:
            self.gusts[actor][0] -= 1
        elif a == MINUS:
            self.gusts[actor][1] -= 1
        if self.step == 2:
            self.pending = a
            self.emit(actor, f"Swing {sw}: You secretly choose {GUST_NAME[a]}.")
            self.emit(opp, f"Swing {sw}: Opponent secretly chooses a Gust option.")
            self.step = 3
            return
        # second gust: reveal and turn
        first = self.pending
        self.pending = None
        starter = opp
        old = self.amp
        new = clamp(old - 1 + GUST_DELTA[first] + GUST_DELTA[a])
        T = side_of(self.swing) * new
        ti = T + 3
        flocks = self.board[ti]
        sums = [0, 0]
        vals = [[], []]
        for o, v in flocks:
            sums[o] += v
            vals[o].append(v)
            self.revealed[o] |= 1 << v
        self.board[ti] = []
        self.pos = T
        self.amp = new
        gv = GVAL[ti]
        if sums[0] != sums[1]:
            w = 0 if sums[0] > sums[1] else 1
            self.score[w] += gv
            if self.nest[w] == ti:
                self.bonus[w] += gv
            self.last_winner = w
        else:
            w = None
        for viewer in (0, 1):
            def nm(p):
                return "you" if p == viewer else "opponent"
            gs = f"start player ({nm(starter)}) {GUST_NAME[first]}, {nm(actor)} {GUST_NAME[a]}"
            rv = "; ".join(
                f"{nm(p).capitalize()}: " + ("+".join(map(str, sorted(vals[p]))) + f" = {sums[p]}" if vals[p] else "none")
                for p in (0, 1))
            if w is None:
                res = "tie, nobody scores" if flocks else "no Flocks there, nobody scores"
            else:
                res = f"{nm(w)} win{'s' if w != viewer else ''} {GROUNDS[ti]} and score{'s' if w != viewer else ''} {gv}"
            txt = (f"Swing {sw}: Gusts revealed: {gs}. Amplitude {old} -> {new}; pendulum turns at "
                   f"{GROUNDS[ti]}. Revealed Flocks: {rv}. Result: {res}. "
                   f"Scores: you {self.score[viewer]}, opponent {self.score[1 - viewer]}.")
            self.emit(viewer, txt)
        self.last_event = (GROUNDS[ti], tuple(sums), w, gv)
        self.swing += 1
        self.step = 0

    # ----- scoring -----
    def final_scores(self):
        return [self.score[0] + self.bonus[0], self.score[1] + self.bonus[1]]

    def _returns(self):
        f = self.final_scores()
        if f[0] != f[1]:
            return [1.0, -1.0] if f[0] > f[1] else [-1.0, 1.0]
        if self.last_winner is None:
            return [0.0, 0.0]
        return [1.0, -1.0] if self.last_winner == 0 else [-1.0, 1.0]

    def heuristic(self, player):
        f = self.final_scores()
        h = f[player] - f[1 - player]
        if self.swing < SWINGS:
            # majority on the default turning point (no gusts) of this swing
            ti = side_of(self.swing) * clamp(self.amp - 1) + 3
            s = [0, 0]
            for o, v in self.board[ti]:
                s[o] += v
            if s[player] != s[1 - player]:
                h += 0.5 * GVAL[ti] * (1 if s[player] > s[1 - player] else -1)
            g = self.gusts
            h += 0.1 * (sum(g[player]) - sum(g[1 - player]))
        return h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 42:
            v, g = divmod(a, 7)
            return f"Land Flock {v} face-down on {GROUNDS[g]} (ground value {GVAL[g]})"
        if self.deal < 2 or self.swing >= SWINGS:
            return GUST_NAME[a]
        side = side_of(self.swing)
        base = self.amp - 1 + GUST_DELTA[a]
        lo = clamp(base - 1)
        hi = clamp(base + 1)
        t0 = GROUNDS[side * clamp(base) + 3]
        return (f"{GUST_NAME[a]} (if the other Gust is Pass: amplitude {clamp(base)} -> turns at {t0}; "
                f"possible amplitude range {lo}-{hi})")

    def _status_gust_note(self, player):
        if self.step == 3 and self.swing % 2 != player:
            return "The start player has already chosen a Gust secretly (unknown to you)."
        if self.step == 3:
            return f"You already chose {GUST_NAME[self.pending]} this swing; waiting for the opponent."
        return ""

    def status_text(self, player):
        if self.deal < 2:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.swing >= SWINGS:
            f = self.final_scores()
            lines.append(f"Game over. Final scores (with Nest bonus): you {f[player]}, opponent {f[opp]}. "
                         f"Your Nest {GROUNDS[self.nest[player]]}, opponent Nest {GROUNDS[self.nest[opp]]}.")
            return "\n".join(lines)
        side = side_of(self.swing)
        starter = self.swing % 2
        phase = "Land" if self.step < 2 else "Gust"
        lines.append(f"You are Player {player}. Swing {self.swing + 1} of {SWINGS}, heading "
                     f"{'East' if side > 0 else 'West'} (destination grounds "
                     f"{'C, E1, E2, E3' if side > 0 else 'W3, W2, W1, C'}); start player: "
                     f"{'you' if starter == player else 'opponent'}; step: {phase}.")
        lines.append(f"Amplitude A = {self.amp}; pendulum at {GROUNDS[self.pos + 3]}. Without any Gusts this "
                     f"swing turns at {GROUNDS[side * clamp(self.amp - 1) + 3]} (A -> {clamp(self.amp - 1)}).")
        cells = []
        for g in range(7):
            mine = sorted(v for o, v in self.board[g] if o == player)
            theirs = sum(1 for o, _ in self.board[g] if o == opp)
            cells.append(f"{GROUNDS[g]}(value {GVAL[g]}): yours [{','.join(map(str, mine))}]"
                         f" sum {sum(mine)}, opponent {theirs} face-down")
        lines.append("Board:\n  " + "\n  ".join(cells))
        lines.append(f"Your hand: Flocks {vals_of(self.hand[player])}. Your Gusts: "
                     f"{self.gusts[player][0]}x(+1), {self.gusts[player][1]}x(-1).")
        unrev = vals_of(FULL_HAND & ~self.revealed[opp])
        n_in_hand = bin(self.hand[opp]).count("1")
        unrev_txt = (f"; values not yet revealed {unrev} (spread over their hand and face-down Flocks)"
                     if self.memory_aids else "")
        # Opponent's Gusts as publicly known: a Gust the opponent has chosen this swing but that is not
        # yet revealed is still counted (fix 15 Dec 2026: the status leaked the secret choice).
        og = list(self.gusts[opp])
        if self.pending is not None and self.step == 3 and self.swing % 2 == opp:
            if self.pending == PLUS:
                og[0] += 1
            elif self.pending == MINUS:
                og[1] += 1
        lines.append(f"Opponent: {n_in_hand} Flocks in hand{unrev_txt}. Opponent Gusts: "
                     f"{og[0]}x(+1), {og[1]}x(-1).")
        lines.append(f"Your secret Nest: {GROUNDS[self.nest[player]]} (wins there count double at the end).")
        lines.append(f"Public scores: you {self.score[player]}, opponent {self.score[opp]}."
                     + (f" Your Nest bonus so far: {self.bonus[player]}." if self.memory_aids else ""))
        if self.last_event and self.memory_aids:
            gn, sums, w, gv = self.last_event
            who = "nobody" if w is None else ("you" if w == player else "opponent")
            lines.append(f"Last turn: {gn} scored by {who} (you {sums[player]} vs opponent {sums[opp]}).")
        note = self._status_gust_note(player)
        if note:
            lines.append(note)
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        opp = 1 - player
        new = list(acts)
        # opponent Nest: uniform among grounds other than own Nest
        if len(new) >= 2:
            new[opp] = rng.choice([g for g in range(7) if g != self.nest[player]])
        # opponent's unrevealed Flock values: permute among their unrevealed landings (+ hand)
        rev = self.revealed[opp]
        idx = []
        for i in range(2, len(new)):
            j = (i - 2) % 4
            if j >= 2:
                continue
            k = (i - 2) // 4
            actor = k % 2 if j == 0 else 1 - k % 2
            if actor != opp:
                continue
            v = new[i] // 7
            if not (rev >> v & 1):
                idx.append(i)
        if idx:
            pool = vals_of(FULL_HAND & ~rev)
            rng.shuffle(pool)
            for n, i in enumerate(idx):
                new[i] = pool[n] * 7 + new[i] % 7
        # opponent's pending (unrevealed) first Gust this swing
        if self.pending is not None and self.step == 3 and self.swing % 2 == opp:
            pl, mi = self.gusts[opp]
            if self.pending == PLUS:
                pl += 1
            elif self.pending == MINUS:
                mi += 1
            opts = [PASS] + ([PLUS] if pl else []) + ([MINUS] if mi else [])
            new[-1] = rng.choice(opts)
        return self.replay(new)


class TurningPointGame(SCGame):
    SHORT_NAME = "turning_point"
    LONG_NAME = "Turning Point"
    NUM_DISTINCT_ACTIONS = 45
    MAX_CHANCE_OUTCOMES = 7
    MAX_GAME_LENGTH = 4 * SWINGS
    STATE_CLS = TurningPointState
    RULES = (Path(__file__).parent / "rules" / "turning_point.md").read_text(encoding="utf-8")
