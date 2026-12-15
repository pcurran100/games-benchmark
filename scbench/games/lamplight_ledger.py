"""Lamplight Ledger (design cand_01). Reference implementation for the game API.

Action ids (players):
  0-2  sweep 1/2/3 slots
  3    hold course
  4-7  swap lit tile with ledger position 0-3
Chance outcomes:
  deal steps 0-14: tile id 0-14 placed at location order
     P0 ledger 0-3, P1 ledger 0-3, ring slots 0-6
  steps 15, 16: charter colour (0-2) for P0, then P1
Tiles: id = colour*5 + k, values [-2, 1, 2, 3, 4][k].
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

COLOURS = ["Amber", "Blue", "Crimson"]
VALUES = [-2, 1, 2, 3, 4]
N_TILES = 15
RING = 7
TURNS = 20
LOCS = [("L", 0, i) for i in range(4)] + [("L", 1, i) for i in range(4)] + [("R", None, i) for i in range(RING)]


def tcol(t):
    return t // 5


def tval(t):
    return VALUES[t % 5]


def tname(t):
    return f"{COLOURS[tcol(t)]} {tval(t):+d}"


class LamplightState(SCState):
    def _setup(self):
        self.ledger = [[None] * 4, [None] * 4]
        self.ring = [None] * RING
        self.faceup = [False] * RING
        self.charter = [None, None]
        self.deal_step = 0
        self.beam = -1          # a step of 1 lights slot 0
        self.turn = 0           # completed turns
        self.phase = 0          # 0 = sweep, 1 = log
        self.knows = [set(), set()]  # tile ids whose location each player knows
        self.inspected = [set(), set()]  # face-down ring tiles each player has seen

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_TILES + 2:
            return pyspiel.PlayerId.CHANCE
        if self.turn >= TURNS:
            return pyspiel.PlayerId.TERMINAL
        return self.turn % 2

    def _legal(self, player):
        return [0, 1, 2] if self.phase == 0 else [3, 4, 5, 6, 7]

    def _chance(self):
        if self.deal_step < N_TILES:
            used = set(t for t in self.ring if t is not None)
            for L in self.ledger:
                used.update(t for t in L if t is not None)
            rem = [t for t in range(N_TILES) if t not in used]
            return [(t, 1.0 / len(rem)) for t in rem]
        if self.deal_step == N_TILES:
            return [(c, 1 / 3) for c in range(3)]
        rem = [c for c in range(3) if c != self.charter[0]]
        return [(c, 0.5) for c in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        k = self.deal_step
        if k < N_TILES:
            kind, owner, _ = LOCS[k]
            if kind == "L":
                return (owner == 0, owner == 1)
            return (False, False)
        owner = 0 if k == N_TILES else 1
        return (owner == 0, owner == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            if k < N_TILES:
                kind, owner, i = LOCS[k]
                if kind == "L":
                    self.ledger[owner][i] = a
                    self.knows[owner].add(a)
                    self.emit(owner, f"Setup: your ledger position {i} holds {tname(a)}.")
                else:
                    self.ring[i] = a
            else:
                owner = 0 if k == N_TILES else 1
                self.charter[owner] = a
                self.emit(owner, f"Setup: your secret charter colour is {COLOURS[a]}.")
            self.deal_step += 1
            return
        opp = 1 - actor
        t_no = self.turn // 2 + 1
        if self.phase == 0:
            step = a + 1
            self.beam = (self.beam + step) % RING
            slot = self.beam
            t = self.ring[slot]
            if self.faceup[slot]:
                self.emit(None, f"Turn {self.turn + 1}: Player {actor} sweeps {step} to slot {slot} "
                                f"(face-up {tname(t)}).")
            else:
                self.emit(actor, f"Turn {self.turn + 1}: You sweep {step} to slot {slot} and privately "
                                 f"see face-down {tname(t)}.")
                self.emit(opp, f"Turn {self.turn + 1}: Opponent sweeps {step} to slot {slot} and privately "
                               f"inspects its face-down tile.")
                self.knows[actor].add(t)
                self.inspected[actor].add(t)
            self.phase = 1
            return
        slot = self.beam
        if a == 3:
            self.emit(None, f"Turn {self.turn + 1}: Player {actor} holds course.")
        else:
            i = a - 4
            lit = self.ring[slot]
            out = self.ledger[actor][i]
            self.ledger[actor][i] = lit
            self.ring[slot] = out
            self.faceup[slot] = True
            for p in (0, 1):
                self.knows[p].add(out)
                self.inspected[p].discard(out)
            self.inspected[0].discard(lit)
            self.inspected[1].discard(lit)
            self.emit(None, f"Turn {self.turn + 1}: Player {actor} swaps the lit tile into ledger position {i}; "
                            f"{tname(out)} goes face-up into slot {slot}.")
        self.phase = 0
        self.turn += 1

    # ----- scoring -----
    def points(self):
        pts = [0, 0]
        for c in range(3):
            s = [sum(tval(t) for t in self.ledger[p] if tcol(t) == c) for p in (0, 1)]
            if s[0] != s[1]:
                w = 0 if s[0] > s[1] else 1
                pts[w] += 2 if self.charter[w] == c else 1
        return pts

    def _returns(self):
        pts = self.points()
        if pts[0] == pts[1]:
            tot = [sum(tval(t) for t in self.ledger[p]) for p in (0, 1)]
            if tot[0] == tot[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if tot[0] > tot[1] else [-1.0, 1.0]
        return [1.0, -1.0] if pts[0] > pts[1] else [-1.0, 1.0]

    def heuristic(self, player):
        pts = self.points()
        tot = [sum(tval(t) for t in self.ledger[p]) for p in (0, 1)]
        return (pts[player] - pts[1 - player]) + 0.05 * (tot[player] - tot[1 - player])

    # ----- presentation -----
    def _action_str(self, player, a):
        if a <= 2:
            return f"Sweep {a + 1} (light slot {(self.beam + a + 1) % RING})" if self.deal_step >= N_TILES + 2 \
                else f"Sweep {a + 1}"
        if a == 3:
            return "Hold course"
        return f"Swap lit tile into ledger position {a - 4}"

    def status_text(self, player):
        if self.deal_step < N_TILES + 2:
            return "Setup in progress."
        lines = [f"Turn {min(self.turn + 1, TURNS)} of {TURNS}; "
                 f"{'sweep' if self.phase == 0 else 'log'} step; beam at slot {self.beam if self.beam >= 0 else '(start)'}."]
        ring = []
        for s in range(RING):
            t = self.ring[s]
            if self.faceup[s]:
                ring.append(f"{s}: face-up {tname(t)}")
            elif not self.memory_aids:
                ring.append(f"{s}: face-down")
            elif t in self.knows[player]:
                ring.append(f"{s}: face-down (you saw {tname(t)})")
            else:
                ring.append(f"{s}: face-down (unknown)")
        lines.append("Ring: " + "; ".join(ring))
        lines.append("Your ledger: " + ", ".join(f"{i}: {tname(t)}" for i, t in enumerate(self.ledger[player])))
        opp = 1 - player
        if self.memory_aids:
            ol = [f"{i}: {tname(t)}" if t in self.knows[player] else f"{i}: unknown"
                  for i, t in enumerate(self.ledger[opp])]
            lines.append("Opponent ledger (what you can track): " + ", ".join(ol))
        else:
            lines.append(f"Opponent ledger: {len(self.ledger[opp])} face-down tiles.")
        lines.append(f"Your charter: {COLOURS[self.charter[player]]}")
        sums = {COLOURS[c]: sum(tval(t) for t in self.ledger[player] if tcol(t) == c) for c in range(3)}
        lines.append("Your colour sums: " + ", ".join(f"{k} {v}" for k, v in sums.items()))
        return "\n".join(lines)

    # ----- determinization: relabel unseen tiles, resample opp charter -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        known = self.knows[player]
        unseen = [t for t in range(N_TILES) if t not in known]
        perm = unseen[:]
        rng.shuffle(perm)
        mapping = dict(zip(unseen, perm))
        new = [mapping.get(a, a) for a in acts[:N_TILES]]
        opp = 1 - player
        my_c = self.charter[player]
        opp_c = rng.choice([c for c in range(3) if c != my_c])
        ch = [None, None]
        ch[player], ch[opp] = my_c, opp_c
        new += ch + acts[N_TILES + 2:]
        return self.replay(new)


class LamplightGame(SCGame):
    SHORT_NAME = "lamplight_ledger"
    LONG_NAME = "Lamplight Ledger"
    NUM_DISTINCT_ACTIONS = 8
    MAX_CHANCE_OUTCOMES = N_TILES
    MAX_GAME_LENGTH = 2 * TURNS
    STATE_CLS = LamplightState
    RULES = (Path(__file__).parent / "rules" / "lamplight_ledger.md").read_text(encoding="utf-8")
