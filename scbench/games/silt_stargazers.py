"""Silt & Stargazers (design cand_12).

Eight fields in a row (shown as fields 1-8; internal index 0-7) carry a hidden
permutation of elevations 1-8. In round r (1..7) the field of elevation r floods.

Action ids (players):
  0-7    Sow a farm on field i+1
  8-15   Harvest own farm on field i-7
  16-23  Survey field i-15
  24     Pass
Chance outcomes (all ids < 8):
  steps 0-7:   elevation (outcome id = elevation - 1) of field 0..7 (seen by nobody)
  steps 8-10:  a field shown privately to Player 0 (field id)
  steps 11-13: a field shown privately to Player 1 (field id, not one of P0's)

Interpretation choices:
  * Round r is started by Player 0 if r is odd, Player 1 if r is even; each round
    has 4 decisions in snake order Start, Other, Other, Start (28 decisions total).
  * Round end: flood (farm on it destroyed, the token is gone for good), then
    silt (+1 on the nearest unflooded field on each side, if any), then growth
    (+1 per surviving farm, cap 3). After the round-7 end the farm, if any, on
    the last field (elevation 8) scores its growth + silt automatically.
  * Pass is always legal. Survey targets an unflooded field whose elevation the
    surveyor does not know (dealt, surveyed or flooded fields are known).
  * Komi (the one rule adjustment): the design gives P1 a 1-point komi "to be
    tuned by self-play". Self-play showed Player 1 is already favoured (raw
    score diff about -1 for P0 over ~130 IS-MCTS/greedy games), so the komi goes
    to Player 0 instead: Player 0 starts with 1 point, Player 1 with 0.
    Equal totals draw.
  * The determinizer fixes every elevation the observer knows, permutes the
    rest, and draws the opponent's 3 dealt fields uniformly among fields not
    dealt to the observer and not surveyed by the opponent (a player cannot
    survey a field they were dealt). No opponent-policy weighting.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

NF = 8
ROUNDS = 7
PASS = 24
KOMI = (1, 0)     # starting points (P0, P1); see docstring
N_CHANCE = NF + 6
ACT_COST = 0.8        # heuristic: value of a future action slot spent harvesting
UNKNOWN_PEN = 0.25    # heuristic: discount on a farm whose owner does not know its height


def _round_start(r):
    return 0 if r % 2 == 1 else 1


def _slot_player(r, slot):
    s = _round_start(r)
    return s if slot in (0, 3) else 1 - s


def _token_value(r):
    """Rough worth of a farm token in supply at round r (more rounds = more cycles)."""
    left = 7 - r
    if left <= 0:
        return 0.0
    return 0.55 * (left if left < 3 else 3)


class SiltState(SCState):
    def _setup(self):
        self.elev = [0] * NF            # 1..8, 0 = not dealt yet
        self.deal_step = 0
        self.dealt = [0, 0]              # bitmask of fields shown at setup
        self.dealt_order = [(), ()]      # same, in deal order
        self.surveyed = [0, 0]           # bitmask of fields surveyed
        self.flooded = 0                 # bitmask
        self.owner = [-1] * NF
        self.growth = [0] * NF
        self.silt = [0] * NF
        self.supply = [3, 3]
        self.lost = [0, 0]
        self.score = list(KOMI)
        self.rnd = 1
        self.slot = 0

    # ----- helpers -----
    def knows(self, p, f):
        return bool(((self.dealt[p] | self.surveyed[p] | self.flooded) >> f) & 1)

    def _field_of_elev(self):
        fe = [0] * (NF + 1)
        for f in range(NF):
            fe[self.elev[f]] = f
        return fe

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_CHANCE:
            return pyspiel.PlayerId.CHANCE
        if self.rnd > ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        return _slot_player(self.rnd, self.slot)

    def _legal(self, player):
        acts = []
        fl = self.flooded
        own = self.owner
        if self.supply[player] > 0:
            for f in range(NF):
                if not (fl >> f) & 1 and own[f] < 0:
                    acts.append(f)
        for f in range(NF):
            if own[f] == player:
                acts.append(8 + f)
        kn = self.dealt[player] | self.surveyed[player] | fl
        for f in range(NF):
            if not (kn >> f) & 1:
                acts.append(16 + f)
        acts.append(PASS)
        return acts

    def _chance(self):
        k = self.deal_step
        if k < NF:
            used = set(self.elev[:k])
            rem = [e - 1 for e in range(1, NF + 1) if e not in used]
        else:
            taken = self.dealt[0] | self.dealt[1]
            rem = [f for f in range(NF) if not (taken >> f) & 1]
        p = 1.0 / len(rem)
        return [(a, p) for a in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        k = self.deal_step
        if k < NF:
            return (False, False)
        return (True, False) if k < NF + 3 else (False, True)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            if k < NF:
                self.elev[k] = a + 1
            else:
                p = 0 if k < NF + 3 else 1
                self.dealt[p] |= 1 << a
                self.dealt_order[p] = self.dealt_order[p] + (a,)
                self.emit(p, f"Setup: you are shown field {a + 1}, elevation {self.elev[a]}.")
            self.deal_step += 1
            return
        r = self.rnd
        tag = f"Round {r}.{self.slot + 1}:"
        if a < 8:
            self.owner[a] = actor
            self.growth[a] = 0
            self.supply[actor] -= 1
            self.emit(None, f"{tag} Player {actor} sows a farm on field {a + 1}.")
        elif a < 16:
            f = a - 8
            pts = self.growth[f] + self.silt[f]
            self.emit(None, f"{tag} Player {actor} harvests field {f + 1} for {pts} points "
                            f"(growth {self.growth[f]} + silt {self.silt[f]}).")
            self.score[actor] += pts
            self.silt[f] = 0
            self.growth[f] = 0
            self.owner[f] = -1
            self.supply[actor] += 1
        elif a < 24:
            f = a - 16
            self.surveyed[actor] |= 1 << f
            self.emit(actor, f"{tag} You survey field {f + 1}: elevation {self.elev[f]}.")
            self.emit(1 - actor, f"{tag} Player {actor} surveys field {f + 1} (result hidden from you).")
        else:
            self.emit(None, f"{tag} Player {actor} passes.")
        self.slot += 1
        if self.slot == 4:
            self._end_round()

    def _end_round(self):
        r = self.rnd
        f = self.elev.index(r)
        self.flooded |= 1 << f
        msg = f"End of round {r}: field {f + 1} (elevation {r}) floods."
        o = self.owner[f]
        if o >= 0:
            msg += f" Player {o}'s farm there (growth {self.growth[f]}) is destroyed."
            self.lost[o] += 1
            self.owner[f] = -1
            self.growth[f] = 0
        self.silt[f] = 0
        got = []
        for step in (-1, 1):
            g = f + step
            while 0 <= g < NF and (self.flooded >> g) & 1:
                g += step
            if 0 <= g < NF:
                self.silt[g] += 1
                got.append(str(g + 1))
        if got:
            msg += " Silt +1 on field " + " and ".join(got) + "."
        for g in range(NF):
            if self.owner[g] >= 0 and self.growth[g] < 3:
                self.growth[g] += 1
        msg += " Surviving farms grow."
        self.emit(None, msg)
        self.slot = 0
        self.rnd += 1
        if r == ROUNDS:
            last = self.elev.index(NF)
            o = self.owner[last]
            if o >= 0:
                pts = self.growth[last] + self.silt[last]
                self.score[o] += pts
                self.emit(None, f"Final: Player {o}'s farm on field {last + 1} scores {pts} points.")
            self.emit(None, f"Game over. Final score: Player 0 {self.score[0]}, Player 1 {self.score[1]}.")

    # ----- scoring -----
    def _returns(self):
        s0, s1 = self.score
        if s0 == s1:
            return [0.0, 0.0]
        return [1.0, -1.0] if s0 > s1 else [-1.0, 1.0]

    def heuristic(self, player):
        if self.deal_step < N_CHANCE:
            return 0.0
        if self.rnd > ROUNDS:
            return float(self.score[player] - self.score[1 - player])
        r = self.rnd
        elev = self.elev
        fe = self._field_of_elev()
        # future silt gains: fsilt[f][k] = silt field f gains at the end of round k (k >= r)
        fl = self.flooded
        fsilt = [[0] * 9 for _ in range(NF)]
        for k in range(r, ROUNDS + 1):
            f = fe[k]
            fl |= 1 << f
            for step in (-1, 1):
                g = f + step
                while 0 <= g < NF and (fl >> g) & 1:
                    g += step
                if 0 <= g < NF:
                    fsilt[g][k] = 1
        # does each player still act this round?
        acts_left = [False, False]
        for s in range(self.slot, 4):
            acts_left[_slot_player(r, s)] = True
        val = [float(self.score[0]), float(self.score[1])]
        for p in (0, 1):
            val[p] += self.supply[p] * _token_value(r)
        for f in range(NF):
            o = self.owner[f]
            if o < 0:
                continue
            e = elev[f]
            g = self.growth[f]
            if e == NF:
                v = min(3, g + ROUNDS + 1 - r) + self.silt[f] + sum(fsilt[f][r:ROUNDS + 1])
                v += 0.3 * _token_value(r)
            elif e > r or (e == r and acts_left[o]):
                v = (min(3, g + e - r) + self.silt[f] + sum(fsilt[f][r:e]) - ACT_COST
                     + _token_value(e))
                if not self.knows(o, f):
                    v -= UNKNOWN_PEN * (3.0 if e <= r + 1 else 1.0)
            else:
                v = 0.0  # drowns: token lost
            val[o] += v
        # knowledge of still-relevant fields (high ground) has some value
        for p in (0, 1):
            kn = self.dealt[p] | self.surveyed[p]
            for f in range(NF):
                if (kn >> f) & 1 and not (self.flooded >> f) & 1 and elev[f] > r:
                    val[p] += 0.12
        return val[player] - val[1 - player]

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 8:
            return f"Sow a farm on field {a + 1}"
        if a < 16:
            f = a - 8
            return (f"Harvest your farm on field {f + 1} (growth {self.growth[f]} + silt {self.silt[f]} "
                    f"= {self.growth[f] + self.silt[f]} points)")
        if a < 24:
            return f"Survey field {a - 15} (privately learn its elevation)"
        return "Pass"

    def status_text(self, player):
        if self.deal_step < N_CHANCE:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.rnd <= ROUNDS:
            r = self.rnd
            order = [_slot_player(r, s) for s in range(4)]
            lines.append(f"Round {r} of {ROUNDS}, action {self.slot + 1} of 4 (order this round: "
                         f"P{order[0]}, P{order[1]}, P{order[2]}, P{order[3]}). "
                         f"At the end of this round the field with elevation {r} floods.")
        else:
            lines.append("Game over.")
        lines.append(f"Scores: you (P{player}) {self.score[player]}, opponent (P{opp}) {self.score[opp]}.")
        lines.append(f"Farms in supply: you {self.supply[player]}, opponent {self.supply[opp]}. "
                     f"Farms lost to floods: you {self.lost[player]}, opponent {self.lost[opp]}.")
        lines.append("Field | elevation                   | farm                 | silt")
        for f in range(NF):
            if (self.flooded >> f) & 1:
                fl = f"{self.elev[f]} (FLOODED)" if self.memory_aids else "FLOODED"
                lines.append(f"  {f + 1}   | {fl}".ljust(40) + "| -                  | -")
                continue
            if not self.memory_aids:
                el = "?"
            elif (self.dealt[player] >> f) & 1:
                el = f"{self.elev[f]} (dealt to you)"
            elif (self.surveyed[player] >> f) & 1:
                el = f"{self.elev[f]} (you surveyed)"
            else:
                el = "?"
            if self.memory_aids and (self.surveyed[opp] >> f) & 1:
                el += " [opp surveyed]"
            o = self.owner[f]
            farm = "-" if o < 0 else (f"{'YOURS' if o == player else 'opponent'} growth {self.growth[f]}")
            lines.append(f"  {f + 1}   | {el}".ljust(40) + f"| {farm}".ljust(23) + f"| {self.silt[f]}")
        kn = self.dealt[player] | self.surveyed[player] | self.flooded
        knownvals = {self.elev[f] for f in range(NF) if (kn >> f) & 1}
        unk = [str(e) for e in range(1, NF + 1) if e not in knownvals]
        if unk and self.memory_aids:
            lines.append(f"Elevations you have not located yet: {', '.join(unk)}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        opp = 1 - player
        kn = self.dealt[player] | self.surveyed[player] | self.flooded
        unknown = [f for f in range(NF) if not (kn >> f) & 1]
        vals = [self.elev[f] for f in unknown]
        rng.shuffle(vals)
        elev = self.elev[:]
        for f, v in zip(unknown, vals):
            elev[f] = v
        cands = [f for f in range(NF)
                 if not (self.dealt[player] >> f) & 1 and not (self.surveyed[opp] >> f) & 1]
        opp_deal = rng.sample(cands, 3)
        deals = [None, None]
        deals[player] = list(self.dealt_order[player])
        deals[opp] = opp_deal
        new = [e - 1 for e in elev] + deals[0] + deals[1] + acts[N_CHANCE:]
        return self.replay(new)


class SiltGame(SCGame):
    SHORT_NAME = "silt_stargazers"
    LONG_NAME = "Silt & Stargazers"
    NUM_DISTINCT_ACTIONS = 25
    MAX_CHANCE_OUTCOMES = NF
    MAX_GAME_LENGTH = 4 * ROUNDS
    STATE_CLS = SiltState
    RULES = (Path(__file__).parent / "rules" / "silt_stargazers.md").read_text(encoding="utf-8")
