"""Hock & Thaw (design cand_32).

40 goods cards, 8 of each kind (weight / value): Watch 1/2, Silver 2/3, Fur 3/4,
Rifle 4/4, Stove 5/3.  Cards of one kind are identical, so the state tracks kinds.
Three lanes North/Middle/South with strength (12, 10, 8) - (week - 1) in week 1..6.
Design "P1" is Player 0; week leaders are Player 0, 1, 1, 0, 0, 1.

Action ids (players), 27 in all:
  0-4    draft: take a face-up card of kind k (Watch, Silver, Fur, Rifle, Stove)
  5      draft: take the top sealed card
  6-20   load: ship kind k face-down to lane l, id = 6 + 3*k + l (l: 0 North, 1 Middle, 2 South)
  21-25  load: pawn kind k (face-up into the Counter row, +1 point)
  26     load: hold
Chance outcomes: a card kind 0-4, drawn with probability proportional to the kinds left
in the deck.  Setup deals 4 cards to Player 0 then 4 to Player 1 (each seen by its owner
only).  Each week starts with 3 face-up Counter cards (public) and 2 sealed cards (seen by
nobody until drafted; the sealed stack is last-in first-out).  Branching is at most 21,
so no action needed factoring.  A game has exactly 60 decisions (forced Holds counted).

Interpretation choices
  * Drafting needs at least one face-up card or a sealed card; each restock adds 5 cards and
    a week has only 4 picks, so a pick is always possible.  38 of the 40 cards are dealt.
  * Hold is always legal (also with cards in hand); with an empty hand it is the only option.
  * A thaw reveals a holding lane's cards in shipping order; a cracked lane reports only how
    many cards each player had on it.  Scores are public; the delivered-card tally (the
    tie-break) is announced at each thaw but is not repeated in status_text.
  * Ships are public by lane; the kind is seen only by the shipper.
  * Determinization (_fast_resample): the cards the resampler never saw fill the opponent's
    unknown slots (4 starting cards, every sealed card they took) and the undrawn sealed
    cards.  The opponent's actions are replayed in order: a kind they pawned or that was
    revealed on a holding lane uses a known card of that kind if they hold one, else forces
    one of their unknown slots in hand to that kind; each unrevealed shipment (cracked or
    pending lane) takes a uniformly random card from their simulated hand.  Worlds where a
    cracked lane would not have exceeded its strength are rejected and redrawn.
Heuristic: score difference + this week's lane cargo (net value, cracked lanes = 0, and a
lane where the other side holds a card heavy enough to crack it and has a load turn left is
discounted by BREAK_P, matching breakers to lanes greedily) + 0.6 x the value of hand cards
that still fit in the remaining load turns and half the remaining ice capacity (best value per
weight first), for both players.
No rule adjustments were made.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

KINDS = ["Watch", "Silver", "Fur", "Rifle", "Stove"]
WT = (1, 2, 3, 4, 5)
VAL = (2, 3, 4, 4, 3)
LANES = ["North", "Middle", "South"]
WEEKS = 6
LEADERS = (0, 1, 1, 0, 0, 1)
STR = tuple(tuple(b - w for b in (12, 10, 8)) for w in range(WEEKS))
N_SETUP = 8
PICKS, LOADS = 4, 6
PER_WEEK = PICKS + LOADS
SEALED, SHIP0, PAWN0, HOLD = 5, 6, 21, 26
CHANCE = pyspiel.PlayerId.CHANCE
TERMINAL = pyspiel.PlayerId.TERMINAL
HAND_F = 0.6       # heuristic: value of a hand card that can still be shipped later
BREAK_P = 0.5      # heuristic: chance a threatened lane is actually broken


def kname(k):
    return f"{KINDS[k]} (weight {WT[k]}, value {VAL[k]})"


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


class HockThawState(SCState):
    def _setup(self):
        self.deck = [8, 8, 8, 8, 8]
        self.hand = [[0] * 5, [0] * 5]
        self.row = [0] * 5               # face-up Counter row, by kind
        self.sealed = []                 # sealed stack of kinds, top = last
        self.cargo = [[], [], []]        # per lane: (player, kind) in shipping order
        self.score = [0, 0]
        self.delivered = [0, 0]
        self.deal_step = 0               # setup deals done (0-8)
        self.week = 0                    # 0-based; 6 = game over
        self.week_deals = 0              # restock deals done this week (0-5)
        self.dec = 0                     # decisions done this week (0-9)
        self.known = [[0] * 5, [0] * 5]  # memory aid only: opp kinds known to be held

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_SETUP:
            return CHANCE
        if self.week >= WEEKS:
            return TERMINAL
        if self.week_deals < 5:
            return CHANCE
        lead = LEADERS[self.week]
        return lead if self.dec % 2 == 0 else 1 - lead

    def _legal(self, player):
        if self.dec < PICKS:
            row = self.row
            acts = [k for k in range(5) if row[k]]
            if self.sealed:
                acts.append(SEALED)
            return acts
        h = self.hand[player]
        ks = [k for k in range(5) if h[k]]
        acts = []
        for k in ks:
            b = SHIP0 + 3 * k
            acts += (b, b + 1, b + 2)
        for k in ks:
            acts.append(PAWN0 + k)
        acts.append(HOLD)
        return acts

    def _chance(self):
        d = self.deck
        n = sum(d)
        return [(k, d[k] / n) for k in range(5) if d[k]]

    def _visible(self, actor, a):
        if actor >= 0:
            if SHIP0 <= a < PAWN0:
                return (actor == 0, actor == 1)
            return (True, True)
        if self.deal_step < N_SETUP:
            owner = self.deal_step // 4
            return (owner == 0, owner == 1)
        if self.week_deals < 3:
            return (True, True)
        return (False, False)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == CHANCE:
            self.deck[a] -= 1
            if self.deal_step < N_SETUP:
                owner = self.deal_step // 4
                self.hand[owner][a] += 1
                self.emit(owner, f"Setup: you are dealt a {kname(a)}.")
                self.deal_step += 1
                return
            w = self.week
            if self.week_deals == 0:
                s = STR[w]
                self.emit(None, f"Week {w + 1} begins. Ice strength: North {s[0]}, Middle {s[1]}, "
                                f"South {s[2]}. Player {LEADERS[w]} leads.")
            if self.week_deals < 3:
                self.row[a] += 1
                self.emit(None, f"Week {w + 1} restock: a {KINDS[a]} is placed face-up on the Counter.")
            else:
                self.sealed.append(a)
                self.emit(None, f"Week {w + 1} restock: a sealed card is added face-down to the top of "
                                f"the sealed stack.")
            self.week_deals += 1
            if self.week_deals == 5:
                self.emit(None, f"Week {w + 1} Counter: face-up row {self._row_text()}; sealed stack "
                                f"{len(self.sealed)} cards; deck {sum(self.deck)} cards.")
            return
        w = self.week
        opp = 1 - actor
        if self.dec < PICKS:
            tag = f"Week {w + 1} pick {self.dec + 1}"
            if a < 5:
                self.row[a] -= 1
                self.hand[actor][a] += 1
                self.known[opp][a] += 1
                self.emit(None, f"{tag}: Player {actor} takes the face-up {KINDS[a]}.")
            else:
                k = self.sealed.pop()
                self.hand[actor][k] += 1
                self.emit(actor, f"{tag}: you (Player {actor}) take the top sealed card: a {kname(k)}.")
                self.emit(opp, f"{tag}: Player {actor} takes the top sealed card (unseen by you).")
        else:
            tag = f"Week {w + 1} load turn {self.dec - PICKS + 1}"
            if a < PAWN0:
                k, l = divmod(a - SHIP0, 3)
                self.hand[actor][k] -= 1
                self.cargo[l].append((actor, k))
                self.emit(actor, f"{tag}: you (Player {actor}) ship a {KINDS[k]} face-down to {LANES[l]}.")
                self.emit(opp, f"{tag}: Player {actor} ships a face-down card to {LANES[l]}.")
            elif a < HOLD:
                k = a - PAWN0
                self.hand[actor][k] -= 1
                self.row[k] += 1
                self.score[actor] += 1
                if self.known[opp][k]:
                    self.known[opp][k] -= 1
                self.emit(None, f"{tag}: Player {actor} pawns a {KINDS[k]} face-up onto the Counter and "
                                f"scores 1 (Player {actor} now has {self.score[actor]}).")
            else:
                why = " (empty hand)" if not any(self.hand[actor]) else ""
                self.emit(None, f"{tag}: Player {actor} holds{why}.")
        self.dec += 1
        if self.dec == PER_WEEK:
            self._thaw()

    def _thaw(self):
        w = self.week
        for l in range(3):
            cg = self.cargo[l]
            s = STR[w][l]
            if not cg:
                self.emit(None, f"Week {w + 1} thaw: {LANES[l]} (strength {s}) is empty.")
                continue
            cnt = [sum(1 for p, _ in cg if p == q) for q in (0, 1)]
            tot = sum(WT[k] for _, k in cg)
            if tot > s:
                self.emit(None, f"Week {w + 1} thaw: {LANES[l]} (strength {s}) CRACKS under "
                                f"{plural(len(cg), 'card')} (Player 0: {cnt[0]}, Player 1: {cnt[1]}); "
                                f"all are lost unseen.")
            else:
                parts = []
                for q in (0, 1):
                    ks = [k for p, k in cg if p == q]
                    if ks:
                        v = sum(VAL[k] for k in ks)
                        self.score[q] += v
                        self.delivered[q] += len(ks)
                        for k in ks:
                            if self.known[1 - q][k]:
                                self.known[1 - q][k] -= 1
                        parts.append(f"Player {q} delivers {', '.join(KINDS[k] for k in ks)} (+{v})")
                self.emit(None, f"Week {w + 1} thaw: {LANES[l]} (strength {s}) holds at total weight "
                                f"{tot}; " + "; ".join(parts) + ".")
        self.cargo = [[], [], []]
        self.emit(None, f"Week {w + 1} scores: Player 0 {self.score[0]}, Player 1 {self.score[1]} "
                        f"(cards delivered so far: {self.delivered[0]} and {self.delivered[1]}).")
        self.week += 1
        self.week_deals = 0
        self.dec = 0
        if self.week >= WEEKS:
            r = self._returns()
            res = "a draw" if r[0] == 0 else f"won by Player {0 if r[0] > 0 else 1}"
            self.emit(None, f"Game over after the week 6 thaw: the game is {res}.")

    # ----- scoring -----
    def _returns(self):
        sc, dl = self.score, self.delivered
        if sc[0] != sc[1]:
            return [1.0, -1.0] if sc[0] > sc[1] else [-1.0, 1.0]
        if dl[0] != dl[1]:
            return [1.0, -1.0] if dl[0] > dl[1] else [-1.0, 1.0]
        return [0.0, 0.0]

    def _turns_left(self):
        """Load turns left this week for each player."""
        if self.dec < PICKS:
            return [3, 3]
        lead = LEADERS[self.week]
        left = [0, 0]
        for i in range(self.dec, PER_WEEK):
            left[lead if i % 2 == 0 else 1 - lead] += 1
        return left

    def _hand_value(self, q, turns, cap):
        """Value of cards q can still ship: best value density first (kind order), limited by
        future load turns and a share of the remaining ice capacity."""
        h = self.hand[q]
        v = 0.0
        for k in range(5):
            n = h[k]
            if not n or turns <= 0:
                continue
            n = min(n, turns, int(cap // WT[k]))
            if n <= 0:
                continue
            v += n * VAL[k]
            turns -= n
            cap -= n * WT[k]
        return HAND_F * v

    def heuristic(self, player):
        o = 1 - player
        val = (self.score[player] - self.score[o]) + 0.05 * (self.delivered[player] - self.delivered[o])
        w = self.week
        if w >= WEEKS:
            return val
        left = self._turns_left()
        s = STR[w]
        # ---- this week's lanes: cargo value at risk of being cracked ----
        margins = [0, 0, 0]
        lane_net = []
        for l in range(3):
            cg = self.cargo[l]
            tot = 0
            net = 0
            for q, k in cg:
                tot += WT[k]
                net += VAL[k] if q == player else -VAL[k]
            m = s[l] - tot
            margins[l] = m
            if m >= 0 and net:
                lane_net.append((net, m))
        if lane_net:
            for who, sign in ((o, 1), (player, -1)):
                # `who` breaks lanes where the other side is ahead, best lanes first
                turns = left[who]
                if not turns:
                    continue
                hw = self.hand[who]
                avail = [hw[k] for k in range(5)]
                for net_s, m in sorted(((net * sign, m) for net, m in lane_net if net * sign > 0),
                                       reverse=True):
                    if not turns:
                        break
                    need = m + 1
                    kb = -1
                    for k in range(5):
                        if WT[k] >= need and avail[k]:
                            kb = k
                            break
                    if kb < 0:
                        continue
                    avail[kb] -= 1
                    turns -= 1
                    val -= BREAK_P * net_s * sign   # net from `player`'s view
            for net, m in lane_net:
                val += net
        # ---- cards in hand: future shipping value ----
        fut_cap = sum(30 - 3 * x for x in range(w + 1, WEEKS)) / 2.0
        now_cap = sum(m for m in margins if m > 0) / 2.0
        for q, sign in ((player, 1), (o, -1)):
            turns = left[q] + 3 * (WEEKS - 1 - w)
            cap = fut_cap + (now_cap if left[q] else 0.0)
            val += sign * self._hand_value(q, turns, cap)
        return val

    # ----- presentation -----
    def _row_text(self):
        items = [f"{self.row[k]} {KINDS[k]}" for k in range(5) if self.row[k]]
        return ", ".join(items) if items else "empty"

    def _action_str(self, player, a):
        if a < 5:
            return f"Take the face-up {kname(a)}"
        if a == SEALED:
            return "Take the top sealed card (you see it when you take it)"
        if a < PAWN0:
            k, l = divmod(a - SHIP0, 3)
            st = f" (strength {STR[self.week][l]} this week)" if self.week < WEEKS else ""
            return f"Ship a {kname(k)} face-down to {LANES[l]}{st}"
        if a < HOLD:
            return f"Pawn a {KINDS[a - PAWN0]}: put it face-up on the Counter and score 1"
        return "Hold (do nothing)"

    def status_text(self, player):
        if self.deal_step < N_SETUP:
            return "Setup in progress."
        o = 1 - player
        lines = [f"You are Player {player}."]
        if self.week >= WEEKS:
            lines.append(f"Game over. Scores: you {self.score[player]}, opponent {self.score[o]}.")
            return "\n".join(lines)
        w = self.week
        if self.week_deals < 5:
            phase = "restock"
        elif self.dec < PICKS:
            phase = f"draft pick {self.dec + 1} of {PICKS}"
        else:
            phase = f"load turn {self.dec - PICKS + 1} of {LOADS}"
        cp = self._cur_player()
        who = f" Player {cp} to act." if cp >= 0 else ""
        lines.append(f"Week {w + 1} of {WEEKS}, {phase} (Player {LEADERS[w]} leads this week).{who}")
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[o]}.")
        lines.append(f"Counter face-up row: {self._row_text()}. Sealed stack: {len(self.sealed)} cards. "
                     f"Deck: {sum(self.deck)} cards.")
        lines.append("Lanes this week:")
        for l in range(3):
            mine = [k for q, k in self.cargo[l] if q == player]
            nop = sum(1 for q, _ in self.cargo[l] if q == o)
            mt = (", ".join(KINDS[k] for k in mine) + f" (weight {sum(WT[k] for k in mine)})") if mine else "none"
            lines.append(f"  {LANES[l]} (strength {STR[w][l]}): your cargo {mt}; "
                         f"opponent {plural(nop, 'face-down card')}.")
        h = self.hand[player]
        ht = ", ".join(f"{h[k]} {KINDS[k]}" for k in range(5) if h[k]) or "empty"
        lines.append(f"Your hand: {ht}.")
        lines.append(f"Opponent hand: {plural(sum(self.hand[o]), 'card')}.")
        if self.memory_aids:
            kn = self.known[player]
            kt = ", ".join(f"{kn[k]} {KINDS[k]}" for k in range(5) if kn[k]) or "none"
            lines.append(f"(Memory aid) Face-up picks by the opponent not yet seen pawned or delivered: {kt}. "
                         f"Cards delivered so far: you {self.delivered[player]}, opponent {self.delivered[o]}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        p, o = player, 1 - player
        hist = self._hist
        acts = [a for _, a, _ in hist]
        pool = [8, 8, 8, 8, 8]
        stack = []
        slot_pos = []            # hist index of each opponent unknown slot's chance deal
        events = []              # opponent events in order
        held = []                # per completed week: tuple of held flags
        my_w = []                # per completed week: my weight per lane
        lane_w = [0, 0, 0]
        mw = [0, 0, 0]
        c = d = week = 0
        for i, (actor, a, _) in enumerate(hist):
            if actor < 0:
                if c < N_SETUP:
                    if c // 4 == p:
                        pool[a] -= 1
                    else:
                        events.append((1, len(slot_pos)))
                        slot_pos.append(i)
                elif (c - N_SETUP) % 5 < 3:
                    pool[a] -= 1
                else:
                    stack.append(i)
                c += 1
                continue
            if a < 5:
                if actor == o:
                    events.append((0, a))
            elif a == SEALED:
                j = stack.pop()
                if actor == p:
                    pool[acts[j]] -= 1
                else:
                    events.append((1, len(slot_pos)))
                    slot_pos.append(j)
            elif a < PAWN0:
                k, l = divmod(a - SHIP0, 3)
                lane_w[l] += WT[k]
                if actor == o:
                    events.append((3, i, k, l, week))
                else:
                    mw[l] += WT[k]
            elif a < HOLD:
                if actor == o:
                    events.append((2, a - PAWN0))
            d += 1
            if d % PER_WEEK == 0:
                held.append(tuple(lane_w[l] <= STR[week][l] for l in range(3)))
                my_w.append(mw)
                lane_w = [0, 0, 0]
                mw = [0, 0, 0]
                week += 1
        nweeks = len(held)
        nslots = len(slot_pos)
        for _attempt in range(200):
            pl = pool[:]
            sk = [-1] * nslots
            hand = []                 # items: kind 0-4 (known) or 10 + slot id
            hidden_ship = []          # (hist idx, item, lane, week)
            ok = True
            for ev in events:
                t = ev[0]
                if t == 0:
                    hand.append(ev[1])
                elif t == 1:
                    hand.append(10 + ev[1])
                else:
                    if t == 3:
                        wk, ln = ev[4], ev[3]
                        if not (wk < nweeks and held[wk][ln]):
                            it = hand.pop(rng.randrange(len(hand)))
                            hidden_ship.append((ev[1], it, ln, wk))
                            continue
                        k = ev[2]
                    else:
                        k = ev[1]
                    idx = [j for j, it in enumerate(hand) if it == k or (it >= 10 and sk[it - 10] == k)]
                    if idx:
                        hand.pop(rng.choice(idx))
                        continue
                    un = [j for j, it in enumerate(hand) if it >= 10 and sk[it - 10] < 0]
                    if not un or pl[k] <= 0:
                        ok = False
                        break
                    j = rng.choice(un)
                    sk[hand[j] - 10] = k
                    pl[k] -= 1
                    hand.pop(j)
            if not ok:
                continue
            rest = [k for k in range(5) for _ in range(pl[k])]
            rng.shuffle(rest)
            ri = 0
            for s in range(nslots):
                if sk[s] < 0:
                    sk[s] = rest[ri]
                    ri += 1
            # cracked lanes must have exceeded their strength
            crack_w = {}
            for hi, it, ln, wk in hidden_ship:
                if wk < nweeks:
                    kk = it if it < 10 else sk[it - 10]
                    crack_w[(wk, ln)] = crack_w.get((wk, ln), 0) + WT[kk]
            for (wk, ln), ow in crack_w.items():
                if my_w[wk][ln] + ow <= STR[wk][ln]:
                    ok = False
                    break
            if not ok:
                continue
            new = acts[:]
            for s in range(nslots):
                new[slot_pos[s]] = sk[s]
            for j in stack:
                new[j] = rest[ri]
                ri += 1
            for hi, it, ln, wk in hidden_ship:
                kk = it if it < 10 else sk[it - 10]
                new[hi] = SHIP0 + 3 * kk + ln
            return self.replay(new)
        return self.clone()


class HockThawGame(SCGame):
    SHORT_NAME = "hock_thaw"
    LONG_NAME = "Hock & Thaw"
    NUM_DISTINCT_ACTIONS = 27
    MAX_CHANCE_OUTCOMES = 5
    MAX_GAME_LENGTH = WEEKS * PER_WEEK
    STATE_CLS = HockThawState
    RULES = (Path(__file__).parent / "rules" / "hock_thaw.md").read_text(encoding="utf-8")
