# Combcipher

## Pitch (2 sentences)
Two rival colonies race to claim the cells of a shared honeycomb, but each colony only harvests cells marked with its two secret glyphs. Every bee you place is a claim, a block, or a lie, and your opponent is decoding your cipher from your placements while you decode theirs.

## Components
- Honeycomb of 19 hex cells: a centre **Queen cell** (no glyph), an inner ring of 6 cells (i0..i5) and an outer ring of 12 cells (o0..o11; even = corner, o(2k) touches i(k); odd o(2k+1) touches i(k), i(k+1)).
- 6 glyphs G0..G5, each printed on exactly 3 cells: i(k) = Gk; corner o(2k) = G(k+3 mod 6); edge o(2k+1) = G(k+5 mod 6). (No two equal glyphs are adjacent; each glyph has one inner, one corner and one edge cell.)
- 6 glyph tiles (one per glyph). 10 bees per player (amber, black).

## Rules
**Setup.** Shuffle the 6 glyph tiles. Deal 2 face-down to each player (their *cipher*) and place the last 2 face-down in pool slots U1 and U2. Amber moves first.

**Turn structure.** Players alternate for exactly 20 turns (10 each). On your turn take exactly one action:

1. **Place**: put one bee from your supply on any cell (19 options). Bees never move.
2. **Scout**: secretly look at the tile in U1 or U2 (2 options). Illegal if you already know that slot's current content.
3. **Recode** (once per game per player): swap one of your cipher tiles with the tile in a pool slot whose current content you know. Both tiles stay face-down. After a Recode on slot S, the *opponent's* knowledge of S is cleared (they may scout it again).

**Control.** A cell is controlled by the player with more bees on it. On a tie, the player who placed a bee there first controls it. Empty cells are uncontrolled.

**Information.** Everyone sees every placement, and which action each player took, including which slot was scouted or recoded. Hidden: which tile you gave away in a Recode, and what you saw. You always know your own cipher and what you have scouted.

**Scoring and end.** The game ends after turn 20. Reveal all tiles. Each player scores:
- 1 point for each cell they control whose glyph is in their **current** cipher;
- 1 point if they control the Queen cell.

Cells of the pool glyphs, and cells you control that carry the opponent's glyphs, score nothing. Highest score wins. If scores are tied, whoever controls the Queen cell wins. If nobody controls it, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your 2 cipher glyphs, what you learned from scouting, and which tile you swapped out when recoding.
- **Hidden from both:** the pool slots, until scouted.
- **Chance:** only the initial deal. All glyphs are symmetric (each has one inner, one corner and one edge cell), so every deal has the same scoring potential. The deal only decides what each player knows: which glyphs are theirs and what is sitting unseen in the pool. After the deal there is no randomness. Scouting and Recode give deterministic results, because you may only recode into a slot you know.

## Why it is strategically deep
- **First claim is everything, and it reveals you.** With arrival-order tie-breaks, the defender of a cell only has to match bees while the attacker has to stay strictly ahead. So whoever claims a cell first nearly owns it. Claiming your own cells scores, but each claim on glyph X invites the opponent to grab the other two X cells first.
- **Every off-cipher placement does two jobs at once.** A bee on one of the 4 glyphs you don't hold is a *block* if that glyph is the opponent's and a *decoy* if it is a pool glyph. You can't tell which without inference or scouting.
- **Scouting trades tempo for knowledge.** Seeing both pool slots identifies the opponent's cipher exactly, but it costs two placements. Scouting also tells you which glyphs are safe pure decoys. Your opponent sees that you scouted, which signals that blocks are coming.
- **Recode is a hidden threat.** If your glyph is exposed and blocked, you can swap it for a known pool glyph whose cells are still open. That wastes the opponent's blocks, but it also writes off your own bees on the old glyph. Because Recode is possible, the opponent can't commit fully to blocking, and an unused Recode keeps its value as a threat.
- **No dominant strategy.** Pure honest claiming gets read and blocked within about 3 turns. Pure decoying scores nothing. Pure blocking without inference is mostly wasted. The Queen cell is a safe neutral point that costs tempo. Good play mixes the order of claims across both your glyphs, uses deliberate tells, reads the opponent's claim order and blocks, and times the late-game overturns (the last few turns let a 2-to-1 steal go unanswered).

## Closest existing game and how this differs
The closest are area-majority games with hidden scoring objectives, such as El Grande's secret Castillo or Hacienda-style hidden goals. The structural differences:
- There is no shared scoring. Each cell is worth points to at most one player, decided by a secret cipher, so the same placement scores, blocks or misleads depending on hidden information.
- Control is decided by arrival order, which turns the game into a race to claim first rather than a struggle for majorities.
- There is a public knowledge-buying action (Scout) whose use is observable but whose result is not.
- There is a once-per-game swap of secret objectives (Recode) that can invalidate the opponent's deductions mid-game.

There is no betting, no bluff-calling, no simultaneous bidding and no resource split across battlefields, so it is not poker, Liar's Dice or blotto.

## Determinization sampler
The hidden state is the initial deal (6 tiles into P1 pair, P2 pair, U1, U2: 180 deals) plus which tile the opponent gave in its Recode (at most 2 choices). For player i:
1. Enumerate all 180 deals × opponent Recode choices (at most 360 histories).
2. Replay the public action sequence on each one and keep it only if it matches every private observation of player i: i's dealt cipher, the tile i saw at each Scout (at that point in history), and the result of i's own Recode.
3. Sample uniformly from the survivors, or weight them by an opponent model.

Exact enumeration is cheap, and there are at most 12 consistent current states. Rejection sampling (deal at random, replay, check) also works.

## Size estimate
- **Decisions per game:** exactly 20 (10 per player), plus 6 chance deal steps.
- **Branching factor:** 19 place + up to 2 scout + up to 4 recode, so about 20-25 early and about 19-21 typical. Bees never run out (10 bees, 10 turns).
- **Distinct action ids:** 33. These are 0-18 Place(cell), 19-20 Scout(slot), and 21-32 Recode(glyph g, slot s), legal only for g in your cipher. Chance outcomes reuse ids 0-5 (glyph dealt).
- **State:** bee counts and first-arrival owner per cell, 6 tile locations, knowledge flags and Recode-used flags.

## Mechanics tags
hidden-objective, area-control, arrival-priority, deduction, bluffing-by-action, information-purchase, objective-swap, tempo
