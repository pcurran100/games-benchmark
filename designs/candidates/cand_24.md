# Waggle Toll

## Pitch (2 sentences)
Two beekeepers race to claim the richest of fourteen face-down meadows. Every time your scout bee peeks at two meadows, it must "dance" a number for the rival tollkeeper, who picks whether you announce their Sum or their Gap. So the knowledge you gain always leaks a clue to your opponent, and every later claim can turn old clues into exact answers.

## Components
- 14 meadow spaces in a row, M1 (west) to M14 (east). West's apiary lies beyond M1 and East's beyond M14.
- 18 flower tiles with the distinct values 1 to 18.
- 6 hives and 6 dance tokens per player.
- A honey score track (integers, may go negative).

## Rules
**Setup.** Shuffle the 18 tiles. Place one face-down on each meadow and deal 2 to each player as a private *reserve*. Reserve tiles are never scored and only give knowledge. Each player gets 6 hives and 6 dance tokens. West starts with 0 honey and East with 2 (komi, to be tuned by self-play). West takes the first turn and turns then alternate. A player with no hives left is skipped.

**Turn.** Take exactly one action:

*A. Claim.* Place one of your hives on an unclaimed meadow. Its tile is flipped face-up for both players, and you gain honey equal to its value. **Toll:** pay 2 honey to the opponent for each opponent hive lying between your apiary and that meadow. For West this means opponent hives on lower-numbered meadows; for East, on higher-numbered meadows.

*B. Scout* (needs a dance token and at least 2 unclaimed meadows). Spend a dance token. Choose an unclaimed meadow (decision 1), then a different unclaimed meadow (decision 2). It may be one you have seen before. You privately look at both tiles (a, b). The opponent, as tollkeeper, then chooses **Sum** or **Gap** (decision 3). The game publicly announces a+b or |a-b| truthfully.

A player with no dance tokens must Claim. Dance tokens still held when a player's last hive is placed are lost.

**Information.**
- Public: every action, meaning which meadows were scouted, by whom, the tollkeeper's choice and the announced number. Also public: claims, face-up values, honey and token counts.
- Private: your reserve and the values of tiles you scouted.
- The displayed *position* shows only the meadows (hives and face-up values), honey, remaining hives and tokens, and your own reserve. Scouted values and announcements are never redisplayed: they exist only in the history.

**Scoring and end.** The game ends when all 12 hives are placed. Two meadows stay unclaimed and are never scored. Each turn spends a hive or a dance token, so there are at most 24 turns. The player with more honey wins and equal honey is a draw.

## Hidden information and chance
- Hidden from both players: unclaimed meadow values and the opponent's reserve.
- Hidden from the opponent: your reserve and the exact values you scouted. The opponent only sees Sum or Gap constraints.
- Chance decides only the deal: which values sit where, and which 4 values are set aside as reserves. Both players have the same tools to uncover the same row, and values are revealed gradually, one per claim. Nothing is decided by a final reveal, because every scored tile is flipped when claimed. The two unclaimed meadows at the end do not score. Luck in the reserves only shifts early knowledge by 2 values out of 18. Who ends up with the big tiles is decided by many scouting, tollkeeping and timing choices.

## Why it is strategically deep
- **Scout pairing.** Two unseen meadows give you two values but give the opponent a fresh constraint. Pairing a target with a meadow you already know gives you only one value. Pairing it with a meadow the *opponent* knows hands them the target exactly. Pairing a prized meadow with junk you never intend to claim hides the prize.
- **Claiming unlocks old clues.** Flipping a meadow turns every earlier announcement involving it into an exact answer (Sum) or a two-way fork (Gap) on its partner, for both players. Claiming your best tile can expose the second-best tile you scouted with it, so the order of claims is a real decision.
- **Tollkeeper choice.** Sum reveals magnitude, which tells the opponent whether the pair is worth racing for. Gap reveals spread, which pins the partner when one value is known. The tollkeeper chooses based on what they already know, so their choice also leaks their knowledge.
- **Tempo versus information.** Scouting earns no honey and the opponent may snipe what your dance hinted at. Claiming early grabs value and sets up tolls, but you claim with less information.
- **Toll geography.** A central or deep hive taxes many of the opponent's later claims. A deep raid into the opponent's side costs you tolls. Sometimes a mid-value central meadow beats a high-value far one, and it can be better to claim a meadow early to tax the opponent's later claims rather than wait.
- **No dominant strategy.** Pure greedy play (always claim the best known tile) under-scouts and opens predictable lanes for the opponent. Pure scouting loses the race. Several plans are viable: an early central toll wall, late sniping from accumulated clues, or a hidden-pair strategy. Many positions therefore offer several near-equal moves. Inference from the opponent's actions matters throughout. If they scouted M4 and M9 and then claimed M2 (value 11), both M4 and M9 are probably below 11, or they are saving a pair whose claim would expose the other.

