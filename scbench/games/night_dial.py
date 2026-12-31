"""Night Dial (design cand4_25, batch 4 creativity track).

Two observatories turn star cards into face-up Dome mounts, face-down Journal logs (timed to a public
Dial schedule) or face-down patron commissions. Exactly 15 rounds x 2 turns x 3 decisions = 90 decisions.

Interpretation choices (see also rules/night_dial.md):
* Cards are handled by TYPE (constellation x value, 2 copies each). The deck is a count vector; every deal
  is a chance node over types weighted by remaining copies, so the two copies are indistinguishable.
* Turn = draw (Horizon slot 1-3 or deck), choose (index into the SORTED hand, duplicates collapsed), place
  (mount / log in slot r / commission under patron slot 1-3). A Horizon take is refilled immediately (public
  chance node), before the choose step.
* A claim is checked only for the player who just commissioned, only under that patron. Demand checks
  are monotone ("some subset meets it"). On a claim the claimer's pile is revealed and goes to the face-up
  discard, the opponent's pile there is discarded unseen, and a new patron is revealed into the same slot
  if any remain (no refill after the final turn).
* Unclaimed patrons: only the face-up open patrons at the end; more cards there scores 2.
* Logs: each mount of constellation c supports up to 2 logs of c; the supported logs are the top 2*mounts
  by (value + clear bonus). Clear bonus (+3 if own c mount total >= opponent's, else +1) applies when the
  log's slot round had c overhead.
* Ties: more claimed patrons wins, then Player 0 wins (returns are never 0).
* KOMI: Player 1 (moves second, design's "B") starts with KOMI points (design: 2; tunable).

Action ids: 0-2 take Horizon slot 1-3; 3 draw from deck; 4-7 choose hand card 1-4 (sorted hand);
8 mount; 9 log; 10-12 commission under patron slot P1-P3.
Chance outcomes: card type 0-23 (type = constellation*6 + value-1); patron id 0-8; Dial start 0-3.

Determinization sampler (_fast_resample): forward simulation of the opponent's hand as tokens (hidden
deals/deck draws = unknown tokens, Horizon takes = known-type tokens). Known exits (mounts; piles revealed
by the opponent's claims) bind tokens; hidden exits (logs, other commissions) pick a random hand token,
avoiding known tokens needed later. Unbound tokens get types from the free pool (2 copies minus every
copy the resampler saw leave the deck). Opponent piles under open patrons (or discarded by the resampler's
claims) must not meet their demand; violations are fixed by local swaps of free-typed cards, else the
whole simulation is retried. The last card of a claimed pile is chosen so the pile did not already meet the
demand before it. The history is then replayed with substituted deal outcomes and hand indices.
"""

from __future__ import annotations

import math
import random
from bisect import bisect_right, insort
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

KOMI = 2  # points Player 1 starts with (seat-balance lever; design says 2, tune 1-3)

CONST = ["Lyre", "Crown", "Hound", "Swan"]
N_TYPES = 24
ROUNDS = 15
TURNS = 2 * ROUNDS
PATRONS = [
    ("Lens Grinder", "three cards of one value", 9, 3),
    ("Cardinal", "two pairs of different values", 10, 4),
    ("Cartographer", "one card of each constellation", 8, 4),
    ("Astronomer Royal", "three cards of one constellation", 7, 3),
    ("Navigator", "three consecutive values", 7, 3),
    ("Abbess", "cards totalling 20 or more", 7, 4),
    ("Duchess", "two 6s", 6, 2),
    ("Almoner", "three cards of value 2 or less", 6, 3),
    ("Twins", "two identical cards", 6, 2),
]
PV = [p[2] for p in PATRONS]
SETUP = 13  # dial, 3 patrons, 3+3 hand cards, 3 Horizon cards
A_DECK, A_CHOOSE, A_MOUNT, A_LOG, A_COMM = 3, 4, 8, 9, 10


