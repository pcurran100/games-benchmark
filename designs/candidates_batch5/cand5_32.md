# Hutbook Season

## Pitch (2 sentences)
Two mountain guides send rope teams up shared routes of different lengths to grab summit flags and bring them down before storms. Each guide privately knows a different part of the season's weather, and the opponent's retreats, ropes and climbs give away the rest. A difficulty level grows the range, hides more of the weather and adds new threats, so the descent arithmetic learned at level 1 still decides games at level 4.

## Components
- **Mountain:** routes of length 3–7. Each route is a column of camps at heights 1 to length−1, with the summit at height = length. All climbers start in the hut at height 0. Between adjacent heights is a segment.
- **Summit flags:**

| Route length | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| First / second flag | 3/1 | 5/2 | 7/3 | 9/4 | 11/5 |

- **Weather cards:** Clear, Wind and Storm, laid as a face-down row of day slots.
- **Per player:** 2–3 climbers, rope tokens, and at level 3+ one client card naming a route.

## Rules
**Levels.**

| L | Routes | Climbers | Ropes | Days | Deck (C/W/S) | Slots you see | Extra |
|---|---|---|---|---|---|---|---|
| 1 | 3,4,5 | 2 | 3 | 10 | 5/3/2 | 5 | — |
| 2 | 3,4,5,6 | 3 | 4 | 12 | 5/4/3 | 4 | Barometer |
| 3 | 3,4,5,6 | 3 | 4 | 12 | 5/3/4 | 4 | +Clients |
| 4 | 3–7 | 3 | 5 | 14 | 5/5/4 | 3 | +Storms cut ropes |

**Setup.**
1. Shuffle the deck face-down into day slots 1..D.
2. Chance gives each player a private random set of slots to look at. The two sets never overlap; at level 1 together they cover every slot. Neither player knows which slots the other saw.
3. At level 3+, each player secretly draws a different route as their client.
4. Chance picks who starts day 1. The starting player then alternates each day.

**A day.** Six turns alternate, starter first, one action per turn. Then the day's card is revealed and its weather applies.

**Actions** (c is one of your climbers):
- **Start(c, r):** c moves from the hut to height 1 of route r.
- **Ascend(c):** c moves up 1. If both of the next two segments are fixed, it may move up 2 instead.
  - It may not end in a camp at height ≥2 that already holds any climber, unless the last segment climbed is fixed.
  - Summits hold any number of climbers.
- **Descend(c):** c moves down 2, never below height 0. Reaching 0 returns c to the hut.
- **Fix(c):** c must be at height ≥2. Spend a rope; the segment directly below c becomes fixed for both players.
- **Barometer** (level 2+): privately look at the earliest future slot you have not yet seen.
- **Wait.**

**Flags.**
- A climber reaching a summit takes the best flag still there. It takes nothing if its owner already holds or has banked a flag from that route.
- A carried flag is **banked** when its climber reaches height ≤1.

**Weather.**
- **Clear:** nothing happens.
- **Wind:** sweeps every climber at height ≥4.
- **Storm:** sweeps every climber at height ≥2. At level 4 it also removes all ropes on segments above height 2.
- A **swept** climber returns to the hut and its owner scores −1. Any flag it carried goes back to its summit.

**Observations.** All actions and revealed days are public. Barometer use is public, but what was seen is not. You see your own slots, your barometer results and your own client.

**End and scoring.**
- The game ends after day D's weather.
- Score = banked flags + 3 per banked flag on your client route − 1 per sweep.
- Higher score wins. Ties go to the player with fewer sweeps, then to the player who did not start day 1. Draws cannot happen.
- All hidden items are revealed in the game record.

## Hidden information and chance
- **Chance happens only at setup.** It shuffles the deck, deals the private slot sets and deals the clients. Weather hits both sides the same way: whoever is exposed is swept. Chance therefore decides who *knows* what, not who wins.
- **Each player starts with complementary partial knowledge.**
  - At level 1 the two sets together cover the whole season, so reading the opponent is enough to know everything.
  - At level 4 eight of 14 days are unseen by both players.
- **Knowledge comes out gradually**, through:
  - daily reveals;
  - public counting against the known deck;
  - barometer reads, which cost one tempo each;
  - inference from the opponent's actions. A retreat suggests a storm they have seen, a deep push suggests clear days, and a route preference suggests a client.

