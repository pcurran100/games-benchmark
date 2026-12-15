# Umbra Vintage

## Pitch (2 sentences)
Two vintners race to identify the exact grape tiles hidden in a 4x5 vineyard, using public surveys that inform both players and private tastings that inform only themselves, while an eclipse sweeps west to east and doubles the value of whatever is harvested in its shadow before that column withers. Every tasting you take shows your rival where you are looking, so the game is about deducing the vineyard faster than your opponent while giving away as little as possible about what you already know.

## Components
- 24 grape tiles: 4 varieties (Red, White, Rose, Amber) x ranks 1-6. Each tile is unique (for example "Red-5").
- A 4x5 vineyard grid: rows A-D, columns 1-5. There are 9 lines: 4 rows and 5 columns.
- 1 eclipse marker and a turn track running from 1 to 42.
- 5 taste tokens per player.
- 18 survey chits: one Census chit and one Brix chit for each line.

## Rules
**Setup.** Shuffle the tiles. Place 20 face-down, one on each plot. Deal 2 to each player as a private hand. Players look at their own hand only; hand tiles are never used in play. P1 starts.

**Turn structure.** There are 42 turns. Players alternate, one action per turn. The turns are grouped into 6 phases of 7 turns each. Phase 0 is Dawn, with no shadow. In phase k (k = 1 to 5) the eclipse shades column k. Because each phase has 7 turns, the player who starts a phase alternates from one phase to the next. When a phase ends, every face-down plot still in the shaded column **withers**: it stays face-down, can never be harvested or tasted, and is never revealed.

**Actions.** On your turn you take exactly one of these actions:
1. **Taste** (costs 1 taste token): pick a live plot (face-down, not withered, and not in the shaded column). You privately see its tile. Your opponent sees which plot you tasted.
2. **Survey**: take an unused chit for one line. Each chit can be used once in the game, by either player. Both players then learn the answer for all plots in that line (harvested and withered plots included):
   - **Census** gives the number of tiles of each variety in the line.
   - **Brix** gives the sum of the ranks in the line.
3. **Harvest**: choose a live plot, which may be in the shaded column, then name a tile. You may not name a tile that is face-up, in your own hand, or already publicly ruled out for that plot.
   - **Correct:** flip the tile face-up into your cellar. It scores its rank, or **double** its rank if the plot is in the shaded column.
   - **Wrong:** you lose 1 point. The plot stays face-down, and both players record publicly that the plot is not the tile you named.
4. **Rest**: do nothing.

**Information.** All actions and their public results are announced to both players. Private information consists of your own hand and the results of your own tastings. The visible table shows only these things: face-down, face-up and withered plots; both cellars; the position of the eclipse; the taste tokens left; and which chits have been used. It does **not** show survey answers, taste results, or plot/tile pairs that were ruled out.

**Scoring and end.** The game ends after turn 42, or earlier if no live plots remain. Each player scores:
- the points from their harvested tiles;
- minus 1 for each wrong guess;
- plus **4 per Blend**, where a Blend is 3 or more harvested tiles of the same variety.

The higher score wins. If scores are tied, the player with fewer wrong guesses wins. If that is also tied, the game is a draw.

## Hidden information and chance
Chance does only one thing: it deals the tiles. This decides the hidden layout of the vineyard, which is the world state, and each player's 2-tile hand. Each hand rules out two identities for its owner, so the two players start with different possibility spaces.

Every taste result is private information that the opponent never sees directly. Each player therefore has a different and growing private picture of the world.

No value is randomly revealed at the end. Points come only from harvests the player chose to make, at the moment they chose to make them, and withered tiles are never revealed. Chance shapes what can be known, but who wins depends on which information each player buys, how well they combine public clues with private ones, and when they cash in.

