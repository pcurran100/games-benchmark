"""Monsoon Forwards (design cand_41).

32 tea cards, card id c = estate*8 + (value-1); estates Hill, Valley, Coast, Delta; values 1-8.
Player 0 moves first and is dealt 5 cards; Player 1 is dealt 6.  32 turns (16 each).

Action ids (players).  Main menu (at most 8 options): 12-15, 20, 54-56.
  0-2    take market slot 0-2         (after Gather)
  3      draw 2 cards blind (1 if the deck holds only 1)   (after Gather)
  4-7    estate 0-3 of the new contract (after Sign)
  8-11   target 8 / 11 / 14 / 17      (after the estate)
  12-13  Ship to your contract slot 0/1 (then 1 card, then a 2nd card or Stop)
  14-15  Deliver your contract slot 0/1
  16-19  rain estate 0-3              (after Rain; then the card to discard)
  20     Pass
  21     Stop shipping (after the first shipped card)
  22-53  card 0-31 (consign / ship / rain discard / hand-limit discard)
  54     Gather   55  Sign   56  Rain
Chance outcomes: card id 0-31, uniform over the deck.  Setup deals item by item: 5 cards to
Player 0 (seen by P0), 6 to Player 1 (seen by P1), 3 market cards (public).  Later chance nodes:
market refills (public) and blind draws (seen only by the drawer).  The deck is drawn lazily.

Interpretation choices
  * Combined actions are factored: Gather -> market slot or blind; Sign -> estate -> target ->
    consigned card; Ship (contract chosen in the main menu) -> card -> second card or Stop;
    Rain -> estate -> discarded card.  The main menu has at most 8 options, so the one-ply
    rollout policy (which samples 6 candidates) nearly always sees Ship and Deliver.  For the
    first step of Gather / Sign / Rain, heuristic() returns the value of the best completion
    (blind draw = expected gain over the deck).  Consigned / shipped card choices are hidden
    from the opponent; the opponent is told the card count.
  * A Rain is resolved after its discard: discard (public), rain +1, every market card of that
    estate is swept to the spent pile, then the emptied slots are refilled from the deck.
  * Sign needs a free slot, a card in hand and own-turn index <= 11 (at least 4 own turns after it).
    A contract signed this turn is not ticked at the end of that turn; it settles at the end of
    the owner's 4th following turn, so every contract has settled after turn 32.
  * A contract may be Delivered on any later own turn, even with 1 card.
  * Hand limit 8 at the end of the active player's own turn: they discard face up one card at a
    time (public decisions).
  * Each signed contract gets a serial number (#1, #2, ...) so the log can refer to it.
  * Tie-break: more successful contracts, else draw.
  * Hard bound: 4 decisions per turn (Sign is 4; Gather + 2 hand-limit discards is 4) -> 128.
  * Determinization: (1) every market card the opponent bought that is still hidden (set K) may
    swap places with a never-seen card in the opponent's hand/pending consignments when the
    timing allows (k bought before the other card's consign/ship, the other card held before k's
    consign/ship); the corresponding hidden card choices are rewritten.  (2) All cards the
    resampling player has never seen are randomly relabelled among themselves in the hidden
    chance outcomes and hidden opponent card choices.  Then the history is replayed.  No action
    likelihood reweighting.
  * status_text shows only current public state plus own hand and own consignments; the spent
    pile's contents, past purchases and the ship sequence stay in the log.
Heuristic: score + expected value of each pending contract (success probability from the
consigned on-estate sum, hand cards that can still be shipped in the turns left, market/deck
supply, and the risk of one more rain before settlement, which is higher when the opponent has
seen the consigned cards) + option value of future contracts from the remaining hand.  The
consigned sum is blended 50/50 with the opponent's public estimate of it, so rollout players
on determinized worlds do not rain omnisciently (this raised gmcts:200 from 0/6 to 4.5/6 vs greedy).
No rule adjustments were made.
"""

from __future__ import annotations

import math
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

ESTATES = ["Hill", "Valley", "Coast", "Delta"]
TARGETS = [8, 11, 14, 17]
N_CARDS = 32
TURNS = 32
HAND_LIMIT = 8
MAX_CONS = 4
TERM = 4
LAST_SIGN_IDX = 11  # own-turn index (0-based) after which signing is illegal
N_DEAL0, N_DEAL1, N_MARKET = 5, 6, 3
N_SETUP = N_DEAL0 + N_DEAL1 + N_MARKET

