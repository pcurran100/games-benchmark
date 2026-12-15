# Shelfmark

## Pitch (2 sentences)
Two archivists pack face-down document tiles into a shared 7x7 archive. Each tile carries a secret seal: a value from 1 to 3, or 0 for a forgery. A filled row or column pays every tile touching it, so each player works to complete the lines that hold their real documents, leaves holes that nothing can fill in the lines that would pay the opponent, and spends a few audits hunting forgeries, which tears holes back into the shelves.

## Components
- A 7x7 grid (the archive). Rows and columns are its 14 **lines**.
- Each player has the same public set of 11 tiles in their own colour: 1 **Patch** (monomino, never sealed), 4 **Dominoes**, 3 **Bars** (straight tromino) and 3 **Hooks** (L-tromino). That is 27 cells per player.
- Each player has 12 seal chits: 0,0,0,1,1,1,2,2,2,3,3,3.
- Audit tokens: 3 for Player 1 and 3 for Player 2.

## Rules
**Setup.** Each player shuffles their own 12 seals and draws 10 into a secret **reserve**. The other 2 seals are set aside face-down. Only their owner may look at them, and they are never used. The grid starts empty. Player 1 moves first. Player 2 receives 0.5 points of compensation, which also rules out ties.

**Turn structure.** Players alternate turns. On your turn you take exactly one of the following actions:

1. **Place.** Choose an unplaced tile and an orientation: Patch 1, Domino 2, Bar 2 or Hook 4 orientations. Choose an anchor cell, which is the top-left cell of the tile's bounding box. Every covered cell must be on the grid and empty. Nothing needs to be adjacent. If the tile is not the Patch, you then secretly choose a seal from your reserve and attach it face-down. Each placed tile uses up one seal.
2. **Audit.** You need an audit token, and the opponent must have a sealed tile on the grid that has not been audited yet. Spend the token and name one such tile. You alone see its seal.
   - If the seal is **0 (forgery)**, this is announced publicly. The tile is removed, its cells become empty and it is out of the game. You score +2 at once.
   - Otherwise only "genuine" is announced. The tile is marked audited and cannot be audited again. The opponent knows that you now know its value.
3. **Pass.** You may pass only when you have no legal placement.

You must place a tile if you can, unless you choose to audit.

**Information.** Both players see every placement (tile, orientation and cells), every audit target and its public result (forgery or genuine), and every pass. You privately know your own reserve, your set-aside seals, the seal on each of your tiles, and the values you saw in your own audits. The position display shows each cell's owner and the audited marks, but never any seal values, including your own.

**End.** The game ends after two passes in a row, which also happens once both players run out of tiles. It always ends within 62 turns: at most 22 placements, 6 audits, and passes that only happen when a player cannot place.

**Scoring.** A line is **complete** when all 7 of its cells are filled. Each sealed tile scores *seal x (number of complete lines it touches)*. A tile touches a line if any of its cells lie in it. A horizontal Bar touches 1 row and 3 columns, so it can touch up to 4 complete lines. Add +2 for each forgery you exposed. Seals are revealed for scoring, and the higher total wins.

## Hidden information and chance
- **Hidden from the opponent:** the seal on each of your unaudited tiles, the contents of your reserve, and your 2 set-aside seals. Because you set 2 seals aside, you hold between one and three forgeries, and the opponent does not know how many.
- **Chance:** only the seal shuffle at setup. Every player has the same 12-chit set, so the shuffle mainly decides what the opponent cannot know: how many 0s and 3s you have to work with. Its effect on score is small. The 2 set-aside seals change your total seal value by at most +/-3 around the average. Points come from line multipliers that both players build together over about 20 placements, so packing skill decides the game, not the deal.
- **Gradual uncovering:** information comes out a little at a time. Audits reveal one value each. Exposed forgeries shrink the set of possible values. Placement behaviour also gives information away, for example a player fighting to complete one particular row. The final reveal only confirms what a careful player has already narrowed down.

