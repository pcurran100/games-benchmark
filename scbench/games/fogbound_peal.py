"""Fogbound Peal (design cand_17).

Two players share a row of 5 bells. They alternately ring "changes" (swaps of
disjoint adjacent pairs) under the no-repeated-row rule, and toll chords of
secret Call cards (bell b in place p) that the row currently satisfies.

Action ids (players):
  0-19   toll card c (add hand card c to the chord being built)
  20     ring (finish the chord and score it)
  21-40  recast card c (discard c face down, draw one)
  41     keep silence
  42-48  change k: swap pairs CHANGES[k] =
         (1-2), (2-3), (3-4), (4-5), {1-2,3-4}, {1-2,4-5}, {2-3,4-5}
Chance outcomes: 0-19, the id of the card drawn (uniform over the undealt
cards). The deal is 4 draws for Player 0 then 4 for Player 1; refills follow.
Card id c enumerates (bell b, place p), b != p, in order b = 1..5, p = 1..5.

Interpretation choices (documented in the rules file too):
* Player 0 is the design's "P1" and rings first; turn 0 has no Toll phase.
  Turn t (t = 0..16) belongs to player t % 2: a Toll phase (t > 0) and then a
  Change (t < 16). Turn 16 is Player 0's final Toll phase.
* Chord cards must be picked in increasing card-id order (removes duplicate
  orderings of the same chord). Once a pick is made, only further picks or
  "ring" are legal. Picks are public (the cards are revealed anyway).
* If a player has no legal change the change is skipped automatically and the
  skip still uses up that change slot. After two consecutive skips the next
  Toll phase (by the other player) is the final one.
* No refill draws happen after the final Toll phase (they could not matter).
* Opponent recasts reveal only that a card was discarded and one drawn.

Revision v2 (13 Dec 2026)
-------------------------
Target: filter (d), room for creativity (v1: only 9% of self-play positions
open; the choice mattered in 30%, usually with ~2 sound moves).
Diagnosis: a Call card only counted when exactly satisfied, and that is rare.
So most changes were equivalent for both players' hands (nothing was close to
paying), and toll phases were either "nothing to do" (recast/silence all
equal) or "toll the single satisfied card now" (forced).
Change: partial credit. A card is *near* when its bell is one place away from
its target place. A chord may include near cards as long as it contains at
least one satisfied card; it scores T(e) + n, where e is the number of
satisfied cards in it and n the number of near cards (each near card adds a
flat 1; only satisfied cards build the chord bonus). The largest-chord
tie-break still counts all cards in the chord. Picks follow the same
increasing-id rule; a pick of a near card is legal only if the chord can still
get a satisfied card (one is already picked, or a satisfied hand card with a
higher id remains), and "ring" needs a satisfied card in the chord. Everything else is unchanged.
Why it targets the cause: many more cards are one step from paying, so a
change can advance (or break) several different cards, and different changes
serve different plans (turn a near card exact for a big chord later, set up
two cards at once, or knock the opponent's bells away). Toll phases gain real
alternatives: toll the satisfied cards alone, add near cards now for 1 point
each (and fresh cards), or hold for a bigger all-satisfied chord.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

CARDS = [(b, p) for b in range(1, 6) for p in range(1, 6) if b != p]
N_CARDS = 20
HAND = 4
TOTAL_CHANGES = 16
LAST_TURN = 16
T = [0, 1, 3, 6, 10]
CHANGES = [(0,), (1,), (2,), (3,), (0, 2), (0, 3), (1, 3)]
CHANGE_NAMES = ["(1-2)", "(2-3)", "(3-4)", "(4-5)", "(1-2)+(3-4)", "(1-2)+(4-5)", "(2-3)+(4-5)"]
A_RING = 20
A_RECAST = 21
A_SILENCE = 41
A_CHANGE = 42
ROUNDS = (1, 2, 3, 4, 5)
SURVIVE = [1.0, 0.55, 0.5]  # value factor of a satisfied card by changes before own next toll


def cname(c):
    b, p = CARDS[c]
    return f"[bell {b} in place {p}]"


def apply_change(row, k):
    r = list(row)
    for i in CHANGES[k]:
        r[i], r[i + 1] = r[i + 1], r[i]
    return tuple(r)


def row_str(row):
    return "-".join(str(b) for b in row)


def satisfied(row, c):
    b, p = CARDS[c]
    return row[p - 1] == b


def dist(row, c):
    """How many places bell b is from its target place p."""
    b, p = CARDS[c]
    return abs(row.index(b) + 1 - p)


def chord_value(k, near):
    """Points for a chord of k cards of which `near` are near (rest satisfied)."""
    return T[k - near] + near


class FogboundState(SCState):
    def _setup(self):
        self.row = ROUNDS
        self.record = {ROUNDS}
        self.hands = [[], []]
        self.discards = [[], []]
        self.tolled = [[], []]
        self.deck = list(range(N_CARDS))
        self.scores = [0, 0]
        self.best = [0, 0]
        self.turn = 0
        self.phase = 1          # 0 = toll, 1 = change
        self.sel = []           # cards picked for the chord in progress
        self.draws = [0] * HAND + [1] * HAND  # pending draw owners
        self.skips = 0
        self.final = False
        self.ended = False
        self.seen = [set(), set()]

    # ----- structure -----
    def _cur_player(self):
        if self.draws:
            return pyspiel.PlayerId.CHANCE
        if self.ended:
            return pyspiel.PlayerId.TERMINAL
        return self.turn % 2

    def _legal_changes(self):
        rec = self.record
        row = self.row
        return [A_CHANGE + k for k in range(7) if apply_change(row, k) not in rec]

    def _legal(self, player):
        if self.phase == 1:
            return self._legal_changes()
        hand = self.hands[player]
        row = self.row
        d = {c: dist(row, c) for c in hand}
        exact = [c for c in hand if d[c] == 0]
        sel = self.sel
        m = sel[-1] if sel else -1
        have = any(d[c] == 0 for c in sel)
        top = exact[-1] if exact else -1   # highest satisfied card id in hand
        picks = [c for c in hand if c > m and (d[c] == 0 or (d[c] == 1 and (have or top > c)))]
        if sel:
            return picks + [A_RING] if have else picks
        acts = picks
        if self.deck:
            acts += [A_RECAST + c for c in hand]
        acts.append(A_SILENCE)
        return acts

    def _chance(self):
        n = len(self.deck)
        return [(c, 1.0 / n) for c in self.deck]

    def _visible(self, actor, action):
        if actor == pyspiel.PlayerId.CHANCE:
            o = self.draws[0]
            return (o == 0, o == 1)
        if A_RECAST <= action < A_SILENCE:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            o = self.draws.pop(0)
            self.deck.remove(a)
            h = self.hands[o]
            h.append(a)
            h.sort()
            self.seen[o].add(a)
            self.emit(o, f"You draw {cname(a)}.")
            self.emit(1 - o, f"Player {o} draws a card.")
            return
        opp = 1 - actor
        if self.phase == 1:
            k = a - A_CHANGE
            self.row = apply_change(self.row, k)
            self.record.add(self.row)
            self.skips = 0
            self.emit(None, f"Change {self.turn + 1}: Player {actor} swaps {CHANGE_NAMES[k]}; "
                            f"the row is now {row_str(self.row)}.")
            self._advance()
            return
        # toll phase
        if a < A_RING:
            self.sel.append(a)
            tag = "satisfied" if satisfied(self.row, a) else "near"
            self.emit(None, f"Player {actor} picks {cname(a)} ({tag}) for a chord.")
            return
        if a == A_RING:
            k = len(self.sel)
            near = sum(1 for c in self.sel if not satisfied(self.row, c))
            pts = chord_value(k, near)
            h = self.hands[actor]
            for c in self.sel:
                h.remove(c)
                self.tolled[actor].append(c)
                self.seen[opp].add(c)
            self.scores[actor] += pts
            self.best[actor] = max(self.best[actor], k)
            self.emit(None, f"Player {actor} tolls a chord of {k} card(s) ({near} near) and scores {pts} "
                            f"(score {self.scores[0]}-{self.scores[1]}).")
            self.sel = []
            if not self.final:
                need = min(HAND - len(h), len(self.deck))
                self.draws.extend([actor] * need)
        elif a == A_SILENCE:
            self.emit(None, f"Player {actor} keeps silence.")
        else:
            c = a - A_RECAST
            self.hands[actor].remove(c)
            self.discards[actor].append(c)
            self.emit(actor, f"You recast: discard {cname(c)} face down.")
            self.emit(opp, f"Player {actor} recasts: discards a card face down.")
            self.draws.append(actor)
        self._end_toll(actor)

    def _end_toll(self, actor):
        if self.final:
            self.ended = True
            self.emit(None, "The final Toll phase is over; the game ends.")
            return
        self.phase = 1
        if not self._legal_changes():
            self.skips += 1
            self.emit(None, f"Player {actor} has no legal change and skips change {self.turn + 1}.")
            self._advance()

    def _advance(self):
        self.turn += 1
        self.phase = 0
        if self.turn >= LAST_TURN or self.skips >= 2:
            self.final = True
        nxt = self.turn % 2
        self.emit(None, f"Turn {self.turn}: Player {nxt}'s Toll phase"
                        f"{' (final)' if self.final else ''}.")

    # ----- scoring -----
    def _returns(self):
        s = self.scores
        if s[0] == s[1]:
            if self.best[0] == self.best[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if self.best[0] > self.best[1] else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def _potential(self, q):
        if self.ended:
            return 0.0
        row = self.row
        pos = [0] * 6
        for i, b in enumerate(row):
            pos[b] = i + 1
        # changes before q's next toll
        me_now = (self.turn % 2 == q)
        if self.phase == 0:
            n = 0 if me_now else 1
        else:
            n = 2 if me_now else 1
        if self.final and not (self.phase == 0 and me_now):
            return 0.0
        # changes still to come after q's next toll (rough reach budget)
        remaining = 0 if self.final else TOTAL_CHANGES - self.turn
        hand = self.hands[q]
        if self.phase == 0 and me_now and self.sel:
            # best finish of the chord in progress: add every remaining eligible card
            m = self.sel[-1]
            ch = list(self.sel) + [c for c in hand if c > m and abs(pos[CARDS[c][0]] - CARDS[c][1]) <= 1]
            e = sum(1 for c in ch if pos[CARDS[c][0]] == CARDS[c][1])
            return float(chord_value(len(ch), len(ch) - e)) if e else 0.0
        sat = near = 0
        val = 0.0
        for c in hand:
            b, p = CARDS[c]
            d = abs(pos[b] - p)
            if d == 0:
                sat += 1
            elif d == 1:
                near += 1
            elif d <= remaining:
                val += 0.15 if d == 2 else 0.06
        f = SURVIVE[n]
        if sat:
            # n == 0: can be tolled right now; otherwise it must survive changes
            # near cards join the chord for 1 point each
            val += f * chord_value(sat + near, near)
            if remaining:
                val += 0.15 * near
        elif remaining:
            val += 0.4 * near
        return val

    def heuristic(self, player):
        opp = 1 - player
        d = (self.scores[player] - self.scores[opp]) + self._potential(player) - self._potential(opp)
        d += 0.05 * (self.best[player] - self.best[opp])
        return d

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_RING:
            tag = "satisfied" if satisfied(self.row, a) else "near, worth 1"
            return f"Toll card {cname(a)} ({tag}; add it to your chord)"
        if a == A_RING:
            k = len(self.sel)
            near = sum(1 for c in self.sel if not satisfied(self.row, c))
            return f"Ring the chord of {k} card(s), {near} near, for {chord_value(k, near)} point(s)"
        if a < A_SILENCE:
            return f"Recast {cname(a - A_RECAST)} (discard it face down, draw one)"
        if a == A_SILENCE:
            return "Keep silence"
        k = a - A_CHANGE
        return f"Change {CHANGE_NAMES[k]} -> row {row_str(apply_change(self.row, k))}"

    def status_text(self, player):
        opp = 1 - player
        if self.ended:
            ph = "Game over"
        elif self.draws:
            ph = "Drawing cards"
        else:
            who = "your" if self.turn % 2 == player else "opponent's"
            ph = (f"Turn {self.turn} ({who} turn), "
                  f"{'Toll phase' + (' (FINAL)' if self.final else '') if self.phase == 0 else 'Change phase'}")
        lines = [ph + f"; changes rung or skipped so far: {self.turn} of {TOTAL_CHANGES}."]
        lines.append("Places: 1 2 3 4 5")
        lines.append("Row:    " + " ".join(str(b) for b in self.row))
        lines.append("Record (rows that can never be rung again): "
                     + ", ".join(row_str(r) for r in sorted(self.record)))
        row = self.row
        pos = {b: i + 1 for i, b in enumerate(row)}
        hand = []
        for c in self.hands[player]:
            b, p = CARDS[c]
            d = abs(pos[b] - p)
            hand.append(f"{cname(c)} " + ("SATISFIED" if d == 0 else
                                          "NEAR (1 place away)" if d == 1 else f"(bell {b} is {d} places away)"))
        lines.append("Your hand: " + ("; ".join(hand) if hand else "(empty)"))
        if self.sel:
            lines.append("Chord being built: " + ", ".join(cname(c) for c in self.sel))
        lines.append("Your face-down discards: " + (", ".join(cname(c) for c in self.discards[player]) or "none"))
        for q, lab in ((player, "Your"), (opp, "Opponent's")):
            lines.append(f"{lab} tolled cards: " + (", ".join(cname(c) for c in self.tolled[q]) or "none"))
        lines.append(f"Scores: you {self.scores[player]}, opponent {self.scores[opp]}; "
                     f"largest chord: you {self.best[player]}, opponent {self.best[opp]}.")
        lines.append(f"Opponent hand size {len(self.hands[opp])}, opponent discards {len(self.discards[opp])}, "
                     f"deck {len(self.deck)}.")
        return "\n".join(lines)

    # ----- determinization: relabel cards the player has never seen -----
    def _fast_resample(self, player, rng):
        seen = self.seen[player]
        unseen = [c for c in range(N_CARDS) if c not in seen]
        perm = unseen[:]
        rng.shuffle(perm)
        mp = dict(zip(unseen, perm))
        opp = 1 - player
        CH = pyspiel.PlayerId.CHANCE
        new = []
        for actor, a, _ in self._hist:
            if actor == CH:
                new.append(mp.get(a, a))
            elif actor == opp and A_RECAST <= a < A_SILENCE:
                c = a - A_RECAST
                new.append(A_RECAST + mp.get(c, c))
            else:
                new.append(a)
        return self.replay(new)


class FogboundGame(SCGame):
    SHORT_NAME = "fogbound_peal"
    LONG_NAME = "Fogbound Peal"
    NUM_DISTINCT_ACTIONS = 49
    MAX_CHANCE_OUTCOMES = N_CARDS
    # 16 toll phases x (4 picks + ring) + 16 changes = 96 decisions, + 20 draws
    MAX_GAME_LENGTH = 16 * 5 + 16 + N_CARDS
    STATE_CLS = FogboundState
    RULES = (Path(__file__).parent / "rules" / "fogbound_peal.md").read_text(encoding="utf-8")