## What a player must remember
The visible position does **not** show:
- any scouted value
- any announcement
- who scouted what
- tollkeeper choices

The history holds all of it:
1. **Your scouted values** (up to 12 meadow views). Only claimed tiles stay visible. Forgetting forces wasted re-scouts or blind claims. Expected cost is about 10 to 20 honey, roughly a lost game against a competent opponent.
2. **Every announcement**: pair, Sum or Gap, and the number. These pay off many turns later, when one meadow of the pair is flipped and the partner becomes known or forked. A player who forgets them loses most of their deduction, often 2 to 4 tiles' worth of knowledge.
3. **Which meadows the opponent has seen.** These are the meadows they can claim confidently and the ones they will race for. They are also the meadows you must never use as an anchor in your own scout.
4. **Your own announcements**: what the opponent can already deduce about your prizes, so you know when to claim before being sniped.
5. **Opponent behaviour after scouts.** Which seen meadows they skipped, and which Sum or Gap they chose as tollkeeper, reveal their private values and knowledge.
6. **Elimination**: the values 1 to 18, minus the face-up ones, minus your reserve, minus the values you scouted. Combined with the sums, this narrows the rest.

## Closest existing game and how this differs
The closest games are **Code 777** and the **Clue** family: you deduce hidden numbers from public arithmetic answers, with a private hand used for elimination. Waggle Toll differs in structure:
- There is no secret target to name and no guessing or accusation.
- The hidden world is a shared row of point tiles that both players claim exclusively and permanently.
- Each look at the world gives private exact knowledge to the scout and a public constraint to the opponent, and the *opponent* chooses that constraint's form.
- Claims flip tiles and so convert old constraints into new facts mid-race.
- A positional toll system ties where you claim to what the opponent pays.

It is not a draft, an auction or a bluff-calling game: every announcement is truthful and automatic.

## Determinization sampler
For player P:
- Known values: face-up tiles, P's reserve, and P's scouted tiles.
- Unknown slots: unseen unclaimed meadows and the opponent's 2 reserve slots, filled from the remaining value pool.
- Constraints: each public announcement involving an unknown slot. An announcement is a Sum or Gap over two meadows, with known values substituted.

Sample by randomized backtracking:
1. Order the unknown slots so that slots linked by constraints come first.
2. Assign values from the shuffled pool.
3. Prune as soon as both meadows of a constraint are assigned and it fails.
4. Fill the reserve slots last with any leftover values.

There are at most 16 slots and at most 12 binary constraints, so this takes microseconds. The opponent's scouted values need no separate sampling, because they are determined by the sampled world. Optionally, weight samples by how plausible the opponent's claims and tollkeeper choices are under them.

## Size estimate
- **Decisions:** at most 12 claims plus 12 scouts at 3 decisions each (two meadow picks and the opponent's Sum or Gap), so 48 at most. Typical games have 40 to 48. The minimum is 12 if nobody scouts.
- **Branching:** claim or first scout pick is up to 14 plus 14, second pick up to 13, tollkeeper choice 2. Branching shrinks as meadows fill.
- **Action ids:** 14 claims, 14 first-scout picks, 14 second-scout picks and 2 dance types, so 44 distinct ids.
- **Game length bound:** 24 turns.

## Mechanics tags
deduction-race, hidden-world-state, information-leak, constraint-inference, exclusive-claiming, positional-toll, tempo, memory
