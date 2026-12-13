# Calving Season

## Pitch (2 sentences)
Two surveyors take turns auctioning blocks of a dying glacier. Each surveyor has sounded only one face of every block, and whoever names the price must keep the block at that price if the rival refuses it.

## Components
- 8 ice blocks laid in a row, positions 1-8 (1 = landward, 8 = seaward).
- 20 depth cards: values -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, two copies of each.
- Coins: 15 per player.
- 2 calving tokens, one per player.

## Rules
**Setup.** Shuffle the 20 depth cards. Under each block, deal one face-down *North* card and one face-down *South* card. That uses 16 cards. The other 4 go face-down out of play and nobody sees them. Player N looks at every North card and player S looks at every South card. A block's **value** is North + South, so it ranges from -6 to 12. Each player starts with 15 coins and 1 calving token. N is the first auctioneer.

**Turn structure.** There are exactly 8 turns, and each turn removes one block. The auctioneer role alternates every turn, so each player is auctioneer 4 times.

**Actions.**
1. *Select:* the auctioneer chooses one remaining block and either
   - **Auction** it (go to step 2), or
   - **Calve** it, if they still have their calving token. They spend the token, the block is discarded, and both of its cards are revealed to both players. The turn ends.
2. *Price:* the auctioneer names an integer price p from 0 to 12, with p no higher than the auctioneer's own coins.
3. *Respond:* the other player chooses:
   - **Buy:** pay p coins to the auctioneer and take the block. Only legal if the responder has at least p coins.
   - **Refuse:** the auctioneer must take the block and pay p coins to the bank.

A taken block stays in its position, owned face-down. Its cards stay hidden, and each player still knows only their own half.

**Information.** Every selection, price, response and coin total is public. Calved blocks are fully revealed. A player never sees the opponent's half of a block or the 4 set-aside cards until the game ends.

**Scoring and end.** After the 8th turn, reveal everything. Each player scores:
- coins,
- plus the total value of the blocks they own,
- plus a **shelf bonus**: for each maximal run of k >= 2 blocks they own in adjacent positions, k - 1 points. A calved block or the opponent's block breaks a run.

The higher score wins. If scores are tied, the player with more coins wins. If that is also tied, the game is a draw.

## Hidden information and chance
- N privately knows the 8 North cards and S privately knows the 8 South cards. Each player is missing exactly the half of every block the other one knows. Neither player knows the 4 set-aside cards.
- Chance decides only the deal: which values sit where and which 4 values are missing. The deck makeup is public, so your own 8 cards limit the opponent's 8 to the remaining 12 cards. Holding many high cards tells you the rival's halves are probably low.
- Both players face the same structural uncertainty, one unknown card per block. The auctioneer role alternates evenly and every price is chosen by a player. Chance therefore shapes what each player knows rather than handing anyone a material edge. Whoever prices better and reads the rival better wins.

## Why it is strategically deep
- **The price reveals information.** With full knowledge, the responder buys exactly when V > 1.5p, so the best price is about 2V/3. A price is therefore a signal of the auctioneer's own half. Pricing honestly gives your hand away. Pricing deceptively risks being stuck with a bad block or selling a good one too cheaply.
- **Choosing the lot reveals information.** Which block you put up, and when, hints at your half. Putting a block up early because of its position (for the shelf bonus) can hide your real reason.
- **Refusing reveals information.** A Buy or Refuse tells the auctioneer whether the responder's half is above or below what the price implies. That reshapes how both players value the remaining blocks, because the opponent's cards come from a fixed known pool.
- **Calving is a trade-off.** It is a free turn that gives up an auction and reveals true values to both players. It can break the rival's shelf, get rid of a block you suspect is very negative, or test a hypothesis. But it hands the opponent the same information.
- **Coins limit what you can do.** Prices are capped by the auctioneer's coins, and Buy requires the responder's coins. Running low on coins limits your future threats, so spending is about timing as well as value.
- There is no dominant strategy. Always refusing lets the rival set prices that dump bad blocks on you. Always buying lets the rival overcharge. A fixed pricing rule is easy to read and exploit.

## Closest existing game and how this differs
The closest is the **fixed-price auction in Modern Art**: the auctioneer names a price, and if nobody buys, the auctioneer must buy the item. Calving Season differs in these ways:
1. **Values are hidden and split in two.** A lot's value is the sum of two cards, one known only to each player, so neither side can value it alone. In Modern Art, values come from public market trends.
2. **The whole game is this one pricing duel,** repeated 8 times with alternating roles. It has no auction-type cards and no market rounds.
3. **The value pool is fixed and public**, so pricing turns into deduction about the opponent's cards.
4. **Position matters on the board**: the shelf bonus and calving add spatial play and a way to reveal information.

It is not a sealed-bid or bidding-war auction. There is a single take-it-or-leave-it price with a forced fallback.

## Determinization sampler
From player N's view, the known cards are N's 8 North cards plus the revealed cards of any calved blocks. The unknown pool is the 20 cards minus the known ones: 12 cards, fewer once blocks are calved.
1. Shuffle the unknown pool and deal one card as the South card of each unrevealed block. The leftover 4 cards are the set-aside cards.
2. Optionally, weight or reject samples that fit badly with observed responses, for example "S bought at p even though N's half plus that South card would be very low." Hard constraints come only from revealed cards, so every uniform sample is legal and rejection is never forced.

The sample space is small (at most 12!/(8!·4!) times the permutations, with heavy duplication from the paired copies), so uniform sampling is trivial and exact. Belief-weighted sampling, such as importance weights from a model of opponent pricing, can be added without any feasibility problems.

## Size estimate
- **Decisions per game:** 8 turns with up to 3 decisions each (select, price, respond), so 22-24 decisions. Each calve saves 2 decisions.
- **Branching:** select has 1-16 options (auction or calve per remaining block), price has 1-13, respond has 1-2. The typical branching factor is about 6-8.
- **Action ids:** 31 in total.
  - 0-7: auction block i.
  - 8-15: calve block i.
  - 16-28: price 0-12.
  - 29: Buy.
  - 30: Refuse.
- **Chance:** one deal at the start, 20!/(2^10) arrangements, sampled as a single chance node or as a sequence of card deals.
- **State:** 16 card slots, 8 ownership flags, 2 coin counts, 2 tokens, and the turn and phase. The game always ends after exactly 8 turns, so it is bounded at 24 decisions.

## Mechanics tags
split-information, fixed-price-auction, forced-purchase, signalling, deduction, card-counting, adjacency-scoring, budget-management, information-revelation
