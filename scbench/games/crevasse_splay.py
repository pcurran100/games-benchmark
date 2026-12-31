"""Crevasse & Splay (design cand4_26, batch 4 creativity track; judge verdict REVISE).

ONE documented revision (the judge's): each player takes THREE actions per round (design: two), and the
crest column gets +4 inflow (design: +2).  Everything else follows the design.  Player 0 = design's P1,
Player 1 = design's P2.  Player 1 starts with KOMI points (design: 1, tunable 0-2).

Board: 5 columns A-E x 4 rows (row 1 = apex, row 4 = sea).  Plot id = (row-1)*5 + col (A=0), so plots are
processed in id order during a flood (rows 1..4, A..E within a row).

Tiles: each player owns 8 levee tiles with ids 0..7, value = id // 2 (0,0,1,1,2,2,3,3).  Ids exist only
for bookkeeping; the two tiles of equal value are interchangeable.  Placing "a v-tile" always takes the
lowest id of value v in hand.

Action ids (players):
  0      Claim (then choose a plot)
  1-4    Levee with a tile of value 0-3 (then choose a plot); seen only by the actor
  5      Breach (then choose the target plot)
  6      Pass
  7-26   plot 0-19 for the pending Claim / Levee / Breach
  27     spill held water down-left (column - 1)
  28     spill held water down-right (column + 1)
Chance outcomes: tile id 0-7 drawn from the drawer's bag (uniform over remaining ids; seen only by the
drawer), or a crest column 0-4 (public, uniform).  Setup: Player 0 draws 4, Player 1 draws 4, crest cards
for rounds 1 and 2.  Rounds 2-5 start with one draw each (Player 0 first) and the crest card of the next
round.

Interpretation choices / edge cases
  * Round order: Player 0 starts odd rounds, Player 1 even rounds; players alternate until each has taken
    3 actions (6 per round, 36 per game).  Pass is always legal.
  * Claim: any unclaimed plot (levees already on it, from either player, stay; the claimer now controls it).
  * Levee: on an unclaimed plot or a plot you claim (a plot the opponent claims is illegal).  No limit on
    tiles per plot.  The opponent sees the plot, not the value.
  * Breach: legal if you have a token and some plot holding at least one face-up tile is orthogonally next
    to a plot you claim (the target itself may be anyone's or unclaimed, even your own).  The highest
    face-up tile there is discarded; ties go to the breacher's opponent's tile, then the earliest placed.
  * Flood: water w > 0 reaching a plot flips all its tiles face-up (values become public).  Wall W = sum
    of its tiles.  w > W: floods (tiles discarded, silt +1 up to 3, w-1 flows straight down; out of row 4
    it drains).  w <= W: holds (tiles stay face-up); its controller sends all w diagonally down-left or
    down-right.  In row 4 the water drains to the sea either way (no decision); at the A/E edges only one
    direction exists (no decision).  Controller: owner if claimed, else the player whose tiles there total
    more; on a tie, the owner of the earliest-placed tile still on the plot.  (A holding plot always has
    W >= 1, so it has tiles and a controller.)
  * Harvest: each claimed plot that did not flood this round scores 1 + its silt for its owner.
  * End after round 6: higher score wins; tie -> more total silt on own claimed plots; tie -> Player 0.
  * Hand counts, bag counts, claim markers and breach tokens of both players are public; a player's
    face-down tile values are known to that player only; all face-up / flooded / breached tiles are public.
  * status_text (memory_aids False) shows only the current board, own hand and public counts; the
    opponent's tiles seen so far (the elimination count) appear only with memory_aids.
  * Determinization (exact sampler of the design): uniformly permute the opponent's tile ids that the
    resampler has not seen face-up; the opponent's hidden draws and hidden Levee-v choices in the history
    are relabelled through that permutation (Levee-v becomes Levee-value(mp[id])), then replayed.  Hand /
    bag / face-down roles are kept, so every replayed action is legal and the resampler's log is identical.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

KOMI = 0            # Player 1's starting points (design 1; seat screen 31 Dec 2026: with 1, Player 0 scored 0.33 [0.19, 0.51], n=30)
NCOL, NROW = 5, 4
NP = NCOL * NROW
ROUNDS = 6
ACTS = 3            # revision: actions per player per round (design: 2)
CREST_BONUS = 4     # revision: crest inflow bonus (design: 2)
BASE = (0, 1, 1, 2, 2, 3, 3)   # base flow per round (index 1..6)
MARKERS = 5
BREACHES = 2
NTILE = 8
SETUP_DRAWS = 4

A_CLAIM, A_LEVEE, A_BREACH, A_PASS, A_PLOT, A_LEFT, A_RIGHT = 0, 1, 5, 6, 7, 27, 28
COLS = "ABCDE"
CH = pyspiel.PlayerId.CHANCE
TERM = pyspiel.PlayerId.TERMINAL


def pname(i):
    return f"{COLS[i % NCOL]}{i // NCOL + 1}"


ADJ = []
for _i in range(NP):
    _r, _c = divmod(_i, NCOL)
    _n = []
    if _r > 0:
        _n.append(_i - NCOL)
    if _r < NROW - 1:
        _n.append(_i + NCOL)
    if _c > 0:
        _n.append(_i - 1)
    if _c < NCOL - 1:
        _n.append(_i + 1)
    ADJ.append(tuple(_n))


def spill_targets(i):
    r, c = divmod(i, NCOL)
    if r >= NROW - 1:
        return ()
    out = []
    if c > 0:
        out.append(i + NCOL - 1)
    if c < NCOL - 1:
        out.append(i + NCOL + 1)
    return tuple(out)


class CrevasseState(SCState):
    def _setup(self):
        self.cq = [0] * SETUP_DRAWS + [1] * SETUP_DRAWS + [11, 12]   # 0/1 = draw for player, 10+k = crest of round k
        self.rnd = 1
        self.stage = 0            # 0 actions, 1 flood (pending spill), 2 over
        self.crest = [-1] * (ROUNDS + 1)
        self.hand = [[], []]
        self.bag = [list(range(NTILE)), list(range(NTILE))]
        self.markers = [MARKERS, MARKERS]
        self.breaches = [BREACHES, BREACHES]
        self.claim = [-1] * NP
        self.silt = [0] * NP
        self.tiles = [[] for _ in range(NP)]   # per plot: list of (owner, id, faceup)
        self.scores = [0, KOMI]
        self.nact = 0
        self.pend = -1
        self.pend_id = -1
        self.lev_ids = [[], []]   # ids chosen by each player's Levee actions, in order
        self.known = [set(), set()]   # each player's tile ids publicly seen face-up
        self.water = [0] * NP
        self.fl = [0] * NP
        self.fidx = 0
        self.spill = -1
        self.spill_w = 0
        self.spill_ctrl = -1

    # ----- structure -----
    def _starter(self):
        return 0 if self.rnd % 2 == 1 else 1

    def _actor(self):
        s = self._starter()
        return s if self.nact % 2 == 0 else 1 - s

    def _cur_player(self):
        if self.cq:
            return CH
        if self.stage == 0:
            return self._actor()
        if self.stage == 1:
            return self.spill_ctrl
        return TERM

    def _breach_targets(self, p):
        cl = self.claim
        out = []
        for i in range(NP):
            tl = self.tiles[i]
            if tl and any(t[2] for t in tl) and any(cl[j] == p for j in ADJ[i]):
                out.append(i)
        return out

    def _legal(self, p):
        if self.stage == 1:
            return [A_LEFT, A_RIGHT]
        cl = self.claim
        pend = self.pend
        if pend < 0:
            acts = []
            if self.markers[p] > 0 and -1 in cl:
                acts.append(A_CLAIM)
            vals = set(t // 2 for t in self.hand[p])
            for v in range(4):
                if v in vals:
                    acts.append(A_LEVEE + v)
            if self.breaches[p] > 0 and self._breach_targets(p):
                acts.append(A_BREACH)
            acts.append(A_PASS)
            return acts
        if pend == A_CLAIM:
            return [A_PLOT + i for i in range(NP) if cl[i] < 0]
        if pend == A_BREACH:
            return [A_PLOT + i for i in self._breach_targets(p)]
        return [A_PLOT + i for i in range(NP) if cl[i] < 0 or cl[i] == p]

    def _chance(self):
        k = self.cq[0]
        if k < 2:
            b = self.bag[k]
            pr = 1.0 / len(b)
            return [(t, pr) for t in sorted(b)]
        return [(c, 0.2) for c in range(NCOL)]

    def _visible(self, actor, action):
        if actor == CH:
            k = self.cq[0]
            if k < 2:
                return (k == 0, k == 1)
            return (True, True)
        if self.stage == 0 and self.pend < 0 and A_LEVEE <= action < A_LEVEE + 4:
            return (actor == 0, actor == 1)
        return (True, True)

    def _controller(self, i):
        o = self.claim[i]
        if o >= 0:
            return o
        tl = self.tiles[i]
        s = [0, 0]
        for t in tl:
            s[t[0]] += t[1] // 2
        if s[0] != s[1]:
            return 0 if s[0] > s[1] else 1
        return tl[0][0]

    # ----- dynamics -----
    def _begin_actions(self):
        cr = self.crest[self.rnd]
        nxt = self.crest[self.rnd + 1] if self.rnd < ROUNDS else -1
        self.emit(None, f"Round {self.rnd} actions begin: base flow {BASE[self.rnd]}, crest column "
                        f"{COLS[cr]} (+{CREST_BONUS})"
                        + (f", next round's crest column {COLS[nxt]}" if nxt >= 0 else "")
                        + f". Player {self._starter()} acts first.")

    def _do(self, actor, a):
        if actor == CH:
            k = self.cq.pop(0)
            when = "Setup" if self.rnd == 1 else f"Round {self.rnd}"
            if k < 2:
                self.bag[k].remove(a)
                self.hand[k].append(a)
                self.emit(k, f"{when}: you draw a {a // 2}-tile from your bag.")
                self.emit(1 - k, f"{when}: Player {k} draws a tile from their bag.")
            else:
                rr = k - 10
                self.crest[rr] = a
                self.emit(None, f"{when}: the crest card for round {rr} is column {COLS[a]}.")
            if not self.cq:
                self._begin_actions()
            return
        p = actor
        r = self.rnd
        if self.stage == 1:
            i = self.spill
            t = i + NCOL - 1 if a == A_LEFT else i + NCOL + 1
            if t not in spill_targets(i):
                raise ValueError("illegal spill")
            self.water[t] += self.spill_w
            self.emit(None, f"Round {r} flood: Player {p} spills {self.spill_w} water from {pname(i)} "
                            f"down-{'left' if a == A_LEFT else 'right'} to {pname(t)}.")
            self.spill = -1
            self.spill_ctrl = -1
            self.fidx = i + 1
            self._run_flood()
            return
        if self.pend < 0:
            if a == A_PASS:
                self.emit(None, f"Round {r}: Player {p} passes.")
                self._end_action()
            elif a == A_CLAIM:
                self.pend = a
                self.emit(p, f"Round {r}: you choose to claim a plot.")
            elif a == A_BREACH:
                self.pend = a
                self.emit(p, f"Round {r}: you choose to breach.")
            else:
                v = a - A_LEVEE
                tid = min(t for t in self.hand[p] if t // 2 == v)
                self.pend = a
                self.pend_id = tid
                self.lev_ids[p].append(tid)
                self.emit(p, f"Round {r}: you choose to place your {v}-tile as a levee.")
            return
        i = a - A_PLOT
        pend = self.pend
        if pend == A_CLAIM:
            self.claim[i] = p
            self.markers[p] -= 1
            self.emit(None, f"Round {r}: Player {p} claims {pname(i)} (silt {self.silt[i]}).")
        elif pend == A_BREACH:
            tl = self.tiles[i]
            best, bk = -1, None
            for j, t in enumerate(tl):
                if t[2]:
                    key = (t[1] // 2, 1 if t[0] != p else 0, -j)
                    if bk is None or key > bk:
                        best, bk = j, key
            t = tl.pop(best)
            self.breaches[p] -= 1
            self.emit(None, f"Round {r}: Player {p} breaches {pname(i)}: Player {t[0]}'s face-up "
                            f"{t[1] // 2}-tile there is discarded.")
        else:
            tid = self.pend_id
            self.hand[p].remove(tid)
            self.tiles[i].append((p, tid, 0))
            self.emit(p, f"Round {r}: you place your {tid // 2}-tile face-down on {pname(i)}.")
            self.emit(1 - p, f"Round {r}: Player {p} places a face-down levee tile on {pname(i)}.")
            self.pend_id = -1
        self.pend = -1
        self._end_action()

    def _end_action(self):
        self.nact += 1
        if self.nact < 2 * ACTS:
            return
        r = self.rnd
        self.stage = 1
        b = BASE[r]
        cr = self.crest[r]
        self.water = [0] * NP
        for c in range(NCOL):
            self.water[c] = b + (CREST_BONUS if c == cr else 0)
        self.fl = [0] * NP
        self.fidx = 0
        self.emit(None, f"Round {r} flood: every row-1 plot receives {b} water, crest column {COLS[cr]} "
                        f"receives {b + CREST_BONUS}.")
        self._run_flood()

    def _run_flood(self):
        r = self.rnd
        W_ = self.water
        while self.fidx < NP:
            i = self.fidx
            w = W_[i]
            if w <= 0:
                self.fidx += 1
                continue
            tl = self.tiles[i]
            parts = []
            wall = 0
            for j, t in enumerate(tl):
                v = t[1] // 2
                wall += v
                if not t[2]:
                    tl[j] = (t[0], t[1], 1)
                    self.known[t[0]].add(t[1])
                    parts.append(f"P{t[0]} {v} (revealed)")
                else:
                    parts.append(f"P{t[0]} {v}")
            desc = ", ".join(parts) if parts else "no tiles"
            row = i // NCOL
            head = f"Round {r} flood: {pname(i)} gets {w} water against wall {wall} ({desc})"
            if w > wall:
                self.tiles[i] = []
                self.silt[i] = min(3, self.silt[i] + 1)
                self.fl[i] = 1
                out = w - 1
                if out > 0 and row < NROW - 1:
                    W_[i + NCOL] += out
                    tail = f"{out} water flows down to {pname(i + NCOL)}"
                elif out > 0:
                    tail = f"{out} water drains to the sea"
                else:
                    tail = "no water flows on"
                self.emit(None, f"{head}: it floods, tiles discarded, silt now {self.silt[i]}; {tail}.")
            else:
                k = self._controller(i)
                tg = spill_targets(i)
                if not tg:
                    self.emit(None, f"{head}: it holds; the water drains to the sea.")
                elif len(tg) == 1:
                    W_[tg[0]] += w
                    self.emit(None, f"{head}: it holds; Player {k} controls it and the water spills to "
                                    f"{pname(tg[0])} (only direction).")
                else:
                    self.emit(None, f"{head}: it holds; Player {k} controls it and chooses where to spill "
                                    f"({pname(tg[0])} or {pname(tg[1])}).")
                    self.spill = i
                    self.spill_w = w
                    self.spill_ctrl = k
                    return
            self.fidx += 1
        self._harvest()

    def _harvest(self):
        r = self.rnd
        gains = [[], []]
        for i in range(NP):
            o = self.claim[i]
            if o >= 0 and not self.fl[i]:
                gains[o].append((i, 1 + self.silt[i]))
        txt = []
        for p in (0, 1):
            g = sum(x for _, x in gains[p])
            self.scores[p] += g
            det = ", ".join(f"{pname(i)} {x}" for i, x in gains[p])
            txt.append(f"Player {p} scores {g}" + (f" ({det})" if det else ""))
        self.emit(None, f"Round {r} harvest: " + "; ".join(txt)
                        + f". Score: Player 0 {self.scores[0]}, Player 1 {self.scores[1]}.")
        self.water = [0] * NP
        self.fidx = 0
        if r >= ROUNDS:
            self.stage = 2
            s0, s1 = self._silt_tot()
            self.emit(None, f"Game over. Final score: Player 0 {self.scores[0]}, Player 1 {self.scores[1]} "
                            f"(silt on claimed plots: {s0} vs {s1}).")
            return
        self.rnd = r + 1
        self.nact = 0
        self.stage = 0
        n = self.rnd
        self.cq = [0, 1, 10 + n + 1] if 2 <= n <= 5 else []
        if not self.cq:
            self._begin_actions()

    def _silt_tot(self):
        s = [0, 0]
        for i in range(NP):
            if self.claim[i] >= 0:
                s[self.claim[i]] += self.silt[i]
        return s

    # ----- scoring -----
    def _returns(self):
        a, b = self.scores
        if a == b:
            s0, s1 = self._silt_tot()
            a, b = (s0, s1) if s0 != s1 else (1, 0)
        return [1.0, -1.0] if a > b else [-1.0, 1.0]

    def _sim(self):
        """Finish the current round's flood with current walls and greedy spills (full information).
        Returns (flooded flags, silt after, walls after) or None if no flood is pending this round."""
        if self.stage == 2:
            return None
        silt = list(self.silt)
        walls = [sum(t[1] // 2 for t in tl) for tl in self.tiles]
        cl = self.claim
        if self.stage == 1:
            water = list(self.water)
            fl = list(self.fl)
            start = self.spill if self.spill >= 0 else self.fidx
        else:
            cr = self.crest[self.rnd]
            b = BASE[self.rnd]
            water = [0] * NP
            for c in range(NCOL):
                water[c] = b + (CREST_BONUS if c == cr else 0)
            fl = [0] * NP
            start = 0
        for i in range(start, NP):
            w = water[i]
            if w <= 0:
                continue
            row = i // NCOL
            if w > walls[i]:
                fl[i] = 1
                walls[i] = 0
                if silt[i] < 3:
                    silt[i] += 1
                if row < NROW - 1 and w > 1:
                    water[i + NCOL] += w - 1
            else:
                tg = spill_targets(i)
                if not tg:
                    continue
                if len(tg) == 1:
                    water[tg[0]] += w
                    continue
                k = self._controller(i)
                bt, bs = tg[0], -1e9
                for t in tg:
                    o = cl[t]
                    inc = water[t] + w
                    if o < 0:
                        s = 0.0
                    else:
                        val = (1 + silt[t]) if inc > walls[t] else 0.3
                        s = val if o != k else -val
                    if s > bs:
                        bt, bs = t, s
                water[bt] += w
        return fl, silt, walls

    def heuristic(self, player):
        sc = self.scores
        h = float(sc[0] - sc[1])
        sim = self._sim()
        if sim is None:
            s0, s1 = self._silt_tot()
            h += 0.01 * (s0 - s1)
            return h if player == 0 else -h
        fl, silt, walls = sim
        F = ROUNDS - self.rnd
        cl = self.claim
        proj = [0.0, 0.0]
        for i in range(NP):
            o = cl[i]
            if o < 0:
                continue
            v = 1 + silt[i]
            if not fl[i]:
                proj[o] += v
            safety = 0.45 + 0.15 * min(walls[i], 3)
            proj[o] += F * v * safety + 0.01 * silt[i]
        for p in (0, 1):
            if self.cq:
                left_now = ACTS
            elif self.stage == 0:
                done = (self.nact + 1) // 2 if p == self._starter() else self.nact // 2
                left_now = ACTS - done
            else:
                left_now = 0
            rem = left_now + ACTS * F
            cur = 1 if left_now > 0 else 0
            proj[p] += min(self.markers[p], rem) * 0.35 * (F + cur)
            if rem > 0:
                tv = 0.0
                for t in self.hand[p]:
                    tv += 1 + t // 2
                for t in self.bag[p]:
                    tv += 1 + t // 2
                proj[p] += 0.15 * tv * min(1.0, (F + cur) / 2.0)
                proj[p] += 0.4 * min(self.breaches[p], rem) * (1 if F + cur > 0 else 0)
        h += proj[0] - proj[1]
        return h if player == 0 else -h

    # ----- presentation -----
    def _action_str(self, player, a):
        if a == A_LEFT or a == A_RIGHT:
            i = self.spill
            if i < 0:
                return "Spill down-left" if a == A_LEFT else "Spill down-right"
            t = i + NCOL - 1 if a == A_LEFT else i + NCOL + 1
            return f"Spill {self.spill_w} water from {pname(i)} down-{'left' if a == A_LEFT else 'right'} to {pname(t)}"
        if a < A_PLOT:
            if a == A_CLAIM:
                return f"Claim a plot (then choose it; {self.markers[player]} markers left)"
            if a == A_BREACH:
                return (f"Breach: discard the highest face-up tile of a plot next to one you claim "
                        f"(then choose it; {self.breaches[player]} tokens left)")
            if a == A_PASS:
                return "Pass"
            return f"Levee: place your {a - A_LEVEE}-tile face-down (then choose a plot)"
        i = a - A_PLOT
        if self.pend == A_CLAIM:
            return f"Claim {pname(i)} (silt {self.silt[i]})"
        if self.pend == A_BREACH:
            return f"Breach {pname(i)}"
        if A_LEVEE <= self.pend < A_LEVEE + 4:
            return f"Place your {self.pend - A_LEVEE}-tile face-down on {pname(i)}"
        return f"Plot {pname(i)}"

    def _cell(self, i, player):
        o = self.claim[i]
        s = f"{'.' if o < 0 else o}s{self.silt[i]}"
        toks = []
        for t in self.tiles[i]:
            v = t[1] // 2
            if t[2]:
                toks.append(f"{t[0]}:{v}")
            elif t[0] == player:
                toks.append(f"{t[0]}:({v})")
            else:
                toks.append(f"{t[0]}:?")
        if toks:
            s += "[" + " ".join(toks) + "]"
        return s

    def status_text(self, player):
        opp = 1 - player
        r = self.rnd
        L = []
        cr = self.crest[r]
        nxt = self.crest[r + 1] if r < ROUNDS else -1
        L.append(f"You are Player {player}. Round {r} of {ROUNDS}; base flow {BASE[r]}; crest column this round: "
                 f"{COLS[cr] if cr >= 0 else 'not yet revealed'} (+{CREST_BONUS}); next round's crest: "
                 + (COLS[nxt] if nxt >= 0 else ("none (last round)" if r >= ROUNDS else "not yet revealed")) + ".")
        if self.cq:
            L.append("Draws / crest forecast in progress.")
        elif self.stage == 0:
            act = self._actor()
            done = [0, 0]
            s = self._starter()
            done[s] = (self.nact + 1) // 2
            done[1 - s] = self.nact // 2
            who = "your" if act == player else "the opponent's"
            L.append(f"Action phase: {who} turn. Actions taken this round: you {done[player]} of {ACTS}, "
                     f"opponent {done[opp]} of {ACTS}. Player {s} started this round.")
            if self.pend >= 0:
                if act == player:
                    what = ("claim" if self.pend == A_CLAIM else "breach" if self.pend == A_BREACH
                            else f"levee with your {self.pend - A_LEVEE}-tile")
                    L.append(f"You are choosing the plot for your {what}.")
        elif self.stage == 1:
            wl = [f"{pname(j)} {self.water[j]}" for j in range(self.spill + 1, NP) if self.water[j] > 0]
            L.append(f"Flood in progress: {pname(self.spill)} holds {self.spill_w} water; Player {self.spill_ctrl} "
                     f"chooses to spill it down-left or down-right. Water already waiting at later plots: "
                     + (", ".join(wl) if wl else "none") + ".")
        else:
            L.append("Game over.")
        L.append("Board: owner (0/1/. unclaimed) + s<silt>, then levee tiles [owner:value]; "
                 "(v) = your face-down tile, ? = opponent face-down tile, plain value = face-up.")
        for row in range(NROW):
            cells = [f"{pname(row * NCOL + c)} {self._cell(row * NCOL + c, player)}" for c in range(NCOL)]
            L.append(f"Row {row + 1}: " + " | ".join(cells))
        hv = ", ".join(str(t // 2) for t in sorted(self.hand[player])) or "empty"
        L.append(f"Your hand: {hv}; your bag: {len(self.bag[player])} tiles. Claim markers {self.markers[player]}, "
                 f"breach tokens {self.breaches[player]}.")
        L.append(f"Opponent: {len(self.hand[opp])} tiles in hand, {len(self.bag[opp])} in bag, claim markers "
                 f"{self.markers[opp]}, breach tokens {self.breaches[opp]}.")
        if self.memory_aids:
            seen = sorted(t // 2 for t in self.known[opp])
            rest = [0, 0, 1, 1, 2, 2, 3, 3]
            for v in seen:
                rest.remove(v)
            L.append("Opponent tiles never seen face-up (hand + bag + face-down): "
                     + (", ".join(map(str, rest)) if rest else "none") + ".")
        L.append(f"Score: you {self.scores[player]}, opponent {self.scores[opp]} "
                 f"(Player 1 started with {KOMI}).")
        return "\n".join(L)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        opp = 1 - player
        known = self.known[opp]
        unseen = [t for t in range(NTILE) if t not in known]
        perm = unseen[:]
        rng.shuffle(perm)
        mp = list(range(NTILE))
        for x, y in zip(unseen, perm):
            mp[x] = y
        lev = self.lev_ids[opp]
        k = 0
        acts = []
        for actor, a, vis in self._hist:
            if actor == CH:
                acts.append(mp[a] if (vis[opp] and not vis[player]) else a)
            elif actor == opp and A_LEVEE <= a < A_LEVEE + 4:
                acts.append(A_LEVEE + mp[lev[k]] // 2)
                k += 1
            else:
                acts.append(a)
        return self.replay(acts)

    def replay(self, actions):
        st = self.get_game().new_initial_state()
        ap = st._apply_action
        for a in actions:
            ap(a)
        return st


class CrevasseGame(SCGame):
    SHORT_NAME = "crevasse_splay"
    LONG_NAME = "Crevasse & Splay"
    NUM_DISTINCT_ACTIONS = 29
    MAX_CHANCE_OUTCOMES = NTILE
    MAX_GAME_LENGTH = ROUNDS * 2 * ACTS * 2 + ROUNDS * 9   # 2 decisions per action + at most 9 spill choices/round
    STATE_CLS = CrevasseState
    RULES = (Path(__file__).parent / "rules" / "crevasse_splay.md").read_text(encoding="utf-8")
