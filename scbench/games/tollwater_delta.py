"""Tollwater Delta (design cand_44): secret 3-order programs over a six-channel river delta.

Players: Player 0 = North, Player 1 = South. Player 0 leads odd rounds (1, 3, 5, 7), Player 1
leads even rounds.

Action ids (players): each order is two consecutive decisions by the same player.
  Step 1, verb: 0 SHIP, 1 GATE, 2 LOCK, 3 DIVERT-LEFT (only if the hand holds a card for channels
  2-6), 4 DIVERT-RIGHT (only if the hand holds a card for channels 1-5).
  Step 2, card: 5 + c for a hand card of channel c (0-5, shown as 1-6); DIVERT-LEFT excludes
  channel 1 and DIVERT-RIGHT excludes channel 6.
  Internally an order is stored as channel * 5 + verb.
Chance outcomes: 0-5 = the channel of the card drawn (one card per chance node, weighted by the
  drawer's remaining deck contents). Setup: Player 0 draws 6, then Player 1 draws 6. After rounds
  1-6: Player 0 draws 3, then Player 1 draws 3.

Interpretation choices
* Simultaneous programming is sequential: the leader programs slots 1, 2, 3, then the follower
  programs slots 1, 2, 3. Each programming decision is seen only by its actor; the opponent only
  learns that a slot was filled face-down. After the follower's slot 3, the six orders resolve
  automatically (leader 1, follower 1, leader 2, ...) and each is revealed publicly with its outcome.
* Card and verb as one decision would give up to 28 options (6 channels x 5 verbs - 2), so each
  order is factored into "verb" then "card" (at most 5 and 6 options). The game has exactly
  48 orders = 96 decisions. The verb step is logged only to its actor.
* Cards of one channel are identical, so hands and decks are per-channel counts. The deck order is
  realised by drawing one card at a time at a chance node with probability proportional to the
  remaining deck contents (equivalent to a shuffled deck).
* LOCK applies to every later order this round that names the channel or diverts into it,
  including the locker's own orders; a LOCK naming an already-locked channel fails (no effect).
  A SHIP that fails pays no toll. Locks clear at the end of the round.
* End: score + toll value of own gates; tie -> more gates; else draw.
* Spent cards are only ever announced in the observation log (when the order is revealed);
  status_text shows hand/deck/spent-pile sizes but never which cards anyone has spent.

Determinization: the rival's unspent multiset (4 per channel minus revealed cards) is known; the
rival's current holdings (hand plus any unrevealed programmed cards) are a uniform sample from it.
Past rival draws are reassigned to draw batches so that every revealed card was drawn before the
round it was played in. Unrevealed rival orders of the current round are sampled from the sampled
holdings, each from a softmax (temperature 1 point) over the rival's heuristic; the heuristic does
not look at the other side's unrevealed orders. Then the history is replayed.
"""

from __future__ import annotations

import math
import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

NCH = 6
COPIES = 4
ROUNDS = 8
SLOTS = 3
FLOW_ROUNDS = 7      # rounds 1-7 add a crate to every channel
DRAW_ROUNDS = 6      # draws after rounds 1-6
VERBS = ["SHIP", "GATE", "LOCK", "DIVERT-LEFT", "DIVERT-RIGHT"]
SHIP, GATE, LOCK, DLEFT, DRIGHT = range(5)
CH0 = 5              # action ids 5-10 = channel cards 1-6 (second step of an order)
NAMES = ["Player 0", "Player 1"]
SAMPLE_TEMP = 1.0     # softmax temperature (points) for sampling unrevealed rival orders


def order_name(a):
    return f"{VERBS[a % 5]} channel {a // 5 + 1}"


