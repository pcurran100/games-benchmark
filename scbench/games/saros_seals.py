"""Saros Seals (design cand_35): staked predictions on a shrouded calendar of 12 skies.

Interpretation choices
  * Players are Player 0 and Player 1. Player 0 leads odd rounds (1, 3, ..., 11), Player 1 even
    rounds. Each round has four turns: leader, other, leader, other. Round r ends with the Dawn of
    Day r. Days are numbered 1-12 in text, 0-11 internally.
  * Claim needs a free Seal and an undawned, unclaimed Day d >= r (the current Day included).
    Value: 2 for Sun/Moon, 4 for a number; +1 if d - r >= 4 when the claim is made.
  * Back / Challenge: a free Seal on an opponent's open claim that has no response yet.
  * Scout: any undawned Day (d >= r), including claimed or already known Days.
  * Veil: two adjacent unclaimed Days, both > r (so both undawned). The opponent sees the pair,
    never the swap/keep choice. Resource is spent when "Scout"/"Veil" is chosen.
  * Seals return at the Dawn of their Day. Scores may go negative.
  * Tie-break: more correct number claims; then a draw.
  * Sampler: the design's exact sampler (<= 8 opponent swap-bit combinations, weighted by
    (unconstrained cards)!), plus its optional plausibility reweighting: when the opponent has
    claimed or responded, 24 exact prior samples are drawn and one is picked in proportion to the
    likelihood of the opponent's claims/responses (informed & consistent 1.0, informed &
    inconsistent 0.05, guess 0.1 for a number claim / 0.35 otherwise).
  * Turns are factored into consecutive decisions by the same player (branching <= ~20):
      turn start -> [Claim Day d -> claim type] | Back d | Challenge d |
                    [Scout -> Day] | [Veil -> pair -> keep/swap] | Rest

Action ids (players):
  0-11  Claim Day d (then a claim-type decision)
  12-19 claim type: 12 Sun, 13 Moon, 14-19 number 1-6
  20-31 Back the claim on Day d
  32-43 Challenge the claim on Day d
  44-55 Scout Day d (after 70)
  56-66 Veil Days (d, d+1) (after 71)
  67    Keep (veil without swapping)      68 Swap      (hidden from the opponent)
  69    Rest
  70    Scout (choose the Day next)        71 Veil (choose the pair next)
Chance outcomes:
  steps 0-11: card id placed on Day 0..11 (cards 0-5 Sun 1-6, 6-11 Moon 1-6)
  steps 12-17: look Day (0-11) for P0 Season 1, P1 Season 1, P0 S2, P1 S2, P0 S3, P1 S3
               (P1's look avoids P0's Day in that Season)

Revision v2 (15 Dec 2026)
  * What changed: Player 0 starts the game with 2 points (KOMI); Player 1 starts with 0. Both
    players are told this at setup and it shows in the scores. Nothing else changed.
  * Why: filter (c) seat balance failed: in gmcts:200 self-play Player 0 scored 0.33 [0.26, 0.40]
    over 160 games. Diagnosis (36 instrumented gmcts:200 self-play games): Player 0's mean final
    margin was -2.1 points. No single round or action type caused it (own-claim points -0.5,
    response points -0.8, the rest spread across the game; the first two Dawns showed no clear
    gap). The edge is the second-mover advantage built into the fixed turn order: Player 0 must
    commit first (it opens with a Claim or a Veil in ~95% of games, which reveals which Days it
    knows before Player 1 has revealed anything), Player 1 always answers, and Player 1 is the
    first to act after 6 of the 11 mid-game Dawns against 5 for Player 0 (Player 0's extra
    first turn is round 1, before any card has been revealed). The alternating leads and the
    unanswerable last turn of each round are central to the design, so the minimal fix is a
    fixed starting compensation equal to the measured margin. Targets filter (c) only.
"""

from __future__ import annotations

from math import factorial
from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

N_DAYS = 12
N_TURNS = 48
N_SETUP = 18
COL = ["Sun", "Moon"]
A_TYPE, A_BACK, A_CHAL, A_SCOUT, A_VEIL = 12, 20, 32, 44, 56
A_KEEP, A_SWAP, A_REST, A_SCOUTCAT, A_VEILCAT = 67, 68, 69, 70, 71
FACT = [factorial(i) for i in range(N_DAYS + 1)]

