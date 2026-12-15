"""Lanternwalk (design cand_48): a card-driven race with hidden-colour lanterns hung in the rival's lane.

Interpretation choices (see rules/lanternwalk.md):
  * The design's first/second player are Player 0 / Player 1. Player 0's runner starts on 0,
    Player 1's on 1 (the design's tempo compensation). Spaces 1-24, the Gate is 25.
  * A turn is two decisions by the same player: an Action (Walk / Hang, or Pass when the hand is
    empty), then a Draw (Market slot 1, Market slot 2, or blind). The Draw is skipped when no card is
    available anywhere; a winning Walk ends the game at once (no draw).
  * Cards of one type are identical, so the Deck is a multiset: every draw is a chance node whose
    outcome is the card type (probability proportional to the copies left in the Deck). Deal is item
    by item: Player 0's 5 cards, Player 1's 5, then Market slots 1 and 2. A taken Market slot is
    refilled from the Deck right after the draw (an empty slot is refilled at the next Market refill
    or draw that finds cards available).
  * When a card must come from an empty Deck, the discard pile (walked cards and snuffed lanterns,
    all of which were shown publicly) becomes the new Deck; this is announced. If both are empty the
    draw / refill does not happen.
  * Walk: the runner moves space by space up to the card's value; entering a lantern space with a
    matching colour snuffs it (shown, discarded) and continues, a different colour stops the runner
    on the space before (both players learn "not that colour"). Reaching 25 wins at once.
  * Hang: target = opponent's runner + value; legal if the target is <= 24 and holds no lantern.
    The hanger sees the colour once (in their log); the victim learns only value and space.
  * Turn cap: 40 turns per player (80 in total). Then the runner further along wins; equal = draw.
  * Memory core (brief point 3): lantern values, own lantern colours, failed crossings and all
    revealed cards appear only in the observation log; status_text shows positions, lantern
    locations (face-down), own hand, Market and counts.
  * Resampler (design's sampler, at type level): the opponent's hand is tracked as known items
    (Market takes) plus unknown tokens (deal and blind draws). Each opponent Walk removes a matching
    known card or pins a token (known cards weighted 16x, roughly the posterior odds); each opponent
    Hang removes a known card of that value whose colour fits the lantern's public constraints
    (excluded colours from failed crossings, or the revealed colour if snuffed) or constrains a token
    to that value and those colours. Tokens are then given types drawn from the unseen copies of their
    shuffle epoch (epoch 0 = all 48 cards; after a reshuffle, the publicly known discard pile minus
    the draws the resampling player saw). Retries 40 times, then keeps the true world.
  * Heuristic: estimated race margin in spaces = 2.5 x (opponent's expected remaining turns - own),
    +-0.5 turn for whoever acts next. Remaining turns = distance minus a hand-quality bonus
    (0.5 x (hand value - 2.5 per card)) over 2.5 per turn, plus a cost per lantern ahead (0.25 turn if
    a hand card of its colour is available for it, else up to 1.2 turns for an adjacent lantern,
    decaying with distance), at least 1 turn, at least 2 unless some hand card reaches the Gate
    through the lanterns ahead. At the end: the capped position difference.

Action ids (players):
  0-15   Walk with card type t (t = colour*4 + value-1; colours Red, Gold, Jade, Violet)
  16-31  Hang card type t-16 on the opponent's lane, value spaces ahead of their runner
  32-33  Draw: take Market slot 1 / slot 2
  34     Draw: blind from the Deck
  35     Pass (only when the hand is empty during the Action)
Chance outcomes: card type 0-15.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

COLOURS = ["Red", "Gold", "Jade", "Violet"]
N_TYPES = 16
COPIES = 3
GATE = 25
TURNS = 80            # 40 per player
HAND = 5
WALK0, HANG0, TAKE0, BLIND, PASS = 0, 16, 32, 34, 35
SPEED = 2.5
# pending chance tasks: kind*2 + idx
T_DEAL, T_BLIND, T_MKT = 0, 1, 2
# hand events (resampler)
E_DRAW, E_TAKE, E_WALK, E_HANG = 0, 1, 2, 3

DECAY = [0.95 * 0.75 ** (max(0, d - 1) / 2.5) for d in range(30)]


def col(t):
    return t >> 2


def val(t):
    return (t & 3) + 1


def cname(t):
    return f"{COLOURS[t >> 2]} {(t & 3) + 1}"


class LanternwalkState(SCState):
    def _setup(self):
        self.hands = [[0] * N_TYPES, [0] * N_TYPES]
        self.pos = [0, 1]
        self.lane = [[-1] * (GATE + 1), [-1] * (GATE + 1)]     # card type of lantern or -1
        self.lser = [[-1] * (GATE + 1), [-1] * (GATE + 1)]     # lantern serial id
        self.lan_excl = []        # per serial: mask of colours publicly excluded
        self.lan_snuff = []       # per serial: revealed type when snuffed, else -1
        self.market = [-1, -1]
        self.deck = [COPIES] * N_TYPES
        self.discard = [0] * N_TYPES
        self.ecaps = [tuple([COPIES] * N_TYPES)]
        self.pending = [T_DEAL * 2 + 0] * HAND + [T_DEAL * 2 + 1] * HAND + [T_MKT * 2, T_MKT * 2 + 1]
        self.draws = []           # (hidx, epoch, receiver or -1 for public, type)
        self.hev = []             # (kind, player, type, hidx, extra)
        self.turn = 0
        self.phase = 0            # 0 = action, 1 = draw
        self.winner = -1          # -1 none, 0/1 winner, 2 = ended by turn cap
        self.setup_done = False

    # ----- structure -----
    def _cur_player(self):
        if self.winner >= 0:
            return pyspiel.PlayerId.TERMINAL
        if self.pending:
            return pyspiel.PlayerId.CHANCE
        return self.turn & 1

    def _legal(self, player):
        h = self.hands[player]
        if self.phase == 0:
            acts = [t for t in range(N_TYPES) if h[t]]
            if not acts:
                return [PASS]
            o = 1 - player
            po = self.pos[o]
            lo = self.lane[o]
            for t in range(N_TYPES):
                if h[t]:
                    tgt = po + (t & 3) + 1
                    if tgt <= GATE - 1 and lo[tgt] < 0:
                        acts.append(HANG0 + t)
            return acts
        acts = []
        if self.market[0] >= 0:
            acts.append(TAKE0)
        if self.market[1] >= 0:
            acts.append(TAKE0 + 1)
        if sum(self.deck) + sum(self.discard) > 0:
            acts.append(BLIND)
        return acts

    def _chance(self):
        d = self.deck
        n = sum(d)
        return [(t, d[t] / n) for t in range(N_TYPES) if d[t]]

    def _visible(self, actor, action):
        if actor >= 0:
            if HANG0 <= action < TAKE0:
                return (actor == 0, actor == 1)
            return (True, True)
        task = self.pending[0]
        kind, idx = task >> 1, task & 1
        if kind == T_MKT:
            return (True, True)
        return (idx == 0, idx == 1)

    # ----- helpers -----
    def _settle(self):
        """Resolve empty-deck situations before the next chance node."""
        while self.pending and sum(self.deck) == 0:
            n = sum(self.discard)
            if n > 0:
                self.deck = self.discard
                self.discard = [0] * N_TYPES
                self.ecaps.append(tuple(self.deck))
                self.emit(None, f"The Deck is empty: the discard pile ({n} cards) is shuffled into a new Deck.")
            else:
                task = self.pending.pop(0)
                kind, idx = task >> 1, task & 1
                if kind == T_MKT:
                    self.emit(None, f"No card is available to refill Market slot {idx + 1}.")
                else:
                    self.emit(None, f"No card is available for Player {idx} to draw.")

    def _end_turn(self):
        self.phase = 0
        self.turn += 1
        if self.turn >= TURNS:
            self.pending = []
            self.winner = 2
            self.emit(None, f"The turn limit is reached: Player 0 is on space {self.pos[0]}, "
                            f"Player 1 on space {self.pos[1]}.")
            return
        for i in (0, 1):
            if self.market[i] < 0 and sum(self.deck) + sum(self.discard) > 0:
                self.pending.append(T_MKT * 2 + i)
        self._settle()

    def _tno(self):
        return f"Turn {self.turn + 1} (Player {self.turn & 1})"

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            task = self.pending.pop(0)
            kind, idx = task >> 1, task & 1
            self.deck[a] -= 1
            hidx = len(self._hist)
            ep = len(self.ecaps) - 1
            if kind == T_MKT:
                self.market[idx] = a
                self.draws.append((hidx, ep, -1, a))
                if self.setup_done:
                    self.emit(None, f"Market slot {idx + 1} is refilled with {cname(a)}.")
                else:
                    self.emit(None, f"Setup: Market slot {idx + 1} shows {cname(a)}.")
            else:
                self.hands[idx][a] += 1
                self.draws.append((hidx, ep, idx, a))
                self.hev.append((E_DRAW, idx, a, hidx, ep))
                if kind == T_DEAL:
                    self.emit(idx, f"Setup: you are dealt {cname(a)}.")
                else:
                    self.emit(idx, f"You draw {cname(a)} blind from the Deck.")
            if not self.setup_done and not self.pending:
                self.setup_done = True
                self.emit(None, "Setup: each player holds 5 cards. Player 0's runner is on space 0, "
                                "Player 1's on space 1. Player 0 moves first.")
            self._settle()
            return
        q = actor
        o = 1 - q
        h = self.hands[q]
        if self.phase == 0:
            if a == PASS:
                self.emit(None, f"{self._tno()}: Player {q} has no cards and passes.")
            elif a < HANG0:
                self._walk(q, a)
                if self.winner >= 0:
                    return
            else:
                t = a - HANG0
                h[t] -= 1
                v = val(t)
                tgt = self.pos[o] + v
                self.lane[o][tgt] = t
                s = len(self.lan_excl)
                self.lser[o][tgt] = s
                self.lan_excl.append(0)
                self.lan_snuff.append(-1)
                self.hev.append((E_HANG, q, t, len(self._hist), s))
                self.emit(q, f"{self._tno()}: you hang {cname(t)} face-down as a lantern on space {tgt} "
                             f"of Player {o}'s lane ({v} ahead of their runner).")
                self.emit(o, f"{self._tno()}: Player {q} hangs a value-{v} lantern face-down on space {tgt} "
                             f"of your lane ({v} ahead of your runner).")
            self.phase = 1
            if not self._legal(q):
                self.emit(None, f"No card is available for Player {q} to draw.")
                self._end_turn()
            return
        # draw phase
        if a == BLIND:
            self.emit(None, f"Player {q} draws blind from the Deck.")
            self.pending.append(T_BLIND * 2 + q)
        else:
            i = a - TAKE0
            m = self.market[i]
            self.market[i] = -1
            h[m] += 1
            self.hev.append((E_TAKE, q, m, len(self._hist), 0))
            self.emit(None, f"Player {q} takes {cname(m)} from Market slot {i + 1}.")
        self._end_turn()

    def _walk(self, q, t):
        h = self.hands[q]
        h[t] -= 1
        c = col(t)
        v = val(t)
        lane = self.lane[q]
        start = self.pos[q]
        p = start
        notes = []
        self.hev.append((E_WALK, q, t, len(self._hist), 0))
        for _ in range(v):
            nxt = p + 1
            if nxt >= GATE:
                p = GATE
                break
            L = lane[nxt]
            if L >= 0:
                s = self.lser[q][nxt]
                if col(L) == c:
                    lane[nxt] = -1
                    self.lser[q][nxt] = -1
                    self.discard[L] += 1
                    self.lan_snuff[s] = L
                    notes.append(f"snuffs the lantern on space {nxt}, which was {cname(L)}")
                    p = nxt
                else:
                    self.lan_excl[s] |= 1 << c
                    notes.append(f"is stopped by the lantern on space {nxt}, which is not {COLOURS[c]}")
                    break
            else:
                p = nxt
        self.pos[q] = p
        self.discard[t] += 1
        mid = (", " + ", then ".join(notes)) if notes else ""
        if p >= GATE:
            self.winner = q
            self.pending = []
            self.emit(None, f"{self._tno()}: Player {q} walks with {cname(t)} from space {start}{mid}, "
                            f"and reaches the Gate. Player {q} wins.")
        else:
            self.emit(None, f"{self._tno()}: Player {q} walks with {cname(t)} from space {start}{mid}; "
                            f"the runner is now on space {p}.")

    # ----- scoring -----
    def _returns(self):
        w = self.winner
        if w == 2:
            if self.pos[0] == self.pos[1]:
                return [0.0, 0.0]
            w = 0 if self.pos[0] > self.pos[1] else 1
        return [1.0, -1.0] if w == 0 else [-1.0, 1.0]

    def _turns_needed(self, q):
        h = self.hands[q]
        pos = self.pos[q]
        R = GATE - pos
        n = 0
        hs = 0
        cols = [0, 0, 0, 0]
        best = [0, 0, 0, 0]      # highest value held per colour
        for t in range(N_TYPES):
            k = h[t]
            if k:
                n += k
                v = (t & 3) + 1
                hs += k * v
                c = t >> 2
                cols[c] += k
                if v > best[c]:
                    best[c] = v
        cost = 0.0
        lane = self.lane[q]
        lcols = 0
        for s in range(pos + 1, GATE):
            L = lane[s]
            if L >= 0:
                c = L >> 2
                lcols |= 1 << c
                if cols[c] > 0:
                    cols[c] -= 1
                    cost += 0.25
                else:
                    cost += 0.25 + DECAY[s - pos]
        # can some hand card reach the Gate next turn?
        can = False
        for c in range(4):
            if best[c] >= R and not (lcols & ~(1 << c)):
                can = True
                break
        if can:
            return 1.0
        T = (R - 0.5 * (hs - SPEED * n)) / SPEED
        if T < 1.0:
            T = 1.0
        T += cost
        return T if T > 2.0 else 2.0

    def heuristic(self, player):
        o = 1 - player
        if self.winner >= 0:
            return float(min(self.pos[player], GATE) - min(self.pos[o], GATE))
        tp = self._turns_needed(player)
        to = self._turns_needed(o)
        if self.pending or self.phase == 0:
            nxt = self.turn & 1
        else:
            nxt = 1 - (self.turn & 1)
        d = to - tp + (0.5 if nxt == player else -0.5)
        return SPEED * d

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < HANG0:
            v = val(a)
            return (f"Walk with {cname(a)} (from space {self.pos[player]}, up to space "
                    f"{min(self.pos[player] + v, GATE)} unless a lantern stops you)")
        if a < TAKE0:
            t = a - HANG0
            o = 1 - player
            return (f"Hang {cname(t)} as a face-down lantern on space {self.pos[o] + val(t)} of the "
                    f"opponent's lane")
        if a < BLIND:
            i = a - TAKE0
            m = self.market[i]
            return f"Draw: take Market slot {i + 1}" + (f" ({cname(m)})" if m >= 0 else "")
        if a == BLIND:
            return "Draw: take the top Deck card blind"
        return "Pass (you have no cards)"

    def status_text(self, player):
        if not self.setup_done:
            return "Setup in progress."
        o = 1 - player
        lines = []
        if self.winner >= 0:
            lines.append("The game is over.")
        else:
            cur = self.turn & 1
            ph = "Action (Walk or Hang)" if self.phase == 0 else "Draw"
            who = "your" if cur == player else "the opponent's"
            lines.append(f"Turn {self.turn + 1} of {TURNS}; {who} turn, {ph} step. You are Player {player}.")
        lines.append(f"Your runner: space {self.pos[player]}. Opponent's runner: space {self.pos[o]}. "
                     f"Gate: {GATE}.")
        for q, name in ((player, "your lane"), (o, "the opponent's lane")):
            sp = [str(s) for s in range(1, GATE) if self.lane[q][s] >= 0]
            lines.append(f"Face-down lanterns on {name}: " + (", ".join(f"space {s}" for s in sp) if sp else "none"))
        hand = [cname(t) for t in range(N_TYPES) for _ in range(self.hands[player][t])]
        lines.append("Your hand: " + (", ".join(hand) if hand else "(empty)"))
        mk = [f"slot {i + 1}: {cname(m)}" if m >= 0 else f"slot {i + 1}: empty" for i, m in enumerate(self.market)]
        lines.append("Market: " + "; ".join(mk))
        lines.append(f"Deck: {sum(self.deck)} cards; discard pile: {sum(self.discard)} cards (face-down); "
                     f"opponent's hand: {sum(self.hands[o])} cards.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        base = [list(c) for c in self.ecaps]
        for hidx, ep, rcv, t in self.draws:
            if rcv != o:
                base[ep][t] -= 1
        acts = self.history_actions()
        for _ in range(40):
            res = self._sample(o, rng, base)
            if res is None:
                continue
            new = acts[:]
            for hidx, a in res:
                new[hidx] = a
            return self.replay(new)
        return self.clone()

    def _sample(self, o, rng, base):
        hand = []        # known type (>= 0) or ~token_index (< 0)
        toks = []        # [hidx, epoch, pinned type, value (0 = free), colour mask]
        hangs = []       # (hidx, known type or ~token)
        for kind, q, t, hidx, ex in self.hev:
            if q != o:
                continue
            if kind == E_DRAW:
                hand.append(~len(toks))
                toks.append([hidx, ex, -1, 0, 15])
            elif kind == E_TAKE:
                hand.append(t)
            elif kind == E_WALK:
                w = [16.0 if x == t else (1.0 if x < 0 else 0.0) for x in hand]
                i = _wpick(rng, w)
                if i < 0:
                    return None
                x = hand.pop(i)
                if x < 0:
                    toks[~x][2] = t
            else:
                v = val(t)
                s = ex
                sn = self.lan_snuff[s]
                mask = (1 << col(sn)) if sn >= 0 else (15 & ~self.lan_excl[s])
                nm = bin(mask).count("1")
                w = []
                for x in hand:
                    if x >= 0:
                        w.append(16.0 if (val(x) == v and (mask >> col(x)) & 1) else 0.0)
                    else:
                        w.append(nm / 4.0)
                i = _wpick(rng, w)
                if i < 0:
                    return None
                x = hand.pop(i)
                if x < 0:
                    toks[~x][3] = v
                    toks[~x][4] = mask
                hangs.append((hidx, x))
        cap = [c[:] for c in base]
        order = list(range(len(toks)))
        rng.shuffle(order)
        order.sort(key=lambda i: 0 if toks[i][2] >= 0 else (1 if toks[i][3] else 2))
        typ = [-1] * len(toks)
        for i in order:
            hidx, ep, pin, v, mask = toks[i]
            cp = cap[ep]
            if pin >= 0:
                if cp[pin] <= 0:
                    return None
                t = pin
            else:
                cand = []
                wts = []
                for t in range(N_TYPES):
                    if cp[t] > 0 and (v == 0 or ((t & 3) + 1 == v and (mask >> (t >> 2)) & 1)):
                        cand.append(t)
                        wts.append(cp[t])
                if not cand:
                    return None
                t = cand[_wpick(rng, wts)]
            cp[t] -= 1
            typ[i] = t
        res = [(toks[i][0], typ[i]) for i in range(len(toks))]
        for hidx, x in hangs:
            res.append((hidx, HANG0 + (x if x >= 0 else typ[~x])))
        return res


def _wpick(rng, w):
    tot = sum(w)
    if tot <= 0:
        return -1
    r = rng.random() * tot
    for i, x in enumerate(w):
        r -= x
        if r < 0 and x > 0:
            return i
    for i in range(len(w) - 1, -1, -1):
        if w[i] > 0:
            return i
    return -1


class LanternwalkGame(SCGame):
    SHORT_NAME = "lanternwalk"
    LONG_NAME = "Lanternwalk"
    NUM_DISTINCT_ACTIONS = 36
    MAX_CHANCE_OUTCOMES = N_TYPES
    MAX_GAME_LENGTH = 2 * TURNS
    STATE_CLS = LanternwalkState
    RULES = (Path(__file__).parent / "rules" / "lanternwalk.md").read_text(encoding="utf-8")
