"""Calving Season (design cand_06).

Player 0 plays the design's "N" (sees every North card, auctions first);
Player 1 plays "S" (sees every South card).

Action ids (players):
  0-7    auction block at position 1-8
  8-15   calve block at position 1-8 (spends the calving token)
  16-28  name price 0-12
  29     Buy
  30     Refuse
Chance outcomes (16 deal steps): a card *value index* 0-9 (value = index - 3),
with probability proportional to the copies of that value still undealt.
  steps 0-7  : North card of block 1-8 (seen only by Player 0)
  steps 8-15 : South card of block 1-8 (seen only by Player 1)
The remaining 4 cards are the set-aside cards; they never affect play or
scoring, so they are not dealt explicitly.

Interpretation choices:
  * Cards of equal value are interchangeable, so the deal is over values.
  * A calve counts as that turn's action (8 turns total, one block removed per
    turn, calved or auctioned). Calving is allowed on any turn, including the
    last, if the auctioneer still has the token.
  * Price p must satisfy 0 <= p <= min(12, auctioneer's coins). Refuse is
    always legal (the auctioneer can always afford p); Buy needs the
    responder to have >= p coins.
  * The set-aside cards are never revealed (they do not affect anything).
  * Score = coins + value of owned blocks + shelf bonus (k-1 per maximal run of
    k>=2 adjacent owned blocks). Tie-break: more coins; then draw.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

NB = 8
NVAL = 10                      # card values -3..6
START_COINS = 15
MAXP = 12
A_CALVE = 8
A_PRICE = 16
A_BUY = 29
A_REFUSE = 30
DEAL = 2 * NB
HALF = ["North", "South"]


def cv(i):
    return i - 3


def fmt(v):
    return f"{v:+d}"


class CalvingState(SCState):
    def _setup(self):
        self.cards = [[0] * NB, [0] * NB]   # value index; [0]=North (P0), [1]=South (P1)
        self.counts = [2] * NVAL            # undealt copies per value index
        self.deal_step = 0
        self.owner = [-1] * NB              # -1 open, 0/1 owner, 2 calved
        self.coins = [START_COINS, START_COINS]
        self.token = [True, True]
        self.turn = 0                       # completed turns
        self.phase = 0                      # 0 select, 1 price, 2 respond
        self.lot = -1
        self.price = 0

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL:
            return pyspiel.PlayerId.CHANCE
        if self.turn >= NB:
            return pyspiel.PlayerId.TERMINAL
        a = self.turn % 2
        return 1 - a if self.phase == 2 else a

    def _legal(self, player):
        if self.phase == 0:
            open_ = [b for b in range(NB) if self.owner[b] == -1]
            if self.token[player]:
                return open_ + [A_CALVE + b for b in open_]
            return open_
        if self.phase == 1:
            return list(range(A_PRICE, A_PRICE + min(MAXP, self.coins[player]) + 1))
        if self.coins[player] >= self.price:
            return [A_BUY, A_REFUSE]
        return [A_REFUSE]

    def _chance(self):
        c = self.counts
        tot = sum(c)
        return [(i, c[i] / tot) for i in range(NVAL) if c[i]]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        side = 0 if self.deal_step < NB else 1
        return (side == 0, side == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            side, b = divmod(k, NB)
            self.cards[side][b] = a
            self.counts[a] -= 1
            self.emit(side, f"Setup: your {HALF[side]} card under block {b + 1} is {fmt(cv(a))}.")
            self.deal_step += 1
            return
        t = self.turn + 1
        if self.phase == 0:
            if a >= A_CALVE:
                b = a - A_CALVE
                self.token[actor] = False
                self.owner[b] = 2
                n, s = cv(self.cards[0][b]), cv(self.cards[1][b])
                self.emit(None, f"Turn {t}: Player {actor} calves block {b + 1}; revealed North {fmt(n)}, "
                                f"South {fmt(s)} (value {fmt(n + s)}).")
                self._end_turn()
            else:
                self.lot = a
                self.phase = 1
                self.emit(None, f"Turn {t}: Player {actor} puts block {a + 1} up for auction.")
            return
        if self.phase == 1:
            self.price = a - A_PRICE
            self.phase = 2
            self.emit(None, f"Turn {t}: Player {actor} names price {self.price} for block {self.lot + 1}.")
            return
        auc = 1 - actor
        b, p = self.lot, self.price
        if a == A_BUY:
            self.coins[actor] -= p
            self.coins[auc] += p
            self.owner[b] = actor
            self.emit(None, f"Turn {t}: Player {actor} buys block {b + 1} for {p}. "
                            f"Coins: P0 {self.coins[0]}, P1 {self.coins[1]}.")
        else:
            self.coins[auc] -= p
            self.owner[b] = auc
            self.emit(None, f"Turn {t}: Player {actor} refuses; Player {auc} keeps block {b + 1} and pays "
                            f"{p} to the bank. Coins: P0 {self.coins[0]}, P1 {self.coins[1]}.")
        self._end_turn()

    def _end_turn(self):
        self.turn += 1
        self.phase = 0
        self.lot = -1
        self.price = 0
        if self.turn >= NB:
            sc = self.scores()
            rev = ", ".join(f"{b + 1}: {fmt(cv(self.cards[0][b]))}/{fmt(cv(self.cards[1][b]))}"
                            for b in range(NB))
            self.emit(None, f"Game over. Cards (North/South) by block: {rev}. "
                            f"Final scores: P0 {sc[0]}, P1 {sc[1]}.")

    # ----- scoring -----
    def value(self, b):
        return cv(self.cards[0][b]) + cv(self.cards[1][b])

    def shelf(self, p):
        bonus, run = 0, 0
        for b in range(NB):
            if self.owner[b] == p:
                run += 1
            else:
                bonus += max(run - 1, 0)
                run = 0
        return bonus + max(run - 1, 0)

    def scores(self):
        return [self.coins[p] + sum(self.value(b) for b in range(NB) if self.owner[b] == p) + self.shelf(p)
                for p in (0, 1)]

    def _returns(self):
        s = self.scores()
        if s[0] == s[1]:
            if self.coins[0] == self.coins[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if self.coins[0] > self.coins[1] else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def heuristic(self, player):
        s = self.scores()
        d = s[player] - s[1 - player]
        return d + 0.01 * (self.coins[player] - self.coins[1 - player])

    # ----- presentation -----
    def _own(self, player, b):
        return fmt(cv(self.cards[player][b]))

    def _action_str(self, player, a):
        if a < A_CALVE:
            if self.deal_step >= DEAL:
                return f"Auction block {a + 1} (your card {self._own(player, a)})"
            return f"Auction block {a + 1}"
        if a < A_PRICE:
            return f"Calve block {a - A_CALVE + 1} (spend token; discard it and reveal both cards)"
        if a < A_BUY:
            return f"Name price {a - A_PRICE}" + (f" for block {self.lot + 1}" if self.lot >= 0 else "")
        lot = f"block {self.lot + 1}" if self.lot >= 0 else "the block"
        if a == A_BUY:
            return f"Buy {lot} for {self.price} (pay the auctioneer)"
        return f"Refuse (auctioneer must keep {lot} and pay {self.price} to the bank)"

    def unseen_pool(self, player):
        """Values player cannot place: opponent halves of non-calved blocks + set-aside."""
        c = [2] * NVAL
        for b in range(NB):
            c[self.cards[player][b]] -= 1
            if self.owner[b] == 2:
                c[self.cards[1 - player][b]] -= 1
        return c

    def status_text(self, player):
        if self.deal_step < DEAL:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.turn >= NB:
            lines.append("Game over.")
        else:
            auc = self.turn % 2
            who = "You are" if auc == player else "Opponent is"
            step = ["select a block (auction or calve)", f"name a price for block {self.lot + 1}",
                    f"respond to price {self.price} for block {self.lot + 1}"][self.phase]
            lines.append(f"Turn {self.turn + 1} of {NB}. {who} the auctioneer. Current step: {step}.")
        lines.append(f"You are Player {player} and see the {HALF[player]} cards.")
        rows = []
        for b in range(NB):
            o = self.owner[b]
            mine = self._own(player, b)
            if o == 2:
                rows.append(f"  Block {b + 1}: calved (North {fmt(cv(self.cards[0][b]))}, "
                            f"South {fmt(cv(self.cards[1][b]))})")
            else:
                st = {-1: "open", player: "YOURS", opp: "opponent's"}[o]
                if self.turn >= NB:
                    rows.append(f"  Block {b + 1}: {st}; North {fmt(cv(self.cards[0][b]))}, "
                                f"South {fmt(cv(self.cards[1][b]))} (value {fmt(self.value(b))})")
                    continue
                rows.append(f"  Block {b + 1}: {st}; your {HALF[player]} card {mine}, "
                            f"{HALF[opp]} card unknown")
        lines.append("Blocks (1 = landward, 8 = seaward):")
        lines.extend(rows)
        pool = self.unseen_pool(player)
        lines.append("Cards you have not seen (opponent's halves of non-calved blocks + 4 set-aside): "
                     + " ".join(fmt(cv(i)) for i in range(NVAL) for _ in range(pool[i])))
        lines.append(f"Coins: you {self.coins[player]}, opponent {self.coins[opp]}. "
                     f"Calving token: you {'yes' if self.token[player] else 'used'}, "
                     f"opponent {'yes' if self.token[opp] else 'used'}.")
        known = self.coins[player] + self.shelf(player) + sum(
            cv(self.cards[player][b]) for b in range(NB) if self.owner[b] == player)
        lines.append(f"Your score so far counting only your known halves: {known} "
                     f"(coins + your halves of owned blocks + shelf bonus {self.shelf(player)}).")
        if self.turn >= NB:
            s = self.scores()
            lines.append(f"Final scores: you {s[player]}, opponent {s[opp]}.")
        return "\n".join(lines)

    # ----- determinization: reshuffle the opponent's unrevealed halves -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        if len(acts) < DEAL:
            return None
        opp = 1 - player
        pool = self.unseen_pool(player)
        vals = [i for i in range(NVAL) for _ in range(pool[i])]
        rng.shuffle(vals)
        slots = [b for b in range(NB) if self.owner[b] != 2]
        new = list(acts)
        for b, v in zip(slots, vals):
            new[opp * NB + b] = v
        return self.replay(new)


class CalvingGame(SCGame):
    SHORT_NAME = "calving_season"
    LONG_NAME = "Calving Season"
    NUM_DISTINCT_ACTIONS = 31
    MAX_CHANCE_OUTCOMES = NVAL
    MAX_GAME_LENGTH = 3 * NB
    STATE_CLS = CalvingState
    RULES = (Path(__file__).parent / "rules" / "calving_season.md").read_text(encoding="utf-8")
