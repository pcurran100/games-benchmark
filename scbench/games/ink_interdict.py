"""Ink and Interdict (design cand_45).

45 sheet cards, card id c = topic*9 + (value-1); topics Crown, Church, Guild, Science,
Scandal; values 1-9.  Four Editions of 8 turns; a turn is a Draft decision then a Print
decision by the same player.  Design "Player 1" is Player 0 (starts Editions 1 and 3);
design "Player 2" is Player 1 (starts Editions 2 and 4).

Action ids (players):
  0-4    open pick: take the card in Tray slot 0-4
  5      blind pick: take the top deck card (only the picker sees it)
  6-50   print card c = a - 6 from your hand
  51     pass (no print; illegal with 6+ cards in hand)
Chance outcomes: card id 0-44, uniform over the cards not yet dealt (the deck is drawn
lazily, so its order is never fixed in advance).  Setup deals item by item: 3 cards to
Player 0 (seen by P0), 3 to Player 1 (seen by P1), then Tray slots 0-4 (public).  Later
chance nodes: the refill of the slot an open pick emptied (public) and the card a blind
pick draws (seen only by the picker).

Interpretation choices
  * 6 + 5 = 11 cards are dealt, 34 stay in the deck and there are only 32 drafts, so the
    deck never runs out and Draft is never skipped (the skip rule is still implemented).
  * Hand size never exceeds 6: pass is illegal at 6+ after the draft, so a print follows.
  * Censor: topic totals over both players' prints this Edition; every topic tied for the
    highest positive total is Censored (nothing is Censored if no card was printed).
    Censored cards score 0 and count as "lost" for their owner; each Censored topic gains
    1 Notoriety (max 3).  Other cards score value + 2 x Notoriety (Notoriety before this
    Censor; a scoring topic's Notoriety does not change).
  * End: -1 per card left in hand; tie-break fewer cards lost to the Censor, else draw.
  * No final reveal: hand sizes are public, hand contents are not.
  * status_text shows only the Tray, this Edition's prints (with this Edition's topic
    totals), Notoriety, scores, deck size, hand sizes and the viewer's own hand.  Earlier
    Editions' prints, the opponent's open picks and lost-card counts stay in the log
    (shown in status only with memory_aids).
  * Determinization: the cards the resampling player has never seen are randomly relabelled
    among themselves in the hidden chance outcomes (the opponent's deal and blind picks),
    then the history is replayed.  Every player action names only cards the resampler has
    seen (open picks name public Tray cards, prints reveal the card), so all actions stay
    legal.  This is exactly the design's sampler.  Passes are not used to weight samples.
Heuristic (points scale): score difference + this Edition's prints weighted by 1 - Censor
risk (soft-max over topic totals plus 0.35 x the biggest card each player could still add,
sharpening as prints run out) + 0.55 x hand cards at expected Notoriety (only as many as can
still be printed; the rest cost 1) + 0.3 per hand card the opponent cannot track + 0.25 x the
best Tray card for whoever drafts next (denial) + a small lost-cards tie-break term.
No rule adjustments were made.
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

TOPICS = ["Crown", "Church", "Guild", "Science", "Scandal"]
N_CARDS = 45
TRAY = 5
HAND0 = 3
N_SETUP = 2 * HAND0 + TRAY
EDITIONS = 4
TURNS_PER_ED = 8
STARTER = [0, 1, 0, 1]
BLIND, PRINT0, PASS = 5, 6, 51
HAND_LIMIT = 6
CHANCE = pyspiel.PlayerId.CHANCE
TERMINAL = pyspiel.PlayerId.TERMINAL

# heuristic weights
FP = 0.55        # expected fraction of a hand card's face value eventually banked
DENY = 0.25      # value of being the next player to draft from the Tray (per point of best card)
INFO = 0.3       # value of a hand card the opponent cannot know about


def ctop(c):
    return c // 9


def cval(c):
    return c % 9 + 1


def cname(c):
    return f"{TOPICS[c // 9]} {c % 9 + 1}"


def bits(mask):
    return [c for c in range(N_CARDS) if (mask >> c) & 1]


def names(cards):
    return ", ".join(cname(c) for c in sorted(cards)) if cards else "none"


class InkState(SCState):
    def _setup(self):
        self.hands = [[], []]
        self.tray = [-1] * TRAY
        self.deck = list(range(N_CARDS))   # undealt cards (order is drawn lazily)
        self.rows = [[], []]               # prints of the current Edition
        self.noto = [0] * 5
        self.score = [0, 0]
        self.lost = [0, 0]
        self.known = [0, 0]                 # bitmask of cards each player has seen
        self.public = [0, 0]                # bitmask of open-picked cards still in each hand (public knowledge)
        self.deal_step = 0
        self.edition = 0
        self.eturn = 0                     # turns completed in this Edition
        self.phase = 0                     # 0 draft, 1 print
        self.pend = 0                      # pending chance: 0 none, 1 refill, 2 blind draw
        self.pend_slot = -1
        self.done = False

    # ----- structure -----
    def _mover(self):
        return STARTER[self.edition] ^ (self.eturn & 1)

    def _cur_player(self):
        if self.deal_step < N_SETUP or self.pend:
            return CHANCE
        if self.done:
            return TERMINAL
        return self._mover()

    def _legal(self, player):
        if self.phase == 0:
            acts = [s for s in range(TRAY) if self.tray[s] >= 0]
            if self.deck:
                acts.append(BLIND)
            return acts
        hand = self.hands[player]
        acts = sorted(PRINT0 + c for c in hand)
        if len(hand) < HAND_LIMIT:
            acts.append(PASS)
        return acts

    def _chance(self):
        p = 1.0 / len(self.deck)
        return [(c, p) for c in self.deck]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        if self.deal_step < N_SETUP:
            if self.deal_step < 2 * HAND0:
                o = self.deal_step // HAND0
                return (o == 0, o == 1)
            return (True, True)
        if self.pend == 2:
            m = self._mover()
            return (m == 0, m == 1)
        return (True, True)

    # ----- dynamics -----
    def _label(self):
        return f"E{self.edition + 1}T{self.eturn + 1}"

    def _begin_edition(self):
        st = STARTER[self.edition]
        self.emit(None, f"--- Edition {self.edition + 1} begins: Player {st} moves first, "
                        f"Player {1 - st} takes the last turn. ---")

    def _start_turn(self):
        self.phase = 0
        if not self.deck and all(t < 0 for t in self.tray):
            self.emit(None, f"{self._label()}: Tray and deck are empty; Player {self._mover()} skips the draft.")
            self.phase = 1

    def _do(self, actor, a):
        if actor == CHANCE:
            self.deck.remove(a)
            if self.deal_step < N_SETUP:
                k = self.deal_step
                if k < 2 * HAND0:
                    o = k // HAND0
                    self.hands[o].append(a)
                    self.known[o] |= 1 << a
                    self.emit(o, f"Setup: you are dealt {cname(a)} (hidden from your opponent).")
                else:
                    s = k - 2 * HAND0
                    self.tray[s] = a
                    self.known[0] |= 1 << a
                    self.known[1] |= 1 << a
                    self.emit(None, f"Setup: Tray slot {s} shows {cname(a)}.")
                self.deal_step += 1
                if self.deal_step == N_SETUP:
                    self.emit(0, "You are Player 0.")
                    self.emit(1, "You are Player 1.")
                    self._begin_edition()
                    self._start_turn()
                return
            m = self._mover()
            if self.pend == 1:
                s = self.pend_slot
                self.tray[s] = a
                self.known[0] |= 1 << a
                self.known[1] |= 1 << a
                self.emit(None, f"{self._label()}: Tray slot {s} is refilled with {cname(a)}.")
            else:
                self.hands[m].append(a)
                self.known[m] |= 1 << a
                self.emit(m, f"{self._label()}: your blind pick is {cname(a)}.")
            self.pend = 0
            self.pend_slot = -1
            self.phase = 1
            return
        lab = self._label()
        if self.phase == 0:
            if a == BLIND:
                self.emit(actor, f"{lab}: You (Player {actor}) take a blind pick from the deck.")
                self.emit(1 - actor, f"{lab}: Player {actor} takes a blind pick from the deck "
                                     f"(you do not see the card).")
                self.pend = 2
                return
            c = self.tray[a]
            self.tray[a] = -1
            self.hands[actor].append(c)
            self.public[actor] |= 1 << c
            self.emit(None, f"{lab}: Player {actor} takes {cname(c)} from Tray slot {a} (open pick).")
            if self.deck:
                self.pend = 1
                self.pend_slot = a
            else:
                self.phase = 1
            return
        if a == PASS:
            self.emit(None, f"{lab}: Player {actor} passes (prints nothing).")
        else:
            c = a - PRINT0
            self.hands[actor].remove(c)
            self.public[actor] &= ~(1 << c)
            self.rows[actor].append(c)
            self.known[0] |= 1 << c
            self.known[1] |= 1 << c
            self.emit(None, f"{lab}: Player {actor} prints {cname(c)}.")
        self.eturn += 1
        if self.eturn < TURNS_PER_ED:
            self._start_turn()
            return
        self._censor()
        self.edition += 1
        self.eturn = 0
        if self.edition >= EDITIONS:
            self._finish()
            return
        self._begin_edition()
        self._start_turn()

    def _totals(self):
        tot = [0] * 5
        for row in self.rows:
            for c in row:
                tot[c // 9] += c % 9 + 1
        return tot

    def _censor(self):
        e = self.edition + 1
        tot = self._totals()
        mx = max(tot)
        cens = [t for t in range(5) if mx > 0 and tot[t] == mx]
        parts = [f"End of Edition {e}. Topic totals: " + ", ".join(f"{TOPICS[t]} {tot[t]}" for t in range(5)) + "."]
        if cens:
            parts.append("Censored: " + ", ".join(TOPICS[t] for t in cens) + ".")
        else:
            parts.append("Nothing was printed, so nothing is Censored.")
        gains = []
        for p in (0, 1):
            lost = [c for c in self.rows[p] if c // 9 in cens]
            kept = [c for c in self.rows[p] if c // 9 not in cens]
            g = sum(c % 9 + 1 + 2 * self.noto[c // 9] for c in kept)
            self.score[p] += g
            self.lost[p] += len(lost)
            gains.append(g)
            parts.append(f"Player {p} loses {names(lost)} to the Censor and scores {g} "
                         f"(from {names(kept)}).")
        for t in cens:
            self.noto[t] = min(3, self.noto[t] + 1)
        if cens:
            parts.append("Notoriety now: " + ", ".join(f"{TOPICS[t]} {self.noto[t]}" for t in range(5)) + ".")
        parts.append(f"Scores: Player 0 {self.score[0]}, Player 1 {self.score[1]}. "
                     f"All printed cards go face-down to the discard pile.")
        self.emit(None, " ".join(parts))
        self.rows = [[], []]

    def _final(self):
        return [self.score[p] - len(self.hands[p]) for p in (0, 1)]

    def _finish(self):
        self.done = True
        f = self._final()
        self.emit(None, f"Game over. Player 0 has {len(self.hands[0])} card(s) left in hand "
                        f"(-{len(self.hands[0])}), Player 1 has {len(self.hands[1])} (-{len(self.hands[1])}). "
                        f"Final scores: Player 0 {f[0]}, Player 1 {f[1]}. Cards lost to the Censor: "
                        f"Player 0 {self.lost[0]}, Player 1 {self.lost[1]}.")

    # ----- scoring -----
    def _returns(self):
        f = self._final()
        if f[0] != f[1]:
            return [1.0, -1.0] if f[0] > f[1] else [-1.0, 1.0]
        if self.lost[0] != self.lost[1]:
            return [1.0, -1.0] if self.lost[0] < self.lost[1] else [-1.0, 1.0]
        return [0.0, 0.0]

    def _remaining_prints(self):
        """Print opportunities left (current turn included if its print is still to come)
        for each player: (this Edition, whole game)."""
        st = STARTER[self.edition]
        rem = [0, 0]
        for t in range(self.eturn, TURNS_PER_ED):
            rem[st ^ (t & 1)] += 1
        later = 4 * (EDITIONS - 1 - self.edition)
        return rem, [rem[0] + later, rem[1] + later]

    def censor_risk(self):
        """Soft estimate of each topic's chance of being Censored this Edition: current totals
        plus a share of the biggest card each player could still add, softened by how many
        prints remain (the Censor threat)."""
        rem, _ = self._remaining_prints()
        A = [0.0] * 5
        for row in self.rows:
            for c in row:
                A[c // 9] += c % 9 + 1
        for i in (0, 1):
            if rem[i] > 0:
                best = [0] * 5
                for c in self.hands[i]:
                    v = c % 9 + 1
                    if v > best[c // 9]:
                        best[c // 9] = v
                for t in range(5):
                    A[t] += 0.35 * best[t]
        mx = max(A)
        if mx <= 0:
            return [0.0] * 5
        tau = 0.8 + 1.2 * (rem[0] + rem[1])
        w = [math.exp((x - mx) / tau) if x > 0 else 0.0 for x in A]
        s = sum(w)
        nmax = sum(1 for x in w if x >= 0.999)
        return [min(1.0, x * nmax / s) for x in w]

    def heuristic(self, player):
        opp = 1 - player
        if self.done:
            f = self._final()
            return (f[player] - f[opp]) + 0.1 * (self.lost[opp] - self.lost[player])
        if self.deal_step < N_SETUP:
            return 0.0
        noto = self.noto
        risk = self.censor_risk()
        n2 = [noto[t] + (risk[t] if noto[t] < 3 else 0.0) for t in range(5)]
        _, slots = self._remaining_prints()
        val = [0.0, 0.0]
        for i in (0, 1):
            v = self.score[i]
            # this Edition's prints, discounted by their Censor risk
            for c in self.rows[i]:
                t = c // 9
                v += (c % 9 + 1 + 2 * noto[t]) * (1.0 - risk[t])
            # hand: the best cards that can still be printed, valued at expected Notoriety;
            # cards beyond the remaining print opportunities cost 1 each at the end
            hv = [c % 9 + 1 + 2 * n2[c // 9] for c in self.hands[i]]
            k = slots[i]
            if len(hv) > k:
                hv.sort(reverse=True)
                v += FP * sum(hv[:k]) - (len(hv) - k)
            else:
                v += FP * sum(hv)
            # hidden cards the opponent cannot track (bluff / information value)
            v += INFO * (len(self.hands[i]) - bin(self.public[i]).count("1"))
            val[i] = v
        h = val[player] - val[opp] + 0.1 * (self.lost[opp] - self.lost[player])
        # denial / tempo: the next drafter gets the best Tray card
        if self.phase == 0 and not self.pend:
            nxt = self._mover()
        elif self.eturn + 1 < TURNS_PER_ED:
            nxt = STARTER[self.edition] ^ ((self.eturn + 1) & 1)
        elif self.edition + 1 < EDITIONS:
            nxt = STARTER[self.edition + 1]
        else:
            nxt = -1
        if nxt >= 0:
            best = max((c % 9 + 1 + 2 * noto[c // 9] for c in self.tray if c >= 0), default=0)
            h += DENY * best if nxt == player else -DENY * best
        return h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < TRAY:
            c = self.tray[a] if 0 <= a < TRAY else -1
            if c >= 0:
                return f"Open pick: take {cname(c)} from Tray slot {a}"
            return f"Open pick: take the card in Tray slot {a}"
        if a == BLIND:
            return "Blind pick: take the top card of the deck (only you see it)"
        if a == PASS:
            return "Pass: print nothing this turn"
        return f"Print {cname(a - PRINT0)}"

    def status_text(self, player):
        if self.deal_step < N_SETUP:
            return "Setup in progress."
        opp = 1 - player
        lines = [f"You are Player {player}."]
        if self.done:
            f = self._final()
            lines.append(f"Game over. Final scores: you {f[player]}, opponent {f[opp]}.")
            return "\n".join(lines)
        st = STARTER[self.edition]
        mover = self._mover()
        step = "draft" if self.phase == 0 and not self.pend else "print"
        lines.append(f"Edition {self.edition + 1} of {EDITIONS}, turn {self.eturn + 1} of {TURNS_PER_ED} "
                     f"(Player {st} started this Edition; Player {1 - st} takes its last turn). "
                     f"Player {mover} to {step}.")
        lines.append("Tray: " + "; ".join(f"slot {s}: {cname(c) if c >= 0 else 'empty'}"
                                          for s, c in enumerate(self.tray)) + f". Deck: {len(self.deck)} cards.")
        lines.append("Notoriety: " + ", ".join(f"{TOPICS[t]} {self.noto[t]}" for t in range(5)) + ".")
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[opp]}.")
        for p in (player, opp):
            who = "Your" if p == player else "Opponent's"
            lines.append(f"{who} prints this Edition: {names(self.rows[p])}.")
        tot = self._totals()
        lines.append("This Edition's topic totals: " + ", ".join(f"{TOPICS[t]} {tot[t]}" for t in range(5)) + ".")
        lines.append(f"Your hand ({len(self.hands[player])}): {names(self.hands[player])}.")
        lines.append(f"Opponent's hand: {len(self.hands[opp])} face-down cards.")
        if self.memory_aids:
            lines.append(f"(Memory aid) Opponent's open picks still in their hand: {names(bits(self.public[opp]))}.")
            gone = [c for c in bits(self.known[player])
                    if c not in self.hands[player] and c not in self.tray and not (self.public[opp] >> c) & 1
                    and c not in self.rows[0] and c not in self.rows[1]]
            lines.append(f"(Memory aid) Cards printed in earlier Editions: {names(gone)}.")
            lines.append(f"(Memory aid) Cards lost to the Censor: you {self.lost[player]}, "
                         f"opponent {self.lost[opp]}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        known = self.known[player]
        unknown = [c for c in range(N_CARDS) if not (known >> c) & 1]
        perm = unknown[:]
        rng.shuffle(perm)
        m = dict(zip(unknown, perm))
        acts = [m.get(a, a) if (actor == CHANCE and not vis[player]) else a for actor, a, vis in self._hist]
        return self.replay(acts)


class InkGame(SCGame):
    SHORT_NAME = "ink_interdict"
    LONG_NAME = "Ink and Interdict"
    NUM_DISTINCT_ACTIONS = 52
    MAX_CHANCE_OUTCOMES = N_CARDS
    MAX_GAME_LENGTH = EDITIONS * TURNS_PER_ED * 2
    STATE_CLS = InkState
    RULES = (Path(__file__).parent / "rules" / "ink_interdict.md").read_text(encoding="utf-8")