## Why it is strategically deep
- **Shared lines, opposed interests.** Every complete line pays both players. You want to complete lines where your sealed value beats the opponent's, and to spoil lines where theirs is higher. A spoiled line is one with an empty cell that cannot be filled. A single isolated hole can only be filled by one of the two Patches, so leaving such a hole is a cheap and permanent way to kill a row and a column at once. Deciding *which* lines to kill requires estimating the opponent's hidden seals.
- **Seal timing versus packing.** Putting a 3 down early on a line that looks safe secures value. Keeping your 3s for later risks getting boxed out, because 54 tile-cells compete for 49 grid cells and someone will be left with tiles that do not fit. Forgeries must go somewhere. A forgery is ideal for blocking, or for completing a line where you are ahead, but an audit that removes it re-opens the line.
- **Audits change the board.** An audit uses a tempo, because it replaces a placement. If it finds a forgery, it scores and also tears a 1-3 cell hole into the opponent's structure. That hole may be refillable by the right remaining tile, or it may be impossible to fill. A wasted audit gives the opponent a free placement and tells them which of their tiles you consider suspicious.
- **No dominant strategy.** Pure line completion lets the opponent pile value onto your lines. Pure spoiling scores little. Hiding 0s in key blocking spots tempts audits. Spreading 3s across many lines dilutes multipliers. Two plans are often equally good: building a dense corner where a high seal touches several lines, or spoiling the opponent's lines from a distance. Patch timing, and which tiles you save for which holes, keep the choice of move flexible.
- **Greedy play is exploitable.** A one-step greedy player completes lines as soon as possible. That pays the opponent too. It also never sets up a hole that only its own remaining tiles can fill, and it never saves the Patch for a decisive moment.

## What a player must remember
- **Your own seals, tile by tile.** The position shows only face-down tiles, so the board does not tell you whether your tile in row 4 is a 3 or a forgery. Every complete-or-spoil decision depends on this. A player who forgets it effectively plays at random about which lines to support, and loses most of the line value.
- **Audit results you saw.** The values of genuine tiles you audited appear only in your history. The board shows an "audited" mark, not the number. They tell you which opponent lines are worth spoiling.
- **Counting the opponent's seals.** The opponent's set is 0,0,0,1,1,1,2,2,2,3,3,3. Subtract their exposed forgeries and the values you saw in audits. That narrows what their unaudited tiles and remaining tiles can hold, for example "two forgeries are gone, so at most one 0 is left, so auditing again is unlikely to pay off". Forgetting this leads to wasted audits, each costing a tempo plus the 2-point bounty you hoped for.
- **Behavioural tells from earlier turns.** Remember which tiles the opponent placed early and in contested spots, and which lines they pushed to complete or chose to spoil. These hint at where their 3s and 0s are, and the hints are not visible in the final shape.
- **Remaining tile inventories, and whether each Patch is used.** These decide whether a hole is permanent. Pieces merge visually on the owner-only display, and removed forgeries leave no trace, so this has to be counted from the history.
- **Rough cost of forgetting:** a player who keeps all of the above should beat an equally strong player who sees only the current position by a clear margin. Most of the gap comes from misjudged spoil and complete decisions and from wasted audits.

## Closest existing game and how this differs
The closest game is **Blokus**, with some flavour of **Patchwork**: polyominoes placed into limited space, where blocking and saving room both matter. The differences are:
1. **Scoring.** Points come from complete lines that pay *both* players according to hidden per-tile values. This is not area covered and not pieces left over, and it creates a cooperate-or-spoil decision about every line.
2. **Placement rules.** There is no corner-contact rule. The spatial weapon is the hole that cannot be filled, made possible by having almost no monominoes.
3. **Hidden values.** Each tile carries a hidden value that its owner chooses as they place it.
4. **Audits.** A player can remove forged tiles from the board, which re-opens space. Packing is therefore not monotone in a trivial way, yet the game is still bounded.

Audits are not bluff-calling. There is no claim to challenge. Each audit is a limited, tempo-costing inspection whose payoff is mostly spatial.

## Determinization sampler
Model the opponent's chits as 12 slots: their placed sealed tiles, their removed tiles, their remaining reserve, and their 2 set-aside seals.
1. Fix the known values. Every exposed forgery is 0, and every tile you audited has the value you saw.
2. Remove those values from the multiset {0,0,0,1,1,1,2,2,2,3,3,3}.
3. Shuffle what remains and deal it uniformly into the unknown slots: unaudited placed tiles, then the reserve, then the set-aside seals.

Every such deal is consistent, so no rejection sampling is needed. A stronger sampler can reweight the deals by a behaviour model, for example "tiles placed to complete a line are more likely high". Your own information is never sampled.

## Size estimate
- **Decisions:** about 20 placements, each with 2-3 decisions (tile and orientation, anchor, seal), plus 3-6 audits of 2 decisions each, plus a few passes. That comes to roughly 55-75 decisions per game, and at most about 100.
- **Branching factor:**
  - tile and orientation: up to 9
  - anchor: about 40 early, falling to a few late
  - seal: up to 4
  - audit target: up to about 10
- **Distinct action ids:** 9 tile-orientation + 49 cells (shared by anchors and audit targets) + 4 seals + Audit + Pass = 64.

## Mechanics tags
spatial-packing, polyomino-placement, hidden-allocation, line-completion, denial, inspection, deduction, counting, tempo