## Why it is strategically deep
- **Public versus private information.** Surveys are free and do not use up a token, but they inform both players. A Brix reading on a row where you have already tasted 3 of the 5 plots solves the last two plots for you and not for your rival. Good surveying means choosing lines where your private knowledge makes the answer worth more to you than to them.
- **Tasting reveals where you are looking.** When you taste a plot, the opponent can see you know it. If that plot is in column 3 and you are waiting for the shadow to double it, your rival may try to deduce the tile and steal it first, or harvest something else in column 3 to force your hand. Tasting just before the shadow arrives is safer, but it costs tempo and the shaded column cannot be tasted at all.
- **Tempo and the doubling.** A tile harvested in Dawn gives a sure 1x. Waiting for the shadow gives 2x, but you have only 7 turns per phase for both players, and plots wither at the end of the phase. Points now trade against more points later and against the opponent's ability to steal. Greedy 1x harvesting loses to a player who sets up doubled harvests of 5s and 6s.
- **Two plans.** Players can chase high ranks inside the shadow, or build Blends by collecting a variety that Census chits have located. The two plans compete for different plots and different surveys, so several moves are often about equally good.
- **Inference from behaviour.** A rival who tastes a plot and does not harvest it probably found a low tile there, or is waiting for the shadow. Their wrong guesses show which tiles they believe are possible, and therefore what they hold or have tasted. Which surveys they choose shows which lines they are close to solving.
- **No dominant strategy.** Pure surveying feeds the opponent. Pure tasting runs out after 5 tokens and signals your targets. Blind guessing costs points and leaks information.

## What a player must remember
- **Every survey answer.** There can be up to 18 numeric or count results, announced once and never shown on the table. Deducing a plot means intersecting its row and column clues. A player who forgets them can harvest safely only plots they tasted, roughly 5 of 20, and loses most of the doubled-shadow points.
- **Your own taste results.** You might taste a plot in turn 6 and harvest it in the shadow in turn 30. If you forget the tile, the information is lost.
- **Excluded pairs from wrong guesses**, made by both players. These narrow plots and reveal what the opponent thinks or knows.
- **Which plots the opponent tasted, and when.** The table shows only the tokens they have left, not where they were spent. This is essential for predicting their shadow harvests and for denial.
- **Tile counting.** Track which identities are face-up, in your hand, and pinned to plots you have tasted. A solved plot is often deduced from "the only Red left that sums correctly". Withered plots, which stay unknown, must still be counted as unknowns in the line arithmetic.

A player who remembers only the current table effectively plays without surveys. In our estimate they would lose most games against a careful player by a large margin, roughly 15-25 points out of typical totals of 40-60.

## Closest existing game and how this differs
The closest game is **The Search for Planet X**, a deduction race over a hidden sector map with a rotating visible window and time-costed surveys. Umbra Vintage differs in several ways:
1. There is no single target to find. Points come from repeated exact-identity claims on individual cells, which both removes information and denies it to the opponent.
2. Each player's knowledge differs through a private hand and private tastings that the opponent can observe being taken.
3. Survey answers are shared between both players, so choosing a line is a decision about relative information gain.
4. The moving eclipse doubles values and then destroys plots permanently, which creates timing races and denial over specific cells.

It also differs from Clue and Mastermind. There is no case file to solve and there is no codemaker: both players query the same static world and score continuously.

## Determinization sampler
The known information for a player is:
- the face-up tiles;
- their own hand;
- the plots they have tasted, which are fixed tiles;
- every survey answer;
- the excluded plot/tile pairs.

The unknown tiles are the 24 tiles minus everything known. These must fill the remaining face-down plots, including withered ones, and the opponent's 2-card hand.

To sample, run a randomized backtracking search over the unknown plots in a random order. Each plot gets a random candidate from the unused unknown tiles, skipping tiles excluded for that plot. After each placement, apply forward checking on every surveyed line: the remaining Brix sum must be reachable with the tiles left, and Census counts must not be exceeded. The leftover 2 tiles become the opponent's hand. At most 18 unknown plots and 22 candidates make this fast, typically under 1 ms per sample. A rejection-sampling fallback, dealing randomly and checking all constraints, also works early in the game.

The opponent's taste results are then implied by the sample. Optionally, sampled worlds can be weighted by how plausible they make the opponent's observed choices to harvest or not harvest.

## Size estimate
- **Turns:** 42 turns, with 21 per player. A Harvest takes 2 decisions (choose a plot, then name a tile), so a game has about 55-65 decisions, with 12-20 harvest attempts.
- **Branching:**
  - action choice, about 10-40 options (Taste up to 16, Survey up to 18, Harvest plot up to 20, Rest);
  - naming a tile, up to 22 options, usually 2-6 sensible ones.
- **Action ids:**

  | Action | Ids |
  |---|---|
  | Taste | 20 |
  | Census | 9 |
  | Brix | 9 |
  | Harvest-select | 20 |
  | Name-tile | 24 |
  | Rest | 1 |
  | **Total** | **83** |
- **State:** 20 plots, 2 hands, 18 chits, wrong-guess list, turn counter.

## Mechanics tags
deduction-race, shared-world-state, public-vs-private-information, tempo, moving-multiplier, denial, set-collection, information-leakage, memory
