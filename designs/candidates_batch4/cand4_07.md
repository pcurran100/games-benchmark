# Slackwater Timetable

## Pitch (2 sentences)
Two face-down ferry lines with different lengths rotate forever. Each tide, a convoy sails from each line, players slip their own ferries into the convoys' ends, and they spend a single pennant to book the tides they believe will be rich, so the timetable you saw hundreds of tides ago decides what you book now.

## Components
- **Ferries**: each ferry has a dock (A–D) and a value (1–6), so there are 24 types. Every ferry is an independent uniform draw from the 24 types.
- **Flood line**: a queue of F convoys. **Ebb line**: a queue of E convoys. Each convoy is 5 ferries in fixed order, from position 1 (lead) to position 5 (tail). F is odd and E is even.
- **Berth**: 3 private ferries per player.
- **Pennant**: 1 per player.
- **Timetable track**: tides 1..N.
- **Score track**.

## Rules
**Setup.** Both lines start face-down; nobody knows their contents. Each player is dealt 3 berth ferries privately. Scores start at 0, and the second player (P2) also holds a komi of +0.5. Each player holds their pennant.

**Tides.** Play runs for tides t = 1..N. P1 acts on odd tides and P2 on even tides. Each tide has four steps:

1. **Sail.** The front convoy of each line is turned face-up on the quay in its order. These are the *Flood convoy* and the *Ebb convoy*.
2. **Collect.** If a pennant lies on tide t, its owner scores the total value of all quay ferries of the named dock (both convoys, 10 ferries) minus 9. This can be negative. The pennant then returns to its owner.
3. **Act.** The active player does exactly one of these:
   - **Work (12 options):** choose a line, an end (lead or tail) of that line's quay convoy, and one berth ferry. The end ferry goes into the active player's berth, and everyone sees which ferry it is. The chosen berth ferry goes face-down into the vacated position. Only its owner knows which ferry it is.
   - **Book (up to 8 options):** only if holding the pennant. Place it on tide t+3 or t+4, naming a dock. The tide must be ≤ N and must not already carry a pennant.
4. **Return.** Each quay convoy keeps its order, including any face-down ferry, and goes to the back of its own line.

So a convoy that sails at tide t sails again at t+F (Flood) or t+E (Ebb). Its middle three ferries never change; only its ends can be worked.

**Consequences of parity.** Because F is odd, a Flood convoy returns on the *other* player's tide. Because E is even, an Ebb convoy returns on the *same* player's tide. A tide's owner has first claim on it (via a t'−4 booking), and the opponent can snipe it at t'−3 if it is still free.

**Observations.** Each event is a log line:
- "Tide 188 (P2): Flood sails D5 A1 C6 C2 B4."
- "Tide 188: Ebb sails A3 A6 D1 B2 C5."
- "Tide 188: P1's pennant (dock A) collects 10−9 = +1."
- "Tide 188: P2 takes Flood tail B4 and slips a hidden ferry there."
- "Tide 188: P2 books dock C on tide 192."
- Private line in the owner's log only: "(You slipped A1.)"

A slipped ferry is revealed simply by being part of its convoy when that convoy next sails.

**End.** The game ends after tide N. The higher score wins. Draws are impossible.

## Load parameter
Lines lengthen and the game lengthens in proportion, so roughly 2.7 Flood laps and 3.3 Ebb laps occur at every load. The convoys to track (F+E) double with each load step.

| load | N (tides = decisions) | F | E | convoys to track |
|---|---|---|---|---|
| 0 | 120 | 43 | 34 | 77 |
| 1 | 500 | 187 | 150 | 337 |
| 2 | 1000 | 373 | 300 | 673 |
| 3 | 2000 | 747 | 600 | 1347 |

**Tokens per tide** (one decision per tide):
- 2 sail lines × ~16 tokens = 32.
- A collection line of ~22 tokens appears on about 45% of tides, adding ~10.
- 1 action line ≈ 16.
- A private slip line of ~8 tokens appears on about 25% of tides, adding ~2.
- Total: about 60 tokens per decision.

**History at the last decision:**
- load 0 ≈ 7k tokens
- load 1 ≈ 30–32k
- load 2 ≈ 60–64k
- load 3 ≈ 120–128k

**Memory delay.** The convoys relevant to a booking last sailed E−4 or F−4 tides ago:
- load 1: ≈9k and ≈11k tokens back.
- load 3: ≈36k and ≈45k tokens back.

An 8k-token window (about 130 tides) never contains them.

