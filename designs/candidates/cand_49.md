# Brimful

## Pitch (2 sentences)
In a drought, the Keeper of the last dam has to release one allotment of water every day, and chooses which field gets it; the Grower plants face-down crops that only pay if they are filled exactly to their hidden thirst. The Keeper tries to overfill (flood) crops whose thirst he can't see, and the Grower tries to bait the Keeper's hidden hand of water into topping crops up to exactly full.

## Components
- 4 plots in a row: A, B, C, D (A-B, B-C and C-D are adjacent).
- Water deck: 30 cards, ten each of value 1, 2 and 3.
- Crop deck: 14 cards with Thirst 3, 4, 5, 6, 7, 8 and 9 (two of each).
- 5 Ditch tokens (Grower), 3 Survey tokens (Keeper), a score track, and the Dry Bed (a face-down discard pile).

## Rules
**Setup.** Shuffle both decks. The Keeper draws 3 water cards and the Grower draws 3 crops, each into a hidden hand. All plots start empty. The Grower moves first, and then the players alternate turns.

**Grower turn: take exactly one action.**
- *Plant:* place a crop from hand face-down on an empty plot (a plot with no crop; it may already hold water), then draw a crop if the deck has any.
- *Harvest:* pick a plot whose water total equals its crop's Thirst. Reveal the crop. The Grower scores its Thirst.
- *Ditch* (spend a token): move the top water card of a plot onto an adjacent plot.
- *Compost:* reveal a crop from hand, discard it, then draw a crop.
- *Pass.*

**Keeper turn: take exactly one action.**
- *Release:* place a water card from hand face-up on top of any plot's stack, then draw if the deck has any.
- *Survey* (spend a token): secretly look at one planted crop.
- *Pass:* allowed only when the Keeper's hand is empty.

**Flood.** As soon as a plot's water total exceeds the Thirst of its crop (after a Release or a Ditch), the crop floods. It is revealed and the Keeper scores its Thirst.

**Clearing.** After a Harvest or a Flood, the crop and all water on that plot go face-down into the Dry Bed, and the plot becomes empty with 0 water. Composted crops also go into the Dry Bed after they are revealed. If an empty plot ever holds more than 9 water, its water goes into the Dry Bed too.

**Information.** These are public at the moment they happen: every released card (value and plot), every Ditch, every plant location, every revealed crop, the plot a Survey targets, deck sizes, tokens and scores. The order of each plot's stack stays visible. The Dry Bed's contents are never shown again. Only the Grower knows the Grower's hand and the identity of the planted crops. The Keeper sees a surveyed crop once. Only the Keeper knows the Keeper's hand.

**End.** After the Keeper releases the last water card (deck and hand both empty), the Grower takes one final turn and the game ends. A game has at most 33 Keeper turns (30 Releases and 3 Surveys) and 34 Grower turns.

**Scoring.** Each crop still planted at the end withers, and the Keeper scores 2 for each one. The higher score wins. If scores are tied, the player with more scoring crops wins (harvests for the Grower; floods plus withers for the Keeper). If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the Keeper:** the Grower's 3-card hand and the Thirst of every face-down planted crop.
- **Hidden from the Grower:** the Keeper's 3 water cards.
- **Chance:** shuffling decides which crops the Grower has to work with and which water values the Keeper holds. Both decks have a known, fixed composition, and every card is revealed when it is used (water when it is released, crops when they are harvested, flooded or composted). So chance mostly shapes what each side knows, and that knowledge shrinks steadily through careful counting.
- **No big final swing:** each crop resolves on its own during play (about 10 to 14 resolutions per game). The only end-of-game effect is withering, which is worth a small, predictable 2 points per crop. The final score is the sum of many small exact-fill decisions, so skill compounds over the whole game.

## Why it is strategically deep
- **The Keeper's forced-release dilemma.** Every card the Keeper plays lands somewhere and adds water. On a crop with gap g = Thirst - water, a card of value c makes progress (c < g), ripens the crop for the Grower (c = g), or floods it for the Keeper (c > g). The Keeper doesn't know g, so each release is a bet built from inference: the water level when the crop was planted, which water levels the Grower declined to harvest at, crop counting, and Survey results.
- **Dumping vs. feeding.** The Keeper can drop water on empty plots so it doesn't feed crops. But pre-watered plots let the Grower plant a crop at a gap of his choosing, which hands him information. Over-dumping past 9 wipes the plot clean. The Keeper has to decide which of these two kinds of help is smaller.
- **The Grower's bluff with gaps.** Planting a Thirst 7 on 5 water (gap 2) looks just like planting a Thirst 6 (gap 1) or a Thirst 8 (gap 3). Small gaps ripen quickly but are easy to flood. Large gaps are safe but slow, high Thirst crops score more but stay exposed longer, and late in the game unfinished crops wither and score for the Keeper. Several plans are viable: rush small crops, nurse big ones, or work a pre-watered plot.
- **Tempo.** The Grower gets one action per turn. If two crops are ripe at once, the Keeper floods one. Ditches can fix a gap but use up the action, and a Ditch also reveals intent ("he wants +2 on B").
- **Hand management for the Keeper.** Holding a 3 keeps a flood threat alive but slows the deck. Playing a 1 on an empty plot also says something about his hand. Surveys give certainty but cost a turn, which gives the Grower a free action with no new water arriving.
- **No dominant strategy.** If the Keeper always plays his biggest card on the crop that looks closest to full, the Grower plants gap 3 to 4 crops beside it and Ditches them home. If he always dumps on empty plots, the Grower gets to pick his gaps freely. If the Grower always plants big crops, he gets withered at the end. If he always plants small ones, he is easy to flood. A greedy player loses to someone who has read the history.

