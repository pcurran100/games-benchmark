"""Homing Season (design cand_30).

28 pigeon cards, card id c = breed*7 + (value-1); breeds Rock, Tumbler, Fantail,
Pouter; values 1-7.  Three crossings A, B, C.  Six seasons of 8 turns.  Design "P1"
is Player 0 (starts seasons 1, 3, 5); design "P2" is Player 1 (starts 2, 4, 6); see
Revision v2 below (the original design had 1, 3, 6 and 2, 4, 5).

Action ids (players):
  0        Forage (draw a secret Wild card)
  1        Rest
  2-4      Lure at crossing A/B/C (then pick the pigeon to place)
  5-10     start a Fly: 5 + crossing*2 + attr, attr 0 = breed, 1 = value
  11-38    card 0-27: pigeon to place (after Lure) or pigeon to add (during a Fly)
  39       Land the flight
Chance outcomes: card id 0-27, uniform over the cards not yet drawn.  Setup deals
item by item: 5 cards to Player 0 (seen by P0), 6 to Player 1 (seen by P1; v2), then
goals for A, B, C (public).  Later chance nodes: refills of empty crossings at the
start of each season (public) and Forage draws (seen only by the forager).  The
Wild deck is drawn lazily, so its order is never fixed in advance.

Interpretation choices
  * 28 - 11 - 3 = 14 Wild cards at the start (v1: 28 - 10 - 3 = 15; the design text
    says 13; arithmetic wins).
  * Fly is factored: crossing+attribute, then one decision per added pigeon, then an
    explicit Land (legal once at least one pigeon was added).  Nothing is applied
    automatically, because a forced Land would reveal that the flyer had no further
    matching card.  Hard bound: 48 turns x (1 + 6 adds + Land) = 384 decisions.
  * Lure is legal at a crossing that is empty or holds a non-fresh goal, if the loft
    is not empty.  Flying a crossing empties it and clears its fresh marker.
  * Homing: at the start of season s >= 3, each player's season s-2 Away pile returns
    to their loft.  The owner is told which pigeons came home (they are now in the
    loft); the opponent is only told how many.  Which pigeons they are is in the log
    (the earlier flight), never in status_text.  Away piles show sizes only.
  * Roost: at the end of each season every crossing holding a goal gains +2 bonus,
    then all fresh markers are removed.
  * Tie-break at the end: higher loft total value, else draw.
  * Determinization: the cards the resampler has never seen are randomly relabelled
    among themselves in the hidden chance outcomes (opponent deal and Forage draws),
    then the history is replayed.  Every player action names only public cards, and
    loft sizes are preserved, so all actions stay legal.  Negative evidence (passes)
    is not used to weight samples.
No rule adjustments were made in v1.

Revision v2 (15 Dec 2026)
  One seat-balance revision targeting filter (c) (Player 0 scored 0.66 [0.55, 0.76] in
  gmcts:200 self-play).  Two parts, nothing else changed:
  1. Season start order: Player 0 now starts seasons 1, 3 and 5 and Player 1 starts
     seasons 2, 4 and 6 (was 1, 3, 6 and 2, 4, 5).  Equivalently, the player who takes
     the last turn of a season takes the first turn of the next one.
  2. Second-player compensation: Player 1 is dealt 6 starting cards instead of 5
     (HAND = (5, 6)), so the Wild deck starts with 14 cards.  The extra card is worth
     one free Forage, i.e. one turn of tempo, against Player 0's first move.
  Why: instrumented self-play showed that Player 0's edge comes from first access to
  crossings.  Each season's starter gets first pick of the crossings just boosted by
  the Roost, the refills and the pigeons that just came home, worth about 10-17 net
  points on turn 1, most of all when the starter also took the previous season's
  last turn (a double turn across the Roost).  Under the old order Player 0 started
  the valuable seasons 3 (season-1 flights come home) and 6 (final, nothing returns)
  with double turns, while Player 1's season-5 start followed Player 0's last turn of
  season 4 and was worth almost nothing (net -2 points).  With strict alternation
  every season start is a double turn for its starter and the late starts are shared
  (Player 0 season 5, Player 1 season 6).  In gmcts:100 self-play this cut Player 0's
  mean margin from +13.4 to about +2.5 points (seat-0 score 0.70 -> 0.55).  What is
  left is the first move of the game: Player 0 flies first at the three opening goals
  and nets about +7-8 points in season 1 under every start order tried.  At gmcts:200
  the order change alone left Player 0 at 0.62 (60 games; order 1,4,6 / 2,3,5 gave
  0.61), and a 6-point komi did not move the win rate (0.63), because the edge is
  tempo (who reaches a crossing first) rather than points.  A tempo compensation does
  move it: with both parts Player 0 scored 0.57 [0.44, 0.68] (60 games, mean margin
  +3.5 points).  Player 0 keeps the first turn of the game and now also has the last.
"""

