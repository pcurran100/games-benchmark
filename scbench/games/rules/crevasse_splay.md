# Crevasse & Splay

Two farmers, Player 0 and Player 1, claim delta plots and hide levee tiles; each round's flood tests the walls, spills held water onward and silts drowned plots.

This version applies one revision to the original design: each player takes **3 actions per round** (not 2), and the crest column gets **+4** inflow (not +2).

## Components
- Board of 5 columns (A–E) by 4 rows (row 1 at the apex, row 4 at the sea): 20 plots, each with silt 0–3 (starts 0).
- Each player: 5 claim markers, 2 breach tokens, and a private bag of 8 levee tiles valued 0, 0, 1, 1, 2, 2, 3, 3. Both bags' contents are public.
- Both players start with 0 points (the design gave Player 1 one point; removed after the seat-balance screen).

## Setup
Player 0 then Player 1 secretly draw 4 random tiles from their own bag. The crest columns of rounds 1 and 2 are revealed (each crest is a uniformly random column).

## Rounds (6)
Base flow is 1 in rounds 1–2, 2 in rounds 3–4, 3 in rounds 5–6.

1. **Draw.** In rounds 2–5, Player 0 then Player 1 secretly draw 1 tile, then the crest column of the next round is revealed. (All 8 tiles are drawn by round 5.)
2. **Actions.** Player 0 starts odd rounds, Player 1 even rounds. Players alternate until each has taken 3 actions. An action is one of:
   - **Claim:** put a marker on any unclaimed plot (levees already there stay). Then choose the plot.
   - **Levee:** choose a tile value from your hand, then put it face-down on an unclaimed plot or a plot you claim (never on a plot the opponent claims). The opponent sees where, not the value.
   - **Breach:** spend a breach token on a plot that has at least one face-up tile and is orthogonally next to a plot you claim. Its highest face-up tile is discarded (ties: the opponent's tile, then the earliest placed).
   - **Pass** (always allowed).
3. **Flood.** Each row-1 plot receives the base flow; the crest column's row-1 plot receives base + 4. Plots are resolved row 1 to row 4, and A to E within a row. When water w > 0 reaches a plot, all its tiles flip face-up. Its wall W is the sum of its tiles.
   - **w > W: the plot floods.** Its tiles are discarded and its silt rises by 1 (max 3). Then w−1 water flows to the plot directly below (from row 4 it drains to the sea).
   - **w ≤ W: the plot holds.** Its tiles stay face-up. Its controller sends all w water diagonally down-left or down-right (one row lower, one column over). At column A or E only one direction exists; from row 4 the water drains to the sea. Both are automatic.
   - **Controller:** the owner if claimed; otherwise the player whose tiles there total more; on a tie, the owner of the earliest-placed tile still there.
   - Water arriving from several sources adds up.
4. **Harvest.** Each claimed plot that did not flood this round scores 1 + its silt for its owner.

## End
After the round-6 harvest the higher score wins. Ties: more total silt on your claimed plots, then Player 0.

## Information
Public: all claims, breaches, passes, spill choices, crests, every flipped or discarded tile, and both players' hand counts, bag counts, markers and breach tokens. Private: your hand, your draws, and the values of your own face-down tiles. You see where the opponent's face-down tiles lie, but not their values; their 8-tile set is public, so revealed tiles narrow down what remains.

