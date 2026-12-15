# Waggle Toll

Two beekeepers race to claim the richest of fourteen face-down meadows. Player 0 is **West** (moves first) and Player 1 is **East**. Scouting shows you two meadows privately, but your opponent then chooses whether their **Sum** or their **Gap** is announced to both players.

## Components
- 14 meadows in a row, M1 (west) to M14 (east). West's apiary lies beyond M1, East's beyond M14.
- 18 flower tiles with the distinct values 1 to 18.
- Each player: 6 hives and 6 dance tokens. Honey scores are integers and may go negative.

## Setup
Shuffle the tiles. Place one face-down on each meadow (nobody sees them) and deal 2 to each player as a private **reserve**. Reserve tiles are never scored; they only tell you which values are not on the board. West starts with 0 honey and East with 2.

## Turns
Players alternate turns, West first. A player with no hives left is skipped (the other player keeps taking turns). On your turn take exactly one action:

**Claim.** Put one of your hives on an unclaimed meadow. Its tile is flipped face-up for both players and you gain honey equal to its value. **Toll:** you pay 2 honey to the opponent for each opponent hive between your apiary and that meadow. For West these are East hives on lower-numbered meadows; for East, West hives on higher-numbered meadows.

**Scout** (needs a dance token). This takes three decisions:
1. You spend a dance token and choose an unclaimed meadow.
2. You choose a different unclaimed meadow. You may pick meadows you have seen before. You privately see both values.
3. Your opponent, the **tollkeeper**, chooses **Sum** or **Gap**. The game then truthfully announces to both players either the sum of the two values or the absolute difference between them.

A player with no dance tokens must claim.

**Scouting floor.** Claims may not run ahead of scouts: you may claim only if the number of hives you have already placed is at most the number of dance tokens you have spent. (Your first claim needs no scout, your second needs 1, ..., your sixth needs 5.) Otherwise you must scout. So each player scouts at least 5 times. Any token still held when your last hive is placed is lost.

## Information
- Public: every action (which meadows each player scouted, the tollkeeper's choice and the announced number), every claim and flipped value, honey, and the counts of hives and tokens.
- Private: your reserve tiles and the values you saw while scouting.
- The displayed position shows only the meadows (hives and face-up values), honey, hives and tokens left, and your own reserve. Scouted values and announcements are **not** shown again. They exist only in the game history, so you must remember them.

Deduction tips: once a meadow is flipped, an earlier Sum involving it gives its partner exactly, and a Gap leaves at most two possibilities. Values on the board are 1-18 minus the face-up tiles, your reserve and anything else you know.

## End and scoring
The game ends when all 12 hives are placed. Two meadows stay unclaimed and are never scored. The player with more honey wins. Equal honey is a draw.

A game has 12 claims and 10 to 12 scouts (three decisions each), so 42 to 48 decisions.