from __future__ import annotations

from pathlib import Path

import pyspiel

from scbench.games.base import SCGame, SCState

BREEDS = ["Rock", "Tumbler", "Fantail", "Pouter"]
N_CARDS = 28
XN = "ABC"
SEASONS = 6
TURNS_PER_SEASON = 8
TOTAL_TURNS = SEASONS * TURNS_PER_SEASON
STARTER = {1: 0, 2: 1, 3: 0, 4: 1, 5: 0, 6: 1}  # v2: strict alternation (was 5: 1, 6: 0)
HAND = (5, 6)               # v2: starting loft sizes (was 5 and 5)
N_DEAL = HAND[0] + HAND[1]
FORAGE, REST, LURE0, FLY0, CARD0, LAND = 0, 1, 2, 5, 11, 39
N_SETUP = N_DEAL + 3
CHANCE = pyspiel.PlayerId.CHANCE
TERMINAL = pyspiel.PlayerId.TERMINAL


def cbreed(c):
    return c // 7


def cval(c):
    return c % 7 + 1


def cname(c):
    return f"{BREEDS[c // 7]} {c % 7 + 1}"


def names(cards):
    return ", ".join(cname(c) for c in cards) if cards else "none"


class HomingState(SCState):
    def _setup(self):
        self.loft = [[], []]
        self.goal = [-1, -1, -1]
        self.bonus = [0, 0, 0]
        self.fresh = [False, False, False]
        self.away = [[[] for _ in range(SEASONS + 1)] for _ in range(2)]  # index by season 1..6
        self.score = [0, 0]
        self.undrawn = set(range(N_CARDS))
        self.knows = [set(), set()]
        self.deal_step = 0
        self.season = 1
        self.tin = 0                # turns completed in this season
        self.phase = 0              # 0 main, 1 lure pick, 2 fly adds
        self.sel = -1               # crossing selected
        self.attr = -1              # 0 breed, 1 value
        self.added = []
        self.forage_for = -1
        self.refill = []
        self.done = False

    # ----- structure -----
    def _cur_player(self):
        if self.deal_step < N_SETUP:
            return CHANCE
        if self.done:
            return TERMINAL
        if self.forage_for >= 0 or self.refill:
            return CHANCE
        return STARTER[self.season] ^ (self.tin & 1)

    def _matches(self, p, c, attr):
        g = self.goal[c]
        if attr == 0:
            b = g // 7
            return [x for x in self.loft[p] if x // 7 == b]
        v = g % 7
        return [x for x in self.loft[p] if x % 7 == v]

    def _legal(self, player):
        if self.phase == 1:
            return [CARD0 + x for x in self.loft[player]]
        if self.phase == 2:
            acts = [CARD0 + x for x in self._matches(player, self.sel, self.attr)]
            if self.added:
                acts.append(LAND)
            return acts
        loft = self.loft[player]
        acts = []
        if self.undrawn and len(loft) <= 7:
            acts.append(FORAGE)
        acts.append(REST)
        if loft:
            for c in range(3):
                if not self.fresh[c]:
                    acts.append(LURE0 + c)
        for c in range(3):
            g = self.goal[c]
            if g < 0:
                continue
            b, v = g // 7, g % 7
            if any(x // 7 == b for x in loft):
                acts.append(FLY0 + 2 * c)
            if any(x % 7 == v for x in loft):
                acts.append(FLY0 + 2 * c + 1)
        return acts

    def _chance(self):
        rem = sorted(self.undrawn)
        p = 1.0 / len(rem)
        return [(c, p) for c in rem]

    def _visible(self, actor, action):
        if actor >= 0:
            return (True, True)
        if self.deal_step < N_SETUP:
            if self.deal_step < N_DEAL:
                o = 0 if self.deal_step < HAND[0] else 1
                return (o == 0, o == 1)
            return (True, True)
        if self.forage_for >= 0:
            return (self.forage_for == 0, self.forage_for == 1)
        return (True, True)

    # ----- dynamics -----
    def _turn_label(self):
        return f"S{self.season}T{self.tin + 1}"

    def _begin_season(self):
        s = self.season
        self.tin = 0
        self.emit(None, f"--- Season {s} begins; Player {STARTER[s]} starts. ---")
        if s >= 3:
            for p in (0, 1):
                back = self.away[p][s - 2]
                if not back:
                    continue
                self.loft[p] = sorted(self.loft[p] + back)
                self.away[p][s - 2] = []
                self.emit(p, f"Homing: your {len(back)} pigeon(s) flown in season {s - 2} come home to your "
                             f"loft: {names(back)}.")
                self.emit(1 - p, f"Homing: Player {p}'s {len(back)} pigeon(s) flown in season {s - 2} come "
                                 f"home to their loft.")
        if self.undrawn:
            self.refill = [c for c in range(3) if self.goal[c] < 0]

    def _end_turn(self):
        self.phase = 0
        self.sel = -1
        self.attr = -1
        self.added = []
        self.tin += 1
        if self.tin < TURNS_PER_SEASON:
            return
        rs = []
        for c in range(3):
            if self.goal[c] >= 0:
                self.bonus[c] += 2
                rs.append(f"{XN[c]} {self.bonus[c]}")
        self.fresh = [False, False, False]
        self.emit(None, f"Roost (end of season {self.season}): crossings holding a goal gain +2 bonus"
                        f" ({'; '.join(rs) if rs else 'none'}). Fresh markers removed.")
        self.season += 1
        if self.season > SEASONS:
            self.done = True
            lv = [sum(cval(x) for x in self.loft[p]) for p in (0, 1)]
            msg = f"Game over. Final scores: Player 0 {self.score[0]}, Player 1 {self.score[1]}."
            if self.score[0] == self.score[1]:
                msg += f" Tied; loft totals: Player 0 {lv[0]}, Player 1 {lv[1]}."
            self.emit(None, msg)
            return
        self._begin_season()

    def _do(self, actor, a):
        if actor == CHANCE:
            self.undrawn.discard(a)
            if self.deal_step < N_SETUP:
                k = self.deal_step
                if k < N_DEAL:
                    o = 0 if k < HAND[0] else 1
                    self.loft[o].append(a)
                    self.loft[o].sort()
                    self.knows[o].add(a)
                    self.emit(o, f"Setup: you are dealt {cname(a)}.")
                else:
                    c = k - N_DEAL
                    self.goal[c] = a
                    self.knows[0].add(a)
                    self.knows[1].add(a)
                    self.emit(None, f"Setup: crossing {XN[c]} gets goal {cname(a)} (bonus 0).")
                self.deal_step += 1
                if self.deal_step == N_SETUP:
                    self._begin_season()
                return
            if self.forage_for >= 0:
                p = self.forage_for
                self.forage_for = -1
                self.loft[p].append(a)
                self.loft[p].sort()
                self.knows[p].add(a)
                self.emit(p, f"You forage {cname(a)} (secret).")
                self._end_turn()
                return
            c = self.refill.pop(0)
            self.goal[c] = a
            self.fresh[c] = False
            self.knows[0].add(a)
            self.knows[1].add(a)
            self.emit(None, f"Refill: crossing {XN[c]} gets goal {cname(a)} (bonus {self.bonus[c]}).")
            if not self.undrawn:
                self.refill = []
            return

        lab = self._turn_label()
        if self.phase == 0:
            if a == FORAGE:
                self.emit(None, f"{lab}: Player {actor} forages a secret card from the Wild deck.")
                self.forage_for = actor
                return
            if a == REST:
                self.emit(None, f"{lab}: Player {actor} rests.")
                self._end_turn()
                return
            if a < FLY0:
                self.sel = a - LURE0
                self.phase = 1
                self.emit(None, f"{lab}: Player {actor} chooses to Lure at crossing {XN[self.sel]}.")
                return
            k = a - FLY0
            self.sel, self.attr = k // 2, k % 2
            self.phase = 2
            g = self.goal[self.sel]
            what = f"breed {BREEDS[g // 7]}" if self.attr == 0 else f"value {cval(g)}"
            self.emit(None, f"{lab}: Player {actor} starts a flight over crossing {XN[self.sel]} "
                            f"(goal {cname(g)}, bonus {self.bonus[self.sel]}) matching {what}.")
            return
        card = a - CARD0
        if self.phase == 1:
            c = self.sel
            self.loft[actor].remove(card)
            old = self.goal[c]
            self.goal[c] = card
            self.fresh[c] = True
            self.knows[0].add(card)
            self.knows[1].add(card)
            if old >= 0:
                self.loft[actor].append(old)
                self.loft[actor].sort()
                self.emit(None, f"{lab}: Player {actor} lures at crossing {XN[c]}: places {cname(card)} as the "
                                f"fresh goal and takes the old goal {cname(old)} into their loft.")
            else:
                self.emit(None, f"{lab}: Player {actor} lures at empty crossing {XN[c]}: places {cname(card)} "
                                f"as the fresh goal.")
            self._end_turn()
            return
        # phase 2
        if a == LAND:
            c = self.sel
            g = self.goal[c]
            flock = [g] + self.added
            pts = sum(cval(x) for x in flock) + self.bonus[c]
            self.score[actor] += pts
            self.away[actor][self.season] = self.away[actor][self.season] + flock
            back = f"comes home at the start of season {self.season + 2}" if self.season + 2 <= SEASONS \
                else "never comes home"
            self.emit(None, f"{lab}: Player {actor} lands the flight over {XN[c]}: {names(flock)} "
                            f"(bonus {self.bonus[c]}) scores {pts}. These pigeons go face-down to Player "
                            f"{actor}'s season-{self.season} Away pile, which {back}.")
            self.goal[c] = -1
            self.bonus[c] = 0
            self.fresh[c] = False
            self._end_turn()
            return
        self.loft[actor].remove(card)
        self.added.append(card)
        self.knows[0].add(card)
        self.knows[1].add(card)
        self.emit(None, f"{lab}: Player {actor} adds {cname(card)} to the flight.")

    # ----- scoring -----
    def _returns(self):
        s = self.score
        if s[0] == s[1]:
            lv = [sum(cval(x) for x in self.loft[p]) for p in (0, 1)]
            if lv[0] == lv[1]:
                return [0.0, 0.0]
            return [1.0, -1.0] if lv[0] > lv[1] else [-1.0, 1.0]
        return [1.0, -1.0] if s[0] > s[1] else [-1.0, 1.0]

    def _best_fly(self, p):
        best = 0
        loft = self.loft[p]
        for c in range(3):
            g = self.goal[c]
            if g < 0:
                continue
            b, v = g // 7, g % 7
            sb = sum(x % 7 + 1 for x in loft if x // 7 == b)
            nv = sum(1 for x in loft if x % 7 == v)
            base = v + 1 + self.bonus[c]
            m = max(sb, nv * (v + 1))
            if m and base + m > best:
                best = base + m
        return best

    def heuristic(self, player):
        opp = 1 - player
        lv = [sum(x % 7 + 1 for x in self.loft[p]) for p in (0, 1)]
        if self.done:
            return float(self.score[player] - self.score[opp]) + 0.01 * (lv[player] - lv[opp])
        turns_done = (self.season - 1) * TURNS_PER_SEASON + self.tin
        left = TOTAL_TURNS - turns_done
        alpha = 0.45 * min(1.0, left / 12.0)
        sc = list(self.score)
        if self.phase == 2:
            mover = STARTER[self.season] ^ (self.tin & 1)
            g = self.goal[self.sel]
            sc[mover] += cval(g) + self.bonus[self.sel] + sum(cval(x) for x in self.added)
        ret = [0, 0]
        for p in (0, 1):
            for s in range(max(1, self.season - 1), min(SEASONS - 2, self.season) + 1):
                if s + 2 > self.season:
                    ret[p] += sum(x % 7 + 1 for x in self.away[p][s])
        bf = [self._best_fly(0), self._best_fly(1)]
        return float(sc[player] - sc[opp]) + alpha * (lv[player] - lv[opp]) \
            + 0.6 * alpha * (ret[player] - ret[opp]) + 0.2 * (bf[player] - bf[opp]) * min(1.0, left / 4.0)

    # ----- presentation -----
    def _action_str(self, player, a):
        if a == FORAGE:
            return "Forage: draw a secret card from the Wild deck"
        if a == REST:
            return "Rest (do nothing)"
        if LURE0 <= a < FLY0:
            c = a - LURE0
            g = self.goal[c]
            what = f"goal {cname(g)}" if g >= 0 else "empty"
            return f"Lure at crossing {XN[c]} ({what}, bonus {self.bonus[c]}); then choose the pigeon to place"
        if FLY0 <= a < CARD0:
            k = a - FLY0
            c, at = k // 2, k % 2
            g = self.goal[c]
            if g < 0:
                return f"Fly crossing {XN[c]} matching {'breed' if at == 0 else 'value'}"
            what = f"breed {BREEDS[g // 7]}" if at == 0 else f"value {cval(g)}"
            return f"Fly crossing {XN[c]} (goal {cname(g)}, bonus {self.bonus[c]}) matching {what}"
        if a == LAND:
            if self.phase == 2 and self.sel >= 0 and self.goal[self.sel] >= 0:
                pts = cval(self.goal[self.sel]) + self.bonus[self.sel] + sum(cval(x) for x in self.added)
                return f"Land the flight now (scores {pts})"
            return "Land the flight"
        card = a - CARD0
        if self.phase == 1 and self.sel >= 0:
            return f"Place {cname(card)} as the new goal at crossing {XN[self.sel]}"
        return f"Add {cname(card)} to the flight"

    def status_text(self, player):
        if self.deal_step < N_SETUP:
            return "Setup in progress."
        opp = 1 - player
        L = [f"You are Player {player}."]
        if self.done:
            L.append(f"Game over. Scores: you {self.score[player]}, opponent {self.score[opp]}.")
        else:
            mover = STARTER[self.season] ^ (self.tin & 1)
            L.append(f"Season {self.season} of {SEASONS}, turn {self.tin + 1} of {TURNS_PER_SEASON} "
                     f"(Player {STARTER[self.season]} started this season). Player {mover} to act.")
            L.append(f"Scores: you {self.score[player]}, opponent {self.score[opp]}.")
        L.append("Crossings:")
        for c in range(3):
            g = self.goal[c]
            if g >= 0:
                fr = " [fresh: cannot be Lured this season]" if self.fresh[c] else ""
                L.append(f"  {XN[c]}: goal {cname(g)}, bonus {self.bonus[c]}{fr}")
            else:
                L.append(f"  {XN[c]}: empty, bonus {self.bonus[c]}")
        L.append(f"Your loft ({len(self.loft[player])}): {names(self.loft[player])}")
        L.append(f"Opponent loft: {len(self.loft[opp])} cards (contents hidden).")
        for who, p in (("Your", player), ("Opponent's", opp)):
            piles = []
            for s in range(1, SEASONS + 1):
                n = len(self.away[p][s])
                if n:
                    when = f"home at start of season {s + 2}" if s + 2 <= SEASONS else "never returns"
                    piles.append(f"season {s}: {n} face-down ({when})")
            L.append(f"{who} Away piles: {'; '.join(piles) if piles else 'none'}")
        L.append(f"Wild deck: {len(self.undrawn)} cards.")
        if self.phase == 1:
            L.append(f"Current step: choose the pigeon to place as the new goal at crossing {XN[self.sel]}.")
        elif self.phase == 2:
            g = self.goal[self.sel]
            what = f"breed {BREEDS[g // 7]}" if self.attr == 0 else f"value {cval(g)}"
            pts = cval(g) + self.bonus[self.sel] + sum(cval(x) for x in self.added)
            L.append(f"Current step: flight over crossing {XN[self.sel]} matching {what}; added so far: "
                     f"{names(self.added)}; landing now scores {pts}.")
        elif not self.done:
            L.append("Current step: choose an action (Forage, Rest, Lure or Fly).")
        return "\n".join(L)

    # ----- determinization -----
    def _fast_resample(self, player, rng):
        known = self.knows[player]
        unseen = [c for c in range(N_CARDS) if c not in known]
        if not unseen:
            return self.replay(self.history_actions())
        perm = unseen[:]
        rng.shuffle(perm)
        mapping = dict(zip(unseen, perm))
        acts = []
        for actor, a, vis in self._hist:
            if actor == CHANCE and not vis[player]:
                a = mapping.get(a, a)
            acts.append(a)
        return self.replay(acts)


class HomingGame(SCGame):
    SHORT_NAME = "homing_season"
    LONG_NAME = "Homing Season"
    NUM_DISTINCT_ACTIONS = 40
    MAX_CHANCE_OUTCOMES = N_CARDS
    MAX_GAME_LENGTH = TOTAL_TURNS * 8
    STATE_CLS = HomingState
    RULES = (Path(__file__).parent / "rules" / "homing_season.md").read_text(encoding="utf-8")