## Why it is strategically deep
- **Every action is the scarcest resource.** A player has 30–42 actions per season. A length-6 route costs about 9 actions: start, ascend, descend. About 8 of those are spent exposed above the storm line.
- **Descent timing has a fixed clock.** A climber at height h needs ⌈(h−1)/2⌉ Descends to be safe. A carrier must therefore leave the summit early enough to be at height ≤1 before an uncertain storm.
- **Being swept costs far more than one point.** The flag goes back to the summit, often for the opponent to take, so a lost first flag on route 6 is a 10–19 point swing.
- **Shared ropes cut both ways.** A rope speeds up your next ascent but also lets the opponent pass your blocking climbers.
- **Blocking is real but risky.** A climber sitting in an unfixed camp at height ≥2 shuts the route to enemy climbers below it, but it is exposed to every storm.
- **Players signal to each other.** Actions are public, so retreats leak forecasts. A strong player feints a retreat to clear a route or bluff caution, which costs real tempo.

## Competing plans and room for creativity
**Viable plans:**
1. **Big wall.** Rope the longest route early and race for its first flag (9 or 11 points). Needs a known clear window.
2. **Short-route harvest.** Route 3 is never hit by Wind and route 4 only at its summit. Cycle climbers quickly for 3–5 points each, taking second flags when beaten to firsts. This is robust under uncertainty.
3. **Parasite.** Spend few ropes and climb the opponent's ropes. Shadow their retreats, which are free forecasts, and scoop flags their swept carriers return.
4. **Blockade / client denial** (level 3+). Plug an unfixed camp on the route the opponent keeps favouring.
5. **Information-first.** Barometer twice early, then commit hard during a confirmed window.

**Typical open positions:**
- *Day 4, next day unseen, two storms left among five unseen days.* Three moves are close in value:
  - push a carrier one camp higher toward the summit of route 5;
  - spend a Barometer;
  - start a fresh climber on route 3.

  Fixing a rope on route 6 that the opponent's waiting climber will use first is clearly bad.
- *Opponent's lone climber sits at height 3 of route 6.* Two moves are close:
  - fix the segment below it to pass;
  - switch to route 5's free first flag.

**Deviations from principle:**
- Stay up through an unseen day when the opponent just pushed three climbers high.
- Deliberately leave a flag for the opponent to take when their carrier cannot get down before a storm you have seen.

## What a strategy book would say
1. **"Never end a day above height 1 on an unseen day if storms are at least a third of the unseen days."**
   - *Wrong when* the opponent has just committed deep. Their knowledge covers your blind spot, especially at level 1.
2. **"Leave the summit with enough descent margin to be at height ≤1 before any storm you have seen."**
   - *Wrong when* staying at the summit blocks nothing but the opponent's carrier is already doomed. Wait one action to retake the returned flag.
3. **"Fix ropes on the long route early."**
   - *Wrong when* the opponent has more climbers queued below. Your rope is their ladder and their way past your block.
4. **"Race for first flags."**
   - *Wrong when* the weather is uncertain. A safe second flag on route 3 or 4 beats a 40% chance at 9 points carried down through two unseen days.
5. **"Mirror the opponent's retreats."**
   - *Wrong against* strong players, who feint a retreat to clear camps. Check whether the "retreat" also unblocks one of their routes.
6. **"Use the Barometer early, when information is worth the most."**
   - *Wrong when* the opponent's actions already reveal the next day, or the deck count settles it (for example, all storms already revealed).
7. **"Spread climbers across routes."**
   - *Wrong when* two of your climbers can chain up one fixed route, two segments per action.

## Learnable structure and skill curve
**First-game mistakes and their cost:**
- **Summiting with no descent margin.** The carrier is swept and the flag is handed back, a swing of about 8–15 points.
- **Treating unseen days as safe.** The player never subtracts already-revealed storms from the deck, so they misjudge late-season risk in both directions.
- **Laying ropes the opponent climbs first.**
- **Ignoring opponent retreats.** At level 1 these give away all the missing weather.
- **Over-waiting.** Tempo is lost and the opponent takes the first flags.

**Lessons from 3–10 games:**
- the descent clock ⌈(h−1)/2⌉;
- the danger lines at heights 2 and 4;
- counting the deck;
- retreat-reading;
- that route 3 is immune to Wind;
- when ropes pay off;
- that a blocker must be withdrawn before unseen storms.

**Why lessons transfer.**
- Deals change only the order of the weather and who saw which days. Flag values and danger lines never change, and each level only adds routes, climbers and days to a fixed table.
- Every level-1 lesson stays valid at level 4.
- New lessons appear at higher levels:
  - Barometer economics (level 2);
  - inferring clients and bluffing about your own client (level 3);
  - rope erosion from storms, which makes ropes laid before storms poor investments (level 4).

**What a record shows.** Each action is one line, such as `D5 P2 Descend c1 R5 h4→h2`, followed by the weather line. The end reveals each player's seen slots and clients. A reader can line up "P2 retreated on day 7; P2 had seen day 8 = Storm" or "my carrier was swept on day 9 holding the 9-flag", and see who took it next. A record runs about 60–84 lines, roughly 1,100–1,600 tokens.

