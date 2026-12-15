"""Index Fossil (design cand_03).

Two players deposit fossil tiles on five shared columns, each secretly trying
to stack their own 4-species lineage in order.

Action ids (players):
  0-24  deposit: column c (0-based, shown as c+1) * 5 + species s
  25    draw market slot 1
  26    draw market slot 2
  27    draw the top of the deck
Chance outcomes: always a species id 0-4 (MAX_CHANCE_OUTCOMES = 5).
  Setup steps (23 chance nodes, in this order):
    0-4   seed of column 1..5 (public)
    5-8   Player 0 hand (private to P0)
    9-12  Player 1 hand (private to P1)
    13-14 market slots 1, 2 (public)
    15-18 Player 0 lineage, one species per step (private to P0)
    19-22 Player 1 lineage, one species per step (private to P1)
  During play: deck draws (private to the drawer) and market refills (public).

Interpretation choices (see rules/index_fossil.md, which matches this code):
* Tile draws: every tile-dealing chance node draws a species with probability
  proportional to the number of not-yet-dealt tiles of that species. The design's
  face-down removed tile is modelled implicitly: the deck holds 14 tiles
  (30 - 5 seeds - 8 hand tiles - 2 market - 1 removed; the design's "15" is an
  arithmetic slip, its own "16 draws" total needs 14), and drawing from the
  15 undealt tiles uniformly is equivalent to drawing from a shuffled deck of
  14 with one random tile removed. The one tile never dealt is the removed tile.
* Lineages are dealt one species at a time; weights are proportional to the
  number of valid completions so each lineage is uniform, and Player 1's
  lineage is uniform over the 119 chains differing from Player 0's.
* A draw happens after every deposit while supply remains (exactly 16 draws, 8
  per player). A market slot whose refill finds the deck empty stays empty.
  If only one draw option exists it is taken automatically (no decision).
  Deposits are never forced (at least 2 columns are always reachable).
* The game ends after 24 deposits. Scoring: maximal runs of 1/2/3 lineage
  steps score 1/3/6; tie-break: longest single run (in steps); else draw.
  (v2: a step is any in-order pair, see below.)

Revision v2 (13 Dec 2026)
-------------------------
Targets filter (d) room for creativity (v1: 8% open positions; the choice mattered in
32% of positions and then usually had one sound move).
Cause: a step had to be an *immediate* lineage successor (X directly followed by
X's successor). Each column top therefore admitted at most one scoring species per
player, so with 3 reachable tops and a 4-tile hand there was typically zero or one
scoring deposit: either nothing mattered, or one obvious move (extend / cover) did.
Change: a step is now any tile placed directly on a tile of a species that comes
*earlier* in your lineage (any gap), e.g. for D->A->E->B the pairs D-A, D-E, D-B,
A-E, A-B, E-B all count (6 ordered pairs instead of 3). A run is a maximal stretch
of such steps (strictly ascending in lineage order; at most 3 steps) and still
scores 1/3/6. The core idea (hidden lineages read off the stacking order in shared
columns, Relay tempo, cover-or-extend) is unchanged; deposits now usually offer
several comparable plans: take a short step now, keep a low top open for a long
ascending run, or cover the opponent's open top.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

SPECIES = ["Ammonite", "Brachiopod", "Crinoid", "Dinosaur", "Eurypterid"]
LETTER = "ABCDE"
NCOL = 5
PER_SPECIES = 6
DECK0 = 14
TOTAL_DRAWS = 16
TOTAL_DEPOSITS = 24
SETUP_STEPS = 23
TRI = [0, 1, 3, 6]
SLOT1, SLOT2, DECK = 25, 26, 27
FACT = [1, 1, 2, 6, 24]

# phases
DEPOSIT, DRAW, DECKDRAW, REFILL = 0, 1, 2, 3


def sname(s):
    return f"{SPECIES[s]} ({LETTER[s]})"


def lin_str(lin):
    return " -> ".join(SPECIES[s] for s in lin)


def run_score(cols, lin):
    """(total points, longest run in steps) for a lineage over the columns."""
    pos = [-9] * 5
    for i, s in enumerate(lin):
        pos[s] = i
    total = longest = 0
    for col in cols:
        run = 0
        prev = None
        for s in col:
            if prev is not None and pos[s] > pos[prev] >= 0:
                run += 1
            else:
                if run:
                    total += TRI[run]
                    if run > longest:
                        longest = run
                run = 0
            prev = s
        if run:
            total += TRI[run]
            if run > longest:
                longest = run
    return total, longest


class IndexFossilState(SCState):
    def _setup(self):
        self.step = 0                    # setup chance step 0..23
        self.pool = [PER_SPECIES] * 5     # undealt tiles per species
        self.cols = [[] for _ in range(NCOL)]
        self.hand = [[0] * 5, [0] * 5]    # species counts
        self.known = [[0] * 5, [0] * 5]   # market picks not yet (known-first) deposited
        self.market = [None, None]
        self.lin = [[], []]
        self.relay = 2                    # column index (column 3)
        self.deck = DECK0
        self.draws = 0
        self.deposits = 0
        self.mover = 0
        self.phase = DEPOSIT
        self.refill_slot = None
        # per-owner events for resampling: ('H', species, hist_idx) hidden receipt,
        # ('M', species, None) market pick, ('D', species, None) deposit
        self.ev = [[], []]
        self.lin_idx = [[], []]

    # ----- structure -----
    def _cur_player(self):
        if self.step < SETUP_STEPS:
            return pyspiel.PlayerId.CHANCE
        if self.deposits >= TOTAL_DEPOSITS:
            return pyspiel.PlayerId.TERMINAL
        if self.phase in (DECKDRAW, REFILL):
            return pyspiel.PlayerId.CHANCE
        return self.mover

    def _draw_options(self):
        opts = []
        if self.market[0] is not None:
            opts.append(SLOT1)
        if self.market[1] is not None:
            opts.append(SLOT2)
        if self.deck > 0:
            opts.append(DECK)
        return opts

    def _legal(self, player):
        if self.phase == DRAW:
            return self._draw_options()
        h = self.hand[player]
        r = self.relay
        out = []
        for c in (r - 1, r, r + 1):
            if 0 <= c < NCOL:
                base = c * 5
                for s in range(5):
                    if h[s]:
                        out.append(base + s)
        return out

    def _chance(self):
        st = self.step
        if 15 <= st < SETUP_STEPS:
            owner = 0 if st < 19 else 1
            pre = self.lin[owner]
            k = len(pre)
            other = self.lin[0] if owner == 1 else None
            w = []
            for c in range(5):
                if c in pre:
                    continue
                cnt = FACT[3 - k]
                if other is not None and pre + [c] == other[:k + 1]:
                    cnt -= 1
                if cnt > 0:
                    w.append((c, cnt))
            tot = sum(x for _, x in w)
            return [(c, x / tot) for c, x in w]
        p = self.pool
        tot = sum(p)
        return [(s, p[s] / tot) for s in range(5) if p[s]]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        st = self.step
        if st < SETUP_STEPS:
            if st < 5 or 13 <= st < 15:
                return (True, True)
            if 5 <= st < 9 or 15 <= st < 19:
                return (True, False)
            return (False, True)
        if self.phase == REFILL:
            return (True, True)
        return (self.mover == 0, self.mover == 1)

    # ----- dynamics -----
    def _deal(self, s):
        self.pool[s] -= 1

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            self._do_chance(a)
            return
        p = actor
        if self.phase == DEPOSIT:
            c, s = divmod(a, 5)
            self.hand[p][s] -= 1
            if self.known[p][s]:
                self.known[p][s] -= 1
            self.ev[p].append(("D", s, None))
            self.cols[c].append(s)
            self.relay = c
            self.deposits += 1
            self.emit(None, f"Turn {self.deposits}: Player {p} deposits {SPECIES[s]} on column {c + 1} "
                            f"(Relay moves to column {c + 1}).")
            if self.draws >= TOTAL_DRAWS:
                self._end_turn()
                return
            opts = self._draw_options()
            if len(opts) > 1:
                self.phase = DRAW
                return
            self._take(p, opts[0], forced=True)
            return
        self._take(p, a, forced=False)

    def _take(self, p, a, forced):
        self.draws += 1
        note = " (only option)" if forced else ""
        if a == DECK:
            self.emit(None, f"Player {p} draws a face-down tile from the deck{note}.")
            self.phase = DECKDRAW
            return
        i = a - SLOT1
        s = self.market[i]
        self.market[i] = None
        self.hand[p][s] += 1
        self.known[p][s] += 1
        self.ev[p].append(("M", s, None))
        self.emit(None, f"Player {p} takes {SPECIES[s]} from market slot {i + 1}{note}.")
        if self.deck > 0:
            self.refill_slot = i
            self.phase = REFILL
        else:
            self.emit(None, f"The deck is empty, so market slot {i + 1} stays empty.")
            self._end_turn()

    def _end_turn(self):
        self.phase = DEPOSIT
        self.mover = 1 - self.mover

    def _do_chance(self, a):
        st = self.step
        if st < SETUP_STEPS:
            idx = len(self._hist)
            if st < 5:
                self._deal(a)
                self.cols[st].append(a)
                self.emit(None, f"Setup: column {st + 1} seed is {SPECIES[a]}.")
            elif st < 13:
                owner = 0 if st < 9 else 1
                self._deal(a)
                self.hand[owner][a] += 1
                self.ev[owner].append(("H", a, idx))
                self.emit(owner, f"Setup: you are dealt {SPECIES[a]}.")
            elif st < 15:
                self._deal(a)
                self.market[st - 13] = a
                self.emit(None, f"Setup: market slot {st - 12} shows {SPECIES[a]}.")
            else:
                owner = 0 if st < 19 else 1
                self.lin[owner].append(a)
                self.lin_idx[owner].append(idx)
                if len(self.lin[owner]) == 4:
                    self.emit(owner, f"Setup: your secret lineage is {lin_str(self.lin[owner])}.")
            self.step += 1
            return
        self._deal(a)
        self.deck -= 1
        if self.phase == REFILL:
            i = self.refill_slot
            self.market[i] = a
            self.emit(None, f"Market slot {i + 1} is refilled with {SPECIES[a]}.")
        else:
            p = self.mover
            self.hand[p][a] += 1
            self.ev[p].append(("H", a, len(self._hist)))
            self.emit(p, f"You drew {SPECIES[a]} from the deck.")
        self._end_turn()

    # ----- scoring -----
    def scores(self):
        return [run_score(self.cols, self.lin[p]) for p in (0, 1)]

    def _returns(self):
        (a, la), (b, lb) = self.scores()
        if a == b:
            if la == lb:
                return [0.0, 0.0]
            return [1.0, -1.0] if la > lb else [-1.0, 1.0]
        return [1.0, -1.0] if a > b else [-1.0, 1.0]

    def heuristic(self, player):
        sc = self.scores()
        me, op = sc[player], sc[1 - player]
        return (me[0] - op[0]) + 0.1 * (me[1] - op[1])

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 25:
            c, s = divmod(a, 5)
            return f"Deposit {SPECIES[s]} on column {c + 1}"
        if a == DECK:
            return f"Draw the top tile of the deck ({self.deck} left)"
        i = a - SLOT1
        s = self.market[i] if self.step >= SETUP_STEPS else None
        return f"Take {SPECIES[s]} from market slot {i + 1}" if s is not None else f"Take market slot {i + 1}"

    def _hand_str(self, counts):
        parts = [f"{counts[s]}x {SPECIES[s]}" if counts[s] > 1 else SPECIES[s] for s in range(5) if counts[s]]
        return ", ".join(parts) if parts else "(empty)"

    def status_text(self, player):
        if self.step < SETUP_STEPS:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.deposits >= TOTAL_DEPOSITS:
            lines.append("Game over.")
        else:
            who = "you" if self.mover == player else "opponent"
            step = "deposit" if self.phase == DEPOSIT else "draw"
            lines.append(f"Turn {self.deposits + (1 if self.phase == DEPOSIT else 0)} of {TOTAL_DEPOSITS}; "
                         f"Player {self.mover} ({who}) to {step}. You are Player {player}.")
        r = self.relay
        reach = [str(c + 1) for c in (r - 1, r, r + 1) if 0 <= c < NCOL]
        lines.append(f"Relay on column {r + 1} (next deposit may go on columns {', '.join(reach)}).")
        lines.append("Columns (bottom -> top):")
        for c in range(NCOL):
            lines.append(f"  {c + 1}: " + " - ".join(SPECIES[s] for s in self.cols[c]))
        mk = [f"slot {i + 1}: {SPECIES[s] if s is not None else '(empty)'}" for i, s in enumerate(self.market)]
        lines.append("Market: " + "; ".join(mk) + f". Deck: {self.deck} tiles. Draws left: {TOTAL_DRAWS - self.draws}.")
        lines.append(f"Your hand: {self._hand_str(self.hand[player])}")
        lin = self.lin[player]
        lines.append(f"Your secret lineage: {lin_str(lin)}")
        steps = ", ".join(f"{SPECIES[lin[i]]}->{SPECIES[lin[j]]}" for i in range(3) for j in range(i + 1, 4))
        lines.append(f"  (your scoring steps, lower tile -> tile on top: {steps})")
        kn = self._hand_str(self.known[opp])
        lines.append(f"Opponent hand: {sum(self.hand[opp])} tiles; known from market picks: "
                     f"{kn if sum(self.known[opp]) else 'none'}.")
        pts, lng = run_score(self.cols, lin)
        lines.append(f"Your current score: {pts} (longest run: {lng} step{'' if lng == 1 else 's'}). Opponent's lineage is secret.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        if self.step < SETUP_STEPS:
            return None
        opp = 1 - player
        acts = self.history_actions()
        avail = list(self.pool)
        slots = []
        reqs = []
        known = [0] * 5
        for kind, s, h in self.ev[opp]:
            if kind == "H":
                slots.append(h)
                avail[s] += 1
            elif kind == "M":
                known[s] += 1
            elif known[s]:
                known[s] -= 1
            else:
                reqs.append((s, len(slots)))
        assigned = [None] * len(slots)
        for s, n in reqs:
            cand = [i for i in range(n) if assigned[i] is None]
            i = rng.choice(cand)
            assigned[i] = s
            avail[s] -= 1
        bag = [s for s in range(5) for _ in range(avail[s])]
        rng.shuffle(bag)
        j = 0
        for i, h in enumerate(slots):
            s = assigned[i]
            if s is None:
                s = bag[j]
                j += 1
            acts[h] = s
        mine = self.lin[player]
        while True:
            perm = [0, 1, 2, 3, 4]
            rng.shuffle(perm)
            perm = perm[:4]
            if perm != mine:
                break
        for h, s in zip(self.lin_idx[opp], perm):
            acts[h] = s
        return self.replay(acts)


class IndexFossilGame(SCGame):
    SHORT_NAME = "index_fossil"
    LONG_NAME = "Index Fossil"
    NUM_DISTINCT_ACTIONS = 28
    MAX_CHANCE_OUTCOMES = 5
    MAX_GAME_LENGTH = TOTAL_DEPOSITS + TOTAL_DRAWS
    STATE_CLS = IndexFossilState
    RULES = (Path(__file__).parent / "rules" / "index_fossil.md").read_text(encoding="utf-8")