## What a player must remember
The current board shows plot stacks, deck sizes, tokens and scores. It does **not** show any of the following:
1. **The water level at which each crop was planted.** This is the Keeper's best clue to its Thirst. Later releases bury it. Forgetting it turns a targeted flood into a coin flip (roughly 3 to 5 points lost per crop).
2. **Which water levels each crop passed through on the Grower's turns without being harvested.** Each one rules out that Thirst value. Only the current total is visible, not the path that led to it.
3. **Survey results.** The Keeper sees each one once and it is never shown again. Forgetting one wastes a turn and gives up a near-certain flood or a safe dump.
4. **Crop counting.** Which Thirsts have been revealed (by harvest, flood or compost) is never shown, because they all go face-down into the Dry Bed. Knowing that both 9s are gone, for example, caps what a crop sitting at 8 water could be.
5. **Water counting.** Cards that were cleared into the Dry Bed disappear from view. The Grower has to subtract every card ever released to know the odds on the Keeper's hand. For example, if seven 3s have been used, a gap-2 crop is fairly safe. Without this the Grower misjudges flood risk on every plant and Ditch.
6. **What each player chose not to do.** The Keeper avoiding a plot while holding cards he must have had, or the Grower Composting instead of planting on a pre-watered plot, reveals a hand. Neither is visible later.

A player who forgets these is left with base-rate guessing, which by estimate costs around 10 to 15 points per game against a careful opponent. That is usually the whole margin.

## Closest existing game and how this differs
The closest structure is the **bust mechanic of Blackjack / Twenty-One**: you reach a target sum exactly and lose if you go over. In Brimful there is no betting, and the cards are chosen by an adversary, not dealt at random. The target sum (Thirst) is hidden from the player who supplies the cards. Up to four targets run at once, and the target owner picks where they go (and pre-watered starting levels). The asymmetric roles also matter: one side only places hidden targets and redistributes water, and the other side only supplies water. The mechanic of planting on a pre-watered plot also differs. The skill being tested is two-sided inference over a long public record, not probability against a dealer.

## Determinization sampler
- **Grower sampling the Keeper's hand:** the unseen water is the full 30-card multiset minus every value ever released (all released cards were public). Deal the Keeper's current hand size uniformly from the unseen cards and put the rest in the deck. Every such sample is consistent with the rules. Plays can be weighted by plausibility if desired.
- **Keeper sampling the Grower's crops:** the unseen crops are the 14-card multiset minus every revealed crop and the Keeper's surveyed crops (which stay fixed). Shuffle the unseen crops and assign them to each face-down planted crop, the Grower's hand, and the rest to the deck. Reject the sample if any planted crop has Thirst < its plot's current water total (it would have flooded), or Thirst < any water total it ever held. Constraints are few, so rejection succeeds in a handful of tries. An optional soft weighting lowers the weight of samples where a crop was ripe on a Grower turn but not harvested.

## Size estimate
- **Decisions per game:** about 30 to 33 Keeper turns and 30 to 34 Grower turns, so about 60 to 67 in total (always at least 60).
- **Branching:** Keeper up to 3 distinct values x 4 plots + Survey up to 4, typically 8 to 14. Grower Plant up to 3 x 4, plus Harvest up to 4, plus Ditch up to 6, plus Compost 3, plus Pass, typically 6 to 20.
- **Distinct action ids: 62.**
  - Keeper (16): Release value 1, 2 or 3 to plot A to D (12); Survey A to D (4); Keeper Pass reuses Grower Pass.
  - Grower (46): Plant Thirst 3 to 9 on A to D (28); Harvest A to D (4); Ditch A→B, B→A, B→C, C→B, C→D, D→C (6); Compost Thirst 3 to 9 (7); Pass (1).
- **State:** 4 stacks of at most about 12 cards, 2 hands of 3, 2 deck counts, tokens and scores. This is very small.

## Mechanics tags
asymmetric-roles, hidden-target, exact-fill, card-counting, deduction, bluffing-by-placement, tempo, hand-management, area-placement
