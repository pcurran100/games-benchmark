# Canker & Comb

Two beekeepers, Player 0 and Player 1, share a row of {N} spots (1 to {N}) for {S} seasons. Each spot holds a living tree or a stump.

## Trees
Every tree has a hidden **rot** (0 and up) and a hidden **strain** (copper or sulphur). A tree is **clean** at rot 0-2, **pale** at rot 3 and **sporing** at rot 4 or more. At the start every spot gets a tree with rot 0-4 (chances 3, 3, 2, 1, 1 in 10) and a random strain. Strain never changes; rot changes only by the rules below, so old observations can be projected forward.

## Keepers and hives
Player 0's keeper starts on spot 1, Player 1's on spot {N}. Each player owns {H} hives, all in the shed at the start. A hive on spot h **covers** spots h-1, h, h+1.

## Seasons
Each season starts with the weather: dry (chance 2/3), copper-damp (1/6) or sulphur-damp (1/6). Player 0 moves first in odd seasons, Player 1 in even seasons; players alternate until each has taken {T} turns ({T2} turns per season).

## A turn
Move your keeper 0, 1 or 2 spots left or right (staying on the row), then act on the keeper's new spot:
- **Scout** (any spot): you privately learn the tree's rot, and its strain only if it is sporing (rot 4+). A stump shows nothing.
- **Spray copper / spray sulphur** (living tree): if the strain matches, rot -2 (not below 0). Nobody is told whether it worked.
- **Harvest** (living tree not yet harvested this season): you gain 3/3/2/1/0 fruit for rot 0/1/2/3/4+ (announced), then the tree gets +1 rot.
- **Hive** (living tree without a hive): place a hive from your shed; if your shed is empty, your oldest placed hive moves here.

**Hum:** after the act, every hive covering the acted-on spot announces the number of clean and of sporing living trees it covers.
**Gust:** then a random spot w is drawn and the game announces the number of sporing living trees on w-1..w+1 and the strain of each of them.

## Season end (all steps use the values at the start of the season end)
1. Each hive, in spot order: if a living tree it covers is sporing, the hive is **dusted** and the announcement names the sporing strains; otherwise its owner gains honey equal to the number of clean trees it covers (announced).
2. From season 3 on, each player privately learns which of their patron spots hold a clean living tree; each gives that player +2 hidden patron points.
3. Every living tree's rot changes by the sum of (not below 0): +1 per dusted hive covering it whose named strains include its strain; +1 per adjacent stump; +1 if the weather matches its strain (copper-damp for copper, sulphur-damp for sulphur) and its rot is 1+; +1 if its rot is 3+; -1 if its rot is 0-2 and an undusted hive covers it.
4. Trees at rot 6+ wither into stumps (announced); a hive on them returns to its owner's shed. A stump that withered two season ends ago sprouts a sapling with a hidden rot 0-2 and strain (uniform); only the sprouting is announced.
5. Harvest marks are cleared.
Steps 3-5 are skipped after the last season.

## Patrons
After season 2 ends, Player 0 secretly picks {K} distinct spots, one decision each, then Player 1 does the same. Both may pick the same spot.

## End
After season {S} the higher total of fruit + honey + patron points wins; Player 1 adds 0.5 (no ties).

## What you can see
The position shows trees and stumps, hives (oldest first), keepers, this season's weather and harvest marks, fruit, honey, your patron spots and points. Everything else (rot, strain, sapling ages, past weather, hives, sprays, harvests, hums, gusts, honey, dust, withers, your scouts) appears only once, in the log.