def resolve(crates, gown, gtoll, score, locked, p, a):
    """Resolve order `a` of player p on the given board lists (mutated in place).
    Returns (new_locked_bitmask, ok, detail)."""
    c, v = divmod(a, 5)
    bit = 1 << c
    if locked & bit:
        return locked, False, f"fails: channel {c + 1} is locked"
    if v == SHIP:
        n = crates[c]
        if n == 0:
            return locked, False, f"fails: channel {c + 1} is empty"
        crates[c] = 0
        score[p] += n
        if gown[c] == 1 - p:
            t = gtoll[c]
            score[p] -= t
            score[1 - p] += t
            return locked, True, f"succeeds: ships {n} crate{'s' if n != 1 else ''} (+{n}) and pays toll {t} to {NAMES[1 - p]}"
        return locked, True, f"succeeds: ships {n} crate{'s' if n != 1 else ''} (+{n})"
    if v == GATE:
        if gown[c] == -1:
            gown[c] = p
            gtoll[c] = 1
            return locked, True, f"succeeds: {NAMES[p]} now owns gate {c + 1} at toll 1"
        if gown[c] == p:
            if gtoll[c] >= 3:
                return locked, False, f"fails: gate {c + 1} is already at toll 3"
            gtoll[c] += 1
            return locked, True, f"succeeds: gate {c + 1} toll rises to {gtoll[c]}"
        gtoll[c] -= 1
        if gtoll[c] == 0:
            gown[c] = -1
            return locked, True, f"succeeds: gate {c + 1} is eroded to 0 and becomes unowned"
        return locked, True, f"succeeds: {NAMES[1 - p]}'s gate {c + 1} is eroded to toll {gtoll[c]}"
    if v == LOCK:
        return locked | bit, True, f"succeeds: channel {c + 1} is locked for the rest of the round"
    d = c - 1 if v == DLEFT else c + 1
    if locked & (1 << d):
        return locked, False, f"fails: target channel {d + 1} is locked"
    n = crates[c]
    if n == 0:
        return locked, False, f"fails: channel {c + 1} is empty"
    crates[c] = 0
    crates[d] += n
    return locked, True, f"succeeds: {n} crate{'s' if n != 1 else ''} move{'s' if n == 1 else ''} from channel {c + 1} to channel {d + 1}"


