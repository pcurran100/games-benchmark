# Floodbell

## Pitch (2 sentences)
A tide floods a narrowing bell tower floor by floor while each player hauls secretly valued relics upward and sends a Ringer to seize the opponent's relics or guard their own. Each phase is shorter, the tower is narrower and the relics at stake are richer, so the opponent habits you spotted in the early phases (and early games) pay off more and more as the water rises.

## Components
- A tower with floors 1–6 and the Belfry (floor 7). Floor *f* holds at most 7−*f* relics in total (6, 5, 4, 3, 2, 1). The Belfry holds 3 relics per player.
- Per player: 7 relics with public back-letters (North A1–A7, South B1–B7). Their hidden values are 0, 0, 1, 2, 3, 4, 5. A 0 is a **Snare**.
- Per player: one Ringer pawn and one Bell token.
- A tide marker.

## Rules
**Setup.** Each player secretly gives values to their letters in order (letter 1, then 2, and so on), choosing each time from their remaining values. Relics start face-down:
- letters 1–3 on floor 1;
- letters 4–5 on floor 2;
- letters 6–7 on floor 3.

Both Ringers start on floor 2.

**Phases.** There are six phases. Each player takes this many turns in each phase: 6, 6, 5, 4, 3, 2. North starts the odd phases and South starts the even phases. Players alternate turns.

When a phase ends, the tide rises to the floor with that phase's number:
- every relic on that floor is revealed and removed (drowned);
- any Ringer there moves to the lowest dry floor.

Drowned floors are closed to everything.

**Turn.** Take exactly one action:
1. **Climb:** move one of your relics up 1 floor.
2. **Haul:** move one of your relics up 2 floors. It may pass over a full floor. The relic is turned face-up permanently.
3. **Walk:** move your Ringer up or down 1 or 2 floors. It may enter the Belfry.
4. **Seize:** pick an opponent relic on your Ringer's floor. You cannot do this if the opponent's Ringer is on that floor. Reveal the relic:
   - If its value is 1 or more, it joins your hoard.
   - If it is a Snare, discard it. The opponent scores 2, and your Ringer drops to the lowest dry floor.
5. **Ring:** if your Ringer is in the Belfry and you still have your Bell, spend the Bell. The current phase ends immediately, and both players' remaining turns in it are lost.

A relic's destination must have room. Relics never move down. Ringers do not count toward capacity. Walk is always legal, so there is no passing.

**Observations.** Every action is public, including relic letters and floors. Values become public when a relic is hauled, seized or drowned, and at final scoring. Each player always knows their own values.

**Scoring.** After phase 6 ends, floors 1–6 are all drowned. Each player's score is:
- the values of their relics in the Belfry, plus
- their hoard, plus
- their Snare points.

Higher score wins. Ties go to South.

**Match ladder.** In game *k* of a match, each of phases 1 to *k*−1 loses one turn per player, to a minimum of 2.

**Bound.** Each player makes 7 setup decisions and at most 26 turns.