TAKE0, BLIND, SIGN0, TGT0, SHIP0, DELIV0, RAIN0, PASS, STOP, CARD0 = 0, 3, 4, 8, 12, 14, 16, 20, 21, 22
GATHER, SIGN_A, RAIN_A = 54, 55, 56
N_ACTIONS = 57

# phases
MAIN, SIGN_T, SIGN_C, SHIP_C, SHIP2, RAIN_C, DISCARD, END, GATHER_C, SIGN_E, RAIN_E = range(11)
# card locations
DECK, HAND0, HAND1, MARKET, CONS0, CONS1, SPENT = range(7)
CHANCE = pyspiel.PlayerId.CHANCE
TERMINAL = pyspiel.PlayerId.TERMINAL


def est(c):
    return c // 8


def val(c):
    return c % 8 + 1


def cname(c):
    return f"{ESTATES[c // 8]} {c % 8 + 1}"


def _sig(x):
    if x > 30:
        return 1.0
    if x < -30:
        return 0.0
    return 1.0 / (1.0 + math.exp(-x))


class MonsoonForwardsState(SCState):
    def _setup(self):
        self.loc = [DECK] * N_CARDS
        self.hand = [[], []]
        self.market = [-1, -1, -1]
        self.rain = [0, 0, 0, 0]
        # contract: None or (estate, target, term, serial, cards_tuple)
        self.con = [[None, None], [None, None]]
        self.score = [0, 0]
        self.succ = [0, 0]
        self.turn = 0
        self.phase = MAIN
        self.deal_step = 0
        self.deck_n = N_CARDS
        self.spent_n = 0
        self.pending = []      # chance queue: 0-2 refill market slot, 10+p blind draw for p
        self.cur_slot = -1     # contract slot of the ongoing Sign/Ship
        self.sign_est = -1
        self.rain_est = -1
        self.signed_slot = -1  # slot signed this turn (not ticked at end of turn)
        self.serial = 0
        self.known = [set(), set()]
        self.entry = [-1] * N_CARDS  # history index at which a card entered its holder's hand
        self.sel = [-1] * N_CARDS    # history index of the hidden consign/ship choice

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_SETUP or self.pending:
            return CHANCE
        if self.turn >= TURNS:
            return TERMINAL
        return self.turn % 2

    def _free_slot(self, p):
        c = self.con[p]
        return 0 if c[0] is None else (1 if c[1] is None else -1)

    def _legal(self, player):
        ph = self.phase
        h = self.hand[player]
        if ph == MAIN:
            acts = []
            for s in range(2):
                c = self.con[player][s]
                if c is not None and len(c[4]) < MAX_CONS and h:
                    acts.append(SHIP0 + s)
            for s in range(2):
                if self.con[player][s] is not None:
                    acts.append(DELIV0 + s)
            acts.append(PASS)
            if self.deck_n > 0 or max(self.market) >= 0:
                acts.append(GATHER)
            if h and self._free_slot(player) >= 0 and self.turn // 2 <= LAST_SIGN_IDX:
                acts.append(SIGN_A)
            if h and min(self.rain) < 3:
                acts.append(RAIN_A)
            return acts
        if ph == GATHER_C:
            acts = [TAKE0 + s for s in range(3) if self.market[s] >= 0]
            if self.deck_n > 0:
                acts.append(BLIND)
            return acts
        if ph == SIGN_E:
            return [SIGN0 + e for e in range(4)]
        if ph == RAIN_E:
            return [RAIN0 + e for e in range(4) if self.rain[e] < 3]
        if ph == SIGN_T:
            return [TGT0 + i for i in range(4)]
        cards = sorted(CARD0 + c for c in h)
        if ph == SHIP2:
            return [STOP] + cards
        return cards

    def _chance(self):
        rem = [c for c in range(N_CARDS) if self.loc[c] == DECK]
        p = 1.0 / len(rem)
        return [(c, p) for c in rem]

    def _visible(self, actor, action):
        if actor == CHANCE:
            k = self.deal_step
            if k < N_DEAL0:
                return (True, False)
            if k < N_DEAL0 + N_DEAL1:
                return (False, True)
            if k < N_SETUP:
                return (True, True)
            q = self.pending[0]
            if q >= 10:
                return (q == 10, q == 11)
            return (True, True)
        if action >= CARD0 and self.phase in (SIGN_C, SHIP_C, SHIP2):
            return (actor == 0, actor == 1)
        return (True, True)

    # ----- dynamics -----
    def _take_into_hand(self, p, c):
        self.hand[p].append(c)
        self.loc[c] = HAND0 + p
        self.entry[c] = len(self._hist)
        self.known[p].add(c)

    def _spend(self, c):
        self.loc[c] = SPENT
        self.spent_n += 1
        self.known[0].add(c)
        self.known[1].add(c)

    def _do(self, actor, a):
        if actor == CHANCE:
            self.deck_n -= 1
            k = self.deal_step
            if k < N_SETUP:
                if k < N_DEAL0 + N_DEAL1:
                    p = 0 if k < N_DEAL0 else 1
                    self._take_into_hand(p, a)
                    self.emit(p, f"Setup: you are dealt {cname(a)}.")
                else:
                    s = k - N_DEAL0 - N_DEAL1
                    self.market[s] = a
                    self.loc[a] = MARKET
                    self.known[0].add(a)
                    self.known[1].add(a)
                    self.emit(None, f"Setup: market slot {s} shows {cname(a)}.")
                self.deal_step += 1
                if self.deal_step == N_SETUP:
                    self.emit(None, "Setup complete: deck 18 cards. Player 0 holds 5 cards, Player 1 holds 6.")
                    self._start_turn()
                return
            q = self.pending.pop(0)
            if q >= 10:
                p = q - 10
                self._take_into_hand(p, a)
                self.emit(p, f"You draw {cname(a)} blind.")
            else:
                self.market[q] = a
                self.loc[a] = MARKET
                self.known[0].add(a)
                self.known[1].add(a)
                self.emit(None, f"Market slot {q} is refilled with {cname(a)} (deck now {self.deck_n}).")
            self._advance()
            return

        p = actor
        opp = 1 - p
        ph = self.phase
        if ph == MAIN:
            if a == GATHER:
                self.emit(None, f"Player {p} chooses to gather.")
                self.phase = GATHER_C
            elif a == SIGN_A:
                self.emit(None, f"Player {p} chooses to sign a new contract.")
                self.phase = SIGN_E
            elif a == RAIN_A:
                self.emit(None, f"Player {p} chooses to bring rain.")
                self.phase = RAIN_E
            elif a < DELIV0:
                self.cur_slot = a - SHIP0
                self.emit(None, f"Player {p} chooses to ship to contract #{self.con[p][self.cur_slot][3]}.")
                self.phase = SHIP_C
            elif a < RAIN0:
                s = a - DELIV0
                self.emit(None, f"Player {p} delivers contract #{self.con[p][s][3]} early.")
                self._settle(p, s)
                self._main_done()
            else:
                self.emit(None, f"Player {p} passes.")
                self._main_done()
            return
        if ph == SIGN_E:
            self.sign_est = a - SIGN0
            self.emit(None, f"Player {p} will sign on {ESTATES[self.sign_est]}.")
            self.phase = SIGN_T
            return
        if ph == RAIN_E:
            self.rain_est = a - RAIN0
            self.emit(None, f"Player {p} will bring rain on {ESTATES[self.rain_est]}.")
            self.phase = RAIN_C
            return
        if ph == GATHER_C:
            if a < 3:
                c = self.market[a]
                self.market[a] = -1
                self._take_into_hand(p, c)
                self.emit(None, f"Player {p} takes {cname(c)} from market slot {a}.")
                self.pending.append(a)
                self._main_done()
            elif a == BLIND:
                n = min(2, self.deck_n)
                self.emit(None, f"Player {p} draws {n} card{'s' if n > 1 else ''} blind from the deck.")
                self.pending += [10 + p] * n
                self._main_done()
            return
        if ph == SIGN_T:
            t = TARGETS[a - TGT0]
            s = self._free_slot(p)
            self.serial += 1
            e = self.sign_est
            self.con[p][s] = (e, t, TERM, self.serial, ())
            self.cur_slot = s
            self.signed_slot = s
            self.emit(None, f"Player {p} signs contract #{self.serial} (slot {s}): {ESTATES[e]}, target {t}, "
                            f"term {TERM}.")
            self.phase = SIGN_C
            return
        if ph in (SIGN_C, SHIP_C, SHIP2):
            s = self.cur_slot
            e, t, term, ser, cards = self.con[p][s]
            if a == STOP:
                self.emit(None, f"Player {p} ships no second card (contract #{ser} holds {len(cards)}).")
                self._main_done()
                return
            c = a - CARD0
            self.hand[p].remove(c)
            self.loc[c] = CONS0 + p
            self.sel[c] = len(self._hist)
            cards = cards + (c,)
            self.con[p][s] = (e, t, term, ser, cards)
            verb = "consign" if ph == SIGN_C else "ship"
            self.emit(p, f"You {verb} {cname(c)} face-down to contract #{ser} (now {len(cards)} card{'s' if len(cards) > 1 else ''}).")
            self.emit(opp, f"Player {p} {verb}s 1 card face-down to contract #{ser} (now {len(cards)} card{'s' if len(cards) > 1 else ''}).")
            if ph == SHIP_C and len(cards) < MAX_CONS and self.hand[p]:
                self.phase = SHIP2
            else:
                self._main_done()
            return
        if ph == RAIN_C:
            c = a - CARD0
            e = self.rain_est
            self.hand[p].remove(c)
            self._spend(c)
            self.rain[e] += 1
            swept = []
            for s in range(3):
                m = self.market[s]
                if m >= 0 and est(m) == e:
                    self.market[s] = -1
                    self._spend(m)
                    swept.append(f"{cname(m)} (slot {s})")
                    self.pending.append(s)
            txt = (f"Player {p} discards {cname(c)} face up and brings rain on {ESTATES[e]} "
                   f"(rain now {self.rain[e]}: {ESTATES[e]} contracts need target + {2 * self.rain[e]}).")
            txt += (" Swept from the market to the spent pile: " + ", ".join(swept) + ".") if swept \
                else " No market card is swept."
            self.emit(None, txt)
            self.rain_est = -1
            self._main_done()
            return
        if ph == DISCARD:
            c = a - CARD0
            self.hand[p].remove(c)
            self._spend(c)
            self.emit(None, f"Player {p} discards {cname(c)} face up (hand limit).")
            if len(self.hand[p]) <= HAND_LIMIT:
                self._next_turn()
            return

    def _main_done(self):
        self.phase = END
        self._advance()

    def _advance(self):
        if self.pending:
            if self.deck_n > 0:
                return
            for q in self.pending:
                if q < 10:
                    self.emit(None, f"The deck is empty: market slot {q} stays empty.")
            self.pending = []
        if self.phase != END:
            return
        p = self.turn % 2
        for s in range(2):
            c = self.con[p][s]
            if c is None or s == self.signed_slot:
                continue
            e, t, term, ser, cards = c
            term -= 1
            self.con[p][s] = (e, t, term, ser, cards)
            if term <= 0:
                self.emit(None, f"Contract #{ser} reaches its deadline.")
                self._settle(p, s)
        self.signed_slot = -1
        self.cur_slot = -1
        self.sign_est = -1
        if len(self.hand[p]) > HAND_LIMIT:
            self.phase = DISCARD
            return
        self._next_turn()

    def _next_turn(self):
        self.turn += 1
        self.phase = MAIN
        if self.turn >= TURNS:
            self.emit(None, f"Game over. Final scores: Player 0 {self.score[0]} ({self.succ[0]} successful), "
                            f"Player 1 {self.score[1]} ({self.succ[1]} successful).")
            return
        self._start_turn()

    def _start_turn(self):
        p = self.turn % 2
        self.emit(None, f"--- Turn {self.turn + 1} of {TURNS} (Player {p}'s turn {self.turn // 2 + 1} of 16) ---")

    def _settle(self, p, s):
        e, t, term, ser, cards = self.con[p][s]
        tot = sum(val(c) for c in cards if est(c) == e)
        req = t + 2 * self.rain[e]
        if tot >= req:
            self.score[p] += t
            self.succ[p] += 1
            res = f"SUCCESS, Player {p} scores +{t}"
        else:
            pen = (t + 1) // 2
            self.score[p] -= pen
            res = f"FAILED, Player {p} scores -{pen}"
        shown = ", ".join(cname(c) for c in cards) if cards else "nothing"
        self.emit(None, f"Contract #{ser} (Player {p}, {ESTATES[e]}, target {t}, rain {self.rain[e]}, needs {req}) "
                        f"is revealed: {shown}. {ESTATES[e]} sum {tot}: {res} (score now {self.score[p]}). "
                        f"The revealed cards go face-down to the spent pile.")
        for c in cards:
            self._spend(c)
        self.con[p][s] = None

    # ----- scoring -----
    def _returns(self):
        d = self.score[0] - self.score[1]
        if d == 0:
            d = self.succ[0] - self.succ[1]
        if d == 0:
            return [0.0, 0.0]
        return [1.0, -1.0] if d > 0 else [-1.0, 1.0]

    # ----- heuristic -----
    def _contract_ev(self, o, e, t, cards, turns, settles_now, in_main, by_est, reff, opp_cards, bonus=0):
        """Expected score of one pending contract; consumes the hand cards it plans to ship."""
        tot = 0
        for c in cards:
            if c // 8 == e:
                tot += c % 8 + 1
        req = t + 2 * reff[e]
        cap = MAX_CONS - len(cards)
        fill = min(cap, 2 * turns + bonus)
        pool = by_est[e]
        used, used_n = 0, 0
        while used_n < fill and pool and tot + used < req + 2:
            used += pool.pop(0)
            used_n += 1
        extra = 0.0
        if turns >= 2 and used_n < cap:
            best_m = 0
            for m in self.market:
                if m >= 0 and m // 8 == e and m % 8 + 1 > best_m:
                    best_m = m % 8 + 1
            extra += 0.45 * best_m
            if self.deck_n > 0:
                dsum = 0
                for c in range(e * 8, e * 8 + 8):
                    if self.loc[c] == DECK:
                        dsum += c % 8 + 1
                extra += 0.5 * dsum / self.deck_n * min(turns - 1, 2)
        # Blend the exact consigned sum with the opponent's public estimate of it, so that one-ply
        # rollout players (who evaluate on fully determinized worlds) do not rain omnisciently.
        ko = self.known[1 - o]
        pub = 0.0
        hid = None
        for c in cards:
            if c in ko:
                if c // 8 == e:
                    pub += c % 8 + 1
            else:
                if hid is None:
                    hs = [x % 8 + 1 for x in range(e * 8, e * 8 + 8) if x not in ko]
                    hid = 0.8 * sum(hs) / len(hs) if hs else 0.0
                pub += hid
        pot = 0.5 * (tot + pub) + 0.9 * used + extra
        sigma = 0.25 + 0.12 * (used + extra)
        deliverable = tot >= req
        if settles_now:
            n = 0
        elif deliverable:
            n = 0 if in_main else 1
        else:
            n = min(turns, 2)
        q = 0.0
        if n and reff[e] < 3 and opp_cards:
            # information value: cards the opponent has seen (market buys) make the gap readable
            kn = 0
            if cards:
                ko = self.known[1 - o]
                for c in cards:
                    if c in ko:
                        kn += 1
                kn = kn / len(cards)
            pr = (0.3 + 0.3 * kn) if 0 <= pot - req < 2 else 0.1 + 0.05 * kn
            q = 1.0 - (1.0 - pr) ** n
        p0 = _sig((pot - req + 0.5) / sigma)
        p = p0 if q == 0 else (1 - q) * p0 + q * _sig((pot - req - 1.5) / sigma)
        return p * t - (1 - p) * ((t + 1) // 2)

    def _side_value(self, o, feats=None):
        v = float(self.score[o])
        by_est = [[], [], [], []]
        for c in sorted(self.hand[o], reverse=True):
            by_est[c // 8].append(c % 8 + 1)
        is_turn = self.turn % 2 == o
        in_main = is_turn and self.phase == MAIN
        reff = self.rain
        if self.phase == RAIN_C:
            reff = list(self.rain)
            reff[self.rain_est] = min(3, reff[self.rain_est] + 1)
        opp_cards = len(self.hand[1 - o]) > 0
        items = []
        for s in range(2):
            c = self.con[o][s]
            if c is not None:
                items.append((c[2], s, c))
        items.sort()
        free = 2 - len(items)
        soon = 0
        for _, s, c in items:
            e, t, term, _, cards = c
            signed_now = is_turn and s == self.signed_slot
            if signed_now:
                turns, settles = TERM, False
            elif is_turn:
                turns = term if in_main else term - 1
                settles = term == 1
            else:
                turns, settles = term, False
            if term <= 2:
                soon += 1
            bonus = 0
            if is_turn and s == self.cur_slot and not signed_now:
                bonus = 2 if self.phase == SHIP_C else (1 if self.phase == SHIP2 else 0)
            v += self._contract_ev(o, e, t, cards, turns, settles, in_main, by_est, reff, opp_cards, bonus)
        if is_turn and self.phase == SIGN_T:
            e = self.sign_est
            best = -99.0
            keep = None
            for t in TARGETS:
                be = [lst[:] for lst in by_est]
                ev = self._contract_ev(o, e, t, (), TERM, False, False, be, reff, opp_cards)
                if ev > best:
                    best, keep = ev, be
            v += best
            by_est = keep
            free -= 1
        # option value of future contracts
        if is_turn:
            nxt = self.turn if in_main else self.turn + 2
        else:
            nxt = self.turn + 1
        signs_left = LAST_SIGN_IDX + 1 - nxt // 2 if nxt < TURNS else 0
        slots = min(2, free + soon)
        if signs_left > 0 and slots > 0:
            fs = []
            for e in range(4):
                s4 = sum(by_est[e][:4])
                if s4 == 0:
                    fs.append(0.0)
                    continue
                grow = 2.0 if signs_left >= 3 else 0.0
                bf = 0.0
                for t in TARGETS:
                    f = t * _sig((s4 + grow - t - 2 * reff[e] + 1) / 2.0)
                    if f > bf:
                        bf = f
                fs.append(bf)
            fs.sort(reverse=True)
            opt = 0.4 * fs[0] + (0.2 * fs[1] if slots >= 2 and signs_left >= 2 else 0.0)
            v += opt * min(1.0, signs_left / 3.0)
        else:
            fs = [0.0, 0.0]
        if feats is not None:
            own_left = (TURNS - self.turn - (0 if is_turn and in_main else 1) + 1) // 2 if not is_turn else (TURNS - self.turn + 1) // 2 - (0 if in_main else 1)
            feats += [float(self.score[o]), v - self.score[o] - (opt * min(1.0, signs_left / 3.0) if signs_left > 0 and slots > 0 else 0.0),
                      fs[0], fs[1], float(len(self.hand[o])), float(sum(c % 8 + 1 for c in self.hand[o])),
                      float(own_left), float(signs_left > 0 and slots > 0)]
        v += 0.08 * len(self.hand[o])
        return v

    def heuristic(self, player):
        if self.deal_step < N_SETUP:
            return 0.0
        if self.turn >= TURNS:
            return float(self.score[player] - self.score[1 - player]) + 0.1 * (self.succ[player] - self.succ[1 - player])
        ph = self.phase
        if ph in (GATHER_C, SIGN_E, RAIN_E):
            # first step of a factored action: value of its best completion
            actor = self.turn % 2
            best = self._best_completion(actor, ph)
            return best if player == actor else -best
        return self._side_value(player) - self._side_value(1 - player)

    def _best_completion(self, a, ph):
        o = 1 - a
        best = -1e9
        if ph == SIGN_E:
            self.phase = SIGN_T
            for e in range(4):
                self.sign_est = e
                v = self._side_value(a) - self._side_value(o)
                best = v if v > best else best
            self.sign_est = -1
        elif ph == RAIN_E:
            self.phase = RAIN_C
            for e in range(4):
                if self.rain[e] >= 3:
                    continue
                self.rain_est = e
                v = self._side_value(a) - self._side_value(o) - 0.3
                best = v if v > best else best
            self.rain_est = -1
        else:
            self.phase = END
            hand = self.hand[a]
            for s in range(3):
                c = self.market[s]
                if c < 0:
                    continue
                self.market[s] = -1
                hand.append(c)
                v = self._side_value(a) - self._side_value(o)
                hand.pop()
                self.market[s] = c
                best = v if v > best else best
            if self.deck_n > 0:
                base = self._side_value(a)
                tot, n = 0.0, 0
                for c in range(N_CARDS):
                    if self.loc[c] == DECK:
                        hand.append(c)
                        tot += self._side_value(a) - base
                        hand.pop()
                        n += 1
                k = min(2, self.deck_n)
                v = base + k * tot / n - self._side_value(o)
                best = v if v > best else best
        self.phase = ph
        return best

    # ----- presentation -----
    def _cdesc(self, p, s):
        c = self.con[p][s]
        e, t, term, ser, cards = c
        return f"#{ser} {ESTATES[e]} target {t}"

    def _action_str(self, player, a):
        if a < 3:
            m = self.market[a] if self.deal_step >= N_SETUP else -1
            return f"Gather: take {cname(m)} from market slot {a}" if m >= 0 else f"Gather: take market slot {a}"
        if a == BLIND:
            n = min(2, self.deck_n)
            return f"Gather: draw {n} card{'s' if n != 1 else ''} blind from the deck"
        if a < TGT0:
            return f"Sign on {ESTATES[a - SIGN0]} (then choose target and consign 1 card)"
        if a < SHIP0:
            t = TARGETS[a - TGT0]
            e = self.sign_est
            if e >= 0:
                return f"Target {t} (needs {ESTATES[e]} sum {t + 2 * self.rain[e]} at current rain)"
            return f"Target {t}"
        if a < DELIV0:
            s = a - SHIP0
            if self.con[player][s] is not None:
                return f"Ship: add 1-2 cards to your contract {self._cdesc(player, s)}"
            return f"Ship to your contract slot {s}"
        if a < RAIN0:
            s = a - DELIV0
            c = self.con[player][s]
            if c is not None:
                e, t = c[0], c[1]
                tot = sum(val(x) for x in c[4] if est(x) == e)
                return (f"Deliver: settle contract {self._cdesc(player, s)} now "
                        f"({ESTATES[e]} sum {tot}, needs {t + 2 * self.rain[e]})")
            return f"Deliver your contract slot {s}"
        if a < PASS:
            e = a - RAIN0
            return (f"Rain on {ESTATES[e]}: raise its rain to {min(3, self.rain[e] + 1)} and sweep {ESTATES[e]} "
                    f"market cards (then discard 1 card face up)")
        if a == PASS:
            return "Pass"
        if a == GATHER:
            return "Gather (then choose a market card or a blind draw)"
        if a == SIGN_A:
            return "Sign a new contract (then choose estate, target and the card to consign)"
        if a == RAIN_A:
            return "Rain (then choose the estate and the card to discard face up)"
        if a == STOP:
            return "Stop shipping (ship only this 1 card)"
        c = a - CARD0
        ph = self.phase
        if ph in (SIGN_C, SHIP_C, SHIP2) and self.cur_slot >= 0 and self.con[player][self.cur_slot] is not None:
            ser = self.con[player][self.cur_slot][3]
            return f"{'Consign' if ph == SIGN_C else 'Ship'} {cname(c)} face-down to contract #{ser}"
        if ph == RAIN_C:
            return f"Discard {cname(c)} face up (pays for the rain on {ESTATES[self.rain_est]})"
        if ph == DISCARD:
            return f"Discard {cname(c)} face up (hand limit)"
        return f"Card {cname(c)}"

    def status_text(self, player):
        if self.deal_step < N_SETUP:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.turn >= TURNS:
            lines.append("Game over.")
        else:
            mover = self.turn % 2
            who = "you" if mover == player else "opponent"
            lines.append(f"Turn {self.turn + 1} of {TURNS}: Player {mover} ({who}) is acting "
                         f"(their turn {self.turn // 2 + 1} of 16). You are Player {player}.")
            if mover == player:
                ph = self.phase
                if ph == MAIN:
                    lines.append("Step: choose your action for this turn.")
                elif ph == GATHER_C:
                    lines.append("Step: choose a market card or a blind draw.")
                elif ph == SIGN_E:
                    lines.append("Step: choose the estate of your new contract.")
                elif ph == RAIN_E:
                    lines.append("Step: choose the estate to bring rain on.")
                elif ph == SIGN_T:
                    lines.append(f"Step: choose the target of your new {ESTATES[self.sign_est]} contract.")
                elif ph == SIGN_C:
                    lines.append("Step: choose the card to consign face-down to your new contract.")
                elif ph == SHIP_C:
                    lines.append(f"Step: choose a card to ship to contract #{self.con[player][self.cur_slot][3]}.")
                elif ph == SHIP2:
                    lines.append(f"Step: ship a second card to contract #{self.con[player][self.cur_slot][3]} "
                                 f"or stop.")
                elif ph == RAIN_C:
                    lines.append(f"Step: choose the card to discard face up for rain on "
                                 f"{ESTATES[self.rain_est]}.")
                elif ph == DISCARD:
                    lines.append(f"Step: hand limit {HAND_LIMIT}, discard a card face up.")
        lines.append(f"Scores: you {self.score[player]} ({self.succ[player]} successful contracts), "
                     f"opponent {self.score[opp]} ({self.succ[opp]} successful).")
        lines.append("Rain: " + ", ".join(f"{ESTATES[e]} {self.rain[e]} (+{2 * self.rain[e]})" for e in range(4)))
        mk = [f"slot {s}: {cname(m)}" if m >= 0 else f"slot {s}: empty" for s, m in enumerate(self.market)]
        lines.append("Market: " + "; ".join(mk))
        lines.append(f"Deck: {self.deck_n} cards. Spent pile: {self.spent_n} cards (face down).")
        hd = sorted(self.hand[player])
        lines.append(f"Your hand ({len(hd)}): " + (", ".join(cname(c) for c in hd) if hd else "empty"))
        lines.append("Your contracts:")
        for s in range(2):
            c = self.con[player][s]
            if c is None:
                lines.append(f"  slot {s}: free")
                continue
            e, t, term, ser, cards = c
            tot = sum(val(x) for x in cards if est(x) == e)
            lines.append(f"  slot {s}: #{ser} {ESTATES[e]} target {t}, needs {t + 2 * self.rain[e]} now, "
                         f"term {term}, consigned {len(cards)}/4: "
                         f"{', '.join(cname(x) for x in cards) if cards else 'none'} ({ESTATES[e]} sum {tot})")
        lines.append(f"Opponent: {len(self.hand[opp])} cards in hand. Opponent contracts:")
        for s in range(2):
            c = self.con[opp][s]
            if c is None:
                lines.append(f"  slot {s}: free")
                continue
            e, t, term, ser, cards = c
            lines.append(f"  slot {s}: #{ser} {ESTATES[e]} target {t}, needs {t + 2 * self.rain[e]} now, "
                         f"term {term}, {len(cards)}/4 cards face-down")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        opp = 1 - player
        known = self.known[player]
        hand_loc, cons_loc = HAND0 + opp, CONS0 + opp
        held = [c for c in range(N_CARDS) if self.loc[c] in (hand_loc, cons_loc)]
        kset = [c for c in held if c in known]
        acts = self.history_actions()
        if kset:
            sel = self.sel[:]
            entry = self.entry
            loc = {c: self.loc[c] for c in held}
            unk = [c for c in held if c not in known]
            rng.shuffle(kset)
            for k in kset:
                opts = [None]
                for x in unk:
                    if loc[k] == hand_loc and loc[x] == hand_loc:
                        continue
                    if sel[x] >= 0 and not entry[k] < sel[x]:
                        continue
                    if sel[k] >= 0 and not entry[x] < sel[k]:
                        continue
                    opts.append(x)
                x = rng.choice(opts)
                if x is None:
                    continue
                sk, sx = sel[k], sel[x]
                if sk >= 0:
                    acts[sk] = CARD0 + x
                if sx >= 0:
                    acts[sx] = CARD0 + k
                sel[k], sel[x] = sx, sk
                loc[k], loc[x] = loc[x], loc[k]
        unseen = [c for c in range(N_CARDS) if c not in known]
        if unseen:
            perm = unseen[:]
            rng.shuffle(perm)
            mp = dict(zip(unseen, perm))
            for i, (actor, a, vis) in enumerate(self._hist):
                if vis[player]:
                    continue
                if actor == CHANCE:
                    acts[i] = mp.get(a, a)
                elif actor == opp:
                    c = acts[i] - CARD0
                    acts[i] = CARD0 + mp.get(c, c)
        return self.replay(acts)


class MonsoonForwardsGame(SCGame):
    SHORT_NAME = "monsoon_forwards"
    LONG_NAME = "Monsoon Forwards"
    NUM_DISTINCT_ACTIONS = N_ACTIONS
    MAX_CHANCE_OUTCOMES = N_CARDS
    MAX_GAME_LENGTH = TURNS * 4
    STATE_CLS = MonsoonForwardsState
    RULES = (Path(__file__).parent / "rules" / "monsoon_forwards.md").read_text(encoding="utf-8")