## Hidden information and chance
- **Chance.** The identity of each ferry is drawn at an explicit chance node (24 outcomes) when it first sails. Each player's 3 berth ferries are drawn at setup. After a line's first lap, no new chance enters that line.
- **Private to each player.**
  - Their berth.
  - The identity of every ferry they slipped, until its convoy re-sails.
- **Unknown to both.** Convoys that have not yet sailed once.
- **Opponent's berth.** You can track it only by inference. Their takes are public, but each hidden slip removes one of their three berth ferries (which one is unknown). That uncertainty chains forward until the slip resurfaces, which takes E or F tides.
- **Role of chance.** Chance decides what exists. Who profits depends on memory, inference, pennant tempo and shaping.

## Why it is strategically deep
- **Pennant tempo.** The pennant is out for 3–4 tides, so a player can collect on at most every other own turn. Every turn you choose among:
  - book now (own tide t+4, known value);
  - wait for t+6;
  - snipe the opponent's t+3, which blocks your next booking;
  - work.

  A booking turn is a turn without shaping.
- **Shaping with direction.**
  - Ebb convoys come back to *you*. You plant high ferries there and remove low ends.
  - Flood convoys go to the *opponent*. You pull high ends out of them (denial, which also fuels your berth) and dump low ferries.

  Each turn you can do only one, so the berth economy links the two.