def tc(t):
    return t // 6


def tv(t):
    return t % 6 + 1


def tn(t):
    return f"{CONST[t // 6]}-{t % 6 + 1}"


def pdesc(P):
    n, d, v, _ = PATRONS[P]
    return f"{n} ({d}, {v} pts)"


def missing(pile, P):
    """Minimum number of further cards needed to meet patron P's demand (0 = met)."""
    if P == 0 or P == 1 or P == 4:
        vc = [0] * 7
        for t in pile:
            vc[tv(t)] += 1
        if P == 0:
            return max(0, 3 - max(vc))
        if P == 1:
            s = sorted(vc, reverse=True)
            return max(0, 2 - s[0]) + max(0, 2 - s[1])
        return min(sum(1 for w in (v, v + 1, v + 2) if vc[w] == 0) for v in range(1, 5))
    if P == 2:
        return 4 - len(set(tc(t) for t in pile))
    if P == 3:
        cc = [0] * 4
        for t in pile:
            cc[tc(t)] += 1
        return max(0, 3 - max(cc))
    if P == 5:
        s = sum(tv(t) for t in pile)
        return 0 if s >= 20 else -(-(20 - s) // 6)
    if P == 6:
        return max(0, 2 - sum(1 for t in pile if tv(t) == 6))
    if P == 7:
        return max(0, 3 - sum(1 for t in pile if tv(t) <= 2))
    # Twins
    return 0 if len(set(pile)) < len(pile) else (1 if pile else 2)


def meets(pile, P):
    return missing(pile, P) == 0


class NightDialState(SCState):
    def _setup(self):
        self.step = 0
        self.dial = 0
        self.deck = [2] * N_TYPES
        self.pdeck = list(range(9))
        self.slots = [-1, -1, -1]
        self.claimed = [-1] * 9
        self.piles = [[[] for _ in range(9)], [[] for _ in range(9)]]
        self.hands = [[], []]
        self.horizon = [-1, -1, -1]
        self.mounts = [[], []]
        self.logs = [[-1] * ROUNDS, [-1] * ROUNDS]
        self.discard = []
        self.ppts = [0, 0]
        self.nclaims = [0, 0]
        self.turn = 0
        self.phase = 0
        self.pending = 0  # 1 deck draw, 2 Horizon refill, 3 patron refill
        self.pslot = 0
        self.chosen = -1
        self.chist = -1
        self.vis_dep = [[0] * N_TYPES, [0] * N_TYPES]
        self.tl = [[], []]

    # ----- helpers -----
    def night(self, r):  # r = 1..15
        return (self.dial + r - 1) % 4

    def rnd(self):
        return self.turn // 2 + 1

    # ----- structure -----
    def _cur_player(self):
        if self.step < SETUP or self.pending:
            return pyspiel.PlayerId.CHANCE
        if self.turn >= TURNS:
            return pyspiel.PlayerId.TERMINAL
        return self.turn % 2

    def _legal(self, player):
        if self.phase == 0:
            hz = self.horizon
            acts = [k for k in range(3) if hz[k] not in hz[:k]]
            acts.append(A_DECK)
            return acts
        if self.phase == 1:
            h = self.hands[player]
            return [A_CHOOSE + i for i in range(len(h)) if i == 0 or h[i] != h[i - 1]]
        return [A_MOUNT, A_LOG] + [A_COMM + k for k in range(3) if self.slots[k] >= 0]

    def _chance(self):
        s = self.step
        if s == 0:
            return [(c, 0.25) for c in range(4)]
        if s < 4 or (s >= SETUP and self.pending == 3):
            n = len(self.pdeck)
            return [(P, 1.0 / n) for P in self.pdeck]
        d = self.deck
        tot = sum(d)
        return [(t, d[t] / tot) for t in range(N_TYPES) if d[t]]

    def _visible(self, actor, action):
        if actor >= 0:
            if self.phase == 1:
                return (actor == 0, actor == 1)
            return (True, True)
        s = self.step
        if 4 <= s < 7:
            return (True, False)
        if 7 <= s < 10:
            return (False, True)
        if s >= SETUP and self.pending == 1:
            p = self.turn % 2
            return (p == 0, p == 1)
        return (True, True)

    # ----- dynamics -----
    def _deal(self, t, viewer):
        self.deck[t] -= 1
        if viewer is None:
            self.vis_dep[0][t] += 1
            self.vis_dep[1][t] += 1
        else:
            self.vis_dep[viewer][t] += 1

    def _reveal_patron(self, k, P):
        self.pdeck.remove(P)
        self.slots[k] = P

    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            s = self.step
            if s < SETUP:
                if s == 0:
                    self.dial = a
                    self.emit(None, f"Setup: the Dial starts at {CONST[a]}; round r has the constellation "
                                    f"{CONST[a]} advanced r-1 steps (Lyre>Crown>Hound>Swan>Lyre) overhead.")
                elif s < 4:
                    self._reveal_patron(s - 1, a)
                    self.emit(None, f"Setup: patron slot P{s} reveals {pdesc(a)}.")
                elif s < 10:
                    p = 0 if s < 7 else 1
                    self._deal(a, p)
                    insort(self.hands[p], a)
                    self.tl[p].append((0, len(self._hist)))
                    self.emit(p, f"Setup: you are dealt {tn(a)}.")
                else:
                    self._deal(a, None)
                    self.horizon[s - 10] = a
                    self.emit(None, f"Setup: Horizon slot {s - 9} shows {tn(a)}.")
                self.step += 1
                return
            pend = self.pending
            self.pending = 0
            if pend == 1:
                p = self.turn % 2
                self._deal(a, p)
                insort(self.hands[p], a)
                self.tl[p].append((0, len(self._hist)))
                self.emit(p, f"You drew {tn(a)} from the deck.")
            elif pend == 2:
                self._deal(a, None)
                self.horizon[self.pslot] = a
                self.emit(None, f"Horizon slot {self.pslot + 1} is refilled with {tn(a)}.")
            else:
                self._reveal_patron(self.pslot, a)
                self.emit(None, f"Patron slot P{self.pslot + 1} reveals {pdesc(a)}.")
            return

        opp = 1 - actor
        r = self.rnd()
        if self.phase == 0:
            head = f"Round {r} ({CONST[self.night(r)]} overhead): Player {actor}"
            if a == A_DECK:
                self.pending = 1
                self.emit(None, f"{head} draws the top card of the deck.")
            else:
                t = self.horizon[a]
                self.horizon[a] = -1
                insort(self.hands[actor], t)
                self.tl[actor].append((1, t))
                self.pending = 2
                self.pslot = a
                self.emit(None, f"{head} takes {tn(t)} from Horizon slot {a + 1}.")
            self.phase = 1
            return
        if self.phase == 1:
            t = self.hands[actor].pop(a - A_CHOOSE)
            self.chosen = t
            self.chist = len(self._hist)
            self.emit(actor, f"You choose {tn(t)} from your hand.")
            self.phase = 2
            return
        t = self.chosen
        ch = self.chist
        if a == A_MOUNT:
            self.mounts[actor].append(t)
            self.tl[actor].append((2, ch, 0, t))
            self.emit(None, f"Player {actor} mounts {tn(t)} face-up in their Dome.")
        elif a == A_LOG:
            self.logs[actor][r - 1] = t
            self.tl[actor].append((2, ch, 1, r))
            nm = CONST[self.night(r)]
            self.emit(actor, f"You log {tn(t)} face-down in Journal slot {r} ({nm} night).")
            self.emit(opp, f"Player {actor} logs a card face-down in Journal slot {r} ({nm} night).")
        else:
            k = a - A_COMM
            P = self.slots[k]
            pile = self.piles[actor][P]
            pile.append(t)
            self.tl[actor].append((2, ch, 2, P))
            n = len(pile)
            self.emit(actor, f"You commission {tn(t)} face-down under {PATRONS[P][0]} (P{k + 1}); "
                             f"you now have {n} card(s) there.")
            self.emit(opp, f"Player {actor} commissions a card face-down under {PATRONS[P][0]} (P{k + 1}); "
                           f"they now have {n} card(s) there.")
            if meets(pile, P):
                self.claimed[P] = actor
                self.ppts[actor] += PV[P]
                self.nclaims[actor] += 1
                self.discard.extend(pile)
                self.discard.sort()
                no = len(self.piles[opp][P])
                self.tl[actor].append((3, P))
                self.tl[opp].append((4, P))
                self.slots[k] = -1
                self.emit(None, f"Player {actor}'s cards under {PATRONS[P][0]} meet its demand: they reveal "
                                f"{', '.join(tn(x) for x in sorted(pile))} and claim it for {PV[P]} points. "
                                f"Those cards go to the face-up discard.")
                if no:
                    self.emit(opp, f"Your {no} card(s) under {PATRONS[P][0]} "
                                   f"({', '.join(tn(x) for x in sorted(self.piles[opp][P]))}) are discarded.")
                    self.emit(actor, f"Player {opp}'s {no} card(s) under {PATRONS[P][0]} are discarded unseen.")
                if self.pdeck and self.turn < TURNS - 1:
                    self.pending = 3
                    self.pslot = k
        self.chosen = -1
        self.phase = 0
        self.turn += 1
        if self.turn >= TURNS:
            self._final_emit()

    # ----- scoring -----
    def breakdown(self):
        mt = [[0] * 4, [0] * 4]
        mc = [[0] * 4, [0] * 4]
        for p in (0, 1):
            for t in self.mounts[p]:
                mt[p][tc(t)] += tv(t)
                mc[p][tc(t)] += 1
        pat = [self.ppts[0], self.ppts[1] + KOMI]
        chairs = [0, 0]
        for c in range(4):
            if mt[0][c] > mt[1][c]:
                chairs[0] += 5
            elif mt[1][c] > mt[0][c]:
                chairs[1] += 5
        obs = [0, 0]
        for p in (0, 1):
            o = 1 - p
            per = [[], [], [], []]
            for i, t in enumerate(self.logs[p]):
                if t < 0:
                    continue
                c = tc(t)
                b = 0
                if self.night(i + 1) == c:
                    b = 3 if mt[p][c] >= mt[o][c] else 1
                per[c].append(tv(t) + b)
            for c in range(4):
                if per[c] and mc[p][c]:
                    per[c].sort(reverse=True)
                    obs[p] += sum(per[c][:2 * mc[p][c]])
        unc = [0, 0]
        for P in self.slots:
            if P >= 0:
                n0, n1 = len(self.piles[0][P]), len(self.piles[1][P])
                if n0 > n1:
                    unc[0] += 2
                elif n1 > n0:
                    unc[1] += 2
        return pat, chairs, obs, unc

    def final_scores(self):
        pat, chairs, obs, unc = self.breakdown()
        return [pat[p] + chairs[p] + obs[p] + unc[p] for p in (0, 1)]

    def _final_emit(self):
        pat, chairs, obs, unc = self.breakdown()
        for p in (0, 1):
            logs = ", ".join(f"slot {i + 1}: {tn(t)}" for i, t in enumerate(self.logs[p]) if t >= 0) or "none"
            self.emit(None, f"Game end: Player {p}'s Journal: {logs}. Hand left: "
                            f"{', '.join(tn(t) for t in self.hands[p])}.")
        for p in (0, 1):
            tot = pat[p] + chairs[p] + obs[p] + unc[p]
            self.emit(None, f"Final score Player {p}: {tot} (patrons{' + komi' if p == 1 else ''} {pat[p]}, "
                            f"chairs {chairs[p]}, observations {obs[p]}, unclaimed-patron majorities {unc[p]}).")

    def _returns(self):
        s = self.final_scores()
        if s[0] != s[1]:
            w = 0 if s[0] > s[1] else 1
        elif self.nclaims[0] != self.nclaims[1]:
            w = 0 if self.nclaims[0] > self.nclaims[1] else 1
        else:
            w = 0
        return [1.0, -1.0] if w == 0 else [-1.0, 1.0]

    # ----- heuristic -----
    def _eval(self, p):
        """Projected final score difference (p minus opponent) from the full state."""
        rem = max(0, TURNS - self.turn)
        frac = rem / TURNS
        mt = [[0] * 4, [0] * 4]
        mc = [[0] * 4, [0] * 4]
        for q in (0, 1):
            for t in self.mounts[q]:
                mt[q][tc(t)] += tv(t)
                mc[q][tc(t)] += 1
        val = [float(self.ppts[0]), float(self.ppts[1] + KOMI)]
        sc = 0.5 + 0.35 * rem / 2
        for c in range(4):
            d = mt[0][c] - mt[1][c]
            if d:
                x = 2.5 * math.tanh(d / sc) if rem else (2.5 if d > 0 else -2.5)
                val[0] += x
                val[1] -= x
        fut = min(1.0, frac * 1.5)
        for q in (0, 1):
            o = 1 - q
            per = [[], [], [], []]
            for i, t in enumerate(self.logs[q]):
                if t < 0:
                    continue
                c = tc(t)
                b = 0
                if self.night(i + 1) == c:
                    d = mt[q][c] - mt[o][c]
                    b = 3 if d >= 0 else 1
                    if rem and abs(d) <= 4:
                        b = 2 + math.tanh((d + 0.5) / sc)
                per[c].append(tv(t) + b)
            for c in range(4):
                lst = per[c]
                if lst:
                    lst.sort(reverse=True)
                    cap = 2 * mc[q][c]
                    val[q] += sum(lst[:cap]) + 0.45 * fut * sum(lst[cap:])
            hm = 0.0
            for t in self.hands[q]:
                hm += 0.6 + 0.3 * tv(t)
            if self.chosen >= 0 and self.turn % 2 == q:
                hm += 0.6 + 0.3 * tv(self.chosen)
            val[q] += hm * min(1.0, rem / 6)
        my_turns_left = rem / 2 + 1
        for P in self.slots:
            if P < 0:
                continue
            D = PATRONS[P][3]
            n = [len(self.piles[0][P]), len(self.piles[1][P])]
            for q in (0, 1):
                if n[q]:
                    m = missing(self.piles[q][P], P)
                    if m <= my_turns_left:
                        prog = (D - m) / D
                        val[q] += PV[P] * prog * prog * 0.6
            if n[0] != n[1]:
                x = 2.0 * (1 - 0.6 * frac)
                if n[0] > n[1]:
                    val[0] += x
                else:
                    val[1] += x
        return val[p] - val[1 - p]

    def heuristic(self, player):
        if self.phase == 2 and self.chosen >= 0 and not self.pending and self.turn < TURNS:
            a = self.turn % 2
            best = -1e9
            for act in self._legal(a):
                c = self.clone()
                c._place_quiet(a, act)
                v = c._eval(a)
                if v > best:
                    best = v
            return best if player == a else -best
        return self._eval(player)

    def _place_quiet(self, actor, a):
        """Apply a placement without logging (heuristic look-ahead only)."""
        t = self.chosen
        if a == A_MOUNT:
            self.mounts[actor].append(t)
        elif a == A_LOG:
            self.logs[actor][self.rnd() - 1] = t
        else:
            k = a - A_COMM
            P = self.slots[k]
            pile = self.piles[actor][P]
            pile.append(t)
            if meets(pile, P):
                self.ppts[actor] += PV[P]
                self.nclaims[actor] += 1
                self.slots[k] = -1
        self.chosen = -1
        self.phase = 0
        self.turn += 1

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < 3:
            t = self.horizon[a]
            return f"Take {tn(t)} from Horizon slot {a + 1}" if t >= 0 else f"Take Horizon slot {a + 1}"
        if a == A_DECK:
            return "Draw the top card of the deck (hidden from the opponent)"
        if a < A_MOUNT:
            h = self.hands[player]
            i = a - A_CHOOSE
            return f"Choose hand card {i + 1} ({tn(h[i])}) to place" if i < len(h) else f"Choose hand card {i + 1}"
        cs = tn(self.chosen) if self.chosen >= 0 else "the chosen card"
        r = self.rnd()
        if a == A_MOUNT:
            return f"Mount {cs} face-up in your Dome"
        if a == A_LOG:
            return f"Log {cs} face-down in Journal slot {r} ({CONST[self.night(r)]} night)"
        k = a - A_COMM
        P = self.slots[k]
        return f"Commission {cs} face-down under P{k + 1}: {pdesc(P)}" if P >= 0 else f"Commission under P{k + 1}"

    def status_text(self, player):
        if self.step < SETUP:
            return "Setup in progress."
        opp = 1 - player
        r = min(self.rnd(), ROUNDS)
        ph = ["draw", "choose a card", "place the chosen card"][self.phase]
        L = []
        if self.turn >= TURNS:
            L.append("The game is over.")
        else:
            L.append(f"Round {r} of {ROUNDS}, Player {self.turn % 2}'s turn ({ph} step). You are Player {player}.")
        sched = ", ".join(f"{q}:{CONST[self.night(q)]}" for q in range(r, min(ROUNDS, r + 4) + 1))
        L.append(f"Overhead now: {CONST[self.night(r)]}. Dial schedule (round:constellation): {sched}, "
                 f"repeating every 4 rounds (round q has {CONST[self.dial]} advanced q-1 steps).")
        L.append("Horizon: " + ", ".join(f"slot {k + 1}: {tn(t) if t >= 0 else '(refilling)'}"
                                         for k, t in enumerate(self.horizon)) + f". Deck: {sum(self.deck)} cards.")
        L.append(f"Patron deck: {len(self.pdeck)} unrevealed.")
        for k, P in enumerate(self.slots):
            if P < 0:
                L.append(f"P{k + 1}: empty.")
                continue
            mine = self.piles[player][P]
            L.append(f"P{k + 1}: {pdesc(P)}; you have {len(mine)} card(s) there"
                     f"{' (' + ', '.join(tn(x) for x in mine) + ')' if mine else ''}; "
                     f"opponent has {len(self.piles[opp][P])} face-down card(s).")
        cl = [f"{PATRONS[P][0]} by {'you' if self.claimed[P] == player else 'opponent'}"
              for P in range(9) if self.claimed[P] >= 0]
        L.append("Claimed patrons: " + (", ".join(cl) if cl else "none") +
                 f". Patron points (incl. Player 1's komi {KOMI}): you "
                 f"{self.ppts[player] + (KOMI if player == 1 else 0)}, opponent "
                 f"{self.ppts[opp] + (KOMI if opp == 1 else 0)}.")
        for who, q in (("Your", player), ("Opponent's", opp)):
            ms = sorted(self.mounts[q])
            tot = [sum(tv(t) for t in ms if tc(t) == c) for c in range(4)]
            L.append(f"{who} Dome: {', '.join(tn(t) for t in ms) if ms else 'empty'}; totals "
                     + ", ".join(f"{CONST[c]} {tot[c]}" for c in range(4)) + ".")
        L.append("Face-up discard: " + (", ".join(tn(t) for t in self.discard) if self.discard else "empty") + ".")
        mj = [f"{i + 1}:{tn(t)}({CONST[self.night(i + 1)]} night)" for i, t in enumerate(self.logs[player]) if t >= 0]
        L.append("Your Journal: " + (", ".join(mj) if mj else "empty") + ".")
        oj = [f"{i + 1}({CONST[self.night(i + 1)]} night)" for i, t in enumerate(self.logs[opp]) if t >= 0]
        L.append("Opponent's Journal: face-down logs in slots " + (", ".join(oj) if oj else "none") + ".")
        hand = ", ".join(tn(t) for t in self.hands[player])
        L.append(f"Your hand: {hand if hand else 'empty'}." +
                 (f" Chosen card to place: {tn(self.chosen)}." if self.chosen >= 0 and self.turn % 2 == player else ""))
        L.append(f"Opponent's hand: {len(self.hands[opp])} hidden card(s).")
        return "\n".join(L)

    # ----- determinization -----
    def _fast_resample(self, player, rng, tries=60):
        o = 1 - player
        tl = self.tl[o]
        F0 = [2 - x for x in self.vis_dep[player]]
        # requirements for the feasibility filter
        req_pos = {}
        hent_pos = {}
        claim_at = {}
        for i, ev in enumerate(tl):
            if ev[0] == 1:
                hent_pos.setdefault(ev[1], []).append(i)
            elif ev[0] == 2 and ev[2] == 0:
                req_pos.setdefault(ev[3], []).append(i)
            elif ev[0] == 3:
                claim_at[ev[1]] = i
                for t in self.piles[o][ev[1]]:
                    req_pos.setdefault(t, []).append(i)
        open_check = [P for P in range(9) if self.claimed[P] != o and self.piles[o][P]]
        for _ in range(tries):
            res = self._sim(rng, tl, F0, req_pos, hent_pos, claim_at, open_check, o)
            if res is not None:
                chance_sub, choose_sub = res
                return self._replay_sub(chance_sub, choose_sub, o)
        return self.clone()

    def _sim(self, rng, tl, F0, req_pos, hent_pos, claim_at, open_check, o):
        Fl = F0[:]
        ttype = []
        tfree = []
        origin = []
        hand = []
        pile_tok = {}
        exit_tok = {}
        mleft = {}
        last_t = {}
        for P in claim_at:
            M = self.piles[o][P]
            cands = []
            for t in sorted(set(M)):
                rest = list(M)
                rest.remove(t)
                if not meets(rest, P):
                    cands.append(t)
            if not cands:
                return None
            lt = rng.choice(cands)
            last_t[P] = lt
            cnt = [0] * N_TYPES
            for t in M:
                cnt[t] += 1
            cnt[lt] -= 1
            mleft[P] = cnt
        n = len(tl)
        for i, ev in enumerate(tl):
            k = ev[0]
            if k == 0:
                ttype.append(-1)
                tfree.append(False)
                origin.append(ev[1])
                hand.append(len(ttype) - 1)
                continue
            if k == 1:
                ttype.append(ev[1])
                tfree.append(False)
                origin.append(-1)
                hand.append(len(ttype) - 1)
                continue
            if k != 2:
                continue
            kind = ev[2]
            if kind == 0:
                T = ev[3]
                cands = [x for x in hand if ttype[x] == T or (ttype[x] < 0 and Fl[T] > 0)]
                if not cands:
                    return None
                x = rng.choice(cands)
                if ttype[x] < 0:
                    ttype[x] = T
                    Fl[T] -= 1
            elif kind == 2 and ev[3] in claim_at:
                P = ev[3]
                is_last = i + 1 < n and tl[i + 1][0] == 3 and tl[i + 1][1] == P
                if is_last:
                    T = last_t[P]
                    cands = [x for x in hand if ttype[x] == T or (ttype[x] < 0 and Fl[T] > 0)]
                    if not cands:
                        return None
                    x = rng.choice(cands)
                    if ttype[x] < 0:
                        ttype[x] = T
                        Fl[T] -= 1
                else:
                    ml = mleft[P]
                    okT = [t for t in range(N_TYPES) if ml[t] > 0 and Fl[t] > 0]
                    cands = [x for x in hand if (ttype[x] >= 0 and ml[ttype[x]] > 0) or (ttype[x] < 0 and okT)]
                    if not cands:
                        return None
                    x = rng.choice(cands)
                    if ttype[x] < 0:
                        T = rng.choice(okT)
                        ttype[x] = T
                        Fl[T] -= 1
                    ml[ttype[x]] -= 1
            else:
                # hidden exit: avoid known tokens still needed later
                good = []
                for x in hand:
                    T = ttype[x]
                    if T < 0:
                        good.append(x)
                        continue
                    rp = req_pos.get(T)
                    need = len(rp) - bisect_right(rp, i) if rp else 0
                    if need == 0:
                        good.append(x)
                        continue
                    hp = hent_pos.get(T)
                    sup = sum(1 for y in hand if y != x and ttype[y] == T) + Fl[T] + \
                        ((len(hp) - bisect_right(hp, i)) if hp else 0)
                    if need <= sup:
                        good.append(x)
                x = rng.choice(good if good else hand)
                if kind == 2:
                    pile_tok.setdefault(ev[3], []).append(x)
            hand.remove(x)
            exit_tok[ev[1]] = x
        # assign remaining unbound tokens from the free pool
        pool = []
        for t in range(N_TYPES):
            if Fl[t] > 0:
                pool.extend([t] * Fl[t])
            elif Fl[t] < 0:
                return None
        rng.shuffle(pool)
        free_toks = [x for x in range(len(ttype)) if ttype[x] < 0]
        if len(free_toks) > len(pool):
            return None
        for j, x in enumerate(free_toks):
            ttype[x] = pool[j]
            tfree[x] = True
        rest = pool[len(free_toks):]
        # open-pile constraint with local swaps
        for _ in range(30):
            bad = None
            for P in open_check:
                toks = pile_tok.get(P, [])
                if meets([ttype[x] for x in toks], P):
                    bad = (P, toks)
                    break
            if bad is None:
                break
            P, toks = bad
            fr = [x for x in toks if tfree[x]]
            if not fr:
                return None
            x = rng.choice(fr)
            others = [y for y in free_toks if y not in toks]
            nr = len(rest)
            j = rng.randrange(nr + len(others)) if nr + len(others) else -1
            if j < 0:
                return None
            if j < nr:
                ttype[x], rest[j] = rest[j], ttype[x]
            else:
                y = others[j - nr]
                ttype[x], ttype[y] = ttype[y], ttype[x]
        else:
            return None
        chance_sub = {}
        for x in range(len(ttype)):
            if origin[x] >= 0:
                chance_sub[origin[x]] = ttype[x]
        choose_sub = {ch: ttype[x] for ch, x in exit_tok.items()}
        return chance_sub, choose_sub

    def _replay_sub(self, chance_sub, choose_sub, o):
        st = self.get_game().new_initial_state()
        for k, (actor, a, vis) in enumerate(self._hist):
            if k in chance_sub:
                a = chance_sub[k]
            elif k in choose_sub:
                a = A_CHOOSE + st.hands[o].index(choose_sub[k])
            st.apply_action(a)
        return st


class NightDialGame(SCGame):
    SHORT_NAME = "night_dial"
    LONG_NAME = "Night Dial"
    NUM_DISTINCT_ACTIONS = 13
    MAX_CHANCE_OUTCOMES = N_TYPES
    MAX_GAME_LENGTH = 3 * TURNS + SETUP + 2 * TURNS
    STATE_CLS = NightDialState
    RULES = (Path(__file__).parent / "rules" / "night_dial.md").read_text(encoding="utf-8")
