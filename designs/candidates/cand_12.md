# Silt & Stargazers

## Pitch (2 sentences)
Two rival farming clans share a river plain whose eight fields have secret heights, and the river rises one notch every round, drowning exactly one field per night. Each clan starts out knowing a few field heights and can spend precious days at the observatory surveying more. Clans sow, time their harvests and read each other's moves to work out which ground is safe, and every flood shows a little more of the truth.

## Components
- 8 field spaces in a row (positions 1-8).
- 8 elevation tiles valued 1-8 (a hidden permutation, one per field).
- 3 farm tokens per player (6 in total).
- Growth cubes (one stack per farm, 0-3) and silt markers (a count per field).
- A round marker (rounds 1-7) and a start-player marker.

## Rules
**Setup.** Shuffle the elevation tiles face-down onto fields 1-8. Chance deals knowledge: 3 random fields are shown privately to P1, 3 of the remaining 5 are shown privately to P2, and nobody sees the last 2. Each player takes 3 farms. P1 starts round 1, and the start player alternates every round. P2 begins with 1 point (komi; tune by self-play).

**Turn structure.** There are 7 rounds. Each round has 4 actions in snake order: Start, Other, Other, Start. Then the round ends:
1. **Flood:** the field with elevation equal to the round number floods, and its tile is revealed. Any farm on it is destroyed and removed from the game permanently. A flooded field is unusable for the rest of the game.
2. **Silt:** the nearest unflooded field on each side of the flooded field gains 1 silt.
3. **Growth:** every surviving farm gains 1 growth, up to a maximum of 3.

**Actions** (one per action slot):
- **Sow(f):** put a farm from your supply on unflooded, empty field f. Each field holds at most one farm. The farm starts at growth 0.
- **Harvest(f):** remove your farm from f and score its growth plus all silt on f. The silt is taken off f, and the farm goes back to your supply so you can sow it again.
- **Survey(f):** privately look at the elevation of unflooded field f, which must be one you don't already know.
- **Pass.**

**Information.** All Sow, Harvest, Survey (including which field) and Pass actions are public. So are floods, the revealed tiles, growth and silt. Each player privately knows their dealt elevations and the results of their own surveys. Neither player knows which fields the other was dealt.

**Scoring and end.** After the round-7 flood, only the elevation-8 field is left. A farm on it scores its growth plus silt automatically. The higher total wins, and equal totals are a draw. The game always ends after exactly 7 rounds, which is 28 decisions.

## Hidden information and chance
- **Hidden from the opponent:** which 3 fields you were dealt, the elevations you know, and what your surveys found. The opponent sees which fields you surveyed, not what you learned.
- **What chance decides:** the elevation permutation and which fields each player gets to see.
- **Why chance mostly affects knowledge, not the outcome:**
  - Elevations come out one per round, in order, so hidden information unravels gradually and no single big reveal settles the game.
  - Growth is capped at 3, so a farm on a high field is not worth a fortune on its own. Its value is that it stays safe for repeated sow/harvest cycles, and action economy limits how many cycles anyone can run.
  - Getting dealt the 8 is therefore a modest edge. It can be matched by surveying, by inferring from your opponent's sowing, or by simply taking that field first.
  - Every elevation is known by the time it matters. The skill lies in using actions efficiently and reading the opponent.

## Why it is strategically deep
- **Tempo vs. points.** Each farm cycle costs 2 actions (sow and harvest) and pays at most 3 + silt. A greedy player who harvests at growth 1 wastes actions. Waiting risks permanently losing a token, and with only 3 farms that loss cripples you.
- **Information value.** A survey scores nothing now, but it shows which fields are safe for a long cycle. The two fields nobody was dealt are a shared race.
- **Silt.** Fields beside early floods pile up silt, which pays out on harvest. They are tempting, but they sit near low ground. Silt left behind after a farm drowns stays for the next claimant.
- **Denial.** Fields hold one farm each. Sowing a field you believe is high blocks your opponent from it, and sowing doubles as a statement about what you know.
- **Inference and bluff.** If your opponent sows field 3 at once and never surveys it, they probably know it is safe. You can follow them onto a neighbouring field, or survey to check. You can also sow a field you know is low as a feint and harvest it just before it floods. If your opponent copies you, they lose a token.
- **Order.** Snake order and the alternating start balance first-claim against last-look. Komi balances P1's 4th start.
- **No loops.** Water only rises, floods are irreversible, and growth is capped. That rules out ping-pong positions and stops greedy one-step play from keeping up.

## Closest existing game and how this differs
The closest is **Minesweeper-style deduction mixed with worker placement**. Among two-player board games, the nearest is probably *Cartographers*/*Lifeboats*-style hazard placement. They differ in several ways:
- Danger is a hidden permutation that is revealed in a fixed order: each round floods the next-lowest field, deterministically.
- The core decision is timing a harvest against a known clock whose identity is hidden, not bidding, bluff-calling or combat.
- There is no wagering, no calling, no simultaneous bid and no hidden-unit combat.
- Unlike Mastermind/Battleship, information comes from your own dealt knowledge, paid surveys, and reading the opponent's placements, not from querying the opponent.

## Determinization sampler
Given a player's observations:
1. Fix every elevation they know (dealt, surveyed or flooded).
2. Randomly assign the remaining values to the unknown fields.
3. Choose the opponent's 3 dealt fields uniformly from the fields that are not in the observer's own dealt set. Flooded fields are allowed, since the opponent's dealt set is fixed at setup.
4. The opponent's survey results follow from the sampled elevations.

Every sample is consistent, so no rejection is needed. Optionally, weight samples by how plausible they make the opponent's sows and passes, for example through rejection with an opponent policy model.

## Size estimate
- **Decisions:** exactly 28 (14 per player). There are no chance nodes after the deal apart from the deterministic floods.
- **Branching:** typically 8-16 options per decision (sow up to 8, harvest up to 3, survey up to 5, plus pass). It shrinks as fields flood.
- **Action ids:** 25 in total (Sow ×8, Harvest ×8, Survey ×8, Pass).
- **State:** an 8-permutation, 2 knowledge masks, farm positions and growth, silt counts, and scores.

## Mechanics tags
hidden-permutation, deduction, push-your-luck-timing, tempo, area-denial, information-purchase, bluffing-by-placement, monotone-clock
