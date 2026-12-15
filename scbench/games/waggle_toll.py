"""Waggle Toll (design cand_24): a deduction race over a shared face-down row.

14 meadows M1..M14 (index 0-13), West = Player 0 (apiary beyond M1), East = Player 1
(apiary beyond M14).  18 flower tiles valued 1-18: one face-down on each meadow, 2 to each
player as a private reserve.  Each player has 6 hives and 6 dance tokens.

Action ids (players):
  0-13   Claim meadow M(a+1)
  14-27  Scout, decision 1: first meadow M(a-13)
  28-41  Scout, decision 2: second meadow M(a-27) (must differ from the first)
  42     Tollkeeper (the scout's opponent): announce Sum
  43     Tollkeeper: announce Gap
Chance outcomes: value v = outcome + 1 (0-17).  Deal steps 0-13 place the tiles on
M1..M14 (seen by nobody), steps 14-15 Player 0's reserve, 16-17 Player 1's reserve.

Interpretation choices
  * Scouting floor (judge requirement): claims may not run ahead of scouts.  A player
    may claim only if the number of hives they have already placed is at most the number
    of dance tokens they have spent (the k-th claim needs k-1 scouts first).  Each player
    therefore scouts at least 5 times and every game has 42-48 decisions (12 claims,
    10-12 scouts of 3 decisions each).  An end-only floor ("hold at most 1 token when
    placing your last hive") was tried first: greedy and IS-MCTS self-play then claimed
    4-5 meadows blind and spent the forced scouts on the last few meadows, where clues are
    nearly worthless.  The interleaved floor has the same minimum but keeps scouts (and so
    clues) spread through the game.  The design's other token rules stand: a player with
    no tokens must claim, and a token still held when the last hive is placed is lost.
  * Turn branching is up to 28 (14 claims + 14 first-scout picks) only before the first
    claim; afterwards at most 26 and shrinking.  We kept the design's factoring (claim or
    first pick, second pick, tollkeeper choice) rather than adding an artificial
    "Claim/Scout" decision.
  * Turns alternate; a player with no hives left is skipped.  The tollkeeper decides even if
    they have no hives left.  Scouting needs a token and at least 2 unclaimed meadows
    (always true before the last claim, since 2 meadows stay unclaimed).
  * Komi: East (Player 1) starts with 2 honey, as in the design.  Equal honey is a draw.
  * Determinization: values the player saw (face-up tiles, own reserve, own scouted tiles)
    are fixed; the other meadows and the opponent's reserve are refilled from the unseen
    value pool by randomized backtracking that respects every public announcement; then the
    history is replayed (player actions never depend on hidden values, so stay legal).
  * Heuristic: honey difference plus 0.8 x the difference of projected future hauls.  Each
    player's haul is the sum of the best (value - toll swing) over its remaining hives,
    where a meadow's value is the true value if that player knows it (scouted, flipped, or
    deduced from announcements: Sum with a known partner, or Gap with one feasible
    partner), half the announced Sum if it was in a Sum pair of two unknowns, else the mean
    of that player's unseen pool.  Meadows in both players' plans count half for each.
    So scouting and the tollkeeper's Sum/Gap choice have information value.
No rule adjustments were made beyond the scouting floor the judge asked for.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N_M = 14
N_V = 18
HIVES = 6
TOKENS = 6
FLOOR = 5          # minimum scouts per player (enforced before the last hive)
KOMI = 2           # East's starting honey
TOLL = 2
N_DEAL = N_M + 4
TOTAL = N_V * (N_V + 1) // 2
LAM = 0.8
SIDE = ["West", "East"]
SCOUT1, SCOUT2, SUM, GAP = 14, 28, 42, 43


def mname(m):
    return f"M{m + 1}"


class WaggleState(SCState):
    def _setup(self):
        self.val = [None] * N_M
        self.reserve = [[], []]
        self.deal_step = 0
        self.owner = [-1] * N_M
        self.honey = [0, KOMI]
        self.hives = [HIVES, HIVES]
        self.tokens = [TOKENS, TOKENS]
        self.actor = 0          # player whose turn it is
        self.phase = 0          # 0 turn start, 1 second scout pick, 2 tollkeeper choice
        self.pick1 = -1
        self.pick2 = -1
        self.turn = 1
        self.ann = []           # (scout, m1, m2, op 0=Sum 1=Gap, number)
        self.knows = [{}, {}]   # meadow -> value each player knows exactly (incl. deductions)
        self.scouted = [set(), set()]

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_DEAL:
            return pyspiel.PlayerId.CHANCE
        if self.hives[0] == 0 and self.hives[1] == 0:
            return pyspiel.PlayerId.TERMINAL
        if self.phase == 2:
            return 1 - self.actor
        return self.actor

    def _must_scout(self, p):
        placed = HIVES - self.hives[p]
        spent = TOKENS - self.tokens[p]
        return spent < min(placed, FLOOR)

    def _legal(self, player):
        if self.phase == 2:
            return [SUM, GAP]
        un = [m for m in range(N_M) if self.owner[m] < 0]
        if self.phase == 1:
            return [SCOUT2 + m for m in un if m != self.pick1]
        acts = [] if self._must_scout(player) else un[:]
        if self.tokens[player] > 0 and len(un) >= 2:
            acts += [SCOUT1 + m for m in un]
        return acts

    def _chance(self):
        used = set(v for v in self.val if v is not None)
        used.update(self.reserve[0])
        used.update(self.reserve[1])
        rem = [v - 1 for v in range(1, N_V + 1) if v not in used]
        p = 1.0 / len(rem)
        return [(a, p) for a in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        k = self.deal_step
        if k < N_M:
            return (False, False)
        return (k < N_M + 2, k >= N_M + 2)

    # ----- knowledge tracking (only for heuristic / memory aids) -----
    def _learn(self, x, m, v):
        kx = self.knows[x]
        stack = [(m, v)]
        while stack:
            m, v = stack.pop()
            if m in kx:
                continue
            kx[m] = v
            for (_, a, b, op, n) in self.ann:
                if a == m:
                    o = b
                elif b == m:
                    o = a
                else:
                    continue
                if o in kx:
                    continue
                w = self._deduce(x, v, op, n)
                if w is not None:
                    stack.append((o, w))

    def _deduce(self, x, v, op, n):
        if op == 0:
            return n - v
        excl = set(self.knows[x].values())
        excl.update(self.reserve[x])
        c = [w for w in (v + n, v - n) if 1 <= w <= N_V and w not in excl]
        return c[0] if len(c) == 1 else None

    # ----- dynamics -----
    def _end_turn(self):
        self.phase = 0
        self.turn += 1
        o = 1 - self.actor
        if self.hives[o] > 0:
            self.actor = o

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal_step
            v = a + 1
            if k < N_M:
                self.val[k] = v
            else:
                p = 0 if k < N_M + 2 else 1
                self.reserve[p].append(v)
                self.emit(p, f"Setup: you receive reserve tile {v} (private, never scored).")
            self.deal_step += 1
            if self.deal_step == N_DEAL:
                self.emit(None, f"Setup complete: 14 face-down meadows M1-M14. Player 0 (West) has 0 honey, "
                                f"Player 1 (East) has {KOMI}. Each has {HIVES} hives and {TOKENS} dance tokens.")
            return
        p = actor
        o = 1 - p
        t = self.turn
        if self.phase == 0 and a < SCOUT1:
            m = a
            v = self.val[m]
            if p == 0:
                cnt = sum(1 for i in range(m) if self.owner[i] == 1)
            else:
                cnt = sum(1 for i in range(m + 1, N_M) if self.owner[i] == 0)
            self.owner[m] = p
            fee = TOLL * cnt
            self.honey[p] += v - fee
            self.honey[o] += fee
            self.hives[p] -= 1
            lost = ""
            if self.hives[p] == 0 and self.tokens[p] > 0:
                lost = f" Its {self.tokens[p]} unused dance token(s) are lost."
                self.tokens[p] = 0
            toll = (f" Toll: {cnt} opposing hive(s) in the way, pays {fee} honey to Player {o}."
                    if cnt else " No toll.")
            self.emit(None, f"Turn {t}: Player {p} claims {mname(m)}, flipping value {v}.{toll} "
                            f"Honey: P0 {self.honey[0]}, P1 {self.honey[1]}.{lost}")
            for x in (0, 1):
                self._learn(x, m, v)
            self._end_turn()
            return
        if self.phase == 0:
            m = a - SCOUT1
            self.tokens[p] -= 1
            self.pick1 = m
            self.phase = 1
            self.emit(None, f"Turn {t}: Player {p} spends a dance token and scouts {mname(m)} first.")
            return
        if self.phase == 1:
            m = a - SCOUT2
            self.pick2 = m
            m1 = self.pick1
            v1, v2 = self.val[m1], self.val[m]
            self.emit(None, f"Turn {t}: Player {p} pairs {mname(m1)} with {mname(m)}; "
                            f"Player {o} is tollkeeper and chooses Sum or Gap.")
            self.emit(p, f"Turn {t}: You privately see {mname(m1)} = {v1} and {mname(m)} = {v2}.")
            self.scouted[p].add(m1)
            self.scouted[p].add(m)
            self._learn(p, m1, v1)
            self._learn(p, m, v2)
            self.phase = 2
            return
        # phase 2: tollkeeper p (= opponent of the scout)
        s = self.actor
        m1, m2 = self.pick1, self.pick2
        v1, v2 = self.val[m1], self.val[m2]
        op = a - SUM
        n = v1 + v2 if op == 0 else abs(v1 - v2)
        self.ann.append((s, m1, m2, op, n))
        word = "Sum" if op == 0 else "Gap"
        expr = f"{mname(m1)} + {mname(m2)} = {n}" if op == 0 else f"|{mname(m1)} - {mname(m2)}| = {n}"
        self.emit(None, f"Turn {t}: Tollkeeper Player {p} chooses {word}; announced: {expr}.")
        for x in (0, 1):
            kx = self.knows[x]
            for (m, w, other) in ((m1, v1, m2), (m2, v2, m1)):
                if m in kx and other not in kx:
                    d = self._deduce(x, kx[m], op, n)
                    if d is not None:
                        self._learn(x, other, d)
        self._end_turn()

    # ----- scoring -----
    def _returns(self):
        h = self.honey
        if h[0] == h[1]:
            return [0.0, 0.0]
        return [1.0, -1.0] if h[0] > h[1] else [-1.0, 1.0]

    def _plan(self, x):
        """Projected claims of player x: (sum of nets, {meadow: net})."""
        h = self.hives[x]
        if h == 0:
            return 0.0, {}
        kx = self.knows[x]
        ks = sum(kx.values()) + sum(self.reserve[x])
        kc = len(kx) + len(self.reserve[x])
        mean = (TOTAL - ks) / max(1, N_V - kc)
        hint = {}
        for (_, a, b, op, n) in self.ann:
            if op == 0 and a not in kx and b not in kx:
                hint[a] = hint[b] = n / 2.0
        owner = self.owner
        nets = []
        if x == 0:
            cnt = 0
            rng = range(N_M)
            opp = 1
        else:
            cnt = 0
            rng = range(N_M - 1, -1, -1)
            opp = 0
        sw = 2 * TOLL
        for m in rng:
            ow = owner[m]
            if ow < 0:
                v = kx.get(m)
                if v is None:
                    v = hint.get(m, mean)
                nets.append((v - sw * cnt, m))
            elif ow == opp:
                cnt += 1
        nets.sort(reverse=True)
        top = nets[:h]
        return sum(n for n, _ in top), {m: n for n, m in top}

    def heuristic(self, player):
        o = 1 - player
        d = self.honey[player] - self.honey[o]
        if self.deal_step < N_DEAL:
            return float(d)
        sp, pp = self._plan(player)
        so, po = self._plan(o)
        for m in pp.keys() & po.keys():
            sp -= 0.5 * pp[m]
            so -= 0.5 * po[m]
        return d + LAM * (sp - so)

    # ----- presentation -----
    def _toll_count(self, p, m):
        if p == 0:
            return sum(1 for i in range(m) if self.owner[i] == 1)
        return sum(1 for i in range(m + 1, N_M) if self.owner[i] == 0)

    def _action_str(self, player, a):
        if a < SCOUT1:
            if self.deal_step < N_DEAL:
                return f"Claim {mname(a)}"
            c = self._toll_count(player, a)
            return f"Claim {mname(a)}" + (f" (toll: pay {TOLL * c} honey)" if c else " (no toll)")
        if a < SCOUT2:
            return f"Scout: spend a dance token, first meadow {mname(a - SCOUT1)}"
        if a < SUM:
            return f"Scout: second meadow {mname(a - SCOUT2)}" + \
                (f" (paired with {mname(self.pick1)})" if self.pick1 >= 0 else "")
        return "Tollkeeper: announce the Sum" if a == SUM else "Tollkeeper: announce the Gap"

    def status_text(self, player):
        if self.deal_step < N_DEAL:
            return "Setup in progress."
        o = 1 - player
        lines = [f"You are Player {player} ({SIDE[player]}; your apiary is beyond "
                 f"{'M1' if player == 0 else 'M14'}). Turn {self.turn}."]
        row = []
        for m in range(N_M):
            ow = self.owner[m]
            if ow < 0:
                row.append(f"{mname(m)}: face-down")
            else:
                who = "your hive" if ow == player else "opponent hive"
                row.append(f"{mname(m)}: {self.val[m]} ({who})")
        lines.append("Meadows (West to East): " + "; ".join(row))
        lines.append(f"Honey: you {self.honey[player]}, opponent {self.honey[o]}.")
        lines.append(f"Hives left: you {self.hives[player]}, opponent {self.hives[o]}. "
                     f"Dance tokens: you {self.tokens[player]}, opponent {self.tokens[o]}.")
        lines.append(f"Your reserve tiles: {', '.join(str(v) for v in sorted(self.reserve[player]))}.")
        if self.memory_aids:
            kn = [f"{mname(m)}={v}" for m, v in sorted(self.knows[player].items()) if self.owner[m] < 0]
            lines.append("Face-down values you know: " + (", ".join(kn) if kn else "none"))
            if self.ann:
                lines.append("Announcements: " + "; ".join(
                    f"P{s} scouted {mname(a)},{mname(b)}: {'Sum' if op == 0 else 'Gap'} {n}"
                    for (s, a, b, op, n) in self.ann))
        if self.is_terminal():
            lines.append("Game over.")
        elif self.phase == 2:
            if player == self.actor:
                lines.append(f"Your scout of {mname(self.pick1)} and {mname(self.pick2)}: "
                             f"waiting for the opponent's Sum/Gap choice.")
            else:
                lines.append(f"Opponent scouted {mname(self.pick1)} and {mname(self.pick2)}. You are the "
                             f"tollkeeper: choose whether their Sum or Gap is announced.")
        elif self.current_player() == player:
            if self.phase == 1:
                lines.append(f"Scouting: first meadow {mname(self.pick1)} chosen; choose the second meadow.")
            elif self._must_scout(player):
                lines.append("Your move. Scouting floor: you have placed more hives than you have spent "
                             "dance tokens, so you must scout now.")
            else:
                lines.append("Your move: claim a meadow or start a scout.")
        else:
            lines.append("Opponent to move.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        if self.deal_step < N_DEAL:
            return None
        o = 1 - player
        fixed = {}
        for m in range(N_M):
            if self.owner[m] >= 0 or m in self.scouted[player]:
                fixed[m] = self.val[m]
        known_vals = set(fixed.values())
        known_vals.update(self.reserve[player])
        pool = [v for v in range(1, N_V + 1) if v not in known_vals]
        cons = [(a, b, op, n) for (s, a, b, op, n) in self.ann
                if s == o and not (a in fixed and b in fixed)]
        cvars = []
        for (a, b, _, _) in cons:
            for m in (a, b):
                if m not in fixed and m not in cvars:
                    cvars.append(m)
        rng.shuffle(cvars)
        assign = dict(fixed)
        used = set()

        def ok(m):
            for (a, b, op, n) in cons:
                if a == m or b == m:
                    va, vb = assign.get(a), assign.get(b)
                    if va is None or vb is None:
                        continue
                    if (va + vb if op == 0 else abs(va - vb)) != n:
                        return False
            return True

        def bt(i):
            if i == len(cvars):
                return True
            m = cvars[i]
            cand = [v for v in pool if v not in used]
            rng.shuffle(cand)
            for v in cand:
                assign[m] = v
                if ok(m):
                    used.add(v)
                    if bt(i + 1):
                        return True
                    used.discard(v)
                del assign[m]
            return False

        if not bt(0):
            return None
        rest = [v for v in pool if v not in used]
        rng.shuffle(rest)
        it = iter(rest)
        vals = [assign[m] if m in assign else next(it) for m in range(N_M)]
        res = [None, None]
        res[player] = list(self.reserve[player])
        res[o] = [next(it), next(it)]
        deal = [v - 1 for v in vals + res[0] + res[1]]
        return self.replay(deal + acts[N_DEAL:])


class WaggleGame(SCGame):
    SHORT_NAME = "waggle_toll"
    LONG_NAME = "Waggle Toll"
    NUM_DISTINCT_ACTIONS = 44
    MAX_CHANCE_OUTCOMES = N_V
    MAX_GAME_LENGTH = 2 * HIVES + 2 * TOKENS * 3 + N_DEAL
    STATE_CLS = WaggleState
    RULES = (Path(__file__).parent / "rules" / "waggle_toll.md").read_text(encoding="utf-8")
