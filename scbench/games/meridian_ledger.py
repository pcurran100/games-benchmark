"""Meridian Ledger (design cand_39): hidden-income economy on a decaying sliding market.

Interpretation choices (see rules/meridian_ledger.md):
  * The design's P1/P2 are Player 0 / Player 1. Player 0 starts with 3 coins, Player 1 with 4.
    Player 0 leads odd nights, Player 1 leads even nights.
  * The whole deal is fixed by chance at the start (3 + 3 setup cards, then the 18-card deck order),
    so a Scan can look at the real top of the deck. The first 2 deck cards open the Horizon.
  * Setup is ONE decision per player (discard one of the 3 dealt cards and file the other two):
    3 x 4 = 12 options. Player 0 decides first, then Player 1, both secretly.
  * Observe is ONE decision that names the slot and the filing (5 x 2 = 10 options), so the search
    never has to average over a separate filing step.
  * Scan is factored: "Scan" (public), then a resolution decision once the cards are seen (keep, or
    move the card at position 1/2/3 to the bottom). Moving the card that is already at the bottom of
    the deck is not offered (it would be a no-op).
  * The deck holds exactly 16 cards after setup, so it is empty after night 8's rise; Scan is then
    unavailable.
  * Tie-break as designed: more leftover coins wins, else draw.
  * Resampler (design's sampler): relabel the cards the viewer never saw (opponent's hand and unseen
    deck slots), redraw the opponent's discard, filings (behavioural prior p_workshop) and Calibrate
    targets (weighted to high Points), and reject if the opponent's public payments become
    unaffordable. After 40 rejections it keeps the opponent's true hidden choices and only relabels
    the unseen deck (a rare safety net).
  * Heuristic: estimated final score. Income is plentiful relative to prices, so coins are valued at
    their end conversion (1/3) plus a small liquidity bonus, Workshop cards at Lens x incomes left / 3
    plus a late-Calibrate option, and majorities exactly.

Action ids (players):
  0-11   setup: discard dealt card d = a // 4 (0-2); the two kept cards (in deal order) are filed
         by bits b = a % 4: first kept = (b >> 1) & 1, second kept = b & 1 (0 Catalogue, 1 Workshop)
  12-21  Observe slot s (1-5) and file f (0 Catalogue, 1 Workshop): a = 12 + 2*(s-1) + f; pays s
  22     Scan (pay 1)
  23     Scan resolution: leave the cards as they are
  24-26  Scan resolution: move the card at deck position 1-3 to the bottom
  27     Rest (gain 1)
  28-51  Calibrate card id a-28 (pay 2, Workshop -> Catalogue)
Chance outcomes: card id 0-23, dealt in order P0 hand x3, P1 hand x3, deck order x18 (top first).
Cards: id = constellation*8 + k, (points, lens) = CARDS[k].
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

CONSTS = ["Swan", "Hound", "Crown"]
CARDS = [(0, 3), (1, 3), (1, 2), (2, 2), (2, 1), (3, 1), (4, 1), (5, 0)]
N_CARDS = 24
NIGHTS = 8
START_COINS = (3, 4)
A_OBS, A_SCAN, A_KEEP, A_BOT, A_REST, A_CAL = 12, 22, 23, 24, 27, 28
# phases
SETUP, TURN, SCANRES, OVER = 0, 1, 2, 3
# timeline event kinds (for the resampler)
EV_SETUP, EV_INCOME, EV_OBS, EV_SCAN, EV_REST, EV_CAL = 0, 1, 2, 3, 4, 5

PTS = [CARDS[c % 8][0] for c in range(N_CARDS)]
LENS = [CARDS[c % 8][1] for c in range(N_CARDS)]
CON = [c // 8 for c in range(N_CARDS)]

# heuristic parameters. Income is plentiful relative to prices, so turns (not coins) are the scarce
# resource: a coin is worth about 1/3 point (its end-game conversion) plus a small liquidity bonus.
LIQ_VALUE = 0.35      # extra value per coin in hand, up to LIQ_CAP coins, while turns remain
LIQ_CAP = 5
CAL_Q = 0.6           # chance a Workshop card will get a spare turn to be Calibrated before the end


def p_workshop(c, incomes_left):
    """Resampler's behavioural prior that a card is filed as Workshop: likelier when its remaining
    income (about Lens x incomes left / 3 points) beats its Points."""
    x = 0.5 + 0.2 * (LENS[c] * incomes_left / 3.0 - PTS[c])
    return 0.1 if x < 0.1 else (0.9 if x > 0.9 else x)


def cname(c):
    p, l = CARDS[c % 8]
    return f"{CONSTS[c // 8]} {p}/{l}"


def file_name(f):
    return "Workshop" if f else "Catalogue"


class MeridianState(SCState):
    def _setup(self):
        self.deal = []
        self.hand = [[], []]
        self.deck = []
        self.horizon = []
        self.cat = [[], []]
        self.ws = [[], []]
        self.disc = [-1, -1]
        self.coins = [START_COINS[0], START_COINS[1]]
        self.night = 0
        self.tin = 0
        self.phase = SETUP
        self.nsetup = 0
        self.scanning = ()
        self.seen = [set(), set()]
        self.tl = [[], []]

    # ----- structure -----
    def _mover(self):
        leader = 0 if self.night % 2 == 1 else 1
        return leader if self.tin % 2 == 0 else 1 - leader

    def _cur_player(self):
        if len(self.deal) < N_CARDS:
            return pyspiel.PlayerId.CHANCE
        if self.phase == SETUP:
            return self.nsetup
        if self.phase == OVER:
            return pyspiel.PlayerId.TERMINAL
        return self._mover()

    def _legal(self, player):
        if self.phase == SETUP:
            return list(range(12))
        if self.phase == SCANRES:
            n = len(self.deck)
            return [A_KEEP] + [A_BOT + i for i in range(len(self.scanning)) if i < n - 1]
        coins = self.coins[player]
        acts = []
        for s in range(1, len(self.horizon) + 1):
            if coins >= s:
                acts.append(A_OBS + 2 * (s - 1))
                acts.append(A_OBS + 2 * (s - 1) + 1)
        if self.deck and coins >= 1:
            acts.append(A_SCAN)
        acts.append(A_REST)
        if coins >= 2:
            acts.extend(sorted(A_CAL + c for c in self.ws[player]))
        return acts

    def _chance(self):
        used = set(self.deal)
        rem = [c for c in range(N_CARDS) if c not in used]
        return [(c, 1.0 / len(rem)) for c in rem]

    def _visible(self, actor, a):
        if actor < 0:
            k = len(self.deal)
            if k < 3:
                return (True, False)
            if k < 6:
                return (False, True)
            return (False, False)
        if a < 12 or A_OBS <= a < A_SCAN or a >= A_CAL:
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _when(self):
        return f"Night {self.night}, turn {self.tin + 1}"

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = len(self.deal)
            self.deal.append(a)
            if k < 6:
                p = k // 3
                self.hand[p].append(a)
                self.seen[p].add(a)
                if len(self.hand[p]) == 3:
                    self.emit(p, "Setup: you are dealt " +
                              ", ".join(f"card {i + 1}: {cname(c)}" for i, c in enumerate(self.hand[p])) +
                              f". You start with {START_COINS[p]} coins (the opponent starts with "
                              f"{START_COINS[1 - p]}).")
            if len(self.deal) == N_CARDS:
                self.deck = self.deal[6:]
            return
        opp = 1 - actor
        hidx = len(self._hist)
        if self.phase == SETUP:
            d, b = a // 4, a % 4
            kept = [self.hand[actor][i] for i in range(3) if i != d]
            fs = ((b >> 1) & 1, b & 1)
            self.disc[actor] = self.hand[actor][d]
            for c, f in zip(kept, fs):
                (self.ws if f else self.cat)[actor].append(c)
            self.tl[actor].append((EV_SETUP, hidx))
            self.emit(actor, f"Setup: you discard {cname(self.hand[actor][d])}, file {cname(kept[0])} as "
                             f"{file_name(fs[0])} and {cname(kept[1])} as {file_name(fs[1])}.")
            self.emit(opp, "Setup: the opponent secretly discards one dealt card and files the other two.")
            self.nsetup += 1
            if self.nsetup == 2:
                for _ in range(2):
                    c = self.deck.pop(0)
                    self.horizon.append(c)
                    self.seen[0].add(c)
                    self.seen[1].add(c)
                self.emit(None, f"The Horizon opens with {cname(self.horizon[0])} (slot 1) and "
                                f"{cname(self.horizon[1])} (slot 2).")
                self.phase = TURN
                self._start_night()
            return
        if self.phase == SCANRES:
            if a == A_KEEP:
                self.emit(actor, f"{self._when()}: you leave the scanned cards in place.")
                self.emit(opp, f"{self._when()}: the opponent leaves the scanned cards in place.")
            else:
                i = a - A_BOT
                c = self.deck.pop(i)
                self.deck.append(c)
                self.emit(actor, f"{self._when()}: you move {cname(c)} (deck position {i + 1}) to the "
                                 f"bottom of the deck.")
                self.emit(opp, f"{self._when()}: the opponent moves the card at deck position {i + 1} to "
                               f"the bottom of the deck.")
            self.scanning = ()
            self.phase = TURN
            self._advance()
            return
        if A_OBS <= a < A_SCAN:
            s, f = (a - A_OBS) // 2 + 1, (a - A_OBS) % 2
            c = self.horizon.pop(s - 1)
            self.coins[actor] -= s
            (self.ws if f else self.cat)[actor].append(c)
            self.tl[actor].append((EV_OBS, hidx, c, s))
            self.emit(actor, f"{self._when()}: you pay {s} to Observe {cname(c)} from slot {s} and file it "
                             f"as {file_name(f)}.")
            self.emit(opp, f"{self._when()}: the opponent pays {s} to Observe {cname(c)} from slot {s} "
                           f"(filing hidden).")
        elif a == A_SCAN:
            self.coins[actor] -= 1
            k = min(3, len(self.deck))
            self.scanning = tuple(self.deck[:k])
            self.seen[actor].update(self.scanning)
            self.tl[actor].append((EV_SCAN,))
            self.emit(actor, f"{self._when()}: you pay 1 to Scan and see the top of the deck: " +
                      ", ".join(f"position {i + 1}: {cname(c)}" for i, c in enumerate(self.scanning)) + ".")
            self.emit(opp, f"{self._when()}: the opponent pays 1 to Scan the top {k} deck cards.")
            self.phase = SCANRES
            return
        elif a == A_REST:
            self.coins[actor] += 1
            self.tl[actor].append((EV_REST,))
            self.emit(actor, f"{self._when()}: you Rest and gain 1 coin.")
            self.emit(opp, f"{self._when()}: the opponent Rests and gains 1 coin.")
        else:
            c = a - A_CAL
            self.ws[actor].remove(c)
            self.cat[actor].append(c)
            self.coins[actor] -= 2
            self.tl[actor].append((EV_CAL, hidx))
            self.emit(actor, f"{self._when()}: you pay 2 to Calibrate {cname(c)} from Workshop to Catalogue.")
            self.emit(opp, f"{self._when()}: the opponent pays 2 to Calibrate (one hidden Workshop card "
                           f"moves to their Catalogue).")
        self._advance()

    def _advance(self):
        self.tin += 1
        if self.tin == 4:
            if self.night == NIGHTS:
                self._end()
            else:
                self._start_night()

    def _start_night(self):
        self.night += 1
        self.tin = 0
        rose, sets = [], []
        for _ in range(2):
            if not self.deck:
                break
            c = self.deck.pop(0)
            rose.append(c)
            self.seen[0].add(c)
            self.seen[1].add(c)
            self.horizon.append(c)
            if len(self.horizon) == 6:
                sets.append(self.horizon.pop(0))
        msg = f"Night {self.night} begins (Player {self._mover()} leads)."
        if rose:
            msg += " Rising at the east end: " + ", ".join(cname(c) for c in rose) + "."
        if sets:
            msg += " Setting (removed from the game): " + ", ".join(cname(c) for c in sets) + "."
        self.emit(None, msg)
        for p in (0, 1):
            lens = sum(LENS[c] for c in self.ws[p])
            self.coins[p] += 1 + lens
            self.tl[p].append((EV_INCOME,))
            self.emit(p, f"Night {self.night} income: 1 + Workshop Lens {lens} = {1 + lens} coins; "
                         f"you now have {self.coins[p]} coins.")

    def _end(self):
        self.phase = OVER
        sc = self.scores()
        for p in (0, 1):
            self.emit(None, f"Final reveal, Player {p}: Catalogue [" +
                      ", ".join(cname(c) for c in self.cat[p]) + "], Workshop [" +
                      ", ".join(cname(c) for c in self.ws[p]) + f"], setup discard {cname(self.disc[p])}, "
                      f"{self.coins[p]} coins left; score {sc[p]}.")

    # ----- scoring -----
    def _majorities(self):
        bonus = [0, 0]
        for k in range(3):
            n0 = sum(1 for c in self.cat[0] if CON[c] == k)
            n1 = sum(1 for c in self.cat[1] if CON[c] == k)
            if n0 > n1:
                bonus[0] += 3
            elif n1 > n0:
                bonus[1] += 3
        return bonus

    def scores(self):
        maj = self._majorities()
        return [sum(PTS[c] for c in self.cat[p]) + maj[p] + self.coins[p] // 3 for p in (0, 1)]

    def _returns(self):
        sc = self.scores()
        if sc[0] == sc[1]:
            if self.coins[0] == self.coins[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if self.coins[0] > self.coins[1] else [-1.0, 1.0]
        return [1.0, -1.0] if sc[0] > sc[1] else [-1.0, 1.0]

    def _turns_left(self, p):
        """Main turns p still has, including the current one if p is to move."""
        if self.phase == SETUP:
            return 2 * NIGHTS
        done_tonight = self.tin if self.phase == TURN else self.tin + 1
        left = 2 * (NIGHTS - self.night)
        leader = 0 if self.night % 2 == 1 else 1
        for t in range(done_tonight, 4):
            if (leader if t % 2 == 0 else 1 - leader) == p:
                left += 1
        return left

    def _value(self, p):
        """Estimated final score of p (without majorities)."""
        incomes = NIGHTS - self.night
        lens = sum(LENS[c] for c in self.ws[p])
        turns = self._turns_left(p)
        fut = self.coins[p] + incomes * (1 + lens)
        v = sum(PTS[c] for c in self.cat[p]) + fut / 3.0
        if turns > 0:
            v += LIQ_VALUE * min(self.coins[p], LIQ_CAP)
            # option to Calibrate a scoring instrument late (pay 2 = 2/3 point)
            v += CAL_Q * sum(max(0.0, PTS[c] - 2.0 / 3.0) for c in self.ws[p])
        return v

    def heuristic(self, player):
        if self.phase == OVER:
            sc = self.scores()
            return float(sc[player] - sc[1 - player])
        maj = self._majorities()
        return (self._value(player) + maj[player]) - (self._value(1 - player) + maj[1 - player])

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 12:
            d, b = a // 4, a % 4
            h = self.hand[player] if len(self.hand[player]) == 3 else None
            fs = ((b >> 1) & 1, b & 1)
            if h is None:
                return f"Discard dealt card {d + 1}; file the others as {file_name(fs[0])}, {file_name(fs[1])}"
            kept = [h[i] for i in range(3) if i != d]
            return (f"Discard {cname(h[d])}; file {cname(kept[0])} as {file_name(fs[0])} and "
                    f"{cname(kept[1])} as {file_name(fs[1])}")
        if A_OBS <= a < A_SCAN:
            s, f = (a - A_OBS) // 2 + 1, (a - A_OBS) % 2
            card = cname(self.horizon[s - 1]) if s <= len(self.horizon) else "?"
            return f"Observe slot {s} ({card}) for {s} coin{'s' if s > 1 else ''}, file as {file_name(f)}"
        if a == A_SCAN:
            return "Scan: pay 1, look at the top 3 deck cards"
        if a == A_KEEP:
            return "Leave the scanned cards in place"
        if A_BOT <= a < A_REST:
            i = a - A_BOT
            card = f" ({cname(self.scanning[i])})" if i < len(self.scanning) else ""
            return f"Move the card at deck position {i + 1}{card} to the bottom of the deck"
        if a == A_REST:
            return "Rest: gain 1 coin"
        return f"Calibrate: pay 2, move {cname(a - A_CAL)} from Workshop to Catalogue"

    def status_text(self, player):
        opp = 1 - player
        if len(self.deal) < N_CARDS:
            return "Setup in progress."
        lines = []
        if self.phase == SETUP:
            lines.append("Setup: choose one dealt card to discard and file the other two.")
            lines.append("Your dealt cards: " + ", ".join(f"{i + 1}: {cname(c)}"
                                                          for i, c in enumerate(self.hand[player])))
        elif self.phase == OVER:
            sc = self.scores()
            lines.append(f"Game over. Scores: you {sc[player]}, opponent {sc[opp]}.")
        else:
            lead = 0 if self.night % 2 == 1 else 1
            lines.append(f"Night {self.night} of {NIGHTS}, turn {self.tin + 1} of 4 (Player {lead} leads "
                         f"tonight). You are Player {player}.")
        if self.phase != SETUP:
            hz = ", ".join(f"slot {i + 1} (cost {i + 1}): {cname(c)}" for i, c in enumerate(self.horizon))
            lines.append("Horizon (west to east): " + (hz if hz else "empty"))
            lines.append(f"Deck: {len(self.deck)} cards.")
        lines.append(f"Your coins: {self.coins[player]}. Your Workshop: " +
                     (", ".join(cname(c) for c in self.ws[player]) or "none") +
                     f" (income {1 + sum(LENS[c] for c in self.ws[player])} per night).")
        lines.append("Your Catalogue: " + (", ".join(cname(c) for c in self.cat[player]) or "none") +
                     f" ({sum(PTS[c] for c in self.cat[player])} points).")
        if self.phase != SETUP:
            lines.append(f"Opponent: {len(self.cat[opp]) + len(self.ws[opp])} cards behind their screen; "
                         f"coins and filings hidden.")
        if self.phase == SCANRES:
            lines.append("You are Scanning. Top of the deck: " +
                         ", ".join(f"position {i + 1}: {cname(c)}" for i, c in enumerate(self.scanning)))
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng, tries=40):
        acts = self.history_actions()
        opp = 1 - player
        seen = self.seen[player]
        hand_slots = [3 * opp + i for i in range(3)]
        deck_slots = [i for i in range(6, N_CARDS) if self.deal[i] not in seen]
        for _ in range(tries):
            slots = hand_slots + deck_slots
            pool = [self.deal[i] for i in slots]
            rng.shuffle(pool)
            new_hand = pool[:3]
            coins = START_COINS[opp]
            ws = []
            over = {}
            ok = True
            inc_left = NIGHTS
            for ev in self.tl[opp]:
                k = ev[0]
                if k == EV_INCOME:
                    coins += 1 + sum(LENS[c] for c in ws)
                    inc_left -= 1
                elif k == EV_OBS:
                    f = 1 if rng.random() < p_workshop(ev[2], inc_left) else 0
                    coins -= ev[3]
                    if coins < 0:
                        ok = False
                        break
                    if f:
                        ws.append(ev[2])
                    over[ev[1]] = A_OBS + 2 * (ev[3] - 1) + f
                elif k == EV_SCAN:
                    coins -= 1
                    if coins < 0:
                        ok = False
                        break
                elif k == EV_REST:
                    coins += 1
                elif k == EV_CAL:
                    coins -= 2
                    if coins < 0 or not ws:
                        ok = False
                        break
                    # prior: Calibrate targets are likelier to be high-Points cards
                    r = rng.random() * sum(PTS[x] + 0.5 for x in ws)
                    j = 0
                    while j < len(ws) - 1 and r >= PTS[ws[j]] + 0.5:
                        r -= PTS[ws[j]] + 0.5
                        j += 1
                    c = ws.pop(j)
                    over[ev[1]] = A_CAL + c
                else:  # setup
                    d = rng.randrange(3)
                    kept = [new_hand[i] for i in range(3) if i != d]
                    b = (2 if rng.random() < p_workshop(kept[0], NIGHTS) else 0) + \
                        (1 if rng.random() < p_workshop(kept[1], NIGHTS) else 0)
                    if b & 2:
                        ws.append(kept[0])
                    if b & 1:
                        ws.append(kept[1])
                    over[ev[1]] = 4 * d + b
            if ok:
                new = list(acts)
                for i, c in zip(slots, pool):
                    new[i] = c
                for i, a in over.items():
                    new[i] = a
                return self.replay(new)
        # fallback: keep the opponent's true hand and hidden choices, relabel the unseen deck only
        pool = [self.deal[i] for i in deck_slots]
        rng.shuffle(pool)
        new = list(acts)
        for i, c in zip(deck_slots, pool):
            new[i] = c
        return self.replay(new)


class MeridianGame(SCGame):
    SHORT_NAME = "meridian_ledger"
    LONG_NAME = "Meridian Ledger"
    NUM_DISTINCT_ACTIONS = A_CAL + N_CARDS
    MAX_CHANCE_OUTCOMES = N_CARDS
    # 2 setup decisions + 32 main turns + at most 28 Scan resolutions (deck empty on night 8)
    MAX_GAME_LENGTH = 2 + 4 * NIGHTS + 4 * (NIGHTS - 1)
    STATE_CLS = MeridianState
    RULES = (Path(__file__).parent / "rules" / "meridian_ledger.md").read_text(encoding="utf-8")
