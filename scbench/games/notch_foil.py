"""Notch & Foil (design cand_11).

Two smuggling gangs land cargo cards in a shared cove. Landed quantities are
public at once, goods are revealed one round later (the tide). Final prices are
set by total landed supply per good: lowest supply 5, then 3, 1, 0.

Simultaneous rounds are modelled sequentially: in each round Player 0 decides
first (card, and a good if it informs), then Player 1 decides without seeing
Player 0's choice; both choices are recorded as *pending* and resolve together
after Player 1's last decision of the round.

Action ids (players):
  0-23   LAND card c (card id c)
  24-47  INFORM: discard card c = a - 24 face-down (a good choice follows)
  48-51  name good g = a - 48 for the INFORM just chosen
Chance outcomes:
  deal steps 0-15: card id 0-23; steps 0-7 go to Player 0's hand, 8-15 to
  Player 1's hand. The 8 undealt cards are the Wreck (never dealt, never seen).
Cards: id = good*6 + (quantity-1); goods Brandy, Tea, Lace, Tobacco; quantities 1-6.

Interpretation choices (documented in the rules file as well):
* An INFORM answer is the number of cards of the named good in the opponent's
  hand after both actions of that round have resolved (so a round-8 INFORM is
  always answered 0). The answerer's log also records the answer it gave.
* Tide: at the end of round r every card landed in round r-1 is turned face-up;
  at the end of round 8 every landed card is face-up.
* Tie-break "landed cards in the lowest-priced good": if several goods share the
  lowest price, cards in all of them count.
* Bound: exactly 8 rounds, at most 32 player decisions.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

GOODS = ["Brandy", "Tea", "Lace", "Tobacco"]
PRICES = [5, 3, 1, 0]
N_CARDS = 24
HAND = 8
ROUNDS = 8
DEAL = 2 * HAND
CARD_G = [c // 6 for c in range(N_CARDS)]
CARD_Q = [c % 6 + 1 for c in range(N_CARDS)]

# card locations
WRECK = -1          # undealt
HAND_LOC = (0, 1)   # hand of player p -> p
LAND_LOC = (2, 3)   # landed by p -> 2 + p
DISC_LOC = (4, 5)   # discarded by p -> 4 + p

# heuristic parameters
W_HAND_SUPPLY = 0.5   # expected share of a hand card's quantity that will be landed
A_HAND_VALUE = 0.55   # value of a hand card relative to a landed card of the same good
P_RESAMPLE_LAND = 0.7  # prior that a hidden pending opponent choice is a LAND


def cname(c):
    return f"{GOODS[CARD_G[c]]} {CARD_Q[c]}"


def exact_prices(S):
    return [PRICES[sum(1 for h in range(4) if h != g and S[h] <= S[g])] for g in range(4)]


def _sig(x):
    if x > 30:
        return 1.0
    if x < -30:
        return 0.0
    return 1.0 / (1.0 + math.exp(-x))


class NotchFoilState(SCState):
    def _setup(self):
        self.loc = [WRECK] * N_CARDS
        self.lround = [-1] * N_CARDS      # round (0-based) a card was landed
        self.faceup = [False] * N_CARDS   # landed card's good is public
        self.lines = [[], []]             # landing lines (card ids in order)
        self.deal_step = 0
        self.round = 0                    # completed rounds
        self.phase = 0                    # 0 P0 card, 1 P0 good, 2 P1 card, 3 P1 good
        self.pend = [None, None]          # pending card action (0-47) this round
        self.pgood = [None, None]         # pending named good
        self.informs = []                 # (round, asker, good, answer)
        self.last = [-1, -1]              # card actions of the most recently resolved round
        self.just = False                 # True right after a resolution, until the next action

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < DEAL:
            return pyspiel.PlayerId.CHANCE
        if self.round >= ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        return 0 if self.phase < 2 else 1

    def _hand(self, p):
        loc = self.loc
        return [c for c in range(N_CARDS) if loc[c] == p]

    def _legal(self, player):
        if self.phase in (1, 3):
            return [48, 49, 50, 51]
        h = self._hand(player)
        return h + [24 + c for c in h]

    def _chance(self):
        rem = [c for c in range(N_CARDS) if self.loc[c] == WRECK]
        return [(c, 1.0 / len(rem)) for c in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (actor == 0, actor == 1)
        owner = 0 if self.deal_step < HAND else 1
        return (owner == 0, owner == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            owner = 0 if self.deal_step < HAND else 1
            self.loc[a] = owner
            self.emit(owner, f"Setup: you are dealt {cname(a)}.")
            self.deal_step += 1
            return
        self.just = False
        r = self.round + 1
        if a >= 48:
            g = a - 48
            self.pgood[actor] = g
            self.emit(actor, f"Round {r}: you will ask the opponent about {GOODS[g]}.")
        else:
            self.pend[actor] = a
            c = a % 24
            if a < 24:
                self.emit(actor, f"Round {r}: you secretly choose to land {cname(c)}.")
            else:
                self.emit(actor, f"Round {r}: you secretly choose to inform, discarding {cname(c)} face-down.")
        # advance phase
        if a < 24 or a >= 48:
            self.phase = 2 if actor == 0 else 4
        else:
            self.phase += 1
        if self.phase == 4:
            self._resolve()

    def _resolve(self):
        t = self.round
        r = t + 1
        acts = (self.pend[0], self.pend[1])
        parts = []
        for p in (0, 1):
            a = acts[p]
            c = a % 24
            if a < 24:
                self.loc[c] = LAND_LOC[p]
                self.lround[c] = t
                self.lines[p].append(c)
                parts.append(f"Player {p} lands a quantity-{CARD_Q[c]} card (good hidden until the next tide)")
            else:
                self.loc[c] = DISC_LOC[p]
                parts.append(f"Player {p} informs (discards a card face-down) and asks about {GOODS[self.pgood[p]]}")
        self.emit(None, f"Round {r} resolves: " + "; ".join(parts) + ".")
        for p in (0, 1):
            if acts[p] >= 24:
                g = self.pgood[p]
                o = 1 - p
                n = sum(1 for c in range(N_CARDS) if self.loc[c] == o and CARD_G[c] == g)
                self.informs.append((t, p, g, n))
                self.emit(p, f"Round {r} answer: the opponent holds {n} {GOODS[g]} card(s) in hand.")
                self.emit(o, f"Round {r}: you privately answer that you hold {n} {GOODS[g]} card(s).")
        # tide
        rev = []
        for p in (0, 1):
            for c in self.lines[p]:
                if not self.faceup[c] and (self.lround[c] == t - 1 or r == ROUNDS):
                    self.faceup[c] = True
                    rev.append(f"Player {p}'s round-{self.lround[c] + 1} landing (quantity {CARD_Q[c]}) is "
                               f"{GOODS[CARD_G[c]]}")
        if rev:
            self.emit(None, "Tide: " + "; ".join(rev) + ".")
        self.last = [acts[0], acts[1]]
        self.pend = [None, None]
        self.pgood = [None, None]
        self.phase = 0
        self.round += 1
        self.just = True
        if self.round == ROUNDS:
            sc = self.scores()
            S = self.supply()
            pr = exact_prices(S)
            self.emit(None, "Final supply/price: " + ", ".join(
                f"{GOODS[g]} {S[g]} -> {pr[g]}" for g in range(4)) +
                f". Scores: Player 0 {sc[0]}, Player 1 {sc[1]}.")

    # ----- scoring -----
    def supply(self):
        S = [0, 0, 0, 0]
        for c in range(N_CARDS):
            if self.loc[c] >= 2 and self.loc[c] <= 3:
                S[CARD_G[c]] += CARD_Q[c]
        return S

    def scores(self):
        pr = exact_prices(self.supply())
        return [sum(pr[CARD_G[c]] for c in self.lines[p]) for p in (0, 1)]

    def tiebreak(self):
        pr = exact_prices(self.supply())
        m = min(pr)
        return [sum(1 for c in self.lines[p] if pr[CARD_G[c]] == m) for p in (0, 1)]

    def _returns(self):
        sc = self.scores()
        if sc[0] == sc[1]:
            sc = self.tiebreak()
            if sc[0] == sc[1]:
                return [0.0, 0.0]
        return [1.0, -1.0] if sc[0] > sc[1] else [-1.0, 1.0]

    def heuristic(self, player):
        """Projected final score difference for `player`.

        Projected supply = landed quantity + W * quantity still in hands; prices
        are a smoothed rank of projected supply (temperature shrinks as hands
        empty). Landed cards are valued at the projected price, hand cards at
        A * projected price. `player`'s own pending choice counts as done; an
        opponent choice `player` could not have seen yet (Player 0's choice of
        the round when Player 1 evaluates) is treated as still in hand, so the
        one-ply rollout policy never reacts to a simultaneous move.
        """
        if self.round >= ROUNDS:
            sc = self.scores()
            tb = self.tiebreak()
            return float(sc[player] - sc[1 - player]) + 0.1 * (tb[player] - tb[1 - player])
        loc = self.loc[:]
        pa = self.pend[player]
        if pa is not None:
            c = pa % 24
            loc[c] = (LAND_LOC if pa < 24 else DISC_LOC)[player]
        if player == 1 and self.just:
            loc[self.last[0] % 24] = 0
        S = [0.0, 0.0, 0.0, 0.0]
        lc = [[0.0] * 4, [0.0] * 4]
        hc = [[0.0] * 4, [0.0] * 4]
        nh = 0
        for c in range(N_CARDS):
            l = loc[c]
            if l < 0 or l >= 4:
                continue
            g = CARD_G[c]
            if l <= 1:
                S[g] += W_HAND_SUPPLY * CARD_Q[c]
                hc[l][g] += 1
                nh += 1
            else:
                S[g] += CARD_Q[c]
                lc[l - 2][g] += 1
        tau = 0.7 + 0.3 * nh
        pr = []
        for g in range(4):
            x = 0.0
            for h in range(4):
                if h != g:
                    x += _sig((S[g] - S[h] + 0.5) / tau)
            i = int(x)
            if i >= 3:
                pr.append(0.0)
            else:
                f = x - i
                pr.append(PRICES[i] * (1 - f) + PRICES[i + 1] * f)
        v = [0.0, 0.0]
        for p in (0, 1):
            v[p] = sum(pr[g] * (lc[p][g] + A_HAND_VALUE * hc[p][g]) for g in range(4))
        return v[player] - v[1 - player]

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 24:
            return f"Land {cname(a)} (quantity {CARD_Q[a]} announced, good hidden until next tide)"
        if a < 48:
            return f"Inform: discard {cname(a - 24)} face-down, then name a good to ask about"
        return f"Ask the opponent how many {GOODS[a - 48]} cards they hold"

    def status_text(self, player):
        if self.deal_step < DEAL:
            return "Setup in progress."
        opp = 1 - player
        rr = min(self.round + 1, ROUNDS)
        if self.round >= ROUNDS:
            head = "Game over."
        else:
            step = "choose a card action" if self.phase in (0, 2) else "name a good for your INFORM"
            head = f"Round {rr} of {ROUNDS}; Player {self._cur_player()} to {step}."
        lines = [f"You are Player {player}. {head}"]
        lines.append("Your hand: " + (", ".join(cname(c) for c in self._hand(player)) or "(empty)"))
        if self.pend[player] is not None and self.round < ROUNDS:
            a = self.pend[player]
            lines.append(f"Your pending choice this round: {'land' if a < 24 else 'inform with'} {cname(a % 24)}"
                         + (f", asking about {GOODS[self.pgood[player]]}" if self.pgood[player] is not None else ""))
        for p in (player, opp):
            who = "Your" if p == player else "Opponent's"
            items = []
            for c in self.lines[p]:
                if p == player or self.faceup[c]:
                    tag = "" if self.faceup[c] else " (face-down)"
                    items.append(f"R{self.lround[c] + 1} {cname(c)}{tag}")
                else:
                    items.append(f"R{self.lround[c] + 1} quantity {CARD_Q[c]} ?")
            lines.append(f"{who} landing line: " + (", ".join(items) or "(none)"))
        disc = [c for c in range(N_CARDS) if self.loc[c] == DISC_LOC[player]]
        lines.append("Your discards: " + (", ".join(cname(c) for c in disc) or "(none)"))
        od = sum(1 for c in range(N_CARDS) if self.loc[c] == DISC_LOC[opp])
        lines.append(f"Opponent: {len(self._hand(opp))} cards in hand, {od} discards.")
        known = [0, 0, 0, 0]
        hidden = 0
        for p in (0, 1):
            for c in self.lines[p]:
                if p == player or self.faceup[c]:
                    known[CARD_G[c]] += CARD_Q[c]
                else:
                    hidden += CARD_Q[c]
        lines.append("Landed supply you can attribute: " + ", ".join(f"{GOODS[g]} {known[g]}" for g in range(4))
                     + f"; plus {hidden} hidden quantity of unknown good.")
        pr = exact_prices(known)
        lines.append("Prices if the game ended on that supply: " + ", ".join(
            f"{GOODS[g]} {pr[g]}" for g in range(4)))
        ans = [f"R{t + 1} {GOODS[g]}: {n}" for t, a, g, n in self.informs if a == player]
        if ans:
            lines.append("Your INFORM answers (opponent's hand count after that round): " + ", ".join(ans))
        if self.round >= ROUNDS:
            sc = self.scores()
            lines.append(f"Final scores: you {sc[player]}, opponent {sc[opp]}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        p, o = player, 1 - player
        hist = self._hist
        acts = [a for _, a, _ in hist]
        own = set(acts[HAND * p:HAND * p + HAND])
        # opponent card-action slots, one per round, in order
        slot_idx = []
        for i in range(DEAL, len(hist)):
            if hist[i][0] == o and hist[i][1] < 48:
                slot_idx.append(i)
        pending = self.pend[o] is not None and self.round < ROUNDS
        kinds = []    # ('f', card) fixed, ('q', q) face-down landed, ('x', 0) free
        fixed = set()
        for k, i in enumerate(slot_idx):
            a = acts[i]
            c = a % 24
            if pending and k == len(slot_idx) - 1:
                kinds.append(('x', 0))
            elif a < 24:
                if self.faceup[c]:
                    kinds.append(('f', c))
                    fixed.add(c)
                else:
                    kinds.append(('q', CARD_Q[c]))
            else:
                kinds.append(('x', 0))
        n_hand = sum(1 for c in range(N_CARDS) if self.loc[c] == o) - (1 if pending else 0)
        cons = [(t, g, n) for t, a, g, n in self.informs if a == p]
        pool = [c for c in range(N_CARDS) if c not in own and c not in fixed]
        ns = len(kinds)
        for _ in range(400):
            rng.shuffle(pool)
            used = [False] * len(pool)
            assign = [None] * ns
            ok = True
            for k, (kd, v) in enumerate(kinds):
                if kd == 'f':
                    assign[k] = v
                elif kd == 'q':
                    for j, c in enumerate(pool):
                        if not used[j] and CARD_Q[c] == v:
                            used[j] = True
                            assign[k] = c
                            break
                    else:
                        ok = False
                        break
            if not ok:
                continue
            rest = [pool[j] for j in range(len(pool)) if not used[j]]
            j = 0
            for k in range(ns):
                if assign[k] is None:
                    assign[k] = rest[j]
                    j += 1
            hand = rest[j:j + n_hand]
            good = True
            for t, g, n in cons:
                cnt = sum(1 for c in hand if CARD_G[c] == g)
                cnt += sum(1 for k in range(t + 1, ns) if CARD_G[assign[k]] == g)
                if cnt != n:
                    good = False
                    break
            if good:
                break
        else:
            # many INFORM constraints: randomized backtracking search instead
            res = self._dfs_assign(kinds, n_hand, cons, pool, rng)
            if res is None:
                return None  # fall back to generic replay resampling
            assign, hand = res
        new = acts[:]
        new[HAND * o:HAND * o + HAND] = assign + hand
        for k, i in enumerate(slot_idx):
            a = acts[i]
            new[i] = assign[k] + (24 if a >= 24 else 0)
        if pending and self.phase >= 2:
            # Player 0's whole choice this round is hidden from Player 1: resample type and good.
            i = slot_idx[-1]
            c = assign[-1]
            tail = acts[i + 1:]
            if acts[i] >= 24:
                tail = tail[1:]   # drop the true good choice
            if rng.random() < P_RESAMPLE_LAND:
                mid = [c]
            else:
                mid = [24 + c, 48 + rng.randrange(4)]
            new = new[:i] + mid + tail
        return self.replay(new)

    @staticmethod
    def _dfs_assign(kinds, n_hand, cons, pool, rng, max_nodes=20000):
        """Assign opponent cards (final hand first, then slots latest-first) with
        pruning on the INFORM count constraints. Returns (slot cards, hand) or None."""
        ns = len(kinds)
        # positions: ('h', None) for hand, else slot index k
        positions = [-1] * n_hand + list(range(ns - 1, -1, -1))
        npos = len(positions)
        # for each constraint, number of positions in H_t (hand + slots > t) not yet assigned
        member = [[pos == -1 or pos > t for pos in positions] for t, _, _ in cons]
        remaining = [sum(m) for m in member]
        cnt = [0] * len(cons)
        used = set()
        chosen = [None] * npos
        nodes = [0]

        def cands(i):
            k = positions[i]
            if k >= 0 and kinds[k][0] == 'f':
                return [kinds[k][1]]
            lst = [c for c in pool if c not in used and (k < 0 or kinds[k][0] == 'x' or CARD_Q[c] == kinds[k][1])]
            rng.shuffle(lst)
            return lst

        def rec(i):
            if i == npos:
                return all(cnt[j] == cons[j][2] for j in range(len(cons)))
            for c in cands(i):
                nodes[0] += 1
                if nodes[0] > max_nodes:
                    return False
                okc = True
                for j, (t, g, n) in enumerate(cons):
                    if member[j][i]:
                        remaining[j] -= 1
                        if CARD_G[c] == g:
                            cnt[j] += 1
                        if cnt[j] > n or cnt[j] + remaining[j] < n:
                            okc = False
                used.add(c)
                chosen[i] = c
                if okc and rec(i + 1):
                    return True
                used.discard(c)
                for j, (t, g, n) in enumerate(cons):
                    if member[j][i]:
                        remaining[j] += 1
                        if CARD_G[c] == g:
                            cnt[j] -= 1
            return False

        if not rec(0):
            return None
        hand = chosen[:n_hand]
        assign = [None] * ns
        for i in range(n_hand, npos):
            assign[positions[i]] = chosen[i]
        return assign, hand


class NotchFoilGame(SCGame):
    SHORT_NAME = "notch_foil"
    LONG_NAME = "Notch & Foil"
    NUM_DISTINCT_ACTIONS = 52
    MAX_CHANCE_OUTCOMES = N_CARDS
    MAX_GAME_LENGTH = 4 * ROUNDS
    STATE_CLS = NotchFoilState
    RULES = (Path(__file__).parent / "rules" / "notch_foil.md").read_text(encoding="utf-8")
