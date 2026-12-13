# Calving Season

Two players: **Player 0** (moves first) and **Player 1**.

## Components
- 8 ice blocks in a row, positions 1-8 (1 = landward, 8 = seaward).
- 20 depth cards: values -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, two copies of each.
- Each player starts with 15 coins and 1 calving token.

## Setup
Shuffle the cards. Under each block deal one face-down *North* card and one face-down *South* card (16 cards). The other 4 cards are set aside face-down; nobody ever sees them and they do not affect play. Player 0 sees every North card; Player 1 sees every South card. A block's **value** is North + South (-6 to 12).

## Turns
There are exactly 8 turns; each turn removes one block. Player 0 is the auctioneer on turns 1, 3, 5, 7 and Player 1 on turns 2, 4, 6, 8. The other player is the responder.

1. *Select:* the auctioneer picks one open block and either
   - **Auction** it (go to step 2), or
   - **Calve** it, if they still have their calving token: the token is spent, the block is discarded, and both its cards are revealed to both players. The turn ends.
2. *Price:* the auctioneer names an integer price p from 0 to 12, no higher than their own coins.
3. *Respond:* the responder chooses
   - **Buy:** pay p coins to the auctioneer and take the block (only if the responder has at least p coins), or
   - **Refuse:** the auctioneer must take the block and pay p coins to the bank.

An owned block stays in its position. Its cards stay hidden: each player still knows only their own half.

## Information
Every selection, price, response and coin total is public. Calved blocks are fully revealed. You never see the opponent's half of a non-calved block or the set-aside cards until the game ends. Because the deck is public, your own 8 cards tell you which 12 cards the opponent's 8 halves (plus the 4 set-aside) come from.

## Scoring and end
After turn 8, all cards are revealed. Each player scores:
- their coins,
- plus the total value of the blocks they own,
- plus a **shelf bonus**: for each maximal run of k >= 2 blocks they own in adjacent positions, k - 1 points. A calved, open or opponent's block breaks a run.

Higher score wins. If scores tie, the player with more coins wins. If coins also tie, the game is a draw.

## Hints
In score difference, Buy is worth V - 2p to the responder and Refuse is worth p - V, so with full knowledge Buy is better exactly when V > 1.5p. Prices, lot choices and Buy/Refuse decisions all leak information about each player's hidden halves.
