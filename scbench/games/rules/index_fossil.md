# Index Fossil

Players are numbered Player 0 (moves first) and Player 1.

## Components
- 30 fossil tiles: 5 species, 6 identical tiles each: Ammonite (A), Brachiopod (B), Crinoid (C), Dinosaur (D), Eurypterid (E).
- Lineages: every ordered chain of 4 distinct species (120 in total, e.g. Dinosaur -> Ammonite -> Eurypterid -> Brachiopod).
- 5 columns in a row, numbered 1 to 5; one Relay token; a 2-slot face-up market.

## Setup
Shuffle the tiles. Place 1 tile face-up as the bottom (seed) of each column. Deal each player a hand of 4 tiles. Put 2 tiles face-up in market slots 1 and 2. Remove 1 tile face-down; nobody ever learns it. The remaining 14 tiles form the face-down deck. Each player gets a secret lineage; the two lineages are always different. The Relay starts on column 3.

## Turn
Players alternate turns, Player 0 first. Each turn has two steps.
1. **Deposit (required).** Choose a species from your hand and a column within one step of the Relay (column r-1, r or r+1, if it exists). Put the tile face-up on top of that column, then move the Relay to that column.
2. **Draw (while supply remains).** Take the tile in market slot 1 or slot 2 (if filled), or the top tile of the deck (if not empty). After taking a market tile, that slot is refilled face-up from the deck; if the deck is empty it stays empty. A deck draw is seen only by you. If only one draw option exists, it is taken automatically.

## Actions
A deposit is "Deposit <species> on column <n>". A draw is "Take <species> from market slot 1/2" or "Draw the top tile of the deck".

## Information
Everyone sees all columns, the market, the Relay, hand sizes, deck size and which market tiles each player took. You see only your own hand, your own deck draws and your own lineage.

## End
Exactly 16 draws happen (8 per player), one after each of the first 16 deposits. Afterwards players keep depositing without drawing until both hands are empty: exactly 24 deposits (12 each). Then lineages are revealed.

## Scoring
Read each column from the bottom up. A **step** is a tile lying directly on a tile whose species comes earlier in your lineage (not necessarily immediately earlier). A **run** is a maximal stretch of 2 or more stacked tiles, each a step on the one below. For lineage D -> A -> E -> B, the stacks D-A, A-B, D-E-B and D-A-E-B are runs, but A-D and D-C are not; in D-E-A the run is just D-E. Each run scores by its number of steps:
- 1 step = 1 point
- 2 steps = 3 points
- 3 steps = 6 points

Add up your runs in all columns (seeds count). Both players may score from the same tiles. The higher total wins. On a tie, the player with the longer single run (in steps) wins. If that is also tied, the game is a draw.
