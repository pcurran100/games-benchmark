"""Waggle Toll, long form (v0.2 memory track): many seasons over a valley of many hidden meadows.

Grown from scbench's Waggle Toll (cand_24). The turn is Waggle Toll's: claim a meadow (its value is
flipped for both players; toll for opposing hives in the way) or scout two meadows (you see both values
privately, and your opponent, the tollkeeper, chooses whether their Sum or their Gap is announced).
What is new is the valley: NB blocks of 8 face-down meadows with fixed values. Each season opens one
block; at the season's end the hives go home and the meadows are turned face-down again, values
unchanged. Every block is visited twice, about NB seasons apart (staggered public schedule), so what
was flipped, scouted or announced on the first visit decides the second. More load = more blocks (more
facts to hold) and longer gaps, same rules.

Changes from the short game, all needed for the long form: values are drawn independently from 1-18
(no distinct-value deck, no reserve tiles); 3 hives and 3 dance tokens per player per season; a
private survey of one meadow per block at setup and of 2 meadows in a random block before each later
season; the first move alternates by season instead of komi. The scouting floor is kept (the k-th claim
of a season needs k-1 scouts first, at most 2).

Determinization is exact: values the player still holds are kept, constrained meadows (remembered
Sum/Gap announcements) are drawn uniformly from all assignments that satisfy them (enumerated per
group, at most 8 meadows), every other meadow uniformly from 1-18. The opponent's surveys are redrawn
and its private lines rewritten.

Action ids: 0-7 claim meadow j of the open block; 8-15 scout, first meadow j; 16-23 scout, second
meadow j; 24 tollkeeper: Sum; 25 tollkeeper: Gap. Chance outcomes: value - 1 (0-17), block, offset.
"""

from __future__ import annotations

import bisect
import heapq
from pathlib import Path

import pyspiel

from membench.games.firn_long import sec_name
from membench.games.longbase import Log, LongState
from scbench.games.base import SCGame

CHANCE = pyspiel.PlayerId.CHANCE
N_V = 18
B = 8
HIVES = 3
TOKENS = 3
FLOOR = 2
TOLL = 2
LAM = 0.8
MU = 0.25
CLAIM, SC1, SC2, SUM, GAP = 0, 8, 16, 24, 25
VALUE_COST = 6.0          # Qwen2.5 tokens per known value in the compact summary ("AB5=14, "), measured
CONS_COST = 10.0          # per open announcement ("|AB2-AB7|=12, ")
CAP = 4000                # largest group of joint solutions enumerated exactly
SIDE = ["West", "East"]


def deduce(v, op, n):
    """The partner's value if a Sum/Gap announcement and one known value fix it, else None."""
    if op == 0:
        w = n - v
        return w if 1 <= w <= N_V else None
    c = [w for w in (v + n, v - n) if 1 <= w <= N_V]
    return c[0] if len(c) == 1 else None


class View:
    """What a player holds under a memory condition, prepared for fast world drawing."""

    __slots__ = ("fixed", "free", "groups", "mask", "cons")

    def __init__(self, fixed, cons, nm, livemask=None):
        self.fixed = fixed
        self.cons = frozenset(cons)
        self.mask = 0
        for m in fixed:
            self.mask |= 1 << m
        # unary constraints (one side fixed) and binary ones among unknown meadows
        par = {}

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        live = []
        for m1, m2, op, n in cons:
            a, b = m1 in fixed, m2 in fixed
            if a and b:
                continue
            live.append((m1, m2, op, n))
            for m in (m1, m2):
                if m not in fixed:
                    par.setdefault(m, m)
            if not a and not b:
                r1, r2 = find(m1), find(m2)
                if r1 != r2:
                    par[r1] = r2
        comps = {}
        for m in par:
            comps.setdefault(find(m), []).append(m)
        bycomp = {r: [] for r in comps}
        for c in live:
            m = c[0] if c[0] not in fixed else c[1]
            bycomp[find(m)].append(c)
        self.groups = []
        for r, vs in comps.items():
            self.groups.append((vs, _solve(vs, bycomp[r], fixed)))
        inc = set(par)
        self.free = [m for m in range(nm) if m not in fixed and m not in inc and (livemask is None or (livemask >> m) & 1)]


