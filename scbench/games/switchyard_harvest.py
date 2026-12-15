"""Switchyard Harvest (design cand_18).

Players are numbered 0 (design "Player 1", starts Harvest 1) and 1 (design
"Player 2", starts Harvest 2).

Turn structure: 2 Harvests x 11 turns. In Harvest 1 Player 0 takes turns
1,3,...,11; in Harvest 2 Player 1 does. Each turn is a throw decision
(followed immediately by the automatic advance), then on turns 1-8 a
dispatch decision by the same player. 22 throws + 16 dispatches = 38
decisions in every game (no early end).

Action ids (players):
  0      pass (no throw)
  1-7    throw switch S1-S7 (costs 1 lever token)
  8-11   dispatch a Wheat / Corn / Grape / Apple wagon onto S1
Chance outcomes (setup step, all public except the hands):
  0-7    crop (0-3) of silo A..H; probabilities make the layout uniform over
         all layouts where each crop has two silos that never share a
         level-3 switch
  8-11   value pair of crop 0..3: 0 -> (2,5), 1 -> (5,2), 2 -> (3,4),
         3 -> (4,3), listed as (lower-letter silo, higher-letter silo)
  12-18  initial setting of S1..S7 (0 = Left, 1 = Right)
  19-27  Player 0's 9 wagons, one at a time, crop with probability
         proportional to the copies left in the 24-card pool
  28-36  Player 1's 9 wagons likewise; the 6 leftover cards are unused.

Interpretation choices:
* Tree: switch Sk sends Left to S(2k), Right to S(2k+1); S4-S7 send to silos
  (S4 -> A/B, S5 -> C/D, S6 -> E/F, S7 -> G/H).
* A throw decision is always offered; with no tokens left, pass is the only
  legal action.
* A player's dealt hand is reported once, as a whole, after their 9th card.
  The public setup (silos and switches) is reported once after step 18.
* Silo award at game end: strictly more matching wagons wins the effective
  value max(0, base - spoilage). Total = deliveries + silo awards; ties broken
  by matching deliveries, then draw.
* No rule adjustment was made.

Heuristic: deliveries plus silo majorities with every wagon in transit
projected along the current switches, after the next thrower's best single
flip (if it is worth more than a token); majorities with a small lead are
discounted while much of the game remains; plus 0.45 per usable token.
"""

from __future__ import annotations

import itertools
import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

CROPS = ["Wheat", "Corn", "Grape", "Apple"]
SILOS = "ABCDEFGH"
VALUE_PAIRS = [(2, 5), (5, 2), (3, 4), (4, 3)]
HAND = 9
TOKENS = 6
TURNS = 11          # per harvest
DISPATCH_TURNS = 8
A_PASS = 0
A_DISP = 8
S_VALUES = 8
S_SWITCH = 12
S_HAND0 = 19
S_HAND1 = 28
SETUP = 37
LR = "LR"


def _layouts():
    out = []
    for perm in set(itertools.permutations([0, 0, 1, 1, 2, 2, 3, 3])):
        if all(perm[2 * j] != perm[2 * j + 1] for j in range(4)):
            out.append(perm)
    return out


_LAYOUTS = _layouts()
_PREFIX = {}
for _lay in _LAYOUTS:
    for _k in range(9):
        _PREFIX[_lay[:_k]] = _PREFIX.get(_lay[:_k], 0) + 1


def art(c):
    return ("an " if CROPS[c][0] in "AEIOU" else "a ") + CROPS[c]


def _route(sw, node):
    """Path of nodes from `node` to a silo under switch settings sw; returns (nodes, silo)."""
    path = []
    while node < 8:
        path.append(node)
        node = 2 * node + sw[node]
    return path, node - 8


