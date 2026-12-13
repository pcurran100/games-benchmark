# Index Fossil

## Pitch (2 sentences)
Two palaeontologists take turns depositing fossil tiles onto five shared rock columns. Each is secretly trying to lay down their own evolutionary lineage in the right order, and every move also picks which columns the rival may dig in next. Every tile you lay opens a new top that one of you can build on, so you are always choosing between scoring now and handing your opponent an opening.

## Components
- 30 fossil tiles: 5 species (A, B, C, D, E), 6 tiles of each. Tiles of the same species are identical.
- 120 lineage cards: one for every ordered chain of 4 distinct species (for example D→A→E→B).
- A board with 5 columns in a row, numbered 1 to 5.
- One Relay token.
- A 2-slot face-up market.

## Rules
**Setup.** Shuffle the tiles. Place 1 tile face-up as the bottom (seed) of each column. Remove 1 tile face-down, unseen; nobody ever learns it. Deal each player a hand of 4 tiles. Put 2 tiles face-up in the market. The 15 tiles left form the face-down deck. Deal each player one secret lineage card, re-dealing the second card if it matches the first. Put the Relay token on column 3. Player 1 goes first.

**Turn structure.** Players alternate turns. Each turn has two steps.
1. **Deposit (required).** Choose a species from your hand and a column within one step of the Relay (column r−1, r or r+1, if it exists). Put the tile face-up on top of that column, then move the Relay to that column.
2. **Draw (if any supply remains).** Take either market slot 1, market slot 2 (if filled), or the top of the deck (if it is not empty). After you take a market tile, refill that slot from the deck if the deck has tiles. A deck draw is seen only by you.

**Actions.** A deposit is (column, species): 25 ids. A draw is slot 1, slot 2 or deck: 3 ids. If only one draw option exists, it is taken automatically.

**Information.** Everyone sees all columns, the market, the Relay position, hand sizes, deck size and which market tiles each player took. You see only your own hand, your own deck draws and your own lineage.

**End.** The market and deck run out after 16 draws, 8 for each player. Play continues until both hands are empty, which takes exactly 24 deposits (12 each). Then both players reveal their lineages.

**Scoring.** Read each column from the bottom up. A **run** is a maximal stretch of 2 or more tiles in a row, each directly on top of the next, whose species match a consecutive part of your lineage in order. For lineage D→A→E→B, the stacks D-A, A-E-B and D-A-E-B are runs, but A-D and D-E are not. Each run scores by its number of steps:
- 1 step = 1 point
- 2 steps = 3 points
- 3 steps = 6 points

Add up your runs in all columns. Both players can score from the same tiles if their lineages share a step. The higher total wins. On a tie, the player with the longer single run wins. If that is also tied, the game is a draw.

## Hidden information and chance
**Hidden from the opponent:**
- your lineage (1 of 120)
- your hand (up to 4 tiles)
- your deck draws
- the removed tile, which is hidden from both players

**Chance decides:**
- the lineages
- the seeds
- the starting hands
- the deck order

Chance mostly affects knowledge rather than the result, for four reasons:
- Every species is equally common.
- Every lineage has the same structure (3 steps).
- The market lets either player get a species they need at the cost of showing it, which smooths out bad draws.
- Points come from the order in which tiles are stacked, and both players fight over the same column tops. Seeds and hands set the starting conditions, but the 24 contested deposits decide the result.

## Why it is strategically deep
- **Every deposit sets up a threat or opens a gift.** Laying species X creates a new top X. That top is good for whoever has a step X→Y in their lineage and a Y in hand. Scoring now can hand your opponent their next step. Covering a top costs a tempo that you could have spent scoring.
- **The Relay controls reach.** Your column choice limits the opponent to three columns. You can always come back to the column you just played, but so can they. That makes it a duel over whether to cover or extend. The other way to gain is to create threats in several reachable columns at once, so the opponent cannot cover them all.
- **Run scoring grows fast but gives you away.** Building D-A-E-B is worth 6, but each extension shows a step of your lineage. The opponent can then cover your open top, or stack species onto it that you can never extend. Strong players take points early with single steps, delay the giveaway extensions, and make fake steps that pretend to be part of a different lineage.
- **The draw choice is about information.** A market pick is reliable but shows what you wanted. A deck draw keeps you hidden but is random.
- **No dominant strategy.** Pure greedy play tells the opponent your lineage and gets your runs capped. Pure blocking gives up tempo. Blocking also needs a guess about which tops matter to the opponent, which means inferring 1 of about 120 lineages from where they stacked tiles and what they took from the market.

## Closest existing game and how this differs
**Closest: Ticket to Ride.** Both games have hidden goals that the opponent infers from what you build and what face-up cards you take, with a face-up and blind draw choice. Index Fossil differs in its core structure:
- Points come from vertical stacking order in shared columns, not from linking routes on a graph.
- Every placement creates a top that either player may use, so moves help or hurt both players depending on the hidden goals.
- Covering a top permanently closes it, which is the main way to block.
- The Relay rule, where your column choice limits the opponent's next legal columns (similar to Ultimate Tic-Tac-Toe), adds a positional tempo layer that Ticket to Ride does not have.

It is not Lost Cities. There are no personal ascending piles and no numeric values; scoring depends on order in shared stacks against a secret permutation.

## Determinization sampler
From player P's point of view:
1. **Opponent's lineage.** Draw uniformly from the 119 chains that differ from P's own. No action is ever illegal under any lineage, so every chain is consistent with P's observations. An agent may optionally weight chains by how likely the opponent's past deposits would be under each one, for example with a softmax over steps they scored.
2. **Track the opponent's known hand tiles.** Keep a multiset K of market tiles the opponent took. When the opponent deposits species s and K[s] > 0, decrement K[s]. Tiles of the same species are identical, so this is exact.
3. **Count unseen tiles.** For each species, unseen = 6 − (seeds and deposits on the board) − (market) − (P's hand) − K.
4. **Sample.** The opponent's hand is K plus (hand size − |K|) tiles drawn at random from the unseen pool. Then draw the removed tile from the remainder, and shuffle what is left into the deck.

No rejection step is needed. Every sample is consistent with what P has observed.

## Size estimate
- **Decisions per game:** 24 deposits plus about 14 non-forced draws, roughly 38 decisions.
- **Branching:** a deposit has up to 3 columns × up to 4 distinct species = 12 options, typically 6 to 10. A draw has up to 3 options.
- **Distinct player action ids:** 28 (25 deposits + 3 draws).
- **Chance:** 120 lineage outcomes plus 5 species outcomes per tile dealt.
- **State:** 5 stacks totalling at most 29 tiles, 2 hands of up to 4 tiles, the market, the deck and the Relay position. The state is small and the game is guaranteed to end after exactly 24 deposits.

## Mechanics tags
hidden-objective, stacking-order, shared-placement, tempo, positional-restriction (relay), deduction, bluffing-by-placement, open-vs-blind-draw