EV_CLAIM, EV_BACK, EV_CHAL, EV_SCOUT, EV_VEIL, EV_DAWN = range(6)
# sampler likelihoods of an opponent's claim/response: knows-and-consistent, knows-and-inconsistent, guessing
# (a guesser names a given number with prob ~1/8, a given colour or response far more often)
LIK_OK, LIK_BAD, LIK_GUESS_NUM, LIK_GUESS = 1.0, 0.05, 0.1, 0.35
N_CAND = 24

KW = 2.0        # heuristic value of a usable known (unclaimed, undawned) Day
LANT_W = 0.8
VEIL_W = 0.5
SEAL_W = 0.4    # a free Seal (keeps rollouts from tying Seals up in zero-value guesses)
KOMI = 2        # Revision v2: Player 0's starting points (compensation for moving first)


def cname(c):
    return f"{COL[c // 6]} {c % 6 + 1}"


def tname(t):
    return COL[t] if t < 2 else f"number {t - 1}"


def matches(c, t):
    return (c // 6 == t) if t < 2 else (c % 6 == t - 2)


class SarosState(SCState):
    def _setup(self):
        self.layout = [-1] * N_DAYS          # current card on each Day
        self.deal = 0                        # setup chance steps done
        self.looks = [[-1] * 3, [-1] * 3]    # look Day per Season
        self.turn = 0                        # completed turns (0..48)
        self.pending = 0                     # 0 start, 1 claim type, 2 scout day, 3 veil pair, 4 keep/swap
        self.pend_day = -1
        self.cl_owner = [-1] * N_DAYS
        self.cl_type = [-1] * N_DAYS
        self.cl_val = [0] * N_DAYS
        self.resp = [0] * N_DAYS             # 0 none, 1 backed, 2 challenged
        self.seals = [4, 4]                  # free Seals
        self.lant = [3, 3]
        self.veils = [3, 3]
        self.score = [KOMI, 0]               # Revision v2: first-player compensation
        self.ncorrect = [0, 0]               # correct number claims (tie-break)
        self.dawn_cards = []
        self.know = [{}, {}]                 # Day -> card each player is certain of (heuristic only)
        self.veil_log = []                   # (actor, day, swapped, hist_index)
        self.obs_marks = [[], []]            # (veils_done, day, card) private observations
        self.dawn_marks = []                 # (veils_done, day, card) public dawns
        self.ev = []                         # public events (code, actor, day, x) for the sampler

    # ----- structure -----
    def _cur_player(self):
        if self.deal < N_SETUP:
            return pyspiel.PlayerId.CHANCE
        if self.turn >= N_TURNS:
            return pyspiel.PlayerId.TERMINAL
        return (self.turn // 4 + self.turn % 4) % 2

    def _veil_pairs(self, r0):
        co = self.cl_owner
        return [d for d in range(r0 + 1, N_DAYS - 1) if co[d] < 0 and co[d + 1] < 0]

    def _legal(self, player):
        pd = self.pending
        r0 = self.turn // 4
        if pd == 0:
            co = self.cl_owner
            acts = []
            free = self.seals[player] > 0
            if free:
                acts = [d for d in range(r0, N_DAYS) if co[d] < 0]
                opp = 1 - player
                resp = [d for d in range(r0, N_DAYS) if co[d] == opp and self.resp[d] == 0]
                acts += [A_BACK + d for d in resp]
                acts += [A_CHAL + d for d in resp]
            acts.append(A_REST)
            if self.lant[player] > 0:
                acts.append(A_SCOUTCAT)
            if self.veils[player] > 0 and self._veil_pairs(r0):
                acts.append(A_VEILCAT)
            return acts
        if pd == 1:
            return list(range(A_TYPE, A_TYPE + 8))
        if pd == 2:
            return [A_SCOUT + d for d in range(r0, N_DAYS)]
        if pd == 3:
            return [A_VEIL + d for d in self._veil_pairs(r0)]
        return [A_KEEP, A_SWAP]

    def _chance(self):
        if self.deal < N_DAYS:
            used = set(self.layout[:self.deal])
            rem = [c for c in range(N_DAYS) if c not in used]
            return [(c, 1.0 / len(rem)) for c in rem]
        j = self.deal - N_DAYS
        s, p = j // 2, j % 2
        other = self.looks[1 - p][s]
        days = [d for d in range(4 * s, 4 * s + 4) if d != other]
        return [(d, 1.0 / len(days)) for d in days]

    def _visible(self, actor, action):
        if actor >= 0:
            if action == A_KEEP or action == A_SWAP:
                return (actor == 0, actor == 1)
            return (True, True)
        if self.deal < N_DAYS:
            return (False, False)
        p = (self.deal - N_DAYS) % 2
        return (p == 0, p == 1)

    # ----- dynamics -----
    def _do(self, actor, a):
        if actor == pyspiel.PlayerId.CHANCE:
            k = self.deal
            if k < N_DAYS:
                self.layout[k] = a
            else:
                j = k - N_DAYS
                s, p = j // 2, j % 2
                if j < 2:
                    self.emit(p, f"You are Player {p}. Player 0 leads odd rounds, Player 1 even rounds. "
                                 f"Player 0 starts with {KOMI} points and Player 1 with 0 "
                                 f"(compensation for moving first).")
                self.looks[p][s] = a
                c = self.layout[a]
                self.know[p][a] = c
                self.obs_marks[p].append((0, a, c))
                self.emit(p, f"Setup: your Season {s + 1} look shows Day {a + 1} holds {cname(c)}.")
            self.deal += 1
            return
        p = actor
        o = 1 - p
        r0 = self.turn // 4
        pre = f"Round {r0 + 1}, turn {self.turn % 4 + 1}: "
        pd = self.pending
        if pd == 0:
            if a < A_TYPE:
                self.pending, self.pend_day = 1, a
                self.emit(None, pre + f"Player {p} places a Seal to claim Day {a + 1}.")
                return
            if a < A_SCOUT:
                d = (a - A_BACK) if a < A_CHAL else (a - A_CHAL)
                back = a < A_CHAL
                self.resp[d] = 1 if back else 2
                self.ev.append((EV_BACK if back else EV_CHAL, p, d, self.cl_type[d]))
                self.seals[p] -= 1
                self.emit(None, pre + f"Player {p} {'backs' if back else 'challenges'} Player {o}'s claim "
                                      f"on Day {d + 1} ({tname(self.cl_type[d])}, Value {self.cl_val[d]}).")
                self._end_turn()
                return
            if a == A_REST:
                self.emit(None, pre + f"Player {p} rests.")
                self._end_turn()
                return
            if a == A_SCOUTCAT:
                self.lant[p] -= 1
                self.pending = 2
                self.emit(None, pre + f"Player {p} spends a Lantern to Scout.")
                return
            self.veils[p] -= 1
            self.pending = 3
            self.emit(None, pre + f"Player {p} spends a Veil.")
            return
        if pd == 1:
            t = a - A_TYPE
            d = self.pend_day
            v = (2 if t < 2 else 4) + (1 if d - r0 >= 4 else 0)
            self.cl_owner[d], self.cl_type[d], self.cl_val[d], self.resp[d] = p, t, v, 0
            self.seals[p] -= 1
            self.ev.append((EV_CLAIM, p, d, t))
            self.emit(None, pre + f"Player {p} claims Day {d + 1} is {tname(t)} (Value {v}).")
            self._end_turn()
            return
        if pd == 2:
            d = a - A_SCOUT
            c = self.layout[d]
            self.know[p][d] = c
            self.ev.append((EV_SCOUT, p, d, 0))
            self.obs_marks[p].append((len(self.veil_log), d, c))
            self.emit(p, pre + f"You scout Day {d + 1} and privately see {cname(c)}.")
            self.emit(o, pre + f"Player {p} scouts Day {d + 1} and privately sees its card.")
            self._end_turn()
            return
        if pd == 3:
            d = a - A_VEIL
            self.pending, self.pend_day = 4, d
            ko = self.know[o]
            ko.pop(d, None)
            ko.pop(d + 1, None)
            self.emit(None, pre + f"Player {p} veils Days {d + 1} and {d + 2} (only Player {p} knows "
                                  f"whether the two cards were swapped).")
            return
        d = self.pend_day
        swap = a == A_SWAP
        self.ev.append((EV_VEIL, p, d, len(self.veil_log)))
        self.veil_log.append((p, d, int(swap), len(self._hist)))
        if swap:
            L = self.layout
            L[d], L[d + 1] = L[d + 1], L[d]
            kp = self.know[p]
            x, y = kp.pop(d, None), kp.pop(d + 1, None)
            if x is not None:
                kp[d + 1] = x
            if y is not None:
                kp[d] = y
            self.emit(p, pre + f"You secretly swap the cards on Days {d + 1} and {d + 2}.")
        else:
            self.emit(p, pre + f"You secretly leave the cards on Days {d + 1} and {d + 2} where they are.")
        self._end_turn()

    def _end_turn(self):
        self.pending, self.pend_day = 0, -1
        self.turn += 1
        if self.turn % 4 == 0:
            self._dawn(self.turn // 4 - 1)

    def _dawn(self, d):
        c = self.layout[d]
        self.dawn_marks.append((len(self.veil_log), d, c))
        self.dawn_cards.append(c)
        self.ev.append((EV_DAWN, -1, d, 0))
        self.know[0].pop(d, None)
        self.know[1].pop(d, None)
        msg = [f"Dawn of Day {d + 1}: the sky is {cname(c)}."]
        ow = self.cl_owner[d]
        if ow >= 0:
            t, v, rs = self.cl_type[d], self.cl_val[d], self.resp[d]
            ot = 1 - ow
            ok = matches(c, t)
            sc = self.score
            if ok:
                sc[ow] += v
                if t >= 2:
                    self.ncorrect[ow] += 1
                part = f"Player {ow}'s claim ({tname(t)}, Value {v}) is correct: Player {ow} +{v}"
                if rs == 1:
                    sc[ot] += 2
                    part += f"; backer Player {ot} +2"
                elif rs == 2:
                    sc[ot] -= v
                    part += f"; challenger Player {ot} -{v}"
            else:
                sc[ow] -= 2
                part = f"Player {ow}'s claim ({tname(t)}, Value {v}) is wrong: Player {ow} -2"
                if rs == 1:
                    sc[ot] -= 3
                    part += f"; backer Player {ot} -3"
                elif rs == 2:
                    sc[ot] += v
                    part += f"; challenger Player {ot} +{v}"
            msg.append(part + ".")
            self.seals[ow] += 1
            if rs:
                self.seals[ot] += 1
            self.cl_owner[d], self.cl_type[d], self.cl_val[d], self.resp[d] = -1, -1, 0, 0
        msg.append(f"The card is shrouded on the Past pile. Scores: Player 0 {self.score[0]}, "
                   f"Player 1 {self.score[1]}.")
        self.emit(None, " ".join(msg))
        if d == N_DAYS - 1:
            self.emit(None, f"Game over. Correct number claims: Player 0 {self.ncorrect[0]}, "
                            f"Player 1 {self.ncorrect[1]}.")

    # ----- scoring -----
    def _returns(self):
        s = self.score
        if s[0] == s[1]:
            n = self.ncorrect
            if n[0] == n[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if n[0] > n[1] else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def heuristic(self, player):
        o = 1 - player
        h = float(self.score[player] - self.score[o]) + 0.1 * (self.ncorrect[player] - self.ncorrect[o])
        if self.turn >= N_TURNS:
            return h
        r0 = self.turn // 4
        kp = self.know[player]
        co, ct, cv, rsp = self.cl_owner, self.cl_type, self.cl_val, self.resp
        pool = None
        for d in range(r0, N_DAYS):
            ow = co[d]
            if ow < 0:
                continue
            t, v = ct[d], cv[d]
            kc = kp if d in kp else self.know[ow]   # own knowledge, else the claimant's (informed claim)
            if d in kc:
                pr = 1.0 if matches(kc[d], t) else 0.0
            else:
                if pool is None:
                    excl = set(self.dawn_cards)
                    excl.update(kp.values())
                    pool = [c for c in range(N_DAYS) if c not in excl]
                pr = (sum(1 for c in pool if matches(c, t)) / len(pool)) if pool else 0.5
            ev = v * pr - 2.0 * (1.0 - pr)
            rs = rsp[d]
            if rs == 1:
                ev -= 2.0 * pr - 3.0 * (1.0 - pr)
            elif rs == 2:
                ev -= v * (1.0 - 2.0 * pr)
            h += ev if ow == player else -ev
        # usable private knowledge
        ko = self.know[o]
        uk = [sum(1 for d in k if d >= r0 and co[d] < 0) for k in (kp, ko)]
        h += KW * (uk[0] - uk[1])
        h += LANT_W * (self.lant[player] - self.lant[o]) + VEIL_W * (self.veils[player] - self.veils[o])
        h += SEAL_W * (self.seals[player] - self.seals[o])
        # value of a half-taken turn (mover committed to Claim / Scout / Veil)
        pd = self.pending
        if pd:
            q = self._cur_player()
            sg = 1.0 if q == player else -1.0
            kq, kn = self.know[q], self.know[1 - q]
            if pd == 1:
                d = self.pend_day
                bonus = 1 if d - r0 >= 4 else 0
                if d in kq:
                    val = 4 + bonus - KW
                else:
                    if pool is None:
                        excl = set(self.dawn_cards)
                        excl.update(kp.values())
                        pool = [c for c in range(N_DAYS) if c not in excl]
                    n = len(pool) or 1
                    pc = max(sum(1 for c in pool if c // 6 == 0), sum(1 for c in pool if c // 6 == 1)) / n
                    val = (2 + bonus) * pc - 2.0 * (1.0 - pc)
                h += sg * (val - SEAL_W)
            elif pd == 2:
                h += sg * KW * 0.8
            elif pd == 3:
                best = max((int(d in kn) + int(d + 1 in kn) for d in self._veil_pairs(r0)), default=0)
                h += sg * KW * best
        return h

    # ----- presentation -----
    def _action_str(self, player, a):
        r0 = min(self.turn // 4, N_DAYS - 1)
        if a < A_TYPE:
            bonus = ", +1 early bonus" if a - r0 >= 4 else ""
            return f"Claim Day {a + 1} (choose the type next; Value 2 colour / 4 number{bonus})"
        if a < A_BACK:
            return f"Claim type: {tname(a - A_TYPE)}"
        if a < A_SCOUT:
            d = (a - A_BACK) if a < A_CHAL else (a - A_CHAL)
            verb = "Back" if a < A_CHAL else "Challenge"
            t = self.cl_type[d]
            desc = f" ({tname(t)}, Value {self.cl_val[d]})" if t >= 0 else ""
            return f"{verb} the opponent's claim on Day {d + 1}{desc}"
        if a < A_VEIL:
            return f"Scout Day {a - A_SCOUT + 1}"
        if a < A_KEEP:
            d = a - A_VEIL
            return f"Veil Days {d + 1} and {d + 2}"
        if a == A_KEEP:
            return "Keep: leave the two veiled cards where they are"
        if a == A_SWAP:
            return "Swap the two veiled cards"
        if a == A_REST:
            return "Rest (do nothing)"
        if a == A_SCOUTCAT:
            return "Scout: spend a Lantern, then choose a Day to look at"
        return "Veil: spend a Veil, then choose two adjacent unclaimed Days"

    def status_text(self, player):
        if self.deal < N_SETUP:
            return "Setup in progress."
        o = 1 - player
        lines = [f"You are Player {player}."]
        if self.turn >= N_TURNS:
            lines.append("The game is over.")
        else:
            r0 = self.turn // 4
            lead = r0 % 2
            cur = self._cur_player()
            lines.append(f"Round {r0 + 1} of 12 (Player {lead} leads; Day {r0 + 1} dawns at the end of this "
                         f"round). Turn {self.turn % 4 + 1} of 4; Player {cur} to act"
                         f"{' (you)' if cur == player else ''}.")
            pd = self.pending
            if pd == 1:
                lines.append(f"Pending: choose the type for the claim on Day {self.pend_day + 1}.")
            elif pd == 2:
                lines.append("Pending: choose the Day to Scout.")
            elif pd == 3:
                lines.append("Pending: choose the two adjacent Days to Veil.")
            elif pd == 4:
                d = self.pend_day
                lines.append(f"Pending: secretly keep or swap the cards on Days {d + 1} and {d + 2}.")
        r0 = self.turn // 4
        cal = []
        for d in range(N_DAYS):
            if d < r0:
                cal.append(f"Day {d + 1}: dawned (card in the face-down Past pile)")
                continue
            ow = self.cl_owner[d]
            s = f"Day {d + 1}: face-down"
            if ow >= 0:
                who = "you" if ow == player else "opponent"
                s += f", claimed by Player {ow} ({who}): {tname(self.cl_type[d])}, Value {self.cl_val[d]}"
                rs = self.resp[d]
                if rs:
                    s += f"; {'backed' if rs == 1 else 'challenged'} by Player {1 - ow}"
                else:
                    s += "; no response yet"
            cal.append(s)
        lines.append("Calendar (Seasons: Days 1-4, 5-8, 9-12):\n  " + "\n  ".join(cal))
        lines.append(f"Scores: you {self.score[player]}, opponent {self.score[o]}.")
        for q, nm in ((player, "You"), (o, "Opponent")):
            lines.append(f"{nm}: {self.seals[q]} free Seals (of 4), {self.lant[q]} Lanterns, "
                         f"{self.veils[q]} Veils.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        if self.deal < N_SETUP:
            return None
        o = 1 - player
        vl = self.veil_log
        opp_js = [j for j, v in enumerate(vl) if v[0] == o]
        marks = self.obs_marks[player] + self.dawn_marks
        base = [v[2] for v in vl]
        options, weights = [], []
        for combo in range(1 << len(opp_js)):
            bits = base[:]
            for i, j in enumerate(opp_js):
                bits[j] = (combo >> i) & 1
            d2c, c2d = {}, {}
            ok = True
            for n, day, card in marks:
                pos = day
                for j in range(n - 1, -1, -1):
                    if bits[j]:
                        vd = vl[j][1]
                        if pos == vd:
                            pos = vd + 1
                        elif pos == vd + 1:
                            pos = vd
                x = d2c.get(pos)
                if x is None:
                    if card in c2d:
                        ok = False
                        break
                    d2c[pos] = card
                    c2d[card] = pos
                elif x != card:
                    ok = False
                    break
            if ok:
                options.append((bits, d2c, c2d))
                weights.append(FACT[N_DAYS - len(d2c)])
        # Exact prior sample; if the opponent has claimed or responded, draw N_CAND prior samples and
        # pick one in proportion to how plausible the opponent's claims/responses are in it
        # (informed play is likely, guesses are neutral, contradicting own knowledge is rare).
        informative = any(e[1] == o and e[0] <= EV_CHAL for e in self.ev)
        cands, liks = [], []
        for _ in range(N_CAND if informative else 1):
            bits, d2c, c2d = rng.choices(options, weights)[0]
            free = [c for c in range(N_DAYS) if c not in c2d]
            rng.shuffle(free)
            it = iter(free)
            init = [d2c[d] if d in d2c else next(it) for d in range(N_DAYS)]
            olooks = [rng.choice([d for d in range(4 * s, 4 * s + 4) if d != self.looks[player][s]])
                      for s in range(3)]
            cands.append((bits, init, olooks))
            if informative:
                liks.append(self._opp_likelihood(o, bits, init, olooks))
        bits, init, olooks = cands[0] if len(cands) == 1 else rng.choices(cands, liks)[0]
        acts = self.history_actions()
        acts[:N_DAYS] = init
        for s in range(3):
            acts[N_DAYS + 2 * s + o] = olooks[s]
        for j in opp_js:
            acts[vl[j][3]] = A_KEEP + bits[j]
        return self.replay(acts)

    def _opp_likelihood(self, o, bits, init, olooks):
        lay = init[:]
        kn = {d: lay[d] for d in olooks}
        vl = self.veil_log
        lik = 1.0
        for code, actor, d, x in self.ev:
            if code == EV_VEIL:
                vd = vl[x][1]
                a, b = kn.pop(vd, None), kn.pop(vd + 1, None)
                if bits[x]:
                    lay[vd], lay[vd + 1] = lay[vd + 1], lay[vd]
                    if actor == o:
                        a, b = b, a
                if actor == o:
                    if a is not None:
                        kn[vd] = a
                    if b is not None:
                        kn[vd + 1] = b
            elif code == EV_DAWN:
                kn.pop(d, None)
            elif actor != o:
                continue
            elif code == EV_SCOUT:
                kn[d] = lay[d]
            else:
                c = kn.get(d)
                if c is None:
                    lik *= LIK_GUESS_NUM if (code == EV_CLAIM and x >= 2) else LIK_GUESS
                else:
                    good = matches(c, x)
                    if code == EV_CHAL:
                        good = not good
                    lik *= LIK_OK if good else LIK_BAD
        return lik


class SarosGame(SCGame):
    SHORT_NAME = "saros_seals"
    LONG_NAME = "Saros Seals"
    NUM_DISTINCT_ACTIONS = 72
    MAX_CHANCE_OUTCOMES = N_DAYS
    # 48 turns; each turn is at most 2 decisions except Veil turns (3, at most 6 per game) -> 102
    MAX_GAME_LENGTH = 2 * N_TURNS + 6 + N_SETUP
    STATE_CLS = SarosState
    RULES = (Path(__file__).parent / "rules" / "saros_seals.md").read_text(encoding="utf-8")