class SwitchyardState(SCState):
    def _setup(self):
        self.step = 0                       # setup chance step
        self.crop = [0] * 8                 # silo crops
        self.base = [0] * 8                 # silo base values
        self.sw = [0] * 8                   # index 1..7 used
        self.hand = [[0] * 4, [0] * 4]
        self.dealt = [[0] * 4, [0] * 4]
        self.tokens = [TOKENS, TOKENS]
        self.net = [-1] * 8                 # node -> owner*4+crop, -1 empty
        self.match = [[0] * 8, [0] * 8]
        self.spoil = [0] * 8
        self.deliv = [0, 0]
        self.arrived = 0
        self.harvest = 0
        self.turn = 0                       # 0..10 within harvest
        self.phase = 0                      # 0 throw, 1 dispatch

    # ----- structure -----
    def _active(self):
        return (self.turn % 2) ^ self.harvest

    def _cur_player(self):
        if self.step < SETUP:
            return pyspiel.PlayerId.CHANCE
        if self.harvest >= 2:
            return pyspiel.PlayerId.TERMINAL
        return self._active()

    def _legal(self, player):
        if self.phase == 1:
            h = self.hand[player]
            return [A_DISP + c for c in range(4) if h[c] > 0]
        if self.tokens[player] > 0:
            return list(range(8))
        return [A_PASS]

    def _chance(self):
        k = self.step
        if k < 8:
            pre = tuple(self.crop[:k])
            tot = _PREFIX[pre]
            outs = []
            for c in range(4):
                n = _PREFIX.get(pre + (c,), 0)
                if n:
                    outs.append((c, n / tot))
            return outs
        if k < S_SWITCH:
            return [(i, 0.25) for i in range(4)]
        if k < S_HAND0:
            return [(0, 0.5), (1, 0.5)]
        rem = [6 - self.dealt[0][c] - self.dealt[1][c] for c in range(4)]
        tot = sum(rem)
        return [(c, rem[c] / tot) for c in range(4) if rem[c] > 0]

    def _visible(self, actor, action):
        if actor >= 0:
            if action >= A_DISP:
                return (actor == 0, actor == 1)
            return (True, True)
        k = self.step
        if k < S_HAND0:
            return (True, True)
        owner = 0 if k < S_HAND1 else 1
        return (owner == 0, owner == 1)

    def _tlabel(self):
        return f"Harvest {self.harvest + 1}, turn {self.turn + 1}"

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            self._do_chance(a)
            return
        if self.phase == 0:
            lab = self._tlabel()
            if a == A_PASS:
                self.emit(None, f"{lab}: Player {actor} passes (no throw).")
            else:
                self.tokens[actor] -= 1
                self.sw[a] ^= 1
                self.emit(None, f"{lab}: Player {actor} throws S{a}, now pointing {LR[self.sw[a]]} "
                                f"({self.tokens[actor]} token(s) left).")
            self._advance()
            if self.turn < DISPATCH_TURNS:
                self.phase = 1
            else:
                self._end_turn()
            return
        c = a - A_DISP
        self.hand[actor][c] -= 1
        self.net[1] = actor * 4 + c
        self.emit(actor, f"{self._tlabel()}: You (Player {actor}) dispatch {art(c)} wagon onto S1.")
        self.emit(1 - actor, f"{self._tlabel()}: Player {actor} dispatches a face-down wagon onto S1.")
        self.phase = 0
        self._end_turn()

    def _end_turn(self):
        self.turn += 1
        if self.turn >= TURNS:
            self.turn = 0
            self.harvest += 1

    def _advance(self):
        net, sw = self.net, self.sw
        for node in (7, 6, 5, 4, 3, 2, 1):
            w = net[node]
            if w < 0:
                continue
            net[node] = -1
            nxt = 2 * node + sw[node]
            if nxt < 8:
                net[nxt] = w
                continue
            s = nxt - 8
            owner, c = divmod(w, 4)
            self.arrived += 1
            if c == self.crop[s]:
                self.match[owner][s] += 1
                self.deliv[owner] += 1
                self.emit(None, f"Player {owner}'s wagon arrives at silo {SILOS[s]} ({CROPS[self.crop[s]]}): "
                                f"it is {CROPS[c]}, a match. Player {owner} scores 1 point.")
            else:
                self.spoil[s] += 1
                self.emit(None, f"Player {owner}'s wagon arrives at silo {SILOS[s]} ({CROPS[self.crop[s]]}): "
                                f"it is {CROPS[c]}, spoilage (silo {SILOS[s]} effective value now "
                                f"{max(0, self.base[s] - self.spoil[s])}).")

    def _do_chance(self, a):
        k = self.step
        if k < 8:
            self.crop[k] = a
        elif k < S_SWITCH:
            c = k - S_VALUES
            v = VALUE_PAIRS[a]
            idx = [s for s in range(8) if self.crop[s] == c]
            self.base[idx[0]], self.base[idx[1]] = v
        elif k < S_HAND0:
            self.sw[k - S_SWITCH + 1] = a
            if k == S_HAND0 - 1:
                silos = ", ".join(f"{SILOS[s]}={CROPS[self.crop[s]]} {self.base[s]}" for s in range(8))
                sws = ", ".join(f"S{i}={LR[self.sw[i]]}" for i in range(1, 8))
                self.emit(None, f"Setup: silos {silos}. Switches {sws}.")
        else:
            owner = 0 if k < S_HAND1 else 1
            self.hand[owner][a] += 1
            self.dealt[owner][a] += 1
            if k == S_HAND0 + HAND - 1 or k == S_HAND1 + HAND - 1:
                self.emit(owner, f"Setup: your 9 wagons are {self._fmt(self.hand[owner])}.")
        self.step += 1

    @staticmethod
    def _fmt(counts):
        parts = [f"{counts[c]} {CROPS[c]}" for c in range(4) if counts[c]]
        return ", ".join(parts) if parts else "none"

    # ----- scoring -----
    def silo_awards(self, match=None, spoil=None):
        match = match or self.match
        spoil = spoil or self.spoil
        pts = [0, 0]
        for s in range(8):
            m0, m1 = match[0][s], match[1][s]
            if m0 != m1:
                pts[0 if m0 > m1 else 1] += max(0, self.base[s] - spoil[s])
        return pts

    def totals(self):
        aw = self.silo_awards()
        return [self.deliv[0] + aw[0], self.deliv[1] + aw[1]]

    def _returns(self):
        t = self.totals()
        if t[0] == t[1]:
            d = self.deliv
            if d[0] == d[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if d[0] > d[1] else [-1.0, 1.0]
        return [1.0, -1.0] if t[0] > t[1] else [-1.0, 1.0]

    def _turns_left(self):
        return (1 - self.harvest) * TURNS + (TURNS - self.turn) if self.harvest < 2 else 0

    TOKEN_V = 0.45  # value of a lever token while turns remain

    def _proj(self, sw, frac):
        """Projected (Player 0 minus Player 1) points if every wagon in transit follows `sw`."""
        m0 = self.match[0][:]
        m1 = self.match[1][:]
        sp = self.spoil[:]
        val = float(self.deliv[0] - self.deliv[1])
        net, crop = self.net, self.crop
        for node in (7, 6, 5, 4, 3, 2, 1):
            w = net[node]
            if w < 0:
                continue
            n = node
            while n < 8:
                n = 2 * n + sw[n]
            s = n - 8
            if (w & 3) == crop[s]:
                if w < 4:
                    m0[s] += 1
                    val += 1
                else:
                    m1[s] += 1
                    val -= 1
            else:
                sp[s] += 1
        base = self.base
        for s in range(8):
            d = m0[s] - m1[s]
            if d == 0:
                continue
            v = base[s] - sp[s]
            if v <= 0:
                continue
            ad = d if d > 0 else -d
            c0 = 0.55 if ad == 1 else (0.85 if ad == 2 else 1.0)
            v *= 1.0 - (1.0 - c0) * frac
            val += v if d > 0 else -v
        return val

    def heuristic(self, player):
        """Projected final score difference: deliveries and silo majorities with every wagon in
        transit following the current switches (after the next thrower's best single flip),
        majorities discounted by how much of the game remains, plus token value."""
        if self.step < SETUP:
            return 0.0
        frac = max(0.0, (16 - self.arrived) / 16.0)
        tl = self._turns_left()
        tv = self.TOKEN_V * min(1.0, tl / 8.0)
        sw = self.sw
        val = self._proj(sw, frac)           # Player 0 perspective
        tok = self.tokens[:]
        if self.harvest < 2:
            nxt = self._active() if self.phase == 0 else 1 - self._active()
            if tok[nxt] > 0:
                sign = 1.0 if nxt == 0 else -1.0
                cand = set()
                for node in range(1, 8):
                    if self.net[node] >= 0:
                        n = node
                        while n < 8:
                            cand.add(n)
                            n = 2 * n + sw[n]
                best, bv = 0, val
                sw2 = sw[:]
                for k in cand:
                    sw2[k] ^= 1
                    v = self._proj(sw2, frac)
                    sw2[k] ^= 1
                    if sign * (v - bv) > 0:
                        best, bv = k, v
                if best and sign * (bv - val) > tv:
                    val = bv
                    tok[nxt] -= 1
        own_left = (tl + 1) // 2
        val += tv * (min(tok[0], own_left) - min(tok[1], own_left))
        return val if player == 0 else -val

    # ----- presentation -----
    def _route_str(self, node):
        path, s = _route(self.sw, node)
        hops = " -> ".join(f"S{n}({LR[self.sw[n]]})" for n in path)
        return f"{hops} -> silo {SILOS[s]} ({CROPS[self.crop[s]]} {self.base[s]})"

    def _action_str(self, player, a):
        if self.step < SETUP:
            return f"Setup outcome {a}"
        if a == A_PASS:
            return "Pass (no throw, keep your tokens)"
        if a < A_DISP:
            cur = self.sw[a]
            sw2 = self.sw[:]
            sw2[a] ^= 1
            nxt = 2 * a + sw2[a]
            dest = f"S{nxt}" if nxt < 8 else f"silo {SILOS[nxt - 8]}"
            return (f"Throw S{a} from {LR[cur]} to {LR[1 - cur]} (it will send wagons to {dest}; "
                    f"costs 1 token, {self.tokens[player] - 1} left)")
        c = a - A_DISP
        return f"Dispatch {art(c)} wagon onto S1 (current route: {self._route_str(1)})"

    def status_text(self, player):
        if self.step < SETUP:
            return "Setup in progress."
        o = 1 - player
        L = []
        if self.harvest >= 2:
            L.append("Game over.")
        else:
            ph = "throw step (then advance)" if self.phase == 0 else "dispatch step"
            kind = "dispatch turn" if self.turn < DISPATCH_TURNS else "flush turn (no dispatch)"
            L.append(f"You are Player {player}. {self._tlabel()} of 11 ({kind}); Player {self._active()} "
                     f"to act, {ph}.")
        L.append(f"Tokens: you {self.tokens[player]}, opponent {self.tokens[o]}. "
                 f"Delivery points: you {self.deliv[player]}, opponent {self.deliv[o]}.")
        s = self.sw
        L.append("Switch tree (Sk: L goes to S2k, R to S2k+1; S4..S7 feed silos):")
        L.append(f"  S1={LR[s[1]]} | S2={LR[s[2]]} S3={LR[s[3]]} | S4={LR[s[4]]}(A/B) S5={LR[s[5]]}(C/D) "
                 f"S6={LR[s[6]]}(E/F) S7={LR[s[7]]}(G/H)")
        wl = []
        for node in range(1, 8):
            w = self.net[node]
            if w < 0:
                continue
            owner, c = divmod(w, 4)
            who = f"your {CROPS[c]} wagon" if owner == player else "opponent's hidden wagon"
            wl.append(f"  at S{node}: {who}; route now {self._route_str(node)}")
        L.append("Wagons in transit:" + ("\n" + "\n".join(wl) if wl else " none"))
        L.append("Silos (base, spoilage -> effective; matching wagons you/opp):")
        for i in range(8):
            mp, mo = self.match[player][i], self.match[o][i]
            lead = "you lead" if mp > mo else ("opp leads" if mo > mp else "tied")
            L.append(f"  {SILOS[i]} {CROPS[self.crop[i]]}: base {self.base[i]}, spoil {self.spoil[i]} -> "
                     f"{max(0, self.base[i] - self.spoil[i])}; {mp}/{mo} ({lead})")
        aw = self.silo_awards()
        L.append(f"If the game ended now: you {self.deliv[player] + aw[player]}, "
                 f"opponent {self.deliv[o] + aw[o]}.")
        L.append(f"Your hand: {self._fmt(self.hand[player])}.")
        rev = [0] * 4
        for w in self._opp_revealed(player):
            rev[w] += 1
        unk = [6 - self.dealt[player][c] - rev[c] for c in range(4)]
        k = sum(1 for w in self.net if w >= 0 and w // 4 == o)
        h = sum(self.hand[o])
        if not self.memory_aids:
            L.append(f"Opponent: {h} cards in hand + {k} hidden wagons in transit.")
            return "\n".join(L)
        L.append(f"Opponent: {h} cards in hand + {k} hidden wagons in transit, drawn from the unseen cards "
                 f"{self._fmt(unk)} (the rest of the unseen cards are unused).")
        return "\n".join(L)

    def _opp_revealed(self, player):
        """Crops of the opponent's wagons that have already arrived (public)."""
        o = 1 - player
        ds = [a - A_DISP for (act, a, _) in self._hist if act == o and a >= A_DISP]
        k = sum(1 for w in self.net if w >= 0 and w // 4 == o)
        return ds[:len(ds) - k]

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        o = 1 - player
        acts = self.history_actions()
        hist = self._hist
        didx = [i for i, (act, a, _) in enumerate(hist) if act == o and a >= A_DISP]
        k = sum(1 for w in self.net if w >= 0 and w // 4 == o)
        n = len(didx)
        revealed = [acts[i] - A_DISP for i in didx[:n - k]]
        unk = [6 - self.dealt[player][c] for c in range(4)]
        for c in revealed:
            unk[c] -= 1
        pool = [c for c in range(4) for _ in range(unk[c])]
        h = sum(self.hand[o])
        draw = rng.sample(pool, h + k)
        transit = draw[:k]
        for j, i in enumerate(didx[n - k:]):
            acts[i] = A_DISP + transit[j]
        cards = revealed + draw
        rng.shuffle(cards)
        start = S_HAND0 if o == 0 else S_HAND1
        acts[start:start + HAND] = cards
        return self.replay(acts)


class SwitchyardGame(SCGame):
    SHORT_NAME = "switchyard_harvest"
    LONG_NAME = "Switchyard Harvest"
    NUM_DISTINCT_ACTIONS = 12
    MAX_CHANCE_OUTCOMES = 4
    MAX_GAME_LENGTH = 38
    STATE_CLS = SwitchyardState
    RULES = (Path(__file__).parent / "rules" / "switchyard_harvest.md").read_text(encoding="utf-8")
