"""Ferryman's Assay (design cand_36): impact-price trading on privately known seal values.

Players are Player 0 (the design's P1, leads odd rounds 1/3/5) and Player 1 (leads rounds 2/4/6).

Action ids (players):
  0-4    buy good g (Salt, Wool, Tin, Amber, Spice)
  5-9    sell good g-5
  10-13  assay Sunk slot S1-S4
  14     pass
  15-34  declare seal id (a - 15)
Chance outcomes: deal steps 0-19, seal id 0-19 placed in location order
  P0 hand 0-5, P1 hand 0-5, Rumour R1-R4, Sunk S1-S4.
Seals: id = good*4 + k, value [-4, -1, +1, +3][k].

Interpretation choices (documented in the rules file too):
* Simultaneous declaration is two consecutive decisions: the leader picks a seal face-down
  (hidden from the other player), then the other player picks, then both are revealed.
* An assay of a Sunk slot you already assayed is illegal (it would only waste coins).
  Assay costs 2 coins, so it needs at least 2 coins.
* The opponent's coins and per-good crates are not shown in the status (only their total crate
  count, as in the design's covered hold); they follow from the public trade log.
* The game always has exactly 58 decisions (6 x 8 trades + 5 x 2 declarations).
* Tie-break: higher score wins; then more coins; then draw (as designed). No rule adjustment.
* Determinization: uniformly relabel the seals the player has not seen (always consistent; the
  opponent's pending face-down declaration is relabelled with them). The design's optional
  trade-likelihood weighting was tried (Gumbel-max over 8 candidates) and did not change the
  greedy-vs-search check (11/20 for greedy either way), so it was left out.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

GOODS = ["Salt", "Wool", "Tin", "Amber", "Spice"]
NG = 5
SEAL_VALUES = [-4, -1, 1, 3]
N_SEALS = 20
HAND = 6
ROUNDS = 6
TRADES = 8
ORDER = (0, 1, 1, 0, 0, 1, 1, 0)  # 0 = leader, 1 = other
START_PRICE = 6
PMIN, PMAX = 1, 12
MAX_CRATES = 5
START_COINS = 25
ASSAY_COST = 2
MAX_ASSAYS = 2
A_BUY, A_SELL, A_ASSAY, A_PASS, A_DECL = 0, 5, 10, 14, 15
# deal location for step k
DEAL_LOCS = [("H", 0, i) for i in range(HAND)] + [("H", 1, i) for i in range(HAND)] + \
            [("R", None, i) for i in range(4)] + [("S", None, i) for i in range(4)]


def sgood(s):
    return s // 4


def sval(s):
    return SEAL_VALUES[s % 4]


def sname(s):
    return f"{GOODS[s // 4]} {SEAL_VALUES[s % 4]:+d}"


SNAMES = [sname(s) for s in range(N_SEALS)]


class FerrymanState(SCState):
    def _setup(self):
        self.deal_step = 0
        self.hand = [[], []]
        self.rumour = [-1] * 4
        self.sunk = [-1] * 4
        self.vals = [START_PRICE] * NG      # true values, set when the deal completes
        self.prices = [START_PRICE] * NG
        self.coins = [START_COINS, START_COINS]
        self.crates = [[1] * NG, [1] * NG]
        self.assays = [0, 0]
        self.assay_round = [0, 0]
        self.assayed = [set(), set()]       # sunk slot indices each player looked at
        self.known = [set(), set()]         # seal ids whose location/value each player knows
        self.rnd = 1
        self.step = 0                       # 0-7 trading, 8 leader declares, 9 other declares
        self.pending = -1                   # leader's face-down declaration
        self.settled = 0

    # ----- structure -----
    def _leader(self):
        return 0 if self.rnd % 2 == 1 else 1

    def _cur_player(self):
        if self.deal_step < N_SEALS:
            return pyspiel.PlayerId.CHANCE
        if self.rnd > ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        L = self._leader()
        if self.step < TRADES:
            return L if ORDER[self.step] == 0 else 1 - L
        return L if self.step == TRADES else 1 - L

    def _legal(self, player):
        if self.step >= TRADES:
            return sorted(A_DECL + s for s in self.hand[player])
        out = []
        pr = self.prices
        cr = self.crates[player]
        c = self.coins[player]
        for g in range(NG):
            if pr[g] < PMAX and c >= pr[g] and cr[g] < MAX_CRATES:
                out.append(A_BUY + g)
        for g in range(NG):
            if pr[g] > PMIN and cr[g] > 0:
                out.append(A_SELL + g)
        if self.assays[player] < MAX_ASSAYS and self.assay_round[player] != self.rnd and c >= ASSAY_COST:
            for k in range(4):
                if k not in self.assayed[player]:
                    out.append(A_ASSAY + k)
        out.append(A_PASS)
        return out

    def _chance(self):
        used = set(self.hand[0]) | set(self.hand[1]) | set(self.rumour) | set(self.sunk)
        rem = [s for s in range(N_SEALS) if s not in used]
        p = 1.0 / len(rem)
        return [(s, p) for s in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            if self.step == TRADES:  # leader's face-down declaration
                return (actor == 0, actor == 1)
            return (True, True)
        kind, owner, _ = DEAL_LOCS[self.deal_step]
        if kind == "H":
            return (owner == 0, owner == 1)
        return (False, False)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            kind, owner, i = DEAL_LOCS[self.deal_step]
            if kind == "H":
                self.hand[owner].append(a)
                self.known[owner].add(a)
                self.emit(owner, f"Setup: you receive the seal {SNAMES[a]}.")
            elif kind == "R":
                self.rumour[i] = a
            else:
                self.sunk[i] = a
            self.deal_step += 1
            if self.deal_step == N_SEALS:
                v = [START_PRICE] * NG
                for s in range(N_SEALS):
                    if s not in self.sunk:
                        v[s // 4] += SEAL_VALUES[s % 4]
                self.vals = v
                for p in (0, 1):
                    self.emit(p, f"Setup complete. You are Player {p}. All prices are 6; each player has 25 "
                                 f"coins and 1 crate of each good. Round 1 begins; Player 0 leads.")
            return
        rnd, step = self.rnd, self.step
        opp = 1 - actor
        if step < TRADES:
            tag = f"R{rnd} trade {step + 1}"
            if a < A_SELL:
                g = a
                p = self.prices[g]
                self.coins[actor] -= p
                self.crates[actor][g] += 1
                self.prices[g] = p + 1
                self.emit(actor, f"{tag}: You buy 1 {GOODS[g]} for {p}; {GOODS[g]} price now {p + 1}.")
                self.emit(opp, f"{tag}: Opponent buys 1 {GOODS[g]} for {p}; {GOODS[g]} price now {p + 1}.")
            elif a < A_ASSAY:
                g = a - A_SELL
                p = self.prices[g]
                self.coins[actor] += p - 1
                self.crates[actor][g] -= 1
                self.prices[g] = p - 1
                self.emit(actor, f"{tag}: You sell 1 {GOODS[g]} for {p - 1}; {GOODS[g]} price now {p - 1}.")
                self.emit(opp, f"{tag}: Opponent sells 1 {GOODS[g]} for {p - 1}; {GOODS[g]} price now {p - 1}.")
            elif a < A_PASS:
                k = a - A_ASSAY
                s = self.sunk[k]
                self.coins[actor] -= ASSAY_COST
                self.assays[actor] += 1
                self.assay_round[actor] = rnd
                self.assayed[actor].add(k)
                self.known[actor].add(s)
                self.emit(actor, f"{tag}: You pay 2 to assay Sunk slot S{k + 1} and privately see "
                                 f"{SNAMES[s]} (it does NOT count toward {GOODS[s // 4]}'s value).")
                self.emit(opp, f"{tag}: Opponent pays 2 to assay Sunk slot S{k + 1} (you do not see the seal).")
            else:
                self.emit(actor, f"{tag}: You pass.")
                self.emit(opp, f"{tag}: Opponent passes.")
            self.step += 1
            if self.step == TRADES and rnd == ROUNDS:
                self._finish()
            return
        # declarations
        self.hand[actor].remove(a - A_DECL)
        if step == TRADES:
            self.pending = a - A_DECL
            self.emit(actor, f"R{rnd} declaration: you set aside {SNAMES[self.pending]} face-down to reveal.")
            self.emit(opp, f"R{rnd} declaration: opponent sets aside a seal face-down.")
            self.step += 1
            return
        L = 1 - actor
        sl, so = self.pending, a - A_DECL
        self.pending = -1
        for p in (0, 1):
            self.known[p].add(sl)
            self.known[p].add(so)
        self.settled += 2
        for p in (0, 1):
            who_l = "you" if p == L else "opponent"
            who_o = "you" if p == actor else "opponent"
            self.emit(p, f"R{rnd} declarations revealed: {who_l} (leader) {SNAMES[sl]}; "
                         f"{who_o} {SNAMES[so]}. Both go face-down to the Settled pile.")
        self.rnd += 1
        self.step = 0
        if 2 <= self.rnd <= 5:
            r = self.rumour[self.rnd - 2]
            for p in (0, 1):
                self.known[p].add(r)
            self.settled += 1
            self.emit(None, f"Round {self.rnd} begins (Player {self._leader()} leads). Rumour R{self.rnd - 1} "
                            f"is revealed: {SNAMES[r]}. It goes face-down to the Settled pile.")
        else:
            self.emit(None, f"Round {self.rnd} begins (Player {self._leader()} leads).")

    def _finish(self):
        self.rnd = ROUNDS + 1
        sc = self.scores()
        for p in (0, 1):
            o = 1 - p
            self.emit(p, "Game over. Final reveal: your last seal " +
                      ", ".join(SNAMES[s] for s in self.hand[p]) + "; opponent's last seal " +
                      ", ".join(SNAMES[s] for s in self.hand[o]) + ". Values: " +
                      ", ".join(f"{GOODS[g]} {self.vals[g]}" for g in range(NG)) +
                      f". Scores: you {sc[p]} (coins {self.coins[p]}), opponent {sc[o]} (coins {self.coins[o]}).")

    # ----- scoring -----
    def scores(self):
        v = self.vals
        return [self.coins[p] + sum(c * x for c, x in zip(self.crates[p], v)) for p in (0, 1)]

    def _returns(self):
        sc = self.scores()
        if sc[0] == sc[1]:
            if self.coins[0] == self.coins[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if self.coins[0] > self.coins[1] else [-1.0, 1.0]
        return [1.0, -1.0] if sc[0] > sc[1] else [-1.0, 1.0]

    def heuristic(self, player):
        # Final-score difference at the (determinized) true values.
        v = self.vals
        o = 1 - player
        cp, co = self.crates[player], self.crates[o]
        d = self.coins[player] - self.coins[o]
        for g in range(NG):
            d += (cp[g] - co[g]) * v[g]
        return float(d) + 0.01 * (self.coins[player] - self.coins[o])

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_SELL:
            return f"Buy 1 {GOODS[a]} for {self.prices[a]} (price then rises to {self.prices[a] + 1})"
        if a < A_ASSAY:
            g = a - A_SELL
            return f"Sell 1 {GOODS[g]} for {self.prices[g] - 1} (price then falls to {self.prices[g] - 1})"
        if a < A_PASS:
            return f"Assay Sunk slot S{a - A_ASSAY + 1} (pay 2 coins, privately see its seal)"
        if a == A_PASS:
            return "Pass"
        return f"Declare (reveal) your seal {SNAMES[a - A_DECL]}"

    def status_text(self, player):
        if self.deal_step < N_SEALS:
            return "Setup in progress."
        o = 1 - player
        if self.rnd > ROUNDS:
            sc = self.scores()
            return f"Game over. Scores: you {sc[player]}, opponent {sc[o]}."
        L = self._leader()
        lead = "you" if L == player else "opponent"
        if self.step < TRADES:
            ph = f"trading action {self.step + 1} of 8"
        elif self.step == TRADES:
            ph = "declaration step (leader chooses first, face-down)"
        else:
            ph = "declaration step (the leader has already chosen a seal face-down)"
        turn = "your turn" if self._cur_player() == player else "opponent's turn"
        lines = [f"Round {self.rnd} of {ROUNDS} (leader: {lead}), {ph}; {turn}."]
        lines.append("Prices: " + ", ".join(f"{GOODS[g]} {self.prices[g]}" for g in range(NG)))
        lines.append("Your hand seals: " + (", ".join(SNAMES[s] for s in sorted(self.hand[player])) or "none"))
        if self.pending >= 0 and L == player:
            lines.append(f"You have set aside for declaration: {SNAMES[self.pending]}")
        lines.append(f"Your coins: {self.coins[player]}. Your crates: " +
                     ", ".join(f"{GOODS[g]} {self.crates[player][g]}" for g in range(NG)))
        can = self.assay_round[player] != self.rnd
        lines.append(f"Your assays used: {self.assays[player]} of {MAX_ASSAYS}"
                     + ("" if self.assays[player] >= MAX_ASSAYS else
                        ("; you may assay this round" if can else "; already assayed this round")))
        nh = len(self.hand[o]) + (1 if self.pending >= 0 and L == o else 0)
        lines.append(f"Opponent: {nh} seals in hand, {sum(self.crates[o])} crates in total (covered hold).")
        unrev = [f"R{i + 1}" for i in range(4) if i >= self.rnd - 1]
        lines.append("Face-down: Rumour slots " + (", ".join(unrev) if unrev else "none left") +
                     f"; Sunk slots S1-S4; Settled pile holds {self.settled} seals.")
        return "\n".join(lines)

    # ----- determinization: relabel seals unknown to `player` -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        known = self.known[player]
        unseen = [s for s in range(N_SEALS) if s not in known]
        perm = unseen[:]
        rng.shuffle(perm)
        mp = list(range(N_SEALS))
        for s, t in zip(unseen, perm):
            mp[s] = t
        new = [mp[a] for a in acts[:N_SEALS]]
        rest = acts[N_SEALS:]
        if self.pending >= 0 and self._leader() != player:
            # the opponent's face-down declaration is the last action taken
            rest = rest[:-1] + [A_DECL + mp[rest[-1] - A_DECL]]
        return self.replay(new + rest)


class FerrymanGame(SCGame):
    SHORT_NAME = "ferrymans_assay"
    LONG_NAME = "Ferryman's Assay"
    NUM_DISTINCT_ACTIONS = A_DECL + N_SEALS
    MAX_CHANCE_OUTCOMES = N_SEALS
    MAX_GAME_LENGTH = ROUNDS * TRADES + (ROUNDS - 1) * 2
    STATE_CLS = FerrymanState
    RULES = (Path(__file__).parent / "rules" / "ferrymans_assay.md").read_text(encoding="utf-8")