def _solve(vs, cons, fixed, cap=CAP):
    """All joint values of `vs` satisfying `cons` (None if more than cap: then drawn by random DFS)."""
    vs = sorted(vs, key=lambda m: -sum(1 for c in cons if m in c[:2]))
    pos = {m: i for i, m in enumerate(vs)}
    checks = [[] for _ in vs]          # constraints checkable once variable i is assigned
    for m1, m2, op, n in cons:
        i = max(pos.get(m1, -1), pos.get(m2, -1))
        checks[i].append((m1, m2, op, n))
    out = []
    cur = {}

    def ok(i):
        for m1, m2, op, n in checks[i]:
            a = fixed[m1] if m1 in fixed else cur[m1]
            b = fixed[m2] if m2 in fixed else cur[m2]
            if (a + b if op == 0 else abs(a - b)) != n:
                return False
        return True

    def rec(i):
        if len(out) > cap:
            return
        if i == len(vs):
            out.append(tuple(cur[m] for m in vs))
            return
        m = vs[i]
        for v in range(1, N_V + 1):
            cur[m] = v
            if ok(i):
                rec(i + 1)
        del cur[m]
    rec(0)
    if len(out) > cap:
        return ("dfs", vs, checks)
    return (vs, out)


def _dfs_draw(vs, checks, fixed, rng):
    cur = {}

    def ok(i):
        for m1, m2, op, n in checks[i]:
            a = fixed[m1] if m1 in fixed else cur[m1]
            b = fixed[m2] if m2 in fixed else cur[m2]
            if (a + b if op == 0 else abs(a - b)) != n:
                return False
        return True

    def rec(i):
        if i == len(vs):
            return True
        vals = list(range(1, N_V + 1))
        rng.shuffle(vals)
        for v in vals:
            cur[vs[i]] = v
            if ok(i) and rec(i + 1):
                return True
        del cur[vs[i]]
        return False
    rec(0)
    return [cur[m] for m in vs]