**Why the rules alone don't give the lessons away.** The rules state the mechanics but not:
- how large a sweep swing really is once the flag goes back to the summit;
- the actual storm risk in an unseen gap;
- how reliable a particular opponent's signals are;
- how quickly ropes hand tempo to the other side.

**How improvement is measured.**
- Normalized score margin per game against fixed MCTS opponents.
- Games needed to reach a 55% win rate at level L, then promotion to level L+1.
- With versus without carried records or notes.
- Tokens spent per game.

## Exploitable opponent styles
- **Skittish.** It descends every exposed climber whenever it knows the next day is a Storm, and climbs greedily otherwise.
  - *In records:* every one of its full retreats comes right before a storm.
  - *Exploit:* treat its retreats as your forecast and take over the routes it vacates. Expected gain is about +0.15 score.
- **Summit-greedy.** It never turns back within one camp of a free flag.
  - *In records:* its carriers are swept on days that were obviously risky.
  - *Exploit:* block it short of the summit, or simply wait below and retake the flags it loses.

## Seat balance
- The day-1 starter is chosen by chance and the starting player alternates every day. Day counts are even, so each player starts half the days.
- The last mover each day sees all moves before the weather resolves. Alternation shares this advantage equally.
- The tie-break goes to the player who did not start day 1, offsetting the first chance to take a flag.
- If self-play shows imbalance, the fallback is to give the second player an extra rope.

## Why simple play loses
- **Random play** is swept constantly, about −5 to −8 per game.
- **Greedy one-move lookahead** maximizes immediate height and flags. It summits without descent margin, ignores the weather until the reveal, and hands flags back.
- **First-legal-move play** keeps starting climber 1 on route 3 and never descends sensibly.

All three should score far below 35% against search, which plans exposure windows several days ahead.

## Closest existing games and how this differs
- **K2 (Rebel).** Climbing with weather and risk at altitude, but its weather is public and its core is a hand of movement cards and acclimatization. Here weather is split, private and inferred from the opponent; flags must be carried down; and ropes and camp blocking are shared.
- **Can't Stop.** Push-your-luck up columns, but risk there comes from dice each turn. Here risk comes from a fixed schedule partly known to each player, so it is a matter of deduction rather than gambling.
- **Silt & Stargazers** (this benchmark). Hidden hazard timing, but those hazards are field floods bought with surveys. Here the hidden schedule is complementary between the players, the board is spatial, and racing, ropes and blocking decide play.
- **Firn Line / Glacier March.** These hide *terrain*; this game hides *time*. There is no edge-claiming.

## Determinization sampler
Given player i's observations, sample in four steps:
1. **Weather.** Remove revealed days and the cards i has seen from the deck. Shuffle the rest uniformly into i's unknown slots. This is exact under a uniform prior.
2. **Opponent's seen set.** Draw k slots uniformly from the slots outside i's own set. At level 1 this means the complement minus one slot.
3. **Opponent's barometer reads.** Recompute them deterministically as "the earliest future slot not seen" at each read time. This is always consistent with the sampled set, so no rejection is needed.
4. **Opponent's client.** Draw uniformly from the routes other than i's client.

An MCTS can optionally reweight samples by how likely the opponent's retreats are under each one, using importance weights rather than rejection.

## Size estimate
- **Decisions:** 60 (L1), 72 (L2–3), 84 (L4).
- **Branching:** typically 6–14, at most 17 (three hut climbers × 5 routes + Barometer + Wait), at least 2 (Wait is always legal).
- **Action ids:** 15 Start + 3 Ascend + 3 Descend + 3 Fix + Barometer + Wait = 26.
- **Playout:** integer updates only, about 1–2 ms in Python.
- **Record:** about 1,100–1,600 tokens.

## Risks
- **Mutual waiting.** Both players may stall to avoid leaking information. Tempo scarcity and the first-flag race should discourage this; tuning should be monitored.
- **Swingy deep levels.** Level 4, with only 3 seen slots each, may make sweeps feel random. The fallback is 4 seen slots.
- **Blocking strength.** Blocking may be too strong or too weak. The tuning knob is whether a rope also allows passing on a +1 Ascend.
- **Last-mover advantage within a day** may need a 3–3 split where the starter's last action is mandatory, or an extra rope for the second player.
- **Dominant short-route harvest.** If it dominates, raise the route-6 and route-7 flag values.

## Mechanics tags
graded difficulty; split private forecasts; hidden schedule; inference from opponent actions; push-your-luck timing; route racing; shared infrastructure; blocking; deck counting; scouting with tempo cost; secret objectives