- **Joint pairing.** Tide t' pairs Ebb convoy (t' mod E) with Flood convoy (t' mod F), and the pairing shifts every lap. Value comes from the sum for one dock across both convoys. Planting a C6 into your Ebb convoy is worth it only if its partner at t+E is C-rich, and that partner was inserted F−E tides *before now*.
- **Sniping and reading.**
  - Your rich tides that your pennant schedule cannot cover are snipeable.
  - The opponent must guess your hidden plant from your berth history and your behaviour.
  - Your bookings reveal what you believe ("booked B where the public sums favour D, so they planted a B").
  - Their decision not to snipe while their pennant was free is also evidence.
- **Viable plans:**
  - phase-locked collecting, where you plant exactly on the tides your pennant cadence will cover;
  - pirate play, sniping the opponent's uncovered tides and starving them via Flood denial;
  - flexible tempo, keeping the pennant free when rich tides cluster.

## What a player must remember
| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Middle ferries (positions 2–4) of every convoy | first sailing (lap 1) | every later lap: E−4 / F−4 tides later and again 2–3 laps later (up to ~25k tokens at load 1) | blind dock choice, worth about 4–6 points per booking |
| Current ends of each convoy, and which end was worked | at its last sailing | one lap later | misjudges the tide's sums; cannot locate slips |
| Own slipped ferries (identity and position) | private line | one lap later | cannot exploit your own plants; books the wrong dock |
| Opponent's takes and work positions | public line | until their slips resurface, often 150+ tides | opponent's berth becomes unknown, so snipes and blocks are guesses |
| Re-sailed slip identities, read via remembered position | at re-sail | re-reading the opponent's berth back to the slip tide, which constrains their *other* unresolved slips | lost joint inference |
| Opponent's booking and snipe choices, with the situation at the time | public line | dozens to hundreds of tides later | weaker reading of plants |
| Which tide pairs with which convoy | rule plus history | every booking and plant | wrong plant timing |

**The position does NOT show:**
- the contents of either line;
- any past convoy;
- which line ferries are slips, or whose they are;
- the opponent's berth or its history;
- past collections (only the scores);
- past actions.

It shows: the tide number, the two quay convoys, your own berth, pennants on the track, and the scores.

## Why it is hard to summarise
**The best short note.** Per convoy, keep the per-dock middle sums (4 small numbers) plus the two end ferries and the owner of each slip. At ~12 tokens × 337 convoys that is about 4k tokens at load 1, roughly 8k at load 2 and roughly 16k at load 3, so it does not fit in 1,500. A writer must compress further, for example to the "best dock and sum" per convoy (~1.3k at load 1). That fails because the value comes from sums across *two* convoys whose pairing changes each lap, so a convoy's best single dock is often the wrong dock.

**Why relevance is unknown at observation:**
- the partner convoy may not yet have sailed;
- ends will be reworked later;
- whether you can cover a tide depends on future pennant tempo.

**What compressed opponent inference loses.** The note also loses the joint berth chain: the exact order of the opponent's takes and slips, which a resurfacing slip re-interprets retroactively. It also loses the context of their bookings and works. "Probably planted high C" is a weak substitute for re-reading their choice at tide 212 once the slip at tide 205 is revealed.

**Memory-aid table, stated honestly.** A printed table of every remembered convoy (its five ferries, slip owners, and the candidate set for each slip) would recover most of the hard-fact value, probably 60–75% of the full-history gap. The residue is the opponent model:
- the timing and context of their actions;
- the berth chain;
- their behaviour with pennant free versus busy.

At load 1 the table carries the claim. At loads 2–3 even a careful note cannot hold the table.

## Seat balance
- **Structure.** Players alternate tides and each gets N/2 turns. The structure is mirror-symmetric because each player has their own Ebb convoys and the Flood convoys alternate ownership.
- **End of game.** The final tides favour neither player: bookings for tides N−1 and N are available to both at offsets 3 and 4, and actions at tide N are worthless.
- **Ebb ownership luck.** Ownership of Ebb convoys is fixed but random. Averaging over 75 or more convoys per player keeps the luck small.
- **Komi.** The +0.5 to P2 only breaks ties. If strong self-play shows a residual first-mover edge, raise it in steps of 1 point, about 10% of one average collection.

## Why simple play loses
- **Greedy one-move lookahead.** No action scores immediately, so it collapses to random or default play. Even a heuristic greedy player that books the best currently visible guess pays the 9 fare blindly and ignores pennant cadence.
- **Random play.** It books blind at negative expected value, plants randomly, and gifts Flood convoys.
- **First legal move.** It always works the Flood lead and never books, so it scores 0. A strong player nets roughly +3 to +6 per collection over about 100 collections at load 1.

## Closest existing games and how this differs
- **Patchwork** has a ring market where order matters. Its market is fully visible and consumed; here two hidden lines recycle permanently with different periods, and only the ends are editable.
- **Bohnanza** has a fixed-order hand. Here the order is shared, scoring comes from bookings on future tides, and there is no trading.
- **Blackjack shoe counting** tracks what has gone. Here you track *where* every card sits in a perpetual timetable.
- **Benchmark games.**
  - **Homing Season**: cards return to their owner after a delay. Here two shared lines pair convoys across periods, there is booking tempo, and slips are identified by position.
  - **Tollwater Delta**: counts public decks.
  - **Saros Seals**: makes claims on single dawning cards with challenges.
- **Not forced-reveal.** Slips are never revealed by choice; they resurface automatically.

## Determinization sampler
From player i's view:

1. **Unsailed ferries.** These do not exist yet because chance is lazy, so nothing is sampled.
2. **Opponent's berth chain.** Process the opponent's works in chronological order with berth tokens of three kinds: known (public take), unknown initial (U), or the token just taken.
   - **Resolved slip** (convoy re-sailed, identity X): remove a known X token if one exists; otherwise remove a U and assign it X. Keeping U whenever possible is feasibility-maximal.
   - **Unresolved slip:** choose uniformly among tokens that keep the remaining resolved constraints feasible. Check this with a greedy forward pass of at most ~100 events and a berth of 3. Optionally, weight choices by a heuristic policy ("dump low in Flood, plant high in Ebb").
   - Remaining U tokens are drawn i.i.d. uniformly.
3. **Fill the slips.** Place the sampled slip identities into their known line positions.

Because ferries are i.i.d. with no deck-composition constraints, this is exact apart from the small U-versus-known weighting. Cost is a few ms.

The generic forgetful sampler can redraw any forgotten ferry identity or opponent move freely, since every draw is an explicit, independent 24-outcome chance node and no global counts can be violated.

## Size estimate
- **Decisions per game:** 120 / 500 / 1,000 / 2,000 at loads 0 / 1 / 2 / 3.
- **Branching:** 12–20 options (12 when the pennant is out), about 15 on average.
- **Action ids:** 20 distinct player action ids plus 24 chance outcomes.
- **Events per decision:** about 4 lines (~60 tokens).
- **Playout at load 1:** 500 decisions plus about 1,700 chance draws on deque-based lines, roughly 15–25 ms in plain Python.

## Risks
1. **Tempo dominates.** If "book every other own tide on the better of the two" is nearly optimal, work decisions may matter too little and skill gaps shrink. Tunable levers: the fare, the booking horizons, and the convoy size.
2. **Memory-aid parity at load 1.** A printed fact table may close most of the memory gap at load 1. The summary-resistance claim rests mainly on loads 2–3 and on opponent modelling.
3. **Luck in lap 1 and in Ebb ownership.** The blind first lap (about 30% of tides) and the random richness of each player's Ebb convoys could add variance and reduce how often the stronger player wins.

## Mechanics tags
order-preserving recycling; dual-period queues; hidden insertion; positional resurfacing; booking/claim timing; single-token tempo; sniping; opponent-berth inference; long-delay memory