class TollwaterState(SCState):
    HEUR_PEEK = False
    W = (0.7, 0.6, 0.4, 0.4, 0.3, 0.25)   # pile, deck-card weight, flow, erosion, raise, unowned

    def _setup(self):
        self.crates = [2] * NCH
        self.gown = [-1] * NCH
        self.gtoll = [0] * NCH
        self.score = [0, 0]
        self.hand = [[0] * NCH, [0] * NCH]
        self.deck = [[COPIES] * NCH, [COPIES] * NCH]
        self.spent_n = [0, 0]
        self.prog = [[], []]          # programmed (unresolved) order ids this round
        self.rnd = 0                  # 0-based round index; 8 = game over
        self.draw_q = [0] * 6 + [1] * 6
        self.batch = []               # channels drawn in the current batch (for the summary line)
        self.pverb = -1               # verb chosen for the slot being programmed (-1: none yet)

    # ----- structure -----
    def leader(self):
        return self.rnd % 2

    def _cur_player(self):
        if self.draw_q:
            return pyspiel.PlayerId.CHANCE
        if self.rnd >= ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        L = self.rnd % 2
        return L if len(self.prog[L]) < SLOTS else 1 - L

    def _legal(self, player):
        h = self.hand[player]
        v = self.pverb
        if v < 0:
            out = [SHIP, GATE, LOCK]
            if any(h[1:]):
                out.append(DLEFT)
            if any(h[:-1]):
                out.append(DRIGHT)
            return out
        lo = 1 if v == DLEFT else 0
        hi = NCH - 1 if v == DRIGHT else NCH
        return [CH0 + c for c in range(lo, hi) if h[c]]

    def _orders(self, player):
        """All complete orders (channel * 5 + verb) available to `player` for the next slot."""
        h = self.hand[player]
        out = []
        for c in range(NCH):
            if h[c]:
                b = c * 5
                out.append(b)
                out.append(b + 1)
                out.append(b + 2)
                if c > 0:
                    out.append(b + 3)
                if c < NCH - 1:
                    out.append(b + 4)
        return out

    def _chance(self):
        d = self.deck[self.draw_q[0]]
        n = sum(d)
        return [(c, d[c] / n) for c in range(NCH) if d[c]]

    def _visible(self, actor, action):
        if actor >= 0:
            return (actor == 0, actor == 1)
        o = self.draw_q[0]
        return (o == 0, o == 1)

    # ----- dynamics -----
    def _round_start_msg(self):
        if self.rnd < ROUNDS:
            self.emit(None, f"Round {self.rnd + 1} of {ROUNDS} begins: {NAMES[self.leader()]} leads "
                            f"(programs first and resolves first in each slot pair).")

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            o = self.draw_q.pop(0)
            self.deck[o][a] -= 1
            self.hand[o][a] += 1
            self.batch.append(a)
            if not self.draw_q or self.draw_q[0] != o:
                cards = ", ".join(str(c + 1) for c in sorted(self.batch))
                when = "Setup" if self.rnd == 0 else f"After round {self.rnd}"
                self.emit(o, f"{when}: you draw {len(self.batch)} cards for channels {cards}.")
                self.emit(1 - o, f"{when}: opponent draws {len(self.batch)} cards (hidden from you).")
                self.batch = []
                if not self.draw_q:
                    self._round_start_msg()
            return
        opp = 1 - actor
        r = self.rnd + 1
        if self.pverb < 0:
            self.pverb = a
            self.emit(actor, f"Round {r}: slot {len(self.prog[actor]) + 1} verb chosen: "
                             f"{VERBS[a]}.")
            return
        a = (a - CH0) * 5 + self.pverb
        self.pverb = -1
        self.hand[actor][a // 5] -= 1
        self.prog[actor].append(a)
        k = len(self.prog[actor])
        self.emit(actor, f"Round {r}: you program slot {k} face-down: {order_name(a)}.")
        self.emit(opp, f"Round {r}: opponent programs slot {k} face-down.")
        if actor != self.leader() and k == SLOTS:
            self._execute()

    def _execute(self):
        L = self.leader()
        r = self.rnd + 1
        locked = 0
        for k in range(SLOTS):
            for p in (L, 1 - L):
                a = self.prog[p][k]
                locked, ok, detail = resolve(self.crates, self.gown, self.gtoll, self.score, locked, p, a)
                self.emit(None, f"Round {r}, {NAMES[p]} slot {k + 1} reveals {order_name(a)}: {detail}.")
        for p in (0, 1):
            self.spent_n[p] += SLOTS
            self.prog[p] = []
        if self.rnd < FLOW_ROUNDS:
            for c in range(NCH):
                self.crates[c] += 1
            flow = " Flow: every channel gains 1 crate."
        else:
            flow = ""
        self.emit(None, f"End of round {r}.{flow} Crates now " +
                  " ".join(f"{c + 1}:{self.crates[c]}" for c in range(NCH)) +
                  f"; scores {NAMES[0]} {self.score[0]}, {NAMES[1]} {self.score[1]}.")
        self.rnd += 1
        if self.rnd <= DRAW_ROUNDS:
            self.draw_q = [0] * SLOTS + [1] * SLOTS
        else:
            self._round_start_msg()
        if self.rnd >= ROUNDS:
            f = self.final_points()
            self.emit(None, f"Game over. Final points (score + own gate tolls): {NAMES[0]} {f[0]}, "
                            f"{NAMES[1]} {f[1]}.")

    # ----- scoring -----
    def final_points(self):
        pts = list(self.score)
        for c in range(NCH):
            if self.gown[c] >= 0:
                pts[self.gown[c]] += self.gtoll[c]
        return pts

    def _returns(self):
        f = self.final_points()
        if f[0] == f[1]:
            g = [sum(1 for c in range(NCH) if self.gown[c] == p) for p in (0, 1)]
            if g[0] == g[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if g[0] > g[1] else [-1.0, 1.0]
        return [1.0, -1.0] if f[0] > f[1] else [-1.0, 1.0]

    def heuristic(self, player):
        """Estimated final point difference for `player`. When `player` has chosen a verb but not
        yet the card, the value is that of the best completion (so the verb step is valued
        correctly by one-ply policies)."""
        v = self.pverb
        if v >= 0 and not self.draw_q and self.rnd < ROUNDS and self._cur_player() == player:
            return max(self._with_order(player, (a - CH0) * 5 + v) for a in self._legal(player))
        return self._heur(player)

    def _with_order(self, p, order):
        """_heur(p) as if p had just programmed `order` (evaluated in place, no clone)."""
        c = order // 5
        hand = self.hand[p]
        prog = self.prog[p]
        hand[c] -= 1
        prog.append(order)
        val = self._heur(p)
        prog.pop()
        hand[c] += 1
        return val

    def _heur(self, player):
        """Estimated final point difference for `player`.
        1. Resolve `player`'s own already-programmed orders of this round on a copy of the board,
           so programming choices are valued by their effect. The rival's unrevealed orders are
           not peeked at (HEUR_PEEK=False); their cards count as still in the rival's hand. This
           keeps one-ply rollout players from reading each other's hidden programs.
        2. Score + gate tolls, with gates adjusted for erosion threat / raise potential given
           the cards each side still holds for that channel.
        3. Contested crate piles: each side's expected share of a pile is proportional to its
           remaining cards for that channel (hand cards weigh more than deck cards: tempo), and a
           pile is worth less to a player who must pay the rival's toll on it."""
        me, op = player, 1 - player
        crates = self.crates[:]
        gown = self.gown[:]
        gtoll = self.gtoll[:]
        score = self.score[:]
        hm, ho = self.hand[me], self.hand[op]
        if self.rnd < ROUNDS and (self.prog[0] or self.prog[1]):
            L = self.rnd % 2
            locked = 0
            if self.HEUR_PEEK:
                for k in range(SLOTS):
                    for p in (L, 1 - L):
                        if k < len(self.prog[p]):
                            locked, _, _ = resolve(crates, gown, gtoll, score, locked, p, self.prog[p][k])
            else:
                for a in self.prog[me]:
                    locked, _, _ = resolve(crates, gown, gtoll, score, locked, me, a)
                if self.prog[op]:
                    ho = ho[:]
                    for a in self.prog[op]:
                        ho[a // 5] += 1
        wpi, wdk, wfl, wer, wra, wun = self.W
        flows_left = max(0, FLOW_ROUNDS - self.rnd)
        v = float(score[me] - score[op])
        dm, do = self.deck[me], self.deck[op]
        ngm = ngo = 0
        for c in range(NCH):
            rm = hm[c] + dm[c]
            ro = ho[c] + do[c]
            g = gown[c]
            t = gtoll[c]
            if g == me:
                ngm += 1
                v += t - wer * min(ro, t) + wra * min(rm, 3 - t)
            elif g == op:
                ngo += 1
                v -= t - wer * min(rm, t) + wra * min(ro, 3 - t)
            else:
                v += wun * (min(rm, 1) - min(ro, 1))
            wm = hm[c] + wdk * dm[c]
            wo = ho[c] + wdk * do[c]
            tot = wm + wo
            if tot <= 0:
                continue
            s = crates[c] + wfl * flows_left
            val_m = s - 2 * t if g == op else s
            val_o = s - 2 * t if g == me else s
            if val_m < 0:
                val_m = 0.0
            if val_o < 0:
                val_o = 0.0
            v += wpi * (wm * val_m - wo * val_o) / tot
        return v + 0.01 * (ngm - ngo)

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < CH0:
            k = len(self.prog[player]) + 1
            desc = {SHIP: "take all crates of a channel",
                    GATE: "build, raise or erode a channel's gate",
                    LOCK: "lock a channel for the rest of the round",
                    DLEFT: "move a channel's crates one channel left",
                    DRIGHT: "move a channel's crates one channel right"}[a]
            return f"Slot {k} verb: {VERBS[a]} ({desc}); the channel card is chosen next"
        c, v = a - CH0, self.pverb
        if v < 0:
            return f"Card for channel {c + 1}"
        ch = c + 1
        if v == SHIP:
            return f"SHIP channel {ch} (take all its crates)"
        if v == GATE:
            g = self.gown[c]
            what = "build" if g == -1 else ("raise your" if g == player else "erode the opponent's")
            return f"GATE channel {ch} ({what} gate {ch}, as the board stands now)"
        if v == LOCK:
            return f"LOCK channel {ch} (later orders naming or diverting into it this round fail)"
        d = ch - 1 if v == DLEFT else ch + 1
        return f"{VERBS[v]} channel {ch} (move its crates to channel {d})"

    def status_text(self, player):
        opp = 1 - player
        if self.draw_q:
            return "Cards are being drawn."
        lines = []
        if self.rnd >= ROUNDS:
            lines.append("The game is over.")
        else:
            L = self.leader()
            role = "you lead" if L == player else "the opponent leads"
            lines.append(f"Round {self.rnd + 1} of {ROUNDS}; {role} this round. "
                         f"Resolution order: leader 1, follower 1, leader 2, follower 2, leader 3, follower 3.")
            if self._cur_player() == player:
                k = len(self.prog[player]) + 1
                if self.pverb < 0:
                    lines.append(f"You are programming slot {k} of {SLOTS}: choose its verb.")
                else:
                    lines.append(f"You are programming slot {k} of {SLOTS}: verb {VERBS[self.pverb]} "
                                 f"chosen, now choose the channel card.")
        lines.append("Delta (channel: crates, gate):")
        for c in range(NCH):
            g = self.gown[c]
            gs = "unowned" if g == -1 else (f"YOURS toll {self.gtoll[c]}" if g == player
                                            else f"OPPONENT's toll {self.gtoll[c]}")
            lines.append(f"  {c + 1}: {self.crates[c]} crate{'s' if self.crates[c] != 1 else ''}, gate {gs}")
        f = self.final_points()
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[opp]} "
                     f"(with current gate tolls: you {f[player]}, opponent {f[opp]}).")
        h = self.hand[player]
        hs = ", ".join(f"channel {c + 1}" + (f" x{h[c]}" if h[c] > 1 else "") for c in range(NCH) if h[c])
        lines.append(f"Your hand ({sum(h)} cards): {hs if hs else 'empty'}.")
        if self.prog[player]:
            lines.append("Your program this round: " +
                         ", ".join(f"slot {k + 1} {order_name(a)}" for k, a in enumerate(self.prog[player])) + ".")
        lines.append(f"Your deck: {sum(self.deck[player])} cards; your spent pile: {self.spent_n[player]} cards.")
        lines.append(f"Opponent: hand {sum(self.hand[opp])} cards, deck {sum(self.deck[opp])}, "
                     f"spent pile {self.spent_n[opp]}, {len(self.prog[opp])} slot(s) programmed face-down this round.")
        if self.memory_aids:
            for who, p in (("Your", player), ("Opponent's", opp)):
                unspent = [COPIES - self._spent_count(p, c) for c in range(NCH)]
                lines.append(f"[memory aid] {who} unspent cards per channel (hand+deck+unrevealed program): " +
                             " ".join(f"{c + 1}:{unspent[c]}" for c in range(NCH)))
        return "\n".join(lines)

    def _spent_count(self, p, c):
        # revealed (resolved) cards of channel c = 4 - hand - deck - pending program
        return COPIES - self.hand[p][c] - self.deck[p][c] - sum(1 for a in self.prog[p] if a // 5 == c)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        hist = self._hist
        acts = [a for _, a, _ in hist]
        draw_idx = []      # history indices of the rival's draws
        order_idx = []     # history indices of the rival's orders
        for i, (actor, a, vis) in enumerate(hist):
            if actor == o:
                order_idx.append(i)
            elif actor < 0 and vis[o] and not vis[player]:
                draw_idx.append(i)
        # batch sizes of the rival's draws so far
        sizes = []
        n = len(draw_idx)
        if n:
            sizes.append(min(6, n))
            rest = n - sizes[0]
            while rest > 0:
                sizes.append(min(SLOTS, rest))
                rest -= sizes[-1]
        nb = len(sizes)
        revealed_rounds = self.rnd  # orders of rounds < rnd are resolved
        cards = []         # (deadline batch, channel)
        unspent = [COPIES] * NCH
        pend = []          # [verb index, channel index or None] of each unrevealed rival order
        for j in range(0, len(order_idx), 2):
            k = j // 2
            r = k // SLOTS
            pair = order_idx[j:j + 2]
            if r < revealed_rounds:
                c = acts[pair[1]] - CH0
                unspent[c] -= 1
                cards.append((min(r, nb - 1), c))
            else:
                pend.append(pair)
        n_hold = sum(self.hand[o]) + sum(1 for pr in pend if len(pr) == 2)
        pool = [c for c in range(NCH) for _ in range(unspent[c])]
        rng.shuffle(pool)
        hold = pool[:n_hold]
        for c in hold:
            cards.append((nb - 1, c))
        # reverse-greedy assignment of cards to draw batches respecting deadlines
        rng.shuffle(cards)
        cards.sort(key=lambda x: -x[0])   # stable: random order among equal deadlines
        assign = [None] * nb
        remaining = cards
        for b in range(nb - 1, -1, -1):
            elig = [j for j, (dl, _) in enumerate(remaining) if dl >= b]
            pick = set(rng.sample(elig, sizes[b]))
            assign[b] = [remaining[j][1] for j in pick]
            remaining = [x for j, x in enumerate(remaining) if j not in pick]
        seq = [c for b in range(nb) for c in assign[b]]
        for i, c in zip(draw_idx, seq):
            acts[i] = c
        if not pend:
            return self.replay(acts)
        # Unrevealed rival orders: sample each from a softmax over the rival's own heuristic
        # (which, by design, does not peek at the other side's pending orders).
        st = self.get_game().new_initial_state()
        verb_at = {pr[0]: pr for pr in pend}
        chan_at = {}
        for i, a in enumerate(acts):
            if i in verb_at:
                pr = verb_at[i]
                order = st._sample_order(o, rng)
                a = order % 5
                if len(pr) == 2:
                    chan_at[pr[1]] = CH0 + order // 5
            elif i in chan_at:
                a = chan_at[i]
            st.apply_action(a)
        return st

    def _sample_order(self, p, rng, temp=SAMPLE_TEMP):
        """Softmax(heuristic / temp) choice of p's next complete order."""
        orders = self._orders(p)
        vals = [self._with_order(p, a) for a in orders]
        m = max(vals)
        w = [math.exp((v - m) / temp) for v in vals]
        return rng.choices(orders, w)[0]


class TollwaterGame(SCGame):
    SHORT_NAME = "tollwater_delta"
    LONG_NAME = "Tollwater Delta"
    NUM_DISTINCT_ACTIONS = CH0 + NCH
    MAX_CHANCE_OUTCOMES = NCH
    MAX_GAME_LENGTH = 2 * ROUNDS * 2 * SLOTS + 2 * COPIES * NCH   # 96 decisions + 48 draws
    STATE_CLS = TollwaterState
    RULES = (Path(__file__).parent / "rules" / "tollwater_delta.md").read_text(encoding="utf-8")