## Hidden information and chance
Each player privately knows their own value assignment. The opponent sees only lettered backs moving through the tower. Information leaks gradually:
- hauls deliberately expose a relic;
- seizes reveal the target (sometimes to the seizer's cost);
- each tide reveals everything left behind;
- the Belfry is revealed at scoring.

There are no chance nodes. The opponent's choices take the place of a deal: the value permutation is their strategic decision. This means full records after the game show exactly where each player put their 5, which relics they climbed first, and where their Snares were. Those are the habits the learning track depends on.

## Why it is strategically deep
- **Three-way tension each turn.** You must split tempo between advancing relics, raiding with your Ringer, and guarding with your Ringer. One Ringer can guard only one floor, so some of your relics are always exposed.
- **The funnel.** Capacities 3/2/1 on floors 4–6 make the upper tower a traffic problem. A Snare parked on floor 6 blocks the opponent. They can haul past it (and expose that relic), seize it (and lose 2 points plus Ringer tempo), or reroute.
- **Escalation.** Phase lengths shrink (6→2). Floors flood from the bottom. Relics still in play late are the ones the owner chose to save, so they are worth more. A Snare's sweep becomes cheaper later, but losing a turn costs more. Early inference becomes late leverage.
- **Ringing.** The Ring forfeits turns for both sides. Its value depends on whose relics are stranded right below the tide line.
- **Reading the opponent.** Inference about values runs entirely through the opponent's choices (which letter climbs, which gets guarded). That gives real bluffing value without any betting.

## Competing plans and room for creativity
1. **Belfry Sprint.** Climb three relics early, park your Ringer in the Belfry as a guard, and Ring to strand the opponent.
2. **Raider.** Walk your Ringer down into the congested middle floors and seize unguarded relics. Accept that some of your own relics will drown.
3. **Funnel Lock.** Put a Snare (or a bluffed real relic) on floor 6 or 5 to choke the opponent's ascent, then win on tempo.
4. **Exposed Tempo.** Haul repeatedly. You give up secrecy for speed and bet that the opponent's Ringer cannot reach the exposed relics.

**Typical open positions.**
- *Phase 2, the opponent's Ringer is in the Belfry.* Climbing your 4 to floor 4 and walking your Ringer down to raid floor 3 are about equal. Hauling a Snare to floor 5 as a fake treasure is a viable third option.
- *Phase 4, two of your relics are on floor 4 and the opponent's Ringer sits on floor 5.* Either relic could climb, and the choice signals value. Seizing on floor 5 is impossible (it is guarded), so you can climb the low relic as bait or walk your Ringer to shadow theirs.

**Deviations a strong player makes.**
- "Guard your best relic" fails when guarding reveals which relic is best.
- "Never haul your 5" fails when the opponent's Ringer is three floors away with only two phases left.

## What a strategy book would say
1. **Climb high values early.** Wrong when the opponent raids leaders. Then climbing a Snare first draws the raid.
2. **Keep your Ringer adjacent to your densest floor.** Wrong late in the game, when the Belfry needs guarding more than relics that will drown anyway.
3. **Don't seize unknown relics on floors that are about to flood.** Wrong when the opponent's revealed values show only high relics remain. The odds then favour the seize.
4. **Hold the Ring for phase 5 or 6.** Wrong when the opponent has three relics stranded one floor above the tide in phase 2.
5. **A Snare belongs on floor 6.** Wrong once the opponent has hauled past it, because it is then a wasted relic.
6. **Haul only to escape a flood.** Wrong when the opponent's Ringer is trapped below a guard and cannot reach the exposed relic.
7. **Count revealed values: the posterior is exact.** Wrong against biased opponents, whose climb order shifts the true odds far from uniform.

## Exploitable opponent styles
1. **Treasurer (climbs 5/4 first).**
   - *In records:* the first relics to reach floor 5 or above are revealed as 4–5 in most games.
   - *Exploit:* send your Ringer after the leading climber and never fear a Snare there.
   - *Gain:* about 5–8 points (roughly +35% win rate).
2. **Snare Sitter (never moves 0s).**
   - *In records:* relics still on floor 1 drown as 0s.
   - *Exploit:* any relic that has climbed is real, so raid freely. Leave stationary relics alone.
   - *Gain:* avoids about 4 points of Snare loss and gives more confident seizes.
3. **Belfry Warden (Ringer stays home once a relic arrives).**
   - *In records:* the Ringer sits in the Belfry from phase 2 or 3 onward.
   - *Exploit:* floors 3–5 are permanently unguarded, so raid there. Its Ring timing is also predictable.
   - *Gain:* about 4–6 points.
4. **Hasty Ringer (rings when ahead or as soon as possible).**
   - *In records:* the Bell is spent in phase 2–3 whenever the Ringer reaches the Belfry.
   - *Exploit:* pre-advance your relics above the next tide line before its Ringer arrives, and walk your Ringer to block its route.
   - *Gain:* the wasted Ring costs it about 3 turns.
5. **Panic Hauler (hauls everything when behind).**
   - *In records:* face-up hauls cluster after it loses a relic.
   - *Exploit:* take an early lead with one seize, then pick off the exposed relics.
   - *Gain:* about 5 points.
6. **Always-Snare chokepoint.**
   - *In records:* the floor-6 blocker is revealed as 0 every time.
   - *Exploit:* haul past it and never seize it.
   - *Gain:* about 2–3 points of tempo.

**Why balanced play resists a fixed counter.** A balanced player randomises climb order and Snare placement and mixes guarding. Every fixed counter can be turned against its user:
- "always raid the leader" walks into Snares;
- "never seize stationary relics" lets sitters survive;
- "always guard the Belfry" concedes the middle.

The match ladder rewards using what you learn early. Later games have fewer turns, so every mistake costs more.

## Seat balance
- Starts alternate by phase. North opens the game and also moves last, because phase lengths are even and the non-starter of phase 6 moves last.
- South gets the tiebreak as compensation.
- If self-play shows bias outside 45–55%, two knobs are available: give South an extra phase-1 turn, or start South's Ringer on floor 3.

## Why simple play loses
- **Random play** wastes turns walking, drowns relics and springs Snares.
- **First-legal play** climbs one relic and ignores the Ringer.
- **Greedy one-ply play** seizes whatever is in reach (eating Snares worth 2 to the opponent plus the sweep), never guards, and Rings the moment it is legal.

Strong play needs multi-turn planning of capacity, tide timing and belief. Value comes from accumulated seizes and arrivals over 6 phases, not from one reveal, so the Elo ladder should be wide.

## Closest existing games and how this differs
- **Survive: Escape from Atlantis.** Both have hidden values under pieces and a sinking board. Floodbell has a deterministic tide instead of random tile removal, a capacity funnel in a tower, a mobile guard/raid Ringer, chosen value assignment, voluntary reveal-for-speed hauls, and a phase-ending Ring.
- **Geister.** Both have bad pieces that punish the capturer. Floodbell has no grid capture by movement. Seizes are positional, blocked by a guard, and race a clock. Snares also act as blockers.
- **Stratego.** Seizing here is not a contest of ranks: values never fight each other.

## Determinization sampler
The opponent's unrevealed relics hold exactly the multiset of their values not yet revealed. Legality and observations never depend on hidden values (only reveals do), so the posterior under a uniform prior is uniform over permutations of that multiset onto the unrevealed letters. **Exact sampler:** shuffle and assign, in O(7). An optional opponent-model sampler can weight permutations by the climb-order likelihood under a learned habit; with at most 7! permutations, this is fully enumerable.

## Size estimate
- **Decisions:** 14 setup decisions plus up to 52 turns, about 60–66 per game (fewer if someone Rings).
- **Branching:** usually 8–18 options (up to 7 climbs, 7 hauls, 4 walks, up to 6 seizes, Ring).
- **Action ids:** 32 in total:
  - setup value 0–5: 6
  - climb letter: 7
  - haul letter: 7
  - walk ±1/±2: 4
  - seize letter: 7
  - ring: 1
- **Playout:** about 66 trivial steps, well under 2 ms in Python.

## Risks
- **Raid dominance.** Seizing may outvalue climbing. Tuning knobs: the Snare payout (2→3) and limiting seizes to once per phase.
- **Funnel deadlock.** Floor 6 might be held by mutual blockers. Hauling past a relic resolves this, so verify it in testing.
- **Ringer shadow-dancing.** Pure ping-pong is bounded by the fixed turn count, but the turns may still be dull. Check the open-position rate.
- **Similarity to Survive.** The differences are structural, but reviewers should confirm.
- **Last-move advantage for North.** Tune with the seat-balance knobs.

## Mechanics tags
Escalating phases; rising tide clock; hidden self-assigned values; capacity funnel; guard/raid pawn; reveal-for-speed; bait pieces; phase-ending trigger; opponent modelling; match ladder.
