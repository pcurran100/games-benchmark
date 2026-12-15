# Shelfmark

Players: Player 0 (moves first) and Player 1. Players pack face-down tiles with secret seals into a shared 7x7 grid. Complete rows and columns pay every tile touching them.

## Components
- A 7x7 grid: columns A-G (left to right), rows 1-7 (top to bottom). Its 7 rows and 7 columns are the 14 **lines**.
- Each player has the same 11 tiles: 1 **Patch** (1 cell, never sealed), 4 **Dominoes** D1-D4 (2 cells), 3 **Bars** B1-B3 (3 in a straight line) and 3 **Hooks** H1-H3 (L-shape: a 2x2 box missing one corner).
- Each player has 12 seal chits: 0,0,0,1,1,1,2,2,2,3,3,3. A 0 is a **forgery**.
- Each player has 3 audit tokens.

## Setup
Each player secretly sets aside 2 random chits of their own. Those are never used. The other 10 form their secret **reserve**. Player 1 receives 0.5 points of compensation.

## Your turn: do exactly one of
1. **Place** (several decisions in a row):
   - pick a shape: Patch, horizontal or vertical Domino, horizontal or vertical Bar, or a Hook in one of 4 orientations (named by its missing corner). You use your lowest-numbered unplaced tile of that type;
   - pick the **anchor row**, then the **anchor column**. The anchor is the top-left cell of the tile's bounding box (for a Hook missing its top-left corner, that is the empty corner of its 2x2 box). Every covered cell must be on the grid and empty. No adjacency is needed. Only options that lead to a legal placement are offered;
   - except for the Patch, pick a seal value from your reserve. It is attached face-down and leaves your reserve.
2. **Audit**: spend an audit token to inspect one of the opponent's sealed tiles on the grid that has not been audited yet.
   - Forgery (seal 0): announced publicly. The tile is removed from the game, its cells become empty, and you score +2.
   - Otherwise "genuine" is announced. Only you see the value. The owner is told you now know it. The tile is marked audited and cannot be audited again.
3. **Pass**: only allowed when you have no legal placement.

## Information
Everyone sees every completed placement (tile, orientation, cells), every audit target and public result, and every pass. The opponent does not see your shape, row and column choices until your placement is complete, and never sees your seals. You know your own reserve, set-aside chits, each of your tiles' seals, and the values you saw in your audits.

The position display shows only which player owns each cell, an audited mark (*), the complete lines, your current reserve, audit tokens, and forgery bonus points. It does **not** show seal values (not even your own), audit results, which tile is which, or which tiles remain unplaced: those you must remember from the history.

## End and scoring
The game ends after two passes in a row (for example once neither player can place). Then all seals are revealed.
- A line is **complete** when all 7 of its cells are filled.
- Each sealed tile scores **seal x (number of complete lines it touches)**. A tile touches a line if any of its cells lies in it (a horizontal Bar touches 1 row and 3 columns). Patches and forgeries score 0.
- Plus 2 points per forgery you exposed. Player 1 adds 0.5.

The higher total wins (no ties are possible).

## Tip
Every complete line pays both players. An isolated empty cell can only be filled by a Patch, so once both Patches are used it kills its row and column for good.
