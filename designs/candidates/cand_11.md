# Notch & Foil

## Pitch (2 sentences)
Two smuggling gangs land cargo in a shared cove, and every landing goes on a split tally: the notch (how much was landed) is public, but the foil (which good it was) stays hidden until the next tide. Goods that land least sell highest, so each gang tries to work out what the other is running, flood those goods to crash their price, and slip its own cargo in quietly.

## Components
- 24 cargo cards: 4 goods (Brandy, Tea, Lace, Tobacco) x quantities 1-6. Each card is unique.
- A tally board showing each player's landing line (face-down or face-up cards with public quantities).
- Price table by supply rank: 5 / 3 / 1 / 0.

## Rules
**Setup.** Shuffle the cards. Deal 8 to each player as a private hand. Put the remaining 8 face-down as the Wreck. Nobody ever sees the Wreck.

**Turn structure.** The game lasts exactly 8 rounds. In each round, both players choose an action secretly. P1 chooses first and P2 does not see P1's choice. Then both actions resolve at the same time. Every action uses up exactly one card from hand, so hands run out after round 8.

**Actions** (pick one):
1. **LAND c**: put card c face-down at the end of your landing line. Its quantity is announced to both players. Its good stays hidden.
2. **INFORM c, g**: discard card c face-down. It never scores and is never revealed. Then name a good g. After both actions resolve, the opponent privately tells you how many cards of good g are left in their hand. You choose c and g as two separate decisions.

**Tide.** At the end of round r, every card landed in round r-1 is turned face-up. At the end of round 8, all landed cards are turned face-up. Discards and the Wreck stay hidden for the whole game.

**Information.** Each player always knows their own hand and discards. Both players see every landed quantity, every face-up good, which action type each player chose, and the good named in each INFORM. The count answered to an INFORM is seen only by the player who asked. Each player also knows the opponent's hand size and discard count.

**Scoring and end.** After round 8, total the landed quantity of each good, counting both players' cards. Rank the goods from lowest total to highest. The ranks give prices 5, 3, 1, 0. If goods tie, each of them gets the lowest price among the ranks they share. For example, two goods tied for lowest supply both get 3. A good with no landings is still ranked. Each landed card scores its good's price for the player who landed it, so quantity does not multiply the score. The higher total wins.

**Tie-break.** The player with more landed cards in the lowest-priced good wins. These are the cards that took on crashing the market. If that is also tied, the game is a draw.

**Bound.** Exactly 8 rounds. Each player makes 1 decision per LAND round and 2 per INFORM round, so each player makes 8-16 decisions.

## Hidden information and chance
- **Hidden from the opponent:** your hand, the goods of your face-down landed cards (at most one round old, plus your last landing at the end), your discards, and the answers you got to your INFORMs. The Wreck is hidden from both players. Because of it, neither player can work out the opponent's hand by subtraction.
- **What chance decides:** only the deal, meaning which goods and quantities each player holds and which 8 cards drop out.
- **Why chance shapes knowledge more than the result:** a card's score depends only on its good's final price, not its quantity. High quantities are good for crashing a market and bad for your own goods. Low quantities are good for quiet scoring. A "strong" or "weak" hand is therefore double-edged, and how it plays out depends on timing and reading the opponent. Hidden goods come out gradually: every landing is revealed one round later, and INFORM answers narrow the opponent's hand. At the end, only the last round's two landings are revealed, which is 2 of at most 16 landed cards, so there is no big final swing. The game is symmetric and moves are simultaneous, so neither seat has a structural advantage.

## Why it is strategically deep
- **Scoring versus revealing.** Landing a low-quantity card in a scarce good scores well. But its good is revealed next round, and then the opponent can crash that good by flooding it with high quantities. Landing late is safer, but every card must be used by round 8, so the order you play your cards is the core skill.
- **Denial costs points.** A crashing card usually scores 0 for you. If you also hold that good, crashing it hurts your own landings. A one-move greedy player keeps landing whatever is scarce right now. It shows its hand and gets crashed. It also spends its high quantities too early or never, when it should keep them back to threaten a crash.
- **Reading public quantities.** A landed 6 probably means a crash into a good the lander does not care about. A landed 1 is probably a scoring card. Players can bluff by doing the opposite, such as quietly crashing with small quantities or scoring with a 6 in a good that is already scarce.
- **Information has a price.** INFORM gives up a landing to learn something. It is also a way to get rid of a card that would only add supply to your own good. Which good you name is public, so the question itself tells the opponent something.
- **No dominant strategy.** Revealing early lets the opponent respond. Holding back leaves you a hand of forced late landings. Crashing costs points. Hoarding one good makes you an easy target. Which line is best depends on what you believe about the opponent's hand, and that belief is built from quantities, tides, informs and card counting.
- **No loops.** Landings only accumulate and hands only shrink.

## Closest existing game and how this differs
The closest is **Modern Art** and stock-manipulation games like **Hab & Gut**, where card plays move public values. The differences are concrete:
- Here, scarcity sets value, not popularity.
- Every play splits into a public magnitude and a hidden identity that becomes public one round later. In Modern Art the artist is public. In Hab & Gut the influence is public and only holdings are hidden.
- There are no auctions, bids or money. The only choice is when to commit which card, made simultaneously each round.
- A card's own size works against its owner, because quantity adds supply but not score.

The game is unlike sealed-bid games such as Goofspiel. There are no prizes to win, and nobody wins a round by playing higher.

## Determinization sampler
From player i's view, the unknown pool is all 24 cards minus i's hand, i's discards and all face-up cards. Hidden opponent slots are:
- each face-down landed card, with its quantity known;
- the opponent's discards, count known;
- the opponent's hand, size known;
- the Wreck, 8 cards.

To sample:
1. Fill each face-down landed slot with a random unknown card of the announced quantity, without replacement.
2. Shuffle the rest and deal it to the opponent's discards, hand and Wreck.
3. Check every INFORM answer i received at round t. Count the good-g cards that were in the opponent's hand then: the cards still in hand, plus the cards landed or discarded after round t. If any count is wrong, reject and resample.

At most a few INFORMs happen per game, and the pool has at most 16 cards, so rejection sampling is fast. Exact enumeration with per-good counts is also possible.

## Size estimate
- **Decisions:** 16-32 per game, typically about 20. Every round has 2 action choices, plus a good choice for each INFORM.
- **Branching:** the first decision of a round has up to 8 LAND options plus up to 8 INFORM-card options, so 16 or fewer. It shrinks every round. The good choice has 4 options.
- **Distinct action ids:** 24 (LAND card) + 24 (INFORM with card) + 4 (name good) = 52.
- **State:** 24 card locations, plus the round number and the INFORM log.

## Mechanics tags
hidden-identity-public-magnitude, simultaneous-commitment, delayed-reveal, market-manipulation, scarcity-pricing, denial, card-counting, deduction, tempo
