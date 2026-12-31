# Waggle Toll (long form)

Two beekeepers harvest a long valley over {SEASONS} seasons. Player 0 is **West** and Player 1 is **East**. The valley has {NB} blocks of 8 face-down meadows (blocks A to {LAST}; block F's meadows are F1, west, to F8, east). Each meadow holds a flower value from 1 to 18, drawn at random when the game starts; values never change. Each season opens one block, and every block is opened **twice**: what you learn about a block on its first visit decides its second visit, about {NB} seasons later.

## Schedule (public)
Seasons 1 to {GAP} open blocks A, B, ... for the first time. After that, seasons alternate between the next first visit and the second visit of the block opened {GAP} first-visits earlier, until every block has been opened twice. Each season's announcement says which block opens and whether it is the first or second visit.

## Surveys (private)
At the start each player privately learns the value of one random meadow in every block. Before every later season each player privately learns the values of 2 random meadows in one random block. A survey may repeat something you know.

## A season
- Each player has 3 hives and 3 dance tokens for the season. West's apiary lies beyond meadow 1 of the open block, East's beyond meadow 8. Player 0 moves first in odd seasons, Player 1 in even seasons. Players alternate turns; a player with no hives left is skipped.
- On your turn take exactly one action in the open block:
  - **Claim.** Put a hive on an unclaimed meadow. Its value is flipped face-up for both players and you gain that much honey. **Toll:** you pay 2 honey to the opponent for each opponent hive between your apiary and that meadow.
  - **Scout** (needs a dance token). Three decisions: you spend a token and choose an unclaimed meadow; you choose a second unclaimed meadow (you may pick meadows you have seen before) and privately see both values; then your opponent, the **tollkeeper**, chooses **Sum** or **Gap**, and the game announces to both players either the sum of the two values or the absolute difference.
- **Scouting floor:** you may claim only if the hives you have placed this season are at most the dance tokens you have spent (your second claim needs 1 scout first, your third needs 2). A player with no dance tokens must claim. Tokens still held when your last hive is placed are lost.
- The season ends when all 6 hives are placed. The hives go home and the 8 meadows are turned face-down again, with their values unchanged. Honey carries over.

## Winning
After the last season the player with more honey wins. Equal honey is a draw.

## What you can see
The position shows only the open block (its claimed meadows with their values), honey, and this season's hives and tokens. Values flipped in earlier seasons, your surveys, your scouted values and all Sum/Gap announcements appear once, in the game log, and must be remembered.
