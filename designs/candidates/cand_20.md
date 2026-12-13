# Caldera Census

## Pitch (2 sentences)
Two clans settle the slopes of a waking volcano, placing families face-down where the soil is richest. Each eruption first holds a census of the slope it strikes, then buries the highest surviving terrace. Each player knows only half of the eruption schedule and has to read the other half from where the rival settles, moves and surveys.

## Components
- Volcano board: 4 slopes (N, E, S, W) × 3 terraces (High, Mid, Low) = 12 sites. Terrace multipliers: High ×3, Mid ×2, Low ×1.
- Per player, 12 family tokens with hidden values: 1,1,1,1, 2,2,2, 3,3, 4,4, 5.
- Eruption deck: 12 cards, 3 per slope.
- VP track.

## Rules
**Setup.** Shuffle the eruption deck. Deal 8 cards face-down in a row, E1 to E8, and set the other 4 aside unseen. Player A privately looks at E1, E4, E6 and E7. Player B privately looks at E2, E3, E5 and E8 (a Thue-Morse split, so each player's known positions sum to 18). Both players hold all 12 tokens in hand.

**Turn structure.** There are 8 rounds. In round k, the *herald* is the player who was originally shown Ek. Each round, players act in the order herald, other, herald, other: 2 actions each. Then Ek erupts.

**Actions** (choose one):
- **Place(v, site):** put a hand token of value v face-down on an unburied site. Any number of tokens may share a site.
- **Migrate(site):** move all your tokens on a site one terrace down the same slope. The site must be High or Mid, and the terrace below must be unburied. Tokens never move uphill.
- **Survey(j):** privately look at Ej, where j > k and you have not seen Ej. Your opponent learns j but not the card.
- **Pass:** always legal.

**Eruption of Ek on slope X.**
1. *Census:* reveal every token on X; revealed tokens stay face-up for the rest of the game. Each player's strength is the sum of value × multiplier over their tokens on X. The stronger player gains VP equal to the number of unburied terraces on X: 3, 2 or 1. On a tie, nobody scores.
2. *Lava:* bury the highest unburied terrace of X. Tokens on it are destroyed, and that site is closed for the rest of the game.

A slope gets at most 3 cards, so it can never erupt with no terrace left.

**Information.** Public: all sites, the positions of all tokens, revealed values, buried terraces, revealed eruption cards, every action taken, and which positions each player has seen. Private: the values of your own face-down tokens and your hand, and the contents of the cards you have seen.

**Scoring and end.** After round 8, hold a *final census* on every slope that still has an unburied terrace. Use the same census rule, with VP equal to the number of unburied terraces; there is no lava. Most VP wins. The first tie-break is the higher total value of surviving tokens on the board. If that is also tied, the game is a draw. The game always ends after exactly 32 actions and 8 eruptions.

## Hidden information and chance
- **Hidden from the opponent:** the values of face-down tokens, which tokens are still in hand, and the contents of the eruption cards you have seen. Each player starts knowing 4 of the 8 scheduled eruptions and can learn more by surveying.
- **What chance decides:** only the order of the eruption deck. That decides who knows which threat. Every card is revealed on schedule, one per round, so the uncertainty shrinks steadily. The 4 cards set aside are never needed.
- **Values come out gradually.** Each census reveals one slope's tokens. By the final census, most tokens have already been revealed in earlier censuses, so there is no single big reveal at the end.
- **Why the outcome is not luck.** The card order changes what players know, but the same cards hit both clans. A player who reads the rival's knowledge from their placements, migrations and surveys effectively learns the whole schedule. A player who signals carelessly hands over their half.

## Why it is strategically deep
- **Richness against survival.** High terraces triple a token's census strength but are buried first. Placing a 5 on High just before that slope erupts wins a 3-VP census but loses the 5. Tokens on Low score in many censuses but weakly. A greedy player that maximizes VP now spends its strong tokens and loses the later and final censuses, where most VP is.
- **Herald dilemma.** The herald acts first with private knowledge. Acting on it, for example by migrating off the doomed slope or stacking for its census, reveals the card. The other player answers in the same round and can contest that census. The herald can instead play a 1 as a decoy or wait with Pass, which costs tempo.
- **Survey value.** A survey costs one action and publicly shows what you were curious about. Skipping the action that surveys Ej is itself a signal.
- **Reading the opponent.** From the opponent's placements and migrations you infer both their hidden token values and their knowledge of the schedule. When a census reveals a slope, the values seen there narrow down the values of their remaining face-down tokens elsewhere, because the multiset is fixed.
- **No loops, no dominant line.** Migration only goes downhill, terraces are only ever buried, and tokens are finite, so every action makes irreversible progress. Strength is relative, so every allocation can be countered: matching, abandoning a slope, or baiting.
- **Seat balance.** The Thue-Morse herald split (ABBA BAAB) gives each player equal knowledge and an equal number of first moves. Each round the herald acts first and the informed-against player acts last, so the last-action advantage goes to the player with less information. Tie-breaks are symmetric.

## Closest existing game and how this differs
**El Grande / Area-control majority games with scoring rounds**, and a little **Ra** for its scoring tension. El Grande's scoring is public and on a fixed schedule. Here:
1. When and where scoring happens is hidden information split between the two players, so the main skill is inferring the schedule from the opponent's actions.
2. Influence values are hidden and get revealed one slope at a time.
3. Each scoring event also destroys the strongest position (the top terrace), which creates a tension between richness and survival that majority games do not have.

There is no bidding, betting, bluff-calling or simultaneous reveal. It is also unlike Battleship and Stratego: there is no hidden-piece capture and no guess-the-location mechanic.

## Determinization sampler
For player P, sample in two independent steps.
1. **Opponent's tokens.** The remaining multiset is the opponent's 12 values minus their revealed tokens. Shuffle it and assign values to their face-down board tokens. The rest becomes their hand. Every permutation is consistent, so no rejection is needed.
2. **Eruption cards.** The unseen pool is the 12-card deck minus the revealed cards and minus the cards P has seen. Shuffle the pool and fill the unknown positions among E1–E8. The leftover cards are the 4 set aside. Any fill is consistent, because the opponent's knowledge only shows through their behaviour.
3. **Optional improvement.** Weight each sample by the likelihood of the opponent's past actions under a simple policy, for example "migrates off slopes about to erupt", and resample with importance weights. This step is not required for correctness.

## Size estimate
- **Decisions:** exactly 32 per game, 16 per player.
- **Branching:** Place offers up to (number of distinct values in hand, 5 or fewer) × (unburied sites, 12 or fewer), at most 60. Migrate offers 8 or fewer, Survey 7 or fewer, plus Pass. A typical turn has about 15–45 legal actions, falling as tokens run out and terraces are buried.
- **Distinct action ids:** 60 (Place: 5 values × 12 sites) + 8 (Migrate) + 8 (Survey positions) + 1 (Pass) = 77.
- **State:** 12 sites × per-player token lists, 2 hands, 8 card slots, VP. This is small and fast to simulate.

## Mechanics tags
hidden-allocation, split-knowledge schedule, deduction, signalling, area-majority, tempo, attrition, information-gathering
