"""Rumour Rose (design cand_05).

Players are numbered 0 (design "P1", plays the first card, wins ties) and
1 (design "P2", places the starting needle).

Decision order (19 decisions): Player 1 places the needle; 16 card turns
alternating starting with Player 0; Player 0 guesses; Player 1 guesses.

Action ids (players):
  0-7    Steer with a card of bearing b (face-up)
  8-15   Rumour: play a card of bearing b-8 face-down
  16-23  place the starting needle on bearing a-16
  24-31  guess that the opponent's lodestar is bearing a-24
Chance outcomes (deal_step):
  0      Player 0's lodestar (0-7, uniform)
  1      Player 1's lodestar (0-7 except Player 0's, uniform)
  2-9    Player 0's 8 cards, one at a time; outcome = bearing, probability
         proportional to the remaining copies among the 32 cards
  10-17  Player 1's 8 cards, likewise. The other 16 cards stay boxed (never
         dealt, never seen).
Bearings 0-7 clockwise = N, NE, E, SE, S, SW, W, NW.

Interpretation choices:
* A guess may not name your own lodestar (lodestars are always distinct, so it
  could never be right); 7 options.
* Resolution sums every rumour against the needle position N after turn 16
  (not sequentially), then moves |S| steps; F = (N + S) mod 8.
* Score 8 - 2d (+3 for a correct guess); equal scores -> Player 0 wins, so
  there are no draws.
* A player's dealt hand is reported once, as a whole, after their 8th card
  (deal order carries no information).
* The opponent learns that a guess was made but not its value (until the
  final reveal).
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

NAMES = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
TURNS = 16
HAND = 8
MAX_RUMOURS = 3
DEAL_STEPS = 2 + 2 * HAND  # 18
PLACE, GUESS = 16, 24


def bname(b):
    return f"{NAMES[b]}({b})"


def ring_dist(a, b):
    d = (a - b) % 8
    return min(d, 8 - d)


def rumour_value(b, n):
    d = (b - n) % 8
    if d == 0 or d == 4:
        return 0
    return 1 if d < 4 else -1


def steer_to(n, b):
    d = (b - n) % 8
    if d == 0 or d == 4:
        return n
    return (n + 1) % 8 if d < 4 else (n - 1) % 8


def fmt_counts(counts):
    parts = []
    for b in range(8):
        if counts[b]:
            parts.append(NAMES[b] if counts[b] == 1 else f"{NAMES[b]} x{counts[b]}")
    return ", ".join(parts) if parts else "(none)"


class RumourRoseState(SCState):
    def _setup(self):
        self.deal_step = 0
        self.lode = [None, None]
        self.hand = [[0] * 8, [0] * 8]
        self.dealt = [[0] * 8, [0] * 8]
        self.deck = [4] * 8
        self.needle = None
        self.turn = 0  # card turns completed
        self.rumours = [[], []]  # (turn number 1-16, bearing)
        self.steers = [[], []]   # (turn number, bearing)
        self.guess = [None, None]
        self.final = None

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL_STEPS:
            return pyspiel.PlayerId.CHANCE
        if self.needle is None:
            return 1
        if self.turn < TURNS:
            return self.turn % 2
        if self.guess[0] is None:
            return 0
        if self.guess[1] is None:
            return 1
        return pyspiel.PlayerId.TERMINAL

    def _legal(self, player):
        if self.needle is None:
            return list(range(PLACE, PLACE + 8))
        if self.turn < TURNS:
            h = self.hand[player]
            acts = [b for b in range(8) if h[b]]
            if len(self.rumours[player]) < MAX_RUMOURS:
                acts += [8 + b for b in range(8) if h[b]]
            return acts
        own = self.lode[player]
        return [GUESS + b for b in range(8) if b != own]

    def _chance(self):
        k = self.deal_step
        if k == 0:
            return [(b, 0.125) for b in range(8)]
        if k == 1:
            return [(b, 1.0 / 7) for b in range(8) if b != self.lode[0]]
        tot = sum(self.deck)
        return [(b, c / tot) for b, c in enumerate(self.deck) if c]

    def _visible(self, actor, action):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            owner = k if k < 2 else (0 if k < 2 + HAND else 1)
            return (owner == 0, owner == 1)
        if 8 <= action < 16 or action >= GUESS:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            if k < 2:
                self.lode[k] = a
                self.emit(k, f"Setup: your secret lodestar is {bname(a)}.")
            else:
                owner = 0 if k < 2 + HAND else 1
                self.hand[owner][a] += 1
                self.dealt[owner][a] += 1
                self.deck[a] -= 1
                if k == 1 + HAND * (owner + 1):
                    self.emit(owner, f"Setup: you are dealt 8 cards: {fmt_counts(self.hand[owner])}.")
            self.deal_step += 1
            return
        opp = 1 - actor
        if a >= GUESS:
            b = a - GUESS
            self.guess[actor] = b
            self.emit(actor, f"Guess: you name {bname(b)} as the opponent's lodestar.")
            self.emit(opp, "Guess: opponent secretly names a bearing as your lodestar.")
            if self.guess[1] is not None:
                self._resolve()
            return
        if a >= PLACE:
            b = a - PLACE
            self.needle = b
            self.emit(actor, f"Setup: you place the needle at {bname(b)}.")
            self.emit(opp, f"Setup: opponent places the needle at {bname(b)}.")
            return
        t = self.turn + 1
        if a < 8:
            b = a
            self.hand[actor][b] -= 1
            self.steers[actor].append((t, b))
            old = self.needle
            new = steer_to(old, b)
            self.needle = new
            if new == old:
                res = f"the needle stays at {bname(old)}"
            else:
                res = f"the needle moves {bname(old)} -> {bname(new)}"
            self.emit(actor, f"Turn {t}: You steer with {bname(b)}; {res}.")
            self.emit(opp, f"Turn {t}: Opponent steers with {bname(b)}; {res}.")
        else:
            b = a - 8
            self.hand[actor][b] -= 1
            self.rumours[actor].append((t, b))
            r = len(self.rumours[actor])
            self.emit(actor, f"Turn {t}: You play {bname(b)} face-down as rumour #{r}.")
            self.emit(opp, f"Turn {t}: Opponent plays a card face-down as their rumour #{r}.")
        self.turn += 1

    def _projection(self):
        """(S, F, scores) given current needle and all rumours/guesses so far."""
        n = self.needle
        s = sum(rumour_value(b, n) for p in (0, 1) for _, b in self.rumours[p])
        f = (n + s) % 8
        sc = []
        for p in (0, 1):
            v = 8 - 2 * ring_dist(f, self.lode[p])
            if self.guess[p] is not None and self.guess[p] == self.lode[1 - p]:
                v += 3
            sc.append(v)
        return s, f, sc

    def _resolve(self):
        s, f, sc = self._projection()
        self.final = sc
        n = self.needle
        lines = ["Resolution:"]
        for p in (0, 1):
            rs = ", ".join(f"{NAMES[b]}({rumour_value(b, n):+d})" for _, b in self.rumours[p]) or "none"
            lines.append(f"  Player {p} rumours: {rs}.")
        lines.append(f"  Needle {bname(n)}, rumour total S = {s:+d}, final bearing F = {bname(f)}.")
        for p in (0, 1):
            g = self.guess[p]
            ok = g == self.lode[1 - p]
            lines.append(f"  Player {p}: lodestar {bname(self.lode[p])}, distance {ring_dist(f, self.lode[p])}, "
                         f"guessed {bname(g)} ({'correct' if ok else 'wrong'}), score {sc[p]}.")
        w = 0 if sc[0] >= sc[1] else 1
        lines.append(f"  Player {w} wins" + (" (tie goes to Player 0)." if sc[0] == sc[1] else "."))
        self.emit(None, "\n".join(lines))

    # ----- scoring -----
    def _returns(self):
        sc = self.final
        return [1.0, -1.0] if sc[0] >= sc[1] else [-1.0, 1.0]

    def heuristic(self, player):
        if self.needle is None or self.lode[1] is None:
            return 0.0
        _, _, sc = self._projection()
        v = sc[player] - sc[1 - player]
        return v + (0.5 if player == 0 else -0.5)

    # ----- presentation -----
    def _action_str(self, player, a):
        if player == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            if k < 2:
                return f"Player {k} lodestar {bname(a)}"
            return f"Deal {bname(a)} to Player {0 if k < 2 + HAND else 1}"
        if a >= GUESS:
            return f"Guess the opponent's lodestar is {bname(a - GUESS)}"
        if a >= PLACE:
            return f"Place the starting needle at {bname(a - PLACE)}"
        n = self.needle
        if a < 8:
            if n is None:
                return f"Steer with {bname(a)}"
            new = steer_to(n, a)
            eff = f"needle stays at {NAMES[n]}" if new == n else f"needle {NAMES[n]} -> {NAMES[new]}"
            return f"Steer with {bname(a)} face-up ({eff})"
        b = a - 8
        if n is None:
            return f"Rumour: play {bname(b)} face-down"
        return (f"Rumour: play {bname(b)} face-down (would count {rumour_value(b, n):+d} "
                f"if the needle ended at {NAMES[n]})")

    def status_text(self, player):
        if self.deal_step < DEAL_STEPS:
            return "Setup in progress."
        opp = 1 - player
        L = []
        cp = self._cur_player()
        if self.needle is None:
            L.append("Phase: Player 1 places the starting needle.")
        elif self.turn < TURNS:
            who = "your" if cp == player else "opponent's"
            L.append(f"Phase: card play, turn {self.turn + 1} of {TURNS} ({who} turn).")
        elif cp >= 0:
            L.append("Phase: guess (" + ("your guess)." if cp == player else "opponent is guessing)."))
        else:
            L.append("Game over.")
        L.append(f"You are Player {player}; " + ("you win ties." if player == 0 else "Player 0 wins ties."))
        L.append("Rose (clockwise): " + ", ".join(f"{b}={NAMES[b]}" for b in range(8)) + ".")
        n = self.needle
        my = self.lode[player]
        if n is not None:
            d = ring_dist(n, my)
            L.append(f"Needle: {bname(n)}. Your lodestar: {bname(my)} (distance {d} -> {8 - 2 * d} points "
                     f"if the needle ended here).")
        else:
            L.append(f"Needle: not placed yet. Your lodestar: {bname(my)}.")
        L.append(f"Your hand ({sum(self.hand[player])}): {fmt_counts(self.hand[player])}.")
        mr = self.rumours[player]
        if mr:
            if n is not None:
                rs = ", ".join(f"{NAMES[b]} (t{t}, {rumour_value(b, n):+d} now)" for t, b in mr)
                tot = sum(rumour_value(b, n) for _, b in mr)
                L.append(f"Your rumours ({len(mr)}/{MAX_RUMOURS}): {rs}; your net {tot:+d} at the current needle.")
        else:
            L.append(f"Your rumours (0/{MAX_RUMOURS}): none.")
        ms = self.steers[player]
        L.append("Your steers: " + (", ".join(f"{NAMES[b]} (t{t})" for t, b in ms) or "none") + ".")
        os_ = self.steers[opp]
        L.append("Opponent steers: " + (", ".join(f"{NAMES[b]} (t{t})" for t, b in os_) or "none") + ".")
        orr = self.rumours[opp]
        L.append(f"Opponent rumours ({len(orr)}/{MAX_RUMOURS}): " +
                 (("face-down, placed on turns " + ", ".join(str(t) for t, _ in orr)) if orr else "none") + ".")
        L.append(f"Opponent cards in hand: {HAND - len(os_) - len(orr)}.")
        unk = [4 - self.dealt[player][b] - sum(1 for _, x in os_ if x == b) for b in range(8)]
        L.append("Unaccounted cards (opponent hand/rumours or boxed): " +
                 ", ".join(f"{NAMES[b]} {unk[b]}" for b in range(8)) + ".")
        if self.guess[player] is not None:
            L.append(f"Your guess: {bname(self.guess[player])}.")
        if self.final is not None:
            L.append(f"Final scores: Player 0 {self.final[0]}, Player 1 {self.final[1]}.")
        return "\n".join(L)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        if len(acts) <= DEAL_STEPS:
            return None  # still dealing (never a decision node); fall back
        opp = 1 - player
        new = list(acts)
        # opponent lodestar
        new[opp] = rng.choice([b for b in range(8) if b != self.lode[player]])
        # opponent's dealt cards: public steers + resampled unknowns
        st = [b for _, b in self.steers[opp]]
        pool = []
        for b in range(8):
            c = 4 - self.dealt[player][b] - st.count(b)
            pool.extend([b] * c)
        rng.shuffle(pool)
        r = len(self.rumours[opp])
        h = HAND - len(st) - r
        hidden = pool[:r + h]
        rum = hidden[:r]
        deal = st + hidden
        rng.shuffle(deal)
        base = 2 + HAND * opp
        new[base:base + HAND] = deal
        # opponent's face-down plays
        ri = 0
        for i in range(DEAL_STEPS + 1, min(len(acts), DEAL_STEPS + 1 + TURNS)):
            k = i - DEAL_STEPS - 1
            if k % 2 == opp and 8 <= acts[i] < 16:
                new[i] = 8 + rum[ri]
                ri += 1
        # Player 0's hidden guess (only unobserved by Player 1)
        gi = DEAL_STEPS + 1 + TURNS
        if player == 1 and len(acts) > gi:
            new[gi] = GUESS + rng.choice([b for b in range(8) if b != new[0]])
        return self.replay(new)


class RumourRoseGame(SCGame):
    SHORT_NAME = "rumour_rose"
    LONG_NAME = "Rumour Rose"
    NUM_DISTINCT_ACTIONS = 32
    MAX_CHANCE_OUTCOMES = 8
    MAX_GAME_LENGTH = 1 + TURNS + 2
    STATE_CLS = RumourRoseState
    RULES = (Path(__file__).parent / "rules" / "rumour_rose.md").read_text(encoding="utf-8")
