"""Monsoon Ropewalk (design cand_27): a player-authored hidden hazard queue.

Five sheds A-E (index 0-4).  30 cloud cards: 5 each of A, B, C, D, E and 5 Clear
(cloud type 0-4 = shed, 5 = Clear).  Each player owns coils valued 1-6.
28 rounds; Player 0 acts first in odd rounds, Player 1 in even rounds.  Each round
each player takes one action, then Rain (front Sky card falls), and after rounds
7, 14, 21 and 28 a Market scores each player's hanging coil total.

Action ids (players):
  0-5    Hang, step 1: choose coil value 1-6 from hand (seen only by the chooser)
  6-10   Hang, step 2: put the chosen coil in shed A-E (public: owner + shed)
  11-16  Shift, step 1: choose hanging coil v = 1-6 (seen only by the chooser)
  17-18  Shift, step 2: move it left / right (public: origin and destination)
  19-24  Seed cloud A, B, C, D, E, Clear to the back of the Sky (public: only that
         a card was seeded and its Sky position)
  25     Peek, step 1: decide to peek
  26-35  Peek, step 2: look at Sky position k = 1..10 (public: k; the card is private)
  36     Pass
Chance outcomes: cloud type 0-5, weighted by the remaining deck composition.
  Setup steps 0-3: Sky positions 1-4 (Player 0 glimpses 1 and 3, Player 1 glimpses
  2 and 4); steps 4-6: Player 0's hand; steps 7-9: Player 1's hand.  After every
  Seed the seeder draws one card if the deck is not empty (seen only by the drawer).

Interpretation choices
  * Hang is factored into two consecutive decisions (coil, then shed), as the judge
    required.  Shift (coil, then direction) and Peek (peek, then position) are
    factored the same way, so the first decision has at most 6+6+3+1+1 = 17 options
    and neutral moves do not crowd out the search.  Shift step 1 offers only coils
    with a legal destination; Hang step 1 is offered only when some shed has room
    (always true: 12 coils, 15 places).  A factored action is still the player's
    single action for the round.
  * Rain is deterministic (the Sky is already dealt); its card is revealed publicly
    and goes to the face-down gutter.  Ruined coils are revealed and return to hand.
  * Peeking a position you already know is legal (just wasteful).
  * The Sky is a list of card instances; a Seed of type T moves the first card of
    type T in the hand (identical cards are interchangeable).
  * Game length: exactly 56 actions; Hang, Shift and Peek take two decisions each,
    so at most 112 player decisions.
  * Tie-break: higher round-28 Market total, else draw (as designed).
  * Determinization: (1) every dealt cloud the resampling player never saw is given
    a type drawn without replacement from the unseen pool (30 cards minus the cards
    the player saw), and the opponent's Seed actions are relabelled accordingly;
    (2) the opponent's hidden coil identities (Hang choices and Shift coils) are
    re-chosen by a randomized depth-first search that respects public shed counts,
    revealed ruin values and Market totals.  The history is then replayed.
No rule adjustments were made.
"""

from __future__ import annotations

import random
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

SHEDS = "ABCDE"
CLOUD = ["A", "B", "C", "D", "E", "Clear"]
ROUNDS = 28
MARKETS = (7, 14, 21, 28)
CAP = 3
N_SETUP = 10

A_PICK = 0
A_SHED = 6
A_SHIFT = 11      # choose coil
A_DIR = 17        # left / right
A_SEED = 19
A_PEEKQ = 25      # decide to peek
A_PEEK = 26       # position k
A_PASS = 36
N_ACTIONS = 37
MAX_DECISIONS = 2 * ROUNDS * 2


def cname(t):
    return "a Clear cloud" if t == 5 else f"cloud {CLOUD[t]}"


