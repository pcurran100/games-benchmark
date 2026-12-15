"""Brimful (design cand_49): asymmetric Keeper vs Grower exact-fill, played as two halves.

Plots A-D (index 0-3; A-B, B-C, C-D adjacent).  Water cards have value 1-3 (ten each),
crops have Thirst 3-9 (two each).  Both decks are fresh for each half.

Action ids (players):
  0-27   Grower: Plant Thirst t on plot p          id = (t-3)*4 + p
  28-31  Grower: Harvest plot p                    id = 28 + p
  32-37  Grower: Ditch A->B, B->A, B->C, C->B, C->D, D->C
  38-44  Grower: Compost a Thirst t crop from hand  id = 38 + (t-3)
  45     Pass (Grower; Keeper only with an empty hand, which cannot occur in practice)
  46-57  Keeper: Release value v on plot p         id = 46 + (v-1)*4 + p
  58-61  Keeper: Survey plot p                     id = 58 + p
Chance outcomes: water draw 0-2 (value 1-3, seen by the Keeper only);
crop draw 0-6 (Thirst 3-9, seen by the Grower only).  Draws are dealt one card at a time.

Interpretation choices
  * Two halves with the roles swapped (judge note: role balance is unproven).  Player 0 is the
    Keeper in half 1 and the Grower in half 2; scores are summed over both halves.  The Grower
    moves first in each half (design), so Player 1 takes the first decision of the game.
    Tie-break: more scoring crops over both halves (harvests as Grower, floods + withers as
    Keeper), then a draw.
  * Plant is illegal on a plot whose water already exceeds the crop's Thirst (it would flood at
    once; the design only defines floods after a Release or a Ditch).
  * The Grower's final turn of a half (after the last water card) has no crop draw (it could not
    matter).  At the end of a half the withering crops are revealed.
  * Survey may target any planted crop (also one surveyed before).  Plant ids carry the Thirst
    and are hidden from the Keeper, who sees "a face-down crop on plot B (holding w water)".
  * Status text shows only current plots, own hand (and the Grower's own planted crops), deck
    sizes, hand sizes, tokens and scores.  Planting levels, released-card history, Survey
    results, revealed crops and half-1 events live only in the observation log.
  * Determinization: Grower view: the Keeper's current hand is redrawn from the unseen water
    (30 minus everything released this half).  Keeper view: every unsurveyed planted crop gets a
    Thirst >= the most water it has ever held (soft weight 0.3 on Thirsts equal to a level the
    Grower passed without harvesting), the Grower's hand is drawn from the rest; draw and plant
    ids are rewritten accordingly.  Only current-half hidden cards are resampled.
  * Length: per half at most 33 Keeper turns + 34 Grower turns = 67 decisions; 134 total.
Heuristic: score difference + projected rest-of-half margin.  The projection models the Keeper
as belief-guided (he knows only the levels each crop has held, the levels the Grower passed,
revealed crops and his own Surveys): for the side to move it resolves the immediate harvest
(Grower) or the Keeper's belief-best release with his actual hand; every other crop is valued
by a memoised Keeper plan (_plan) that climbs safely, then bets the card with the best belief
value, so overfill risk depends on how well the Keeper can know the Thirst (Surveys, passed
levels, crop counting).  Water left limits plans (unfinished crops wither, -2); unused Ditch and
Survey tokens are worth +0.5 / -0.8 for the Grower, fading over the last 20 water cards.
Half 2 is projected as 0 (each player plays both roles).
No rule adjustments (beyond the two-half format requested for balance).
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

CHANCE = pyspiel.PlayerId.CHANCE
TERMINAL = pyspiel.PlayerId.TERMINAL
PL = "ABCD"
GROWER, KEEPER = 0, 1
A_HARV, A_DITCH, A_COMP, A_PASS, A_REL, A_SURV = 28, 32, 38, 45, 46, 58
DITCHES = [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2)]
N_DITCH, N_SURVEY = 5, 3
W_DRAW, C_DRAW = 1, 2

_PLAN = {}  # memo for _plan


_CARD_P = (0.6, 0.3, 0.1)


def _plan(t, w, T):
    """Fate of a crop with true Thirst t at water w against a Keeper who knows only the
    belief T ((thirst, weight) pairs, all >= w): he raises the water safely to just below the
    smallest possible Thirst, then releases a card judged by its belief value (+Thirst if it
    floods, -0.9 Thirst if it ripens): the best card with prob. 0.6, the second 0.3, the third
    0.1 (he may not hold the best one), never a card with negative belief value.  The Grower
    passes each new level, so the belief is cut above it.  Memoised (see _PLAN).
    Returns (expected Grower margin, expected Keeper releases needed)."""
    key = (t, w, T)
    r = _PLAN.get(key)
    if r is not None:
        return r
    w0 = w
    steps = 0.0
    lo = min(v for v, _ in T)
    if lo - 1 > w:
        steps = (lo - w) // 2
        w = lo - 1
    es = []
    for c in (1, 2, 3):
        e = 0.0
        for v, x in T:
            if v < w + c:
                e += x * v
            elif v == w + c:
                e -= 0.9 * x * v
        es.append((e, c))
    es.sort(reverse=True)
    opts = [(p, c) for p, (e, c) in zip(_CARD_P, es) if e >= 0]
    if not opts:           # every release is a bad bet: the Keeper leaves it to wither
        r = (-2.0, steps + 1)
    else:
        z = sum(p for p, _ in opts)
        val = st = 0.0
        for p, c in opts:
            p /= z
            w2 = w + c
            if t < w2:
                v2, s2 = -float(t), 1.0
            elif t == w2:
                v2, s2 = 0.85 * t, 1.0
            else:
                T2 = tuple((v, x) for v, x in T if v > w2) or ((t, 1.0),)
                v2, s2 = _plan(t, w2, T2)
                s2 += 1.0
            val += p * v2
            st += p * s2
        r = (val, steps + st)
    if len(_PLAN) > 300000:
        _PLAN.clear()
    _PLAN[(t, w0, T)] = r
    return r


class BrimfulState(SCState):
    def _setup(self):
        self.half = 0
        self.done = False
        self.role = GROWER            # role to move
        self.final = False            # Grower's last turn of the half
        self.turn = 0
        self.score = [0, 0]
        self.ncrops = [0, 0]
        self._new_half()

    def _new_half(self):
        self.deal = [W_DRAW] * 3 + [C_DRAW] * 3
        self.wdeck = [10, 10, 10]
        self.cdeck = [2] * 7
        self.khand = []
        self.khand_hi = []
        self.ghand = []
        self.ghand_hi = []
        self.crop = [-1] * 4
        self.c_draw = [-1] * 4        # history index of the crop's draw / plant
        self.c_plant = [-1] * 4
        self.stacks = [[], [], [], []]
        self.water = [0] * 4
        self.maxw = [0] * 4
        self.passed = [0] * 4         # bitmask of water levels seen on Grower turns
        self.surv = [0] * 4
        self.revealed = [0] * 7
        self.ditch = N_DITCH
        self.surveys = N_SURVEY
        self.role = GROWER
        self.final = False
        self.turn = 0
        k = self.keeper()
        self.emit(None, f"Half {self.half + 1} of 2 begins: Player {k} is the Keeper and Player {1 - k} "
                        f"is the Grower. Fresh decks (30 water, 14 crops); all plots empty. The Grower moves first.")

    def keeper(self):
        return 0 if self.half == 0 else 1

    def grower(self):
        return 1 - self.keeper()

    # ----- structure -----
    def _cur_player(self):
        if self.done:
            return TERMINAL
        if self.deal:
            return CHANCE
        return self.grower() if self.role == GROWER else self.keeper()

    def _legal(self, player):
        if self.role == KEEPER:
            if not self.khand:
                return [A_PASS]
            acts = []
            for v in sorted(set(self.khand)):
                b = A_REL + (v - 1) * 4
                acts.extend(range(b, b + 4))
            if self.surveys > 0:
                acts.extend(A_SURV + p for p in range(4) if self.crop[p] >= 0)
            return acts
        acts = []
        hand = sorted(set(self.ghand))
        for t in hand:
            for p in range(4):
                if self.crop[p] < 0 and self.water[p] <= t:
                    acts.append((t - 3) * 4 + p)
        for p in range(4):
            if self.crop[p] >= 0 and self.water[p] == self.crop[p]:
                acts.append(A_HARV + p)
        if self.ditch > 0:
            for i, (s, d) in enumerate(DITCHES):
                if self.stacks[s]:
                    acts.append(A_DITCH + i)
        acts.extend(A_COMP + t - 3 for t in hand)
        acts.append(A_PASS)
        return acts

    def _chance(self):
        if self.deal[0] == W_DRAW:
            n = sum(self.wdeck)
            return [(i, c / n) for i, c in enumerate(self.wdeck) if c]
        n = sum(self.cdeck)
        return [(i, c / n) for i, c in enumerate(self.cdeck) if c]

    def _visible(self, actor, action):
        k, g = self.keeper(), self.grower()
        if actor == CHANCE:
            who = k if self.deal[0] == W_DRAW else g
            return (who == 0, who == 1)
        if actor == g and action < A_HARV:  # plant: Thirst hidden from the Keeper
            return (g == 0, g == 1)
        return (True, True)

    # ----- dynamics -----
    def _clear(self, p):
        self.crop[p] = -1
        self.c_draw[p] = self.c_plant[p] = -1
        self.stacks[p] = []
        self.water[p] = 0
        self.maxw[p] = 0
        self.passed[p] = 0
        self.surv[p] = 0

    def _resolve(self, p, cause):
        """Water on p changed (Release or Ditch): flood or drain if needed. Returns text."""
        w = self.water[p]
        t = self.crop[p]
        if t >= 0:
            if w > self.maxw[p]:
                self.maxw[p] = w
            if w > t:
                k = self.keeper()
                self.score[k] += t
                self.ncrops[k] += 1
                self.revealed[t - 3] += 1
                self._clear(p)
                return (f" The crop on {PL[p]} floods: it had Thirst {t}. The Keeper (Player {k}) scores {t}. "
                        f"Plot {PL[p]} is cleared into the Dry Bed.")
            return ""
        if w > 9:
            self._clear(p)
            return f" Plot {PL[p]} has no crop and more than 9 water: its water drains into the Dry Bed."
        return ""

    def _do(self, actor, a):
        hi = len(self._hist)
        k, g = self.keeper(), self.grower()
        if actor == CHANCE:
            kind = self.deal.pop(0)
            if kind == W_DRAW:
                v = a + 1
                self.wdeck[a] -= 1
                self.khand.append(v)
                self.khand_hi.append(hi)
                self.emit(k, f"You draw a water card of value {v}.")
            else:
                t = a + 3
                self.cdeck[a] -= 1
                self.ghand.append(t)
                self.ghand_hi.append(hi)
                self.emit(g, f"You draw a crop with Thirst {t}.")
            return
        self.turn += 1
        tag = f"H{self.half + 1} turn {self.turn}"
        if self.role == GROWER:
            # levels the Grower passes without harvesting
            for p in range(4):
                if self.crop[p] >= 0 and a != A_HARV + p:
                    self.passed[p] |= 1 << self.water[p]
            if a < A_HARV:
                t, p = a // 4 + 3, a % 4
                i = self.ghand.index(t)
                self.ghand.pop(i)
                self.c_draw[p] = self.ghand_hi.pop(i)
                self.c_plant[p] = hi
                self.crop[p] = t
                self.maxw[p] = self.water[p]
                self.passed[p] = 0
                self.surv[p] = 0
                self.emit(g, f"{tag}: You (Grower) plant your Thirst {t} crop face-down on plot {PL[p]}, "
                             f"which holds {self.water[p]} water.")
                self.emit(k, f"{tag}: The Grower plants a face-down crop on plot {PL[p]}, "
                             f"which holds {self.water[p]} water.")
                if sum(self.cdeck) and not self.final:
                    self.deal.append(C_DRAW)
            elif a < A_DITCH:
                p = a - A_HARV
                t = self.crop[p]
                self.score[g] += t
                self.ncrops[g] += 1
                self.revealed[t - 3] += 1
                self._clear(p)
                self.emit(None, f"{tag}: The Grower (Player {g}) harvests plot {PL[p]}: Thirst {t} crop filled "
                                f"exactly. The Grower scores {t}. Plot {PL[p]} is cleared into the Dry Bed.")
            elif a < A_COMP:
                s, d = DITCHES[a - A_DITCH]
                c = self.stacks[s].pop()
                self.water[s] -= c
                self.stacks[d].append(c)
                self.water[d] += c
                self.ditch -= 1
                ws, wd = self.water[s], self.water[d]
                extra = self._resolve(d, "ditch")
                self.emit(None, f"{tag}: The Grower ditches the top card ({c}) of plot {PL[s]} onto plot {PL[d]} "
                                f"({PL[s]} now {ws} water, {PL[d]} now {wd}).{extra}")
            elif a < A_PASS:
                t = a - A_COMP + 3
                i = self.ghand.index(t)
                self.ghand.pop(i)
                self.ghand_hi.pop(i)
                self.revealed[t - 3] += 1
                self.emit(None, f"{tag}: The Grower composts a Thirst {t} crop from hand (revealed, then "
                                f"discarded into the Dry Bed).")
                if sum(self.cdeck) and not self.final:
                    self.deal.append(C_DRAW)
            else:
                self.emit(None, f"{tag}: The Grower passes.")
            if self.final:
                self._end_half()
            else:
                self.role = KEEPER
            return
        # Keeper
        if a >= A_SURV:
            p = a - A_SURV
            self.surveys -= 1
            self.surv[p] = 1
            self.emit(k, f"{tag}: You (Keeper) survey plot {PL[p]}: its crop has Thirst {self.crop[p]} "
                         f"(it holds {self.water[p]} water).")
            self.emit(g, f"{tag}: The Keeper surveys your crop on plot {PL[p]}.")
        elif a >= A_REL:
            v, p = (a - A_REL) // 4 + 1, (a - A_REL) % 4
            i = self.khand.index(v)
            self.khand.pop(i)
            self.khand_hi.pop(i)
            self.stacks[p].append(v)
            self.water[p] += v
            w = self.water[p]
            extra = self._resolve(p, "release")
            self.emit(None, f"{tag}: The Keeper releases a {v} onto plot {PL[p]} (water now {w}).{extra}")
            if sum(self.wdeck):
                self.deal.append(W_DRAW)
            elif not self.khand:
                self.final = True
                self.emit(None, "That was the last water card of this half: the Grower takes one final turn.")
        else:
            self.emit(None, f"{tag}: The Keeper passes.")
        self.role = GROWER

    def _end_half(self):
        k = self.keeper()
        msg = []
        for p in range(4):
            t = self.crop[p]
            if t >= 0:
                self.score[k] += 2
                self.ncrops[k] += 1
                self.revealed[t - 3] += 1
                msg.append(f"{PL[p]} (Thirst {t})")
        w = ("Withering crops: " + ", ".join(msg) + f"; the Keeper scores 2 for each.") if msg \
            else "No crops wither."
        self.emit(None, f"Half {self.half + 1} ends. {w} Scores: Player 0 {self.score[0]}, "
                        f"Player 1 {self.score[1]}.")
        if self.half == 0:
            self.half = 1
            self._new_half()
        else:
            self.done = True
            self.emit(None, "The game is over.")

    # ----- scoring -----
    def _returns(self):
        s, c = self.score, self.ncrops
        if s[0] != s[1]:
            return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]
        if c[0] != c[1]:
            return [1.0, -1.0] if c[0] > c[1] else [-1.0, 1.0]
        return [0.0, 0.0]

    # ----- heuristic -----
    def _belief(self, p):
        """Keeper-knowable weights over the Thirst of the crop on p: list of (t, weight)."""
        if self.surv[p]:
            return [(self.crop[p], 1.0)]
        lo = max(3, self.maxw[p])
        m = self.passed[p]
        out = []
        for t in range(lo, 10):
            c = 2 - self.revealed[t - 3]
            if c > 0:
                out.append((t, c * (0.3 if (m >> t) & 1 else 1.0)))
        return out or [(self.crop[p], 1.0)]

    def _crop_ev(self, p, w, strict, avail):
        """Projected Grower margin of the crop on p if it now holds w water, with the Keeper
        playing a belief-guided plan (see _plan); strict: level w is known not to be the Thirst."""
        t = self.crop[p]
        T = tuple((v, x) for v, x in self._belief(p) if v > w or (v == w and not strict))
        if not T:
            T = ((t, 1.0),)
        val, steps = _plan(t, w, T)
        if steps > avail:
            f = avail / steps
            val = f * val - 2.0 * (1.0 - f)
        return 0.8 * val + 0.2 * (-0.35 * t)

    def _proj(self):
        """Projected margin (Grower minus Keeper) for the rest of the current half."""
        L = len(self.khand) + sum(self.wdeck)
        crop, water = self.crop, self.water
        plots = [p for p in range(4) if crop[p] >= 0]
        avail = 0.7 * L / (len(plots) or 1)
        ev = 0.0
        if self.role == GROWER:
            ripe = [p for p in plots if water[p] == crop[p]]
            best = max(ripe, key=lambda p: crop[p]) if ripe else -1
            if self.final:
                return sum(crop[p] if p == best else -2.0 for p in plots)
            for p in plots:
                t = crop[p]
                if p == best:
                    ev += 0.95 * t
                elif t == water[p]:
                    ev += 0.25 * t - 0.7 * t
                else:
                    ev += self._crop_ev(p, water[p], True, avail)
        else:
            # Keeper's release guided by what he can know about each crop
            # with an empty plot he can dump safely; otherwise he must feed some crop
            bestv, bc, bp = (0.3 if len(plots) < 4 else -99.0), 0, -1
            for c in set(self.khand):
                for p in plots:
                    w = water[p]
                    num = den = 0.0
                    for t, wt in self._belief(p):
                        den += wt
                        if t < w + c:
                            num += wt * t
                        elif t == w + c:
                            num -= 0.9 * wt * t
                    v = num / den
                    if v > bestv:
                        bestv, bc, bp = v, c, p
            avail = 0.7 * (L - 1) / (len(plots) or 1)
            for p in plots:
                t = crop[p]
                gap = t - water[p]
                base = (0.9 * t if gap == 0 else self._crop_ev(p, water[p], False, avail))
                if p == bp:
                    if bc > gap:
                        out = -t
                    elif bc == gap:
                        out = 0.9 * t
                    else:
                        out = self._crop_ev(p, water[p] + bc, True, avail)
                    ev += 0.85 * out + 0.15 * base
                else:
                    ev += base
        tf = L / 20.0 if L < 20 else 1.0
        ev += tf * (0.5 * self.ditch - 0.8 * self.surveys)
        return ev

    def heuristic(self, player):
        d = self.score[player] - self.score[1 - player]
        if self.done:
            return float(d)
        pr = self._proj()
        return d + (pr if player == self.grower() else -pr)

    # ----- presentation -----
    def _action_str(self, player, a):
        if a < A_HARV:
            t, p = a // 4 + 3, a % 4
            return f"Plant your Thirst {t} crop on plot {PL[p]} (holds {self.water[p]} water, gap {t - self.water[p]})"
        if a < A_DITCH:
            p = a - A_HARV
            return f"Harvest plot {PL[p]} (water {self.water[p]} = Thirst; score {self.water[p]})"
        if a < A_COMP:
            s, d = DITCHES[a - A_DITCH]
            c = self.stacks[s][-1] if self.stacks[s] else "?"
            return (f"Ditch: move the top card ({c}) of plot {PL[s]} onto plot {PL[d]} "
                    f"(costs 1 of {self.ditch} Ditch tokens)")
        if a < A_PASS:
            return f"Compost your Thirst {a - A_COMP + 3} crop (reveal, discard, draw)"
        if a == A_PASS:
            return "Pass"
        if a < A_SURV:
            v, p = (a - A_REL) // 4 + 1, (a - A_REL) % 4
            crop = "face-down crop" if self.crop[p] >= 0 else "no crop"
            return f"Release your {v} onto plot {PL[p]} ({crop}; water {self.water[p]} -> {self.water[p] + v})"
        p = a - A_SURV
        return f"Survey plot {PL[p]} (secretly see its crop's Thirst; {self.surveys} Survey tokens left)"

    def status_text(self, player):
        if self.done:
            return f"Game over. Scores: Player 0 {self.score[0]}, Player 1 {self.score[1]}."
        k, g = self.keeper(), self.grower()
        me = "Keeper" if player == k else "Grower"
        lines = [f"Half {self.half + 1} of 2. You are Player {player}, the {me} this half "
                 f"(Player 0 is Keeper in half 1, Grower in half 2)."]
        if self.deal:
            lines.append("Cards are being dealt.")
        else:
            who = "Grower" if self.role == GROWER else "Keeper"
            fin = " (the Grower's final turn of this half)" if self.final else ""
            lines.append(f"Turn {self.turn + 1} of this half: the {who} (Player {g if self.role == GROWER else k}) "
                         f"to move{fin}.")
        lines.append("Plots (water stack bottom -> top):")
        for p in range(4):
            st = ",".join(str(c) for c in self.stacks[p]) or "-"
            if self.crop[p] < 0:
                c = "no crop"
            elif player == g:
                c = f"your face-down crop, Thirst {self.crop[p]} (gap {self.crop[p] - self.water[p]})"
            else:
                c = "face-down crop"
            lines.append(f"  {PL[p]}: water {self.water[p]} [{st}]; {c}")
        if player == k:
            lines.append("Your water hand: " + (", ".join(str(v) for v in sorted(self.khand)) or "empty"))
            lines.append(f"Grower's hand: {len(self.ghand)} crops.")
        else:
            lines.append("Your crop hand (Thirst): " + (", ".join(str(t) for t in sorted(self.ghand)) or "empty"))
            lines.append(f"Keeper's hand: {len(self.khand)} water cards.")
        lines.append(f"Water deck: {sum(self.wdeck)} cards. Crop deck: {sum(self.cdeck)} cards. "
                     f"Ditch tokens (Grower): {self.ditch}. Survey tokens (Keeper): {self.surveys}.")
        lines.append(f"Scores (both halves): you {self.score[player]}, opponent {self.score[1 - player]}.")
        return "\n".join(lines)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        if self.done:
            return self.clone()
        acts = self.history_actions()
        if player == self.grower():
            # redraw the Keeper's hand from the unseen water of this half
            if not self.khand:
                return self.replay(acts)
            pool = []
            for i in range(3):
                pool += [i] * (self.wdeck[i] + self.khand.count(i + 1))
            new = rng.sample(pool, len(self.khand))
            for hi, a in zip(self.khand_hi, new):
                acts[hi] = a
            return self.replay(acts)
        # Keeper: reassign unsurveyed planted crops and the Grower's hand
        cnt = list(self.cdeck)
        for t in self.ghand:
            cnt[t - 3] += 1
        hidden = [p for p in range(4) if self.crop[p] >= 0 and not self.surv[p]]
        for p in hidden:
            cnt[self.crop[p] - 3] += 1
        hidden.sort(key=lambda p: -self.maxw[p])
        for p in hidden:
            lo = max(3, self.maxw[p])
            m = self.passed[p]
            opts, wts = [], []
            for t in range(lo, 10):
                c = cnt[t - 3]
                if c:
                    opts.append(t)
                    wts.append(c * (0.3 if (m >> t) & 1 else 1.0))
            t = rng.choices(opts, wts)[0]
            cnt[t - 3] -= 1
            acts[self.c_draw[p]] = t - 3
            acts[self.c_plant[p]] = (t - 3) * 4 + p
        if self.ghand:
            pool = []
            for i in range(7):
                pool += [i] * cnt[i]
            new = rng.sample(pool, len(self.ghand))
            for hi, a in zip(self.ghand_hi, new):
                acts[hi] = a
        return self.replay(acts)


class BrimfulGame(SCGame):
    SHORT_NAME = "brimful"
    LONG_NAME = "Brimful"
    NUM_DISTINCT_ACTIONS = 62
    MAX_CHANCE_OUTCOMES = 7
    MAX_GAME_LENGTH = 134
    STATE_CLS = BrimfulState
    RULES = (Path(__file__).parent / "rules" / "brimful.md").read_text(encoding="utf-8")
