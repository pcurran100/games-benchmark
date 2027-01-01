"""Slag Ledger (design cand_21): falling-price casting with a shared, recycled slag heap and forced loans.

Interpretation choices (see rules/slag_ledger.md):
  * The design's P1/P2 are Player 0 / Player 1. Player 0 is dealt 4 cards, Player 1 5. 44 turns
    (22 each), alternating, Player 0 first.
  * Cards of one metal are identical, so the deck is a multiset: every draw is a chance node whose
    outcome is a metal (probability proportional to the copies left in the deck). The deal is item by
    item: Player 0's 4 cards, Player 1's 5, then market slots 0-2.
  * Repay is not a separate step: during your main decision the legal set contains the main actions
    plus "repay X" for each open debt you can pay. Repaying keeps the turn at the main decision.
    Pass is legal only if no main action (Mine/Build/Cast/Borrow) is legal.
  * Mine options are deduplicated by the metals taken (taking the lowest-numbered slot), so equal
    choices are not offered twice. Blind draws are resolved before the market is refilled (left to
    right). If the deck is empty and only one market card remains, "slot i + blind" takes that card
    alone (otherwise Mine always takes exactly 2 cards).
  * Borrow may name a metal you already owe (at most 2 open debts in total).
  * Discard (hand above 8 after the main action) is one card per decision.
  * Production: at the start of each turn, each of the mover's furnaces takes one card of its metal
    from that slag heap if one is there (several furnaces of one metal take several cards).
  * The game ends after 44 turns; each open debt costs 3 points; higher score wins, exact tie draws.
  * Resampler (design's sampler): the opponent's hand is modelled as known cards (market takes,
    productions, loans, repayments received) plus unknown tokens (deal and blind draws). Every card the
    opponent reveals or gives removes a known card of that metal if any, else pins a random eligible
    token; "none" answers forbid that metal for every token held at that moment. Unpinned tokens get
    metals drawn from the unseen counts (10 minus every draw this player saw minus pins). Retries 30
    times, then keeps the true hidden draws.
  * Heuristic: estimated final score difference: points, minus 3 per open debt, plus hand value at the
    expected future cast price (singletons discounted, at most one cast per remaining turn), plus
    expected furnace production (the slag heap and its expected inflow shared between the two players'
    furnaces on that metal, in proportion to their remaining production turns), plus a small value per
    remaining turn.

Revision v2 (1 Jan 2027)
  * What changed: Player 0 starts the game with KOMI = 2 points; Player 1 starts with 0. Both players
    are told at setup and it shows in the scores. Nothing else changed (Player 1 is still dealt 5 cards).
  * Why: under the repaired search filter (c) failed: in gmcts:200:w8:t0.08 self-play Player 0 scored
    0.36 [0.29, 0.44] over 160 games (0.43 under the old search). Diagnosis (80 instrumented self-play
    games, docs/v0.2/logs/fixes.md): the last turn (Player 1's) is not the edge (both seats cast on
    their final turn in >= 95% of games; Player 1 scores ~4 points on turn 44, no more than a normal
    turn); furnaces (3 each) and debts are equal by seat. The one seat asymmetry with a measured effect
    is the design's compensation for moving first, Player 1's fifth card: dealing Player 1 only 4 moves
    the mean margin by +4.3 points to Player 0 (seat 0 0.56 -> 0.64). Pooling all measurements, Player 0
    is ~2 points short (seat 0 ~0.40), i.e. the extra card over-compensates by about half its value
    under the stronger search. A 2-point komi for Player 0 returns that half; removing the card would
    overshoot (0.64).

Action ids (players):
  0      Mine: 2 blind cards
  1-3    Mine: market slot i (0-2) + 1 blind card (slot i alone if the deck is empty and it is the
         only market card)
  4-6    Mine: market slots (0,1), (0,2), (1,2)
  7-10   Build a furnace of metal x (Iron, Copper, Tin, Silver)
  11-38  Cast k cards of metal x: a = 11 + 7*x + (k-2), k = 2..8
  39-42  Borrow metal x
  43-46  Repay a debt of metal x
  47-50  Discard 1 card of metal x
  51     Pass
Chance outcomes: metal 0-3 of the drawn card.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

METALS = ["Iron", "Copper", "Tin", "Silver"]
N_PER = 10
TURNS = 44
HAND_LIMIT = 8
KOMI = 2  # Revision v2: Player 0's starting points (the extra card for Player 1 over-compensates)
MAX_FURN = 3
MAX_DEBTS = 2
DEBT_COST = 3
A_MINE, A_BUILD, A_CAST, A_BORROW, A_REPAY, A_DISCARD, A_PASS = 0, 7, 11, 39, 43, 47, 51
PAIRS = [(0, 1), (0, 2), (1, 2)]
MAIN, DISCARD = 0, 1
# pending chance codes: 0/1 = hidden draw by that player, 2+i = market refill of slot i
PD_MKT = 2
# event kinds for the resampler: (kind, player, metal, hist_index)
EV_HID, EV_KNOWN, EV_LEAVE, EV_NONE, EV_PASS, EV_PUB = 0, 1, 2, 3, 4, 5

# heuristic parameters
TURN_VALUE = 1.5        # value of a remaining main action beyond the cards it already counts
TURN_VALUE_DECK = 5.5   # extra value of a turn while the deck still feeds Mine (scaled by deck size)
INFLOW = 0.35           # expected cards per turn entering each slag heap
PROD_USE = 0.8          # value factor of a future produced card
SINGLE = 0.5            # value factor of an unpaired card while turns remain


def mn(x):
    return METALS[x]


def hand_str(h):
    parts = [f"{mn(x)} x{h[x]}" for x in range(4) if h[x]]
    return ", ".join(parts) if parts else "nothing"


class SlagState(SCState):
    def _setup(self):
        self.hand = [[0] * 4, [0] * 4]
        self.deck = [N_PER] * 4
        self.market = [-1, -1, -1]
        self.slag = [0] * 4
        self.price = [5] * 4
        self.furn = [[0] * 4, [0] * 4]
        self.debt = [[0] * 4, [0] * 4]
        self.score = [KOMI, 0]             # Revision v2: komi for Player 0
        self.turn = 0
        self.phase = MAIN
        self.main_done = False
        self.setup = True
        self.pending = [0] * 4 + [1] * 5 + [PD_MKT, PD_MKT + 1, PD_MKT + 2]
        self.ev = []            # resampler events (tuples of 4 ints)
        self.over = False

    # ----- helpers -----
    def _deck_n(self):
        return sum(self.deck)

    def _hand_n(self, p):
        return sum(self.hand[p])

    def _tag(self):
        return f"Turn {self.turn + 1} (Player {self.turn % 2})"

    # ----- structure -----
    def _cur_player(self):
        if self.pending:
            return pyspiel.PlayerId.CHANCE
        if self.over:
            return pyspiel.PlayerId.TERMINAL
        return self.turn % 2

    def _main_legal(self, p):
        acts = []
        h = self.hand[p]
        dn = self._deck_n()
        mk = self.market
        nm = sum(1 for m in mk if m >= 0)
        if dn >= 2:
            acts.append(A_MINE)
        for i in range(3):
            if mk[i] >= 0 and (dn >= 1 or nm == 1) and all(mk[j] != mk[i] for j in range(i)):
                acts.append(1 + i)
        seen = set()
        for n, (i, j) in enumerate(PAIRS):
            if mk[i] >= 0 and mk[j] >= 0:
                key = (min(mk[i], mk[j]), max(mk[i], mk[j]))
                if key not in seen:
                    seen.add(key)
                    acts.append(4 + n)
        if sum(self.furn[p]) < MAX_FURN:
            for x in range(4):
                if h[x] >= 2:
                    acts.append(A_BUILD + x)
        for x in range(4):
            for k in range(2, min(h[x], 8) + 1):
                acts.append(A_CAST + 7 * x + k - 2)
        if sum(self.debt[p]) < MAX_DEBTS:
            acts.extend(A_BORROW + x for x in range(4))
        if not acts:
            acts.append(A_PASS)
        return acts

    def _legal(self, p):
        h = self.hand[p]
        if self.phase == DISCARD:
            return [A_DISCARD + x for x in range(4) if h[x] > 0]
        acts = self._main_legal(p)
        rep = [A_REPAY + x for x in range(4) if self.debt[p][x] > 0 and h[x] > 0]
        if rep:
            acts = sorted(acts + rep)
        return acts

    def _chance(self):
        n = self._deck_n()
        return [(x, self.deck[x] / n) for x in range(4) if self.deck[x] > 0]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        code = self.pending[0]
        if code < PD_MKT:
            return (code == 0, code == 1)
        return (True, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            self._do_chance(a)
            return
        p = actor
        o = 1 - p
        tag = self._tag()
        h = self.hand[p]
        if self.phase == DISCARD:
            x = a - A_DISCARD
            h[x] -= 1
            self.slag[x] += 1
            self.ev.append((EV_LEAVE, p, x, 0))
            self.emit(None, f"{tag}: Player {p} discards 1 {mn(x)} onto the {mn(x)} slag heap "
                            f"(holds {self._hand_n(p)} cards).")
            if self._hand_n(p) <= HAND_LIMIT:
                self._end_turn()
            return
        if A_REPAY <= a < A_DISCARD:
            x = a - A_REPAY
            h[x] -= 1
            self.hand[o][x] += 1
            self.debt[p][x] -= 1
            self.ev.append((EV_LEAVE, p, x, 0))
            self.ev.append((EV_KNOWN, o, x, 0))
            self.emit(None, f"{tag}: Player {p} repays a {mn(x)} debt, giving 1 {mn(x)} to Player {o}.")
            return
        self.main_done = True
        if a <= 6:
            self._do_mine(p, a, tag)
            return
        if a < A_CAST:
            x = a - A_BUILD
            h[x] -= 2
            self.slag[x] += 2
            self.furn[p][x] += 1
            self.ev.append((EV_LEAVE, p, x, 0))
            self.ev.append((EV_LEAVE, p, x, 0))
            self.emit(None, f"{tag}: Player {p} builds a {mn(x)} furnace, putting 2 {mn(x)} on the "
                            f"{mn(x)} slag heap (now {self.slag[x]}).")
        elif a < A_BORROW:
            x, k = divmod(a - A_CAST, 7)
            k += 2
            pr = self.price[x]
            h[x] -= k
            self.slag[x] += k
            self.score[p] += k * pr
            self.price[x] = max(1, pr - 1)
            for _ in range(k):
                self.ev.append((EV_LEAVE, p, x, 0))
            self.emit(None, f"{tag}: Player {p} casts {k} {mn(x)} at price {pr} for {k * pr} points "
                            f"(score {self.score[p]}); the {mn(x)} price falls to {self.price[x]} and "
                            f"the {mn(x)} slag heap holds {self.slag[x]}.")
        elif a < A_REPAY:
            x = a - A_BORROW
            if self.hand[o][x] > 0:
                self.hand[o][x] -= 1
                h[x] += 1
                self.debt[p][x] += 1
                self.ev.append((EV_LEAVE, o, x, 0))
                self.ev.append((EV_KNOWN, p, x, 0))
                self.emit(None, f"{tag}: Player {p} borrows {mn(x)}: Player {o} must give 1 {mn(x)} "
                                f"to Player {p}, who now owes a {mn(x)} debt.")
            else:
                self.ev.append((EV_NONE, o, x, 0))
                self.emit(None, f"{tag}: Player {p} borrows {mn(x)}: Player {o} answers \"none\" "
                                f"(holds no {mn(x)} right now).")
        else:
            self.ev.append((EV_PASS, p, 0, 0))
            self.emit(None, f"{tag}: Player {p} passes (no other action is possible).")
        self._after_main()

    def _do_mine(self, p, a, tag):
        mk = self.market
        h = self.hand[p]
        takes, blind = [], 0
        if a == 0:
            blind = 2
        elif a <= 3:
            takes = [a - 1]
            blind = 1 if self._deck_n() >= 1 else 0
        else:
            takes = list(PAIRS[a - 4])
        names = []
        for i in takes:
            x = mk[i]
            mk[i] = -1
            h[x] += 1
            self.ev.append((EV_KNOWN, p, x, 0))
            names.append(f"{mn(x)} from market slot {i}")
        desc = " and ".join(names)
        if blind:
            bl = f"{blind} blind card{'s' if blind > 1 else ''} from the deck"
            desc = f"{desc} and {bl}" if desc else bl
        self.emit(None, f"{tag}: Player {p} mines {desc}.")
        refill = [PD_MKT + i for i in range(3) if mk[i] < 0]
        refill = refill[:max(0, self._deck_n() - blind)]
        self.pending = [p] * blind + refill
        if not self.pending:
            self._after_main()

    def _do_chance(self, x):
        code = self.pending.pop(0)
        self.deck[x] -= 1
        hidx = len(self._hist)
        if code < PD_MKT:
            q = code
            self.hand[q][x] += 1
            self.ev.append((EV_HID, q, x, hidx))
            if self.setup:
                self.emit(q, f"Setup: you are dealt 1 {mn(x)}.")
            else:
                self.emit(q, f"{self._tag()}: your blind draw is 1 {mn(x)}.")
        else:
            i = code - PD_MKT
            self.market[i] = x
            self.ev.append((EV_PUB, -1, x, hidx))
            if self.setup:
                self.emit(None, f"Setup: market slot {i} shows {mn(x)}.")
            else:
                self.emit(None, f"{self._tag()}: market slot {i} is refilled with {mn(x)} "
                                f"({self._deck_n()} cards left in the deck).")
        if not self.pending:
            if self.setup:
                self.setup = False
                self.emit(None, "Setup complete: Player 0 holds 4 hidden cards, Player 1 holds 5. "
                                f"All prices are 5. Player 0 starts with {KOMI} points (komi), Player 1 "
                                "with 0. Player 0 moves first.")
                self._start_turn()
            else:
                self._after_main()

    def _after_main(self):
        p = self.turn % 2
        if self._hand_n(p) > HAND_LIMIT:
            self.phase = DISCARD
            self.emit(None, f"{self._tag()}: Player {p} holds {self._hand_n(p)} cards and must discard "
                            f"down to {HAND_LIMIT}.")
        else:
            self._end_turn()

    def _end_turn(self):
        self.turn += 1
        self.phase = MAIN
        self.main_done = False
        if self.turn >= TURNS:
            self.over = True
            for q in (0, 1):
                nd = sum(self.debt[q])
                if nd:
                    self.score[q] -= DEBT_COST * nd
                    owed = ", ".join(f"{mn(x)} x{self.debt[q][x]}" for x in range(4) if self.debt[q][x])
                    self.emit(None, f"End: Player {q} has {nd} open debt(s) ({owed}) and loses "
                                    f"{DEBT_COST * nd} points.")
            self.emit(None, f"Game over after {TURNS} turns. Final scores: Player 0 {self.score[0]}, "
                            f"Player 1 {self.score[1]}.")
            return
        self._start_turn()

    def _start_turn(self):
        p = self.turn % 2
        got = []
        for x in range(4):
            for _ in range(self.furn[p][x]):
                if self.slag[x] > 0:
                    self.slag[x] -= 1
                    self.hand[p][x] += 1
                    self.ev.append((EV_KNOWN, p, x, 0))
                    got.append(x)
        if got:
            what = ", ".join(f"{got.count(x)} {mn(x)}" for x in range(4) if x in got)
            heaps = ", ".join(f"{mn(x)} {self.slag[x]}" for x in range(4) if x in got)
            self.emit(None, f"{self._tag()}: Player {p}'s furnaces produce {what} from the slag "
                            f"(heaps now {heaps}).")

    # ----- scoring -----
    def _returns(self):
        s = self.score
        if s[0] == s[1]:
            return [0.0, 0.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def _turns_left(self, q):
        """Main actions q still takes (including the current one if not yet taken)."""
        t = self.turn
        n = 0
        if t < TURNS:
            n = (TURNS - t + (1 if t % 2 == q else 0)) // 2
            if t % 2 == q and self.main_done:
                n -= 1
        return n

    def _prod_left(self, q):
        """Production steps q still gets (start of each of q's future turns)."""
        t = self.turn
        if t >= TURNS:
            return 0
        n = (TURNS - t + (1 if t % 2 == q else 0)) // 2
        if t % 2 == q and not self.setup:
            n -= 1  # this turn's production already happened
        return n

    def _pvalue(self, q, tl, pl, rest):
        o = 1 - q
        v = float(self.score[q]) - DEBT_COST * sum(self.debt[q])
        if tl == 0:
            return v
        h = self.hand[q]
        oh = self.hand[o]
        # cards above the limit after q's main action are discarded; before it, one cast can make room
        cap = HAND_LIMIT if (self.turn % 2 == q and self.main_done) else HAND_LIMIT + 2
        excess = h[0] + h[1] + h[2] + h[3] - cap
        if excess > 0:
            # cards above the limit will be discarded: drop the least valuable (fewest copies, low price)
            h = h[:]
            while excess > 0:
                x = min((x for x in range(4) if h[x]), key=lambda y: (h[y] >= 2, self.price[y] * h[y]))
                h[x] -= 1
                excess -= 1
        groups = []
        single_f = SINGLE if tl >= 3 else SINGLE * tl / 3.0
        for x in range(4):
            pr = self.price[x]
            # expected drop before we cast: larger when the rival holds a castable set of x
            d = 0.35 + (0.5 if oh[x] >= 2 else 0.0) + 0.02 * rest
            pe = pr - d
            if pe < 1.0:
                pe = 1.0
            n = h[x]
            got = 0.0
            f = self.furn[q][x]
            if f and pl[q]:
                # this player's share of the heap and its expected inflow, by remaining production turns
                dq = f * pl[q]
                do = self.furn[o][x] * pl[o]
                sup = self.slag[x] + INFLOW * rest
                got = sup * dq / (dq + do)
                if got > dq:
                    got = dq
                # produced cards arrive later and are cast at lower prices
                pp = 0.5 * (pe + 1.0)
                v += PROD_USE * got * pp * (1.0 if n + got >= 2 else single_f)
            if n >= 2 or (n and got >= 1):
                groups.append(n * pe)
            elif n:
                v += n * pe * single_f
        if groups:
            if len(groups) > tl:
                groups.sort(reverse=True)
                groups = groups[:tl]
            v += sum(groups)
        dn = self.deck[0] + self.deck[1] + self.deck[2] + self.deck[3]
        tv = TURN_VALUE + (TURN_VALUE_DECK * (dn - 8) / 20.0 if dn > 8 else 0.0)
        return v + tv * tl

    def heuristic(self, player):
        rest = TURNS - self.turn
        tl = (self._turns_left(0), self._turns_left(1))
        pl = (self._prod_left(0), self._prod_left(1))
        v0 = self._pvalue(0, tl[0], pl, rest)
        v1 = self._pvalue(1, tl[1], pl, rest)
        return v0 - v1 if player == 0 else v1 - v0

    # ----- presentation -----
    def _action_str(self, player, a):
        mk = self.market

        def slot(i):
            return f"slot {i} ({mn(mk[i])})" if mk[i] >= 0 else f"slot {i}"

        if a == 0:
            return "Mine: draw 2 blind cards from the deck"
        if a <= 3:
            i = a - 1
            if self._deck_n() == 0:
                return f"Mine: take market {slot(i)} (deck empty)"
            return f"Mine: take market {slot(i)} + draw 1 blind card"
        if a <= 6:
            i, j = PAIRS[a - 4]
            return f"Mine: take market {slot(i)} and {slot(j)}"
        if a < A_CAST:
            x = a - A_BUILD
            return f"Build a {mn(x)} furnace (2 {mn(x)} go to the {mn(x)} slag heap)"
        if a < A_BORROW:
            x, k = divmod(a - A_CAST, 7)
            k += 2
            return f"Cast {k} {mn(x)} at price {self.price[x]} for {k * self.price[x]} points"
        if a < A_REPAY:
            return f"Borrow {mn(a - A_BORROW)} from the opponent"
        if a < A_DISCARD:
            x = a - A_REPAY
            return f"Repay a {mn(x)} debt (give 1 {mn(x)} to the opponent)"
        if a < A_PASS:
            return f"Discard 1 {mn(a - A_DISCARD)}"
        return "Pass"

    def status_text(self, player):
        if self.setup:
            return "Setup in progress."
        o = 1 - player
        lines = []
        if self.over:
            lines.append(f"Game over. You are Player {player}.")
        else:
            cur = self.turn % 2
            who = "your" if cur == player else "the opponent's"
            step = (f"discard down to {HAND_LIMIT}" if self.phase == DISCARD
                    else "main action (you may repay debts first)")
            lines.append(f"Turn {self.turn + 1} of {TURNS}, {who} turn (you are Player {player}); "
                         f"step: {step}. You have {self._turns_left(player)} main action(s) left.")
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[o]}.")
        lines.append("Prices: " + ", ".join(f"{mn(x)} {self.price[x]}" for x in range(4)))
        lines.append("Slag heaps: " + ", ".join(f"{mn(x)} {self.slag[x]}" for x in range(4)))
        lines.append("Market: " + ", ".join(f"slot {i} {mn(m) if m >= 0 else '(empty)'}"
                                            for i, m in enumerate(self.market))
                     + f". Deck: {self._deck_n()} cards.")

        def furn(q):
            fs = [mn(x) for x in range(4) for _ in range(self.furn[q][x])]
            return ", ".join(fs) if fs else "none"

        def debts(q):
            ds = [f"{mn(x)} x{self.debt[q][x]}" for x in range(4) if self.debt[q][x]]
            return ", ".join(ds) if ds else "none"

        lines.append(f"Furnaces: yours {furn(player)}; opponent's {furn(o)}.")
        lines.append(f"Open debts: you owe {debts(player)}; opponent owes {debts(o)}.")
        lines.append(f"Your hand ({self._hand_n(player)}): {hand_str(self.hand[player])}.")
        lines.append(f"Opponent's hand: {self._hand_n(o)} hidden cards.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        acts = self.history_actions()
        ev = self.ev
        observed = [0] * 4
        for k, q, x, hidx in ev:
            if (k == EV_HID and q == player) or k == EV_PUB:
                observed[x] += 1
        has_pass = any(k == EV_PASS and q == o for k, q, _, _ in ev)
        for _ in range(30):
            res = self._sample_tokens(o, rng, observed)
            if res is None:
                continue
            new = acts[:]
            for hidx, x in res:
                new[hidx] = x
            try:
                return self._replay_checked(new, o if has_pass else -1)
            except ValueError:
                continue
        return self.clone()

    def _sample_tokens(self, o, rng, observed):
        kn = [0] * 4
        tokens = []          # [hidx, forbid_mask, pinned_metal]
        held = []            # indices into tokens
        for k, q, x, hidx in self.ev:
            if q != o:
                continue
            if k == EV_HID:
                held.append(len(tokens))
                tokens.append([hidx, 0, -1])
            elif k == EV_KNOWN:
                kn[x] += 1
            elif k == EV_LEAVE:
                if kn[x] > 0:
                    kn[x] -= 1
                else:
                    bit = 1 << x
                    el = [i for i in held if not tokens[i][1] & bit]
                    if not el:
                        return None
                    i = rng.choice(el)
                    tokens[i][2] = x
                    held.remove(i)
            elif k == EV_NONE:
                bit = 1 << x
                for i in held:
                    tokens[i][1] |= bit
        avail = [N_PER - observed[x] for x in range(4)]
        for t in tokens:
            if t[2] >= 0:
                avail[t[2]] -= 1
        if min(avail) < 0:
            return None
        free = [t for t in tokens if t[2] < 0]
        rng.shuffle(free)
        for t in free:
            m = t[1]
            w = [avail[x] if not (m >> x) & 1 else 0 for x in range(4)]
            tot = w[0] + w[1] + w[2] + w[3]
            if tot <= 0:
                return None
            r = rng.random() * tot
            x = 3
            for y in range(4):
                if r < w[y]:
                    x = y
                    break
                r -= w[y]
            if w[x] == 0:
                return None
            avail[x] -= 1
            t[2] = x
        return [(t[0], t[2]) for t in tokens]

    def _replay_checked(self, actions, check_pass_for):
        st = self.get_game().new_initial_state()
        for a in actions:
            if a == A_PASS and check_pass_for >= 0 and st._cur_player() == check_pass_for:
                if A_PASS not in st._legal(check_pass_for):
                    raise ValueError("pass illegal in resampled world")
            st.apply_action(a)
        return st


class SlagGame(SCGame):
    SHORT_NAME = "slag_ledger"
    LONG_NAME = "Slag Ledger"
    NUM_DISTINCT_ACTIONS = 52
    MAX_CHANCE_OUTCOMES = 4
    # 44 main actions + at most 44 repays (one per borrow) + at most 7 discards per turn
    MAX_GAME_LENGTH = TURNS * (1 + 1 + 7)
    STATE_CLS = SlagState
    RULES = (Path(__file__).parent / "rules" / "slag_ledger.md").read_text(encoding="utf-8")