class MonsoonState(SCState):
    def _setup(self):
        self.setup_step = 0
        # (append-only / rarely changed fields are tuples so cloning is cheap)
        self.ctype = ()                # instance id -> cloud type
        self.inst_hidx = ()            # instance id -> history index of its deal
        self.deck = (5,) * 6           # undealt cards per type
        self.hand = [[], []]           # instance ids
        self.sky = []                  # instance ids, index 0 = Sky position 1
        self.gutter = 0
        self.loc = [[-1] * 7, [-1] * 7]  # coil value -> shed index, -1 = in hand
        self.kn = (frozenset(), frozenset())  # instance ids whose type each player has seen
        self.seed_rec = ()             # (history index, actor, instance)
        self.cev = ((), ())            # coil events per player (for determinization)
        self.rnd = 1
        self.acted = 0
        self.pending = 0               # coil chosen for a Hang (0 = none)
        self.pshift = 0                # coil chosen for a Shift (0 = none)
        self.ppeek = 0                 # 1 = Peek chosen, position pending
        self.draw_for = -1             # player owed a draw
        self.score = (0, 0)
        self.last_market = (0, 0)

    # ----- structure -----
    def _actor(self):
        first = (self.rnd - 1) % 2
        return first if self.acted == 0 else 1 - first

    def _cur_player(self):
        if self.setup_step < N_SETUP or self.draw_for >= 0:
            return pyspiel.PlayerId.CHANCE
        if self.rnd > ROUNDS:
            return pyspiel.PlayerId.TERMINAL
        return self._actor()

    def _shed_counts(self):
        cnt = [0] * 5
        for L in self.loc:
            for v in range(1, 7):
                s = L[v]
                if s >= 0:
                    cnt[s] += 1
        return cnt

    def _legal(self, player):
        cnt = self._shed_counts()
        if self.pending:
            return [A_SHED + s for s in range(5) if cnt[s] < CAP]
        L = self.loc[player]
        if self.pshift:
            s = L[self.pshift]
            acts = []
            if s > 0 and cnt[s - 1] < CAP:
                acts.append(A_DIR)
            if s < 4 and cnt[s + 1] < CAP:
                acts.append(A_DIR + 1)
            return acts
        if self.ppeek:
            return [A_PEEK + k - 1 for k in range(1, min(10, len(self.sky)) + 1)]
        acts = []
        if min(cnt) < CAP:
            acts += [A_PICK + v - 1 for v in range(1, 7) if L[v] < 0]
        for v in range(1, 7):
            s = L[v]
            if s >= 0 and ((s > 0 and cnt[s - 1] < CAP) or (s < 4 and cnt[s + 1] < CAP)):
                acts.append(A_SHIFT + v - 1)
        types = sorted(set(self.ctype[x] for x in self.hand[player]))
        acts += [A_SEED + t for t in types]
        if self.sky:
            acts.append(A_PEEKQ)
        acts.append(A_PASS)
        return acts

    def _chance(self):
        n = sum(self.deck)
        return [(t, c / n) for t, c in enumerate(self.deck) if c > 0]

    def _visible(self, actor, action):
        if actor >= 0:
            if action < A_SHED or A_SHIFT <= action < A_DIR or A_SEED <= action < A_PEEKQ:
                return (actor == 0, actor == 1)   # hang coil, shift coil, seeded card
            return (True, True)
        if self.setup_step < N_SETUP:
            k = self.setup_step
            if k < 4:
                return (k % 2 == 0, k % 2 == 1)
            return (k < 7, k >= 7)
        return (self.draw_for == 0, self.draw_for == 1)

    # ----- dynamics -----
    def _new_inst(self, t):
        x = len(self.ctype)
        self.ctype += (t,)
        self.inst_hidx += (len(self._hist),)
        d = list(self.deck)
        d[t] -= 1
        self.deck = tuple(d)
        return x

    def _learn(self, p, x):
        kn = list(self.kn)
        kn[p] = kn[p] | {x}
        self.kn = tuple(kn)

    def _cev(self, p, e):
        c = list(self.cev)
        c[p] = c[p] + (e,)
        self.cev = tuple(c)

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            x = self._new_inst(a)
            k = self.setup_step
            if k < N_SETUP:
                if k < 4:
                    self.sky.append(x)
                    p = k % 2
                    self._learn(p, x)
                    self.emit(p, f"Setup: you glimpse Sky position {k + 1}: it is {cname(a)}.")
                else:
                    p = 0 if k < 7 else 1
                    self.hand[p].append(x)
                    self._learn(p, x)
                    self.emit(p, f"Setup: {cname(a)} is dealt into your hand.")
                self.setup_step += 1
                if self.setup_step == N_SETUP:
                    self.emit(None, "Setup complete. Round 1 begins; Player 0 acts first.")
                return
            p = self.draw_for
            self.hand[p].append(x)
            self._learn(p, x)
            self.emit(p, f"You draw {cname(a)} from the deck.")
            self.emit(1 - p, "Opponent draws a cloud from the deck.")
            self.draw_for = -1
            self._advance()
            return

        opp = 1 - actor
        r = self.rnd
        L = self.loc[actor]
        if a < A_SHED:
            v = a - A_PICK + 1
            self.pending = v
            self._cev(actor, ("P", len(self._hist)))
            self.emit(actor, f"Round {r}: you choose your coil {v} to hang.")
            return
        if a < A_SHIFT:
            s = a - A_SHED
            v = self.pending
            L[v] = s
            self.pending = 0
            self._cev(actor, ("H", s))
            self.emit(actor, f"Round {r}: you hang your coil {v} face-down in shed {SHEDS[s]}.")
            self.emit(opp, f"Round {r}: opponent hangs a face-down coil in shed {SHEDS[s]}.")
            self._advance()
            return
        if a < A_DIR:
            v = a - A_SHIFT + 1
            self.pshift = v
            self._cev(actor, ("Q", len(self._hist)))
            self.emit(actor, f"Round {r}: you choose your coil {v} (in shed {SHEDS[L[v]]}) to shift.")
            return
        if a < A_SEED:
            v = self.pshift
            d = a - A_DIR
            s = L[v]
            t = s - 1 if d == 0 else s + 1
            L[v] = t
            self.pshift = 0
            self._cev(actor, ("S", s, d))
            self.emit(actor, f"Round {r}: you shift your coil {v} from shed {SHEDS[s]} to shed {SHEDS[t]}.")
            self.emit(opp, f"Round {r}: opponent shifts one of their coils from shed {SHEDS[s]} "
                           f"to shed {SHEDS[t]}.")
            self._advance()
            return
        if a < A_PEEKQ:
            t = a - A_SEED
            H = self.hand[actor]
            x = next(i for i in H if self.ctype[i] == t)
            H.remove(x)
            self.sky.append(x)
            self.seed_rec += ((len(self._hist), actor, x),)
            pos = len(self.sky)
            self.emit(actor, f"Round {r}: you seed {cname(t)} face-down at the back of the Sky "
                             f"(Sky position {pos}).")
            self.emit(opp, f"Round {r}: opponent seeds a face-down cloud at the back of the Sky "
                           f"(Sky position {pos}).")
            if sum(self.deck) > 0:
                self.draw_for = actor
                return
            self.emit(None, "The deck is empty, so no card is drawn.")
            self._advance()
            return
        if a == A_PEEKQ:
            self.ppeek = 1
            self.emit(actor, f"Round {r}: you decide to peek at the Sky.")
            return
        if a < A_PASS:
            self.ppeek = 0
            k = a - A_PEEK + 1
            x = self.sky[k - 1]
            self._learn(actor, x)
            self.emit(actor, f"Round {r}: you peek at Sky position {k}: it is {cname(self.ctype[x])}.")
            self.emit(opp, f"Round {r}: opponent peeks at Sky position {k}.")
            self._advance()
            return
        self.emit(actor, f"Round {r}: you pass.")
        self.emit(opp, f"Round {r}: opponent passes.")
        self._advance()

    def _advance(self):
        self.acted += 1
        if self.acted < 2:
            return
        r = self.rnd
        # Rain
        if not self.sky:
            self.emit(None, f"Rain after round {r}: the Sky is empty, no cloud falls.")
        else:
            x = self.sky.pop(0)
            t = self.ctype[x]
            self.gutter += 1
            self._learn(0, x)
            self._learn(1, x)
            if t == 5:
                self.emit(None, f"Rain after round {r}: the front Sky cloud is Clear; nothing happens. "
                                f"It goes to the gutter.")
            else:
                ruined = [[], []]
                for p in (0, 1):
                    L = self.loc[p]
                    for v in range(1, 7):
                        if L[v] == t:
                            L[v] = -1
                            ruined[p].append(v)
                    if ruined[p]:
                        self._cev(p, ("R", t, tuple(ruined[p])))
                for p in (0, 1):
                    parts = []
                    if ruined[p]:
                        parts.append("your coil" + ("s " if len(ruined[p]) > 1 else " ")
                                     + ", ".join(map(str, ruined[p])))
                    if ruined[1 - p]:
                        parts.append("opponent's coil" + ("s " if len(ruined[1 - p]) > 1 else " ")
                                     + ", ".join(map(str, ruined[1 - p])))
                    res = ("Ruined and returned to hand: " + "; ".join(parts) + ".") if parts \
                        else "The shed was empty."
                    self.emit(p, f"Rain after round {r}: the front Sky cloud is {CLOUD[t]} and rains on "
                                 f"shed {SHEDS[t]}. {res} The cloud goes to the gutter.")
        # Market
        if r in MARKETS:
            tot = [sum(v for v in range(1, 7) if self.loc[p][v] >= 0) for p in (0, 1)]
            self.score = (self.score[0] + tot[0], self.score[1] + tot[1])
            for p in (0, 1):
                self._cev(p, ("M", tot[p]))
            self.last_market = tuple(tot)
            for p in (0, 1):
                self.emit(p, f"Market after round {r}: your hanging coils total {tot[p]}, the opponent's "
                             f"total {tot[1 - p]}. Scores: you {self.score[p]}, opponent "
                             f"{self.score[1 - p]}.")
        self.rnd += 1
        self.acted = 0
        if self.rnd <= ROUNDS:
            self.emit(None, f"Round {self.rnd} begins; Player {(self.rnd - 1) % 2} acts first.")

    # ----- scoring -----
    def _returns(self):
        s = self.score
        if s[0] == s[1]:
            m = self.last_market
            if m[0] == m[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if m[0] > m[1] else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def heuristic(self, player):
        """Score difference plus projected Market income.  A hanging coil earns full
        value at each remaining Market before the first known rain on its shed and 35%
        after it (it may dodge or be rehung); a coil in hand earns 45% of the Markets
        after this round; a coil chosen for a Hang is valued in its best open shed.
        Plus a threat term for shed clouds in hand aimed at the opponent's value."""
        r = self.rnd
        if r > ROUNDS:
            return float(self.score[player] - self.score[1 - player])
        mk = [m for m in MARKETS if m >= r]
        n = len(mk)
        rain_rnd = [99] * 5
        ctype = self.ctype
        for j, x in enumerate(self.sky):
            t = ctype[x]
            if t < 5 and rain_rnd[t] == 99:
                rain_rnd[t] = r + j
        w = []
        for s in range(5):
            nb = 0
            for m in mk:
                if m < rain_rnd[s]:
                    nb += 1
            w.append(nb + 0.35 * (n - nb))
        wh = 0.45 * (n - 1 if mk[0] == r else n)
        pend_w = 0.0
        pp = -1
        sv = 0
        if self.pending or self.pshift:
            cnt = self._shed_counts()
            pp = self._actor()
            if self.pending:
                pend_w = max(w[s] for s in range(5) if cnt[s] < CAP)
            else:
                sv = self.pshift
                s0 = self.loc[pp][sv]
                pend_w = max([w[s0]] + [w[s] for s in (s0 - 1, s0 + 1) if 0 <= s < 5 and cnt[s] < CAP])
        val = [float(self.score[0]), float(self.score[1])]
        for p in (0, 1):
            L = self.loc[p]
            acc = 0.0
            for v in range(1, 7):
                s = L[v]
                if s >= 0:
                    acc += v * (pend_w if (v == sv and p == pp) else w[s])
                elif self.pending == v and pp == p:
                    acc += v * pend_w
                else:
                    acc += v * wh
            val[p] += acc
        # Threat: a shed cloud in hand can later ruin the shed where the opponent's
        # hanging value exceeds yours (only sheds not already doomed by a Sky card).
        if n:
            V = [[0] * 5, [0] * 5]
            for p in (0, 1):
                L = self.loc[p]
                for v in range(1, 7):
                    if L[v] >= 0:
                        V[p][L[v]] += v
            k = 0.3 * n
            for p in (0, 1):
                o = 1 - p
                for t in set(ctype[x] for x in self.hand[p]):
                    if t < 5 and rain_rnd[t] == 99 and V[o][t] > V[p][t]:
                        val[p] += k * (V[o][t] - V[p][t])
        return val[player] - val[1 - player]

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_SHED:
            return f"Hang (step 1): choose your coil {a - A_PICK + 1} to hang"
        if a < A_SHIFT:
            return f"Hang (step 2): put the chosen coil in shed {SHEDS[a - A_SHED]}"
        if a < A_DIR:
            v = a - A_SHIFT + 1
            s = self.loc[player][v] if 0 <= player <= 1 else -1
            where = f" (now in shed {SHEDS[s]})" if s >= 0 else ""
            return f"Shift (step 1): choose your coil {v}{where} to move"
        if a < A_SEED:
            d = a - A_DIR
            v = self.pshift
            s = self.loc[player][v] if v and 0 <= player <= 1 else -1
            if s >= 0:
                t = s - 1 if d == 0 else s + 1
                return f"Shift (step 2): move coil {v} from shed {SHEDS[s]} to shed {SHEDS[t]}"
            return f"Shift (step 2): move the chosen coil {'left' if d == 0 else 'right'}"
        if a < A_PEEKQ:
            t = a - A_SEED
            return f"Seed {cname(t)} at the back of the Sky (it becomes Sky position {len(self.sky) + 1})"
        if a == A_PEEKQ:
            return "Peek (step 1): look at one Sky card (choose the position next)"
        if a < A_PASS:
            return f"Peek at Sky position {a - A_PEEK + 1}"
        return "Pass"

    def status_text(self, player):
        if self.setup_step < N_SETUP:
            return "Setup in progress."
        opp = 1 - player
        lines = []
        if self.rnd > ROUNDS:
            lines.append("The game is over.")
        else:
            first = (self.rnd - 1) % 2
            nm = next(m for m in MARKETS if m >= self.rnd)
            who = "You" if first == player else "Opponent"
            lines.append(f"Round {self.rnd} of {ROUNDS}. {who} act{'s' if who == 'Opponent' else ''} first "
                         f"this round. Next Market after round {nm}.")
            if self.pending and self._actor() == player:
                lines.append(f"Hang in progress: you chose coil {self.pending}; now choose its shed.")
            if self.pshift and self._actor() == player:
                lines.append(f"Shift in progress: you chose coil {self.pshift}; now choose a direction.")
            if self.ppeek and self._actor() == player:
                lines.append("Peek in progress: choose a Sky position.")
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[opp]}.")
        lines.append("Sheds (capacity 3 coils each):")
        for s in range(5):
            mine = [str(v) for v in range(1, 7) if self.loc[player][v] == s]
            theirs = sum(1 for v in range(1, 7) if self.loc[opp][v] == s)
            items = [f"your {v}" for v in mine] + ["opponent coil (face-down)"] * theirs
            lines.append(f"  {SHEDS[s]}: " + (", ".join(items) if items else "empty")
                         + f"  [{len(mine) + theirs}/3]")
        hand_c = [v for v in range(1, 7) if self.loc[player][v] < 0 and v != self.pending]
        lines.append("Your coils in hand: " + (", ".join(map(str, hand_c)) if hand_c else "none"))
        oh = sum(1 for v in range(1, 7) if self.loc[opp][v] < 0)
        lines.append(f"Opponent coils in hand: {oh}")
        hc = sorted(self.ctype[x] for x in self.hand[player])
        lines.append("Your cloud hand: " + (", ".join(CLOUD[t] for t in hc) if hc else "empty"))
        lines.append(f"Opponent cloud hand: {len(self.hand[opp])} cards. Sky: {len(self.sky)} face-down "
                     f"clouds (position 1 falls next). Deck: {sum(self.deck)}. Gutter: {self.gutter}.")
        if self.memory_aids:
            known = [f"{j + 1}={CLOUD[self.ctype[x]]}" for j, x in enumerate(self.sky) if x in self.kn[player]]
            lines.append("[aid] Sky positions you know: " + (", ".join(known) if known else "none"))
            fallen = [0] * 6
            for x in range(len(self.ctype)):
                if x in self.kn[player] and x not in self.sky and all(x not in h for h in self.hand):
                    fallen[self.ctype[x]] += 1
            lines.append("[aid] Fallen clouds: " + ", ".join(f"{CLOUD[t]} {fallen[t]}" for t in range(6)))
        return "\n".join(lines)

    # ----- determinization -----
    def _coil_dfs(self, events, rng):
        """Choose opponent coil identities for P (hang) and Q (shift) choice events."""
        n = len(events)
        dead = set()
        choices = []

        def rec(k, loc):
            if k == n:
                return True
            key = (k, loc)
            if key in dead:
                return False
            ev = events[k]
            kind = ev[0]
            if kind == "P":
                cands = [v for v in range(1, 7) if loc[v] < 0]
                rng.shuffle(cands)
                s = events[k + 1][1]  # following "H" event
                for v in cands:
                    nl = list(loc)
                    nl[v] = s
                    choices.append(v)
                    if rec(k + 2, tuple(nl)):
                        return True
                    choices.pop()
            elif kind == "Q":
                s, d = events[k + 1][1], events[k + 1][2]  # following "S" event
                cands = [v for v in range(1, 7) if loc[v] == s]
                rng.shuffle(cands)
                for v in cands:
                    nl = list(loc)
                    nl[v] = s - 1 if d == 0 else s + 1
                    choices.append(v)
                    if rec(k + 2, tuple(nl)):
                        return True
                    choices.pop()
            elif kind == "R":
                s, vals = ev[1], ev[2]
                if tuple(v for v in range(1, 7) if loc[v] == s) == vals:
                    nl = list(loc)
                    for v in vals:
                        nl[v] = -1
                    if rec(k + 1, tuple(nl)):
                        return True
            else:  # "M"
                if sum(v for v in range(1, 7) if loc[v] >= 0) == ev[1]:
                    if rec(k + 1, loc):
                        return True
            dead.add(key)
            return False

        if not rec(0, (-1,) * 7):
            return None
        return choices

    def _fast_resample(self, player, rng):
        acts = self.history_actions()
        opp = 1 - player
        # (1) clouds
        known = self.kn[player]
        pool = []
        for t in range(6):
            pool += [t] * 5
        unknown = []
        for x, t in enumerate(self.ctype):
            if x in known:
                pool.remove(t)
            else:
                unknown.append(x)
        newt = list(self.ctype)
        if unknown:
            for x, t in zip(unknown, rng.sample(pool, len(unknown))):
                newt[x] = t
                acts[self.inst_hidx[x]] = t
        for h, actor, x in self.seed_rec:
            if actor == opp:
                acts[h] = A_SEED + newt[x]
        # (2) opponent coils
        ev = self.cev[opp]
        if ev and ev[-1][0] in "PQ":
            ev = ev[:-1]  # opponent mid-action (cannot happen at our own decision)
        choices = self._coil_dfs(ev, rng)
        if choices is not None:
            ci = 0
            for e in ev:
                if e[0] == "P":
                    acts[e[1]] = A_PICK + choices[ci] - 1
                    ci += 1
                elif e[0] == "Q":
                    acts[e[1]] = A_SHIFT + choices[ci] - 1
                    ci += 1
        return self.replay(acts)


class MonsoonGame(SCGame):
    SHORT_NAME = "monsoon_ropewalk"
    LONG_NAME = "Monsoon Ropewalk"
    NUM_DISTINCT_ACTIONS = N_ACTIONS
    MAX_CHANCE_OUTCOMES = 6
    MAX_GAME_LENGTH = MAX_DECISIONS
    STATE_CLS = MonsoonState
    RULES = (Path(__file__).parent / "rules" / "monsoon_ropewalk.md").read_text(encoding="utf-8")