class WaggleLongState(LongState):
    _MUT = ("owner", "honey", "hives", "tokens", "cq", "kn")
    _LOGS = ("ann",)
    _LOGS2 = ("seen", "priv", "sstart")
    TOK_RATIO = 1.0           # set per game from measurement (see the class below)

    # ------------------------------------------------------------ setup
    def _setup(self):
        self.C = g = type(self.get_game())
        self.TOK_RATIO = g.TOK_RATIO_G
        self.NM = g.NB * B
        self.val = ()
        self.season = -1
        self.blk = -1
        self.owner = [-1] * B
        self.honey = [0, 0]
        self.hives = [0, 0]
        self.tokens = [0, 0]
        self.actor = 0
        self.phase = 0
        self.pick1 = -1
        self.pick2 = -1
        self.turn = 0
        self.annb = tuple(() for _ in range(g.NB))     # per block: (m1, m2, op, n)
        self.ann = Log()                               # all announcements, global index = fact id - NM
        self.kn = [0, 0]                               # meadows known exactly (incl. deductions)
        self.pubk = 0
        self.seen = [Log(), Log()]                     # (log index, fact id)
        self.priv = [Log(), Log()]                     # (log index, hist indices, kind, data)
        self.sstart = [Log(), Log()]
        self.svb, self.svp, self.svh = -1, (), ()
        self.cq = [("v",)] * self.NM + [("u", p, b) for b in range(g.NB) for p in (0, 1)]

    def mname(self, m):
        return self.C.MNAMES[m]

    # ------------------------------------------------------------ structure
    def _cur_player(self):
        if self.cq:
            return CHANCE
        if self.season >= self.C.SEASONS:
            return pyspiel.PlayerId.TERMINAL
        if self.phase == 2:
            return 1 - self.actor
        return self.actor

    def _chance(self):
        t = self.cq[0]
        if t[0] == "v":
            o = range(N_V)
        elif t[0] == "x":
            o = range(self.C.NB)
        elif t[0] == "u":
            o = range(B)
        else:
            o = [j for j in range(B) if j not in self.svp]
        p = 1.0 / len(o)
        return [(a, p) for a in o]

    def _visible(self, actor, action):
        if actor != CHANCE:
            return (True, True)
        t = self.cq[0]
        if t[0] == "v":
            return (False, False)
        return (t[1] == 0, t[1] == 1)

    def _must_scout(self, p):
        placed = HIVES - self.hives[p]
        spent = TOKENS - self.tokens[p]
        return spent < min(placed, FLOOR)

    def _legal(self, p):
        if self.phase == 2:
            return [SUM, GAP]
        un = [j for j in range(B) if self.owner[j] < 0]
        if self.phase == 1:
            return [SC2 + j for j in un if j != self.pick1]
        acts = [] if self._must_scout(p) else [CLAIM + j for j in un]
        if self.tokens[p] > 0 and len(un) >= 2:
            acts += [SC1 + j for j in un]
        return acts

    # ------------------------------------------------------------ knowledge
    def _fact(self, p, fid, li):
        self.seen[p].append((li, fid))

    def _know(self, x, m):
        """x knows meadow m exactly; propagate deductions through announcements of its block."""
        stack = [m]
        while stack:
            m = stack.pop()
            if (self.kn[x] >> m) & 1:
                continue
            self.kn[x] |= 1 << m
            v = self.val[m]
            for m1, m2, op, n in self.annb[m // B]:
                o = m2 if m1 == m else (m1 if m2 == m else -1)
                if o >= 0 and not (self.kn[x] >> o) & 1 and deduce(v, op, n) is not None:
                    stack.append(o)

    def _render(self, d):
        k = d[0]
        if k == "u":
            return f"Setup survey (private): {self.mname(d[1])} = {d[2]}."
        if k == "s":
            _, label, m1, v1, m2, v2 = d
            return f"{label} (private): {self.mname(m1)} = {v1}, {self.mname(m2)} = {v2}."
        _, tag, m1, v1, m2, v2 = d
        return f"{tag} You see {self.mname(m1)} = {v1} and {self.mname(m2)} = {v2}."

    # ------------------------------------------------------------ dynamics
    def _toll_count(self, p, j):
        if p == 0:
            return sum(1 for i in range(j) if self.owner[i] == 1)
        return sum(1 for i in range(j + 1, B) if self.owner[i] == 0)

    def _do(self, actor, a):
        if actor == CHANCE:
            return self._do_chance(a)
        p, o = actor, 1 - actor
        tag = f"S{self.season + 1} T{self.turn}:"
        b = self.blk
        if self.phase == 0 and a < SC1:
            j = a
            m = b * B + j
            v = self.val[m]
            cnt = self._toll_count(p, j)
            fee = TOLL * cnt
            self.owner[j] = p
            self.honey[p] += v - fee
            self.honey[o] += fee
            self.hives[p] -= 1
            lost = ""
            if self.hives[p] == 0 and self.tokens[p] > 0:
                lost = f" Its {self.tokens[p]} unused dance token(s) are lost."
                self.tokens[p] = 0
            toll = f" Toll: pays {fee} to Player {o}." if cnt else " No toll."
            for x in (0, 1):
                self._fact(x, m, len(self._obs[x]))
            self.emit(None, f"{tag} Player {p} claims {self.mname(m)}, flipping {v}.{toll} "
                            f"Honey: {self.honey[0]} - {self.honey[1]}.{lost}")
            self.pubk |= 1 << m
            for x in (0, 1):
                self._know(x, m)
            return self._end_turn()
        if self.phase == 0:
            self.tokens[p] -= 1
            self.pick1 = a - SC1
            self.phase = 1
            self.emit(None, f"{tag} Player {p} spends a dance token on {self.mname(b * B + self.pick1)}.")
            return
        if self.phase == 1:
            self.pick2 = a - SC2
            m1, m2 = b * B + self.pick1, b * B + self.pick2
            self.emit(None, f"{tag} Player {p} pairs it with {self.mname(m2)}; Player {o} chooses Sum or Gap.")
            d = ("c", tag, m1, self.val[m1], m2, self.val[m2])
            li = len(self._obs[p])
            self.priv[p].append((li, (), "c", (tag, m1, m2)))
            self._fact(p, m1, li)
            self._fact(p, m2, li)
            self.emit(p, self._render(d), d)
            self._know(p, m1)
            self._know(p, m2)
            self.phase = 2
            return
        # phase 2: tollkeeper p, scout s
        s = self.actor
        m1, m2 = b * B + self.pick1, b * B + self.pick2
        v1, v2 = self.val[m1], self.val[m2]
        op = a - SUM
        n = v1 + v2 if op == 0 else abs(v1 - v2)
        idx = len(self.ann)
        self.ann.append((m1, m2, op, n))
        ab = list(self.annb)
        ab[b] = ab[b] + ((m1, m2, op, n),)
        self.annb = tuple(ab)
        for x in (0, 1):
            self._fact(x, self.NM + idx, len(self._obs[x]))
        expr = f"{self.mname(m1)} + {self.mname(m2)} = {n}" if op == 0 else f"|{self.mname(m1)} - {self.mname(m2)}| = {n}"
        self.emit(None, f"{tag} Player {p} chooses {'Sum' if op == 0 else 'Gap'}: {expr}.")
        for x in (0, 1):
            k1, k2 = (self.kn[x] >> m1) & 1, (self.kn[x] >> m2) & 1
            if k1 != k2:
                kv, other = (v1, m2) if k1 else (v2, m1)
                if deduce(kv, op, n) is not None:
                    self._know(x, other)
        self._end_turn()

    def _end_turn(self):
        self.phase = 0
        self.pick1 = self.pick2 = -1
        self.turn += 1
        if self.hives[0] == 0 and self.hives[1] == 0:
            return self._end_season()
        o = 1 - self.actor
        if self.hives[o] > 0:
            self.actor = o

    def _end_season(self):
        self.emit(None, f"Season {self.season + 1} ends; the meadows of block {sec_name(self.blk)} are turned "
                        f"face-down again. Honey: Player 0 {self.honey[0]}, Player 1 {self.honey[1]}.")
        if self.season + 1 >= self.C.SEASONS:
            self.season = self.C.SEASONS
            return
        for p in (0, 1):
            self.cq += [("x", p), ("y", p), ("y", p)]

    def _do_chance(self, a):
        t = self.cq.pop(0)
        hi = len(self._hist)
        if t[0] == "v":
            self.val = self.val + (a + 1,)
        elif t[0] == "u":
            p, b = t[1], t[2]
            m = b * B + a
            li = len(self._obs[p])
            d = ("u", m, self.val[m])
            self.priv[p].append((li, (hi,), "u", (b,)))
            self._fact(p, m, li)
            self.emit(p, self._render(d), d)
            self._know(p, m)
        elif t[0] == "x":
            self.svb, self.svh = a, (hi,)
        else:
            p = t[1]
            self.svp += (a,)
            self.svh += (hi,)
            if len(self.svp) == 2:
                b = self.svb
                m1, m2 = b * B + self.svp[0], b * B + self.svp[1]
                label = f"Survey before season {self.season + 2}"
                li = len(self._obs[p])
                d = ("s", label, m1, self.val[m1], m2, self.val[m2])
                self.priv[p].append((li, self.svh, "s", (label, b)))
                self._fact(p, m1, li)
                self._fact(p, m2, li)
                self.emit(p, self._render(d), d)
                self._know(p, m1)
                self._know(p, m2)
                self.svb, self.svp, self.svh = -1, (), ()
        if not self.cq:
            self._start_season()

    def _start_season(self):
        g = self.C
        self.season += 1
        s = self.season
        self.blk = b = g.SCHED[s]
        self.owner = [-1] * B
        self.hives = [HIVES, HIVES]
        self.tokens = [TOKENS, TOKENS]
        self.actor = s % 2
        self.phase = 0
        self.turn = 1
        visit = g.VISITS_OF[b].index(s) + 1
        for p in (0, 1):
            self.sstart[p].append(len(self._obs[p]))
        X = sec_name(b)
        self.emit(None, f"Season {s + 1} of {g.SEASONS} opens block {X} (visit {visit} of 2): meadows {X}1-{X}8 "
                        f"face-down, West apiary beyond {X}1, East beyond {X}8. Player {self.actor} moves first.")

    # ------------------------------------------------------------ scoring
    def _returns(self):
        h = self.honey
        if h[0] == h[1]:
            return [0.0, 0.0]
        return [1.0, -1.0] if h[0] > h[1] else [-1.0, 1.0]

    def _plan(self, x):
        h = self.hives[x]
        if h == 0:
            return 0.0, {}
        b = self.blk
        base = b * B
        kx = self.kn[x]
        val = self.val
        hint = None
        for m1, m2, op, n in self.annb[b]:
            if op == 0 and not (kx >> m1) & 1 and not (kx >> m2) & 1:
                if hint is None:
                    hint = {}
                hint[m1] = hint[m2] = n / 2.0
        opp = 1 - x
        owner = self.owner
        cnt = 0
        nets = []
        for j in (range(B) if x == 0 else range(B - 1, -1, -1)):
            ow = owner[j]
            if ow < 0:
                m = base + j
                if (kx >> m) & 1:
                    v = val[m]
                elif hint is not None:
                    v = hint.get(m, 9.5)
                else:
                    v = 9.5
                nets.append((v - 4 * cnt, j))         # 2 * TOLL: you pay it and the opponent gains it
            elif ow == opp:
                cnt += 1
        nets.sort(reverse=True)
        top = nets[:h]
        return sum(n for n, _ in top), {j: n for n, j in top}

    def heuristic(self, player):
        o = 1 - player
        d = float(self.honey[player] - self.honey[o])
        if self.cq or self.season < 0 or self.season >= self.C.SEASONS:
            return d
        sp, pp = self._plan(player)
        so, po = self._plan(o)
        for j in pp.keys() & po.keys():
            sp -= 0.5 * pp[j]
            so -= 0.5 * po[j]
        fut = self.C.FUT[self.season]
        k = (self.kn[player] & fut).bit_count() - (self.kn[o] & fut).bit_count()
        return d + LAM * (sp - so) + MU * k

    # ------------------------------------------------------------ presentation
    def _action_str(self, player, a):
        b = max(self.blk, 0)
        if a < SC1:
            m = b * B + a
            c = self._toll_count(player, a)
            return f"Claim {self.mname(m)}" + (f" (toll: pay {TOLL * c} honey)" if c else " (no toll)")
        if a < SC2:
            return f"Scout: spend a dance token, first meadow {self.mname(b * B + a - SC1)}"
        if a < SUM:
            return f"Scout: second meadow {self.mname(b * B + a - SC2)}" + \
                (f" (paired with {self.mname(b * B + self.pick1)})" if self.pick1 >= 0 else "")
        return "Tollkeeper: announce the Sum" if a == SUM else "Tollkeeper: announce the Gap"

    def aids_text(self, player):
        g = self.C
        kx = self.kn[player]
        rows = []
        start = max(self.season, 0)
        order = []
        for s in range(start, g.SEASONS):
            if g.SCHED[s] not in order:
                order.append(g.SCHED[s])
        order += [b for b in range(g.NB) if b not in order]
        for b in order:
            vals = [f"{self.mname(m)}={self.val[m]}" for m in range(b * B, b * B + B) if (kx >> m) & 1]
            anns = [(f"{self.mname(m1)}+{self.mname(m2)}={n}" if op == 0 else f"|{self.mname(m1)}-{self.mname(m2)}|={n}")
                    for m1, m2, op, n in self.annb[b] if not ((kx >> m1) & 1 and (kx >> m2) & 1)]
            if vals or anns:
                rows.append(f"{sec_name(b)}: " + ", ".join(vals + anns))
        return "Known values and open announcements, by block (next needed first): " + (" | ".join(rows) or "none") + "."

    def status_text(self, player):
        g = self.C
        o = 1 - player
        if self.season >= g.SEASONS:
            return f"Game over. You are Player {player}. Honey: you {self.honey[player]}, opponent {self.honey[o]}."
        if self.cq or self.season < 0:
            return f"You are Player {player}. The next season is being prepared."
        b = self.blk
        X = sec_name(b)
        L = [f"You are Player {player} ({SIDE[player]}; your apiary is beyond {X}{1 if player == 0 else B}). "
             f"Season {self.season + 1} of {g.SEASONS}, block {X} (visit {g.VISITS_OF[b].index(self.season) + 1} of 2). "
             f"Turn {self.turn}."]
        row = []
        for j in range(B):
            ow = self.owner[j]
            m = b * B + j
            row.append(f"{self.mname(m)}: face-down" if ow < 0 else
                       f"{self.mname(m)}: {self.val[m]} ({'your hive' if ow == player else 'opponent hive'})")
        L.append("Meadows (West to East): " + "; ".join(row))
        L.append(f"Honey: you {self.honey[player]}, opponent {self.honey[o]}.")
        L.append(f"This season: hives left you {self.hives[player]}, opponent {self.hives[o]}; dance tokens you "
                 f"{self.tokens[player]}, opponent {self.tokens[o]}.")
        if self.phase == 2:
            if player == self.actor:
                L.append(f"Your scout of {self.mname(b * B + self.pick1)} and {self.mname(b * B + self.pick2)}: "
                         f"waiting for the opponent's Sum/Gap choice.")
            else:
                L.append(f"Opponent scouted {self.mname(b * B + self.pick1)} and {self.mname(b * B + self.pick2)}. "
                         f"You are the tollkeeper: choose whether their Sum or Gap is announced.")
        elif self.current_player() == player:
            if self.phase == 1:
                L.append(f"Scouting: first meadow {self.mname(b * B + self.pick1)} chosen; choose the second meadow.")
            elif self._must_scout(player):
                L.append("Your move. Scouting floor: you have placed more hives than you have spent dance tokens "
                         "(at most 2 needed), so you must scout now.")
            else:
                L.append("Your move: claim a meadow or start a scout.")
        else:
            if self.phase == 1:
                L.append(f"Opponent is scouting; first meadow {self.mname(b * B + self.pick1)}.")
            else:
                L.append("Opponent to move.")
        if self.memory_aids:
            L.append(self.aids_text(player))
        return "\n".join(L)

    # ------------------------------------------------------------ memory views
    def facts(self, p):
        NM = self.NM
        out = []
        for li, fid in self.seen[p]:
            if fid < NM:
                out.append((li, fid, VALUE_COST, fid // B))
            else:
                out.append((li, fid, CONS_COST, self.ann[fid - NM][0] // B))
        return out

    def fact_cost(self, fid):
        return VALUE_COST if fid < self.NM else CONS_COST

    def known_all(self, p):
        return self.kn[p] | sum(1 << m for m in self.visible_values())

    def summary_size(self, p):
        """Tokens of the complete summary: every value known (deductions included) and every
        announcement not yet resolved (the memory-aids text)."""
        kx = self.kn[p]
        open_ = sum(1 for m1, m2, _, _ in self.ann if not ((kx >> m1) & 1 and (kx >> m2) & 1))
        return kx.bit_count() * VALUE_COST + open_ * CONS_COST

    def summary_facts(self, p, budget):
        """Belady summary (longbase) with the bookkeeping a perfect summariser would do: an
        announcement whose two values are held is dropped, and one that fixes the partner of a held
        value is replaced by that value."""
        NM = self.NM
        held, cby = {}, {}
        total = 0.0
        heap, last_t, t = [], None, 0
        t_of = self._clock(p)

        def add(fid, li):
            nonlocal total
            if fid < NM:
                cost, item = VALUE_COST, fid // B
            else:
                cost, item = CONS_COST, self.ann[fid - NM][0] // B
            held[fid] = (cost, item, li)
            total += cost
            heapq.heappush(heap, (-self.next_use(item, t), li, fid))

        def drop(fid):
            nonlocal total
            total -= held.pop(fid)[0]
            if fid >= NM:
                m1, m2 = self.ann[fid - NM][:2]
                cby.get(m1, set()).discard(fid)
                cby.get(m2, set()).discard(fid)

        def value(m, li):
            stack = [m]
            while stack:
                m = stack.pop()
                if m in held:
                    continue
                add(m, li)
                for c in list(cby.get(m, ())):
                    m1, m2, op, n = self.ann[c - NM]
                    o = m2 if m1 == m else m1
                    drop(c)
                    if o not in held and deduce(self.val[m], op, n) is not None:
                        stack.append(o)

        for li, fid in self.seen[p]:
            t = t_of(li)
            if t != last_t:
                last_t = t
                heap = [(-self.next_use(it, t), l0, f) for f, (_, it, l0) in held.items()]
                heapq.heapify(heap)
            if fid < NM:
                value(fid, li)
            elif fid not in held:
                m1, m2, op, n = self.ann[fid - NM]
                h1, h2 = m1 in held, m2 in held
                if h1 != h2 and deduce(self.val[m1 if h1 else m2], op, n) is not None:
                    value(m2 if h1 else m1, li)
                elif not (h1 and h2):
                    add(fid, li)
                    cby.setdefault(m1, set()).add(fid)
                    cby.setdefault(m2, set()).add(fid)
            while total > budget and heap:
                _, _, f = heapq.heappop(heap)
                if f in held:
                    drop(f)
        return set(held)

    def starts(self, p):
        return self.sstart[p].tolist()

    def history_actions(self):
        h = LongState.history_actions(self)
        for m, v in enumerate(self.val):       # value draws are the first NM chance outcomes
            h[m] = v - 1
        return h

    def next_use(self, item, t):
        vs = self.C.VISITS_OF[item]
        i = bisect.bisect_left(vs, t)
        return vs[i] if i < len(vs) else 10 ** 6

    def live_mask(self):
        """Meadows whose values can still affect play: the open block and blocks visited again later.
        Values elsewhere are never drawn again in worlds (they cannot change any future outcome)."""
        if self.season < 0 or self.cq and self.season < 0:
            return None
        s = max(self.season, 0)
        if s >= self.C.SEASONS:
            return 0
        return self.C.FUT[s] | (((1 << B) - 1) << (self.blk * B))

    def visible_values(self):
        if self.season < 0 or self.season >= self.C.SEASONS or self.cq:
            return {}
        b = self.blk
        return {b * B + j: self.val[b * B + j] for j in range(B) if self.owner[j] >= 0}

    def memory_view(self, p, mode):
        NM = self.NM
        if mode is None:
            fs = [fid for _, fid in self.seen[p]]
        elif mode[0] == "s":
            fs = self.summary_facts(p, mode[1])
        else:
            cut = self._window_cut(p, mode)
            fs = [fid for li, fid in self.seen[p] if li >= cut]
        fixed = self.visible_values()
        cons = []
        for f in set(fs):
            if f < NM:
                fixed[f] = self.val[f]
            else:
                cons.append(self.ann[f - NM])
        return View(fixed, cons, NM, self.live_mask())

    def forgetting_options(self, p):
        """{action: ("scout", log index)} for scout picks of a meadow whose value p's own log states
        (survey, scout or flip; not deductions, not the current board) while an unclaimed meadow p does
        not know is available for the same pick: the pick buys information p already has."""
        if self.is_terminal() or self.cq or self.season < 0 or self.phase == 2:
            return {}
        if self.current_player() != p:
            return {}
        b = self.blk
        vis = self.visible_values()
        last = {}
        for li, fid in self.seen[p]:
            if fid < self.NM and fid // B == b:
                last[fid] = li
        wasted, useful = {}, False
        for a in self.legal_actions():
            if not (SC1 <= a < SUM):
                continue
            m = b * B + (a - SC1 if a < SC2 else a - SC2)
            if m in last and m not in vis:
                wasted[a] = ("scout", last[m])
            elif not (self.kn[p] >> m) & 1:
                useful = True
        return wasted if useful else {}

    # ------------------------------------------------------------ determinization
    def world(self, player, rng, view):
        w = self.clone()
        vals = list(self.val)
        fixed = view.fixed
        if view.free:
            for m, v in zip(view.free, rng.choices(range(1, N_V + 1), k=len(view.free))):
                vals[m] = v
        for _, sol in view.groups:
            if sol[0] == "dfs":
                for m, v in zip(sol[1], _dfs_draw(sol[1], sol[2], fixed, rng)):
                    vals[m] = v
            else:
                for m, v in zip(sol[0], rng.choice(sol[1])):
                    vals[m] = v
        hsub = {}
        w.val = tuple(vals)
        o = 1 - player
        NB = self.C.NB
        pv, newd, newf = [], {}, {}
        priv_m = 0
        for li, hidx, kind, data in self.priv[o]:
            if kind == "u":
                b = data[0]
                j = rng.randrange(B)
                hsub[hidx[0]] = j
                m = b * B + j
                newd[li] = ("u", m, vals[m])
                newf[li] = (m,)
                priv_m |= 1 << m
            elif kind == "s":
                label = data[0]
                b = rng.randrange(NB)
                j1, j2 = rng.sample(range(B), 2)
                hsub[hidx[0]], hsub[hidx[1]], hsub[hidx[2]] = b, j1, j2
                m1, m2 = b * B + j1, b * B + j2
                newd[li] = ("s", label, m1, vals[m1], m2, vals[m2])
                newf[li] = (m1, m2)
                priv_m |= (1 << m1) | (1 << m2)
                data = (label, b)
            else:
                tag, m1, m2 = data
                newd[li] = ("c", tag, m1, vals[m1], m2, vals[m2])
                priv_m |= (1 << m1) | (1 << m2)
            pv.append((li, hidx, kind, data))
        w.priv[o] = Log(tuple(pv))
        w.kn[o] = self.pubk | priv_m            # `seen` of the opponent is left as it was (unused in search)
        if view.mask != self.kn[player]:
            w.kn[player] = view.mask
        w._rewrite_private(o, [(li, newd.get(li, d)) for li, d in self._pd[o]], hsub)
        return w

    def _fast_resample(self, player, rng):
        if len(self.val) < self.NM:
            return None
        return self.world(player, rng, self.memory_view(player, None))

    def resample_forgetful(self, player, rng, k):
        return self.world(player, rng, self.memory_view(player, None if k is None else ("k", k)))


_RULES = (Path(__file__).parent / "rules" / "waggle_long.md").read_text(encoding="utf-8")


class WaggleLongGame(SCGame):
    NB = 26
    STATE_CLS = WaggleLongState
    NUM_DISTINCT_ACTIONS = 26
    TOK_RATIO_G = 1.70        # Qwen2.5 tokens per chars/4 of the log (measured on a load-1 game)

    @classmethod
    def finish(cls):
        nb = cls.NB
        g = nb // 2
        sched = []
        for i in range(nb + g):
            if i < nb:
                sched.append(i)
            if i >= g:
                sched.append(i - g)
        cls.SCHED = tuple(sched)
        cls.MNAMES = tuple(f"{sec_name(m // B)}{m % B + 1}" for m in range(nb * B))
        cls.SEASONS = len(sched)
        cls.VISITS_OF = tuple(tuple(s for s, x in enumerate(sched) if x == b) for b in range(nb))
        fut = []
        for s in range(cls.SEASONS):
            m = 0
            for b in range(nb):
                if any(v > s for v in cls.VISITS_OF[b]):
                    m |= ((1 << B) - 1) << (b * B)
            fut.append(m)
        cls.FUT = tuple(fut)
        cls.MAX_CHANCE_OUTCOMES = max(N_V, nb, B)
        cls.MAX_GAME_LENGTH = cls.SEASONS * (2 * HIVES + 3 * 2 * TOKENS)
        cls.RULES = _RULES.format(NB=nb, LAST=sec_name(nb - 1), SEASONS=cls.SEASONS, GAP=g)
        return cls


def _level(lv, **kw):
    return type(f"WaggleLongGame{lv}", (WaggleLongGame,), {"SHORT_NAME": f"waggle_long_{lv}",
                                                            "LONG_NAME": f"Waggle Toll long form (load {lv})",
                                                            **kw}).finish()


LEVELS = {
    1: _level(1, NB=26),        # 52 seasons, ~36k Qwen tokens, ~1,040 decisions (search play)
    2: _level(2, NB=50),        # 100 seasons, ~69k tokens, ~2,000 decisions
    3: _level(3, NB=100),       # 200 seasons, ~139k tokens, ~4,000 decisions
}
