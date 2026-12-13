# Lamplight Ledger

## Pitch (2 sentences)
Two lighthouse keepers share one rotating beam that sweeps a ring of fog-bound cargo crates. Each turn you choose where the beam lands, privately inspect what it lights, and decide whether to swap it into your secret ledger, which means putting one of your own crates face-up in the ring for everyone to see.

## Components
- 15 cargo tiles: 3 colours (Amber, Blue, Crimson) × values {-2, 1, 2, 3, 4}.
- 3 charter cards, one per colour.
- A ring of 7 slots around a lighthouse, and one beam pointer.
- Two ledgers, each with 4 numbered positions (0-3).

## Rules
**Setup.** Shuffle the tiles. Deal each player 4 tiles face-down into ledger positions 0-3. Each player looks only at their own ledger. Place the other 7 tiles face-down in ring slots 0-6. Shuffle the charters, deal one secretly to each player, and set the third aside unseen. The beam starts pointing between slot 6 and slot 0, so a step of 1 lights slot 0. Player 1 moves first.

**Turn structure.** Players alternate turns until each has taken exactly 10 turns (20 turns in total). A turn has two decisions:
1. **Sweep:** move the beam 1, 2 or 3 slots clockwise. The tile in the lit slot is *illuminated*. If it is face-down, only the active player looks at it.
2. **Log:** choose one of these:
   - **Hold course:** do nothing. The tile stays as it is, so a face-down tile stays face-down.
   - **Swap i** (i = 0-3): take the lit tile into ledger position i, where it is hidden from the opponent. The tile that was in position i goes into the lit slot **face-up**.

**Actions.** The Sweep has 3 legal actions. The Log has 5 legal actions: Hold, or Swap 0-3. The ring always holds 7 tiles and each ledger always holds 4.

**Information.** Both players see:
- every face-up ring tile
- the beam position
- the full action history: every step, every Hold, and every Swap with its ledger position.

Each player also privately knows:
- their own charter and ledger
- every face-down tile they have illuminated. A face-down tile never moves until someone swaps it out, so this knowledge stays valid.

Players therefore also know the exact contents of any opponent ledger position that received a tile they had seen, either a face-up tile or one they had privately illuminated.

**Scoring and end.** After turn 20, reveal everything. For each colour, add up each player's ledger values in that colour. The player with the strictly higher sum **wins the colour**. A tie, including 0-0, means nobody wins it. Winning a colour scores 1 point, or **2 points if it matches your own charter**. The player with more points wins. If points are tied, the higher total ledger value wins. If that is also tied, the game is a draw.

## Hidden information and chance
**What each player hides from the opponent:**
- **Their charter.** From the opponent's view it is one of two colours, because the third charter is set aside.
- **Their ledger tiles,** except those the opponent can track.
- **Their private knowledge of face-down ring tiles they have illuminated.**

The opponent sees *that* a tile was inspected and what was done with it, but not what the tile is.

**What chance decides:** the starting ledgers, where tiles sit in the ring, and who holds which charter. The game has no chance after setup.

**Why chance mostly affects knowledge, not outcome.**
- Each player has 10 swaps and only 4 ledger positions, so a weak starting hand can be completely replaced.
- The ring is shared and positional, and anything you discard becomes public and available to your opponent.
- In practice, the deal mostly decides who knows what and where good tiles are hidden. Converting that into colour wins depends on beam tempo, inference and concealment.
- A bad deal of two -2 tiles costs about two tempo turns, out of ten.

## Why it is strategically deep
- **The beam is shared.** A step of 1-3 decides which tile you inspect. It also decides which three slots your opponent can reach next. Landing next to a juicy face-up tile hands it to them, so every sweep is also a denial move.
- **Swapping reveals.** Each swap puts one of your tiles face-up, so you must give information away to improve. Dumping a -2 is safe but uses a turn. Discarding a mid-value tile in a colour you are abandoning feeds the opponent if that colour is their charter.
- **Charter inference.** Your charter colour is worth 2 to you and 1 to your opponent. If they identify it, they contest it. If you can make them believe your charter is the colour actually set aside, they waste swaps on it. You can take decoy tiles to mislead them, but every decoy costs one of your 4 ledger positions.
- **Holding course is informative.** When the opponent inspects a face-down tile and passes, the tile is probably weak for them, either a debt or off-charter. That is evidence about the tile and about their charter. Tiles you have inspected form a private map. Swapping for a face-down tile the opponent has *not* inspected keeps your gain invisible to them.
- **Majority economy.** With 4 positions and 3 colours you cannot win everything. Over-investing in a colour you already win wastes positions, and a tie wins nothing.
- **No dominant strategy.** Greedy swapping leaks information and feeds the ring. Pure concealment loses tempo. A fixed step pattern hands the opponent predictable reach. The best choice in each case depends on beliefs about the opponent's charter and ledger.

## Closest existing game and how this differs
The closest is **Cabo / Golf**, card games where you swap into a hidden personal grid and peek at cards. Lamplight Ledger differs in these ways:
- It has no draw pile. Tiles move only through a fixed shared ring.
- Access is controlled by a shared rotating pointer that both players move, which creates positional tempo and reach-denial.
- Discards go face-up into the ring, where the opponent can take them. They are not lost.
- Peeks are public *events* with private *content*.
- Scoring is per-colour majorities against the opponent, weighted by a secret charter, not minimising your own total.

The game has no bidding, no claims or bluff-calling, and no simultaneous allocation.

## Determinization sampler
From player P's view:
- **Known locations:** P's ledger, face-up ring tiles, face-down slots P has illuminated, and opponent ledger positions whose incoming tile P saw. Track these by replaying the history.
- **Unknown pool:** U = the 15 tiles minus all known tiles.
- **Unknown locations:** face-down ring slots P has not inspected, plus opponent ledger positions with unknown contents. Their count always equals |U|.

To sample:
1. Shuffle U uniformly into the unknown locations.
2. Choose the opponent's charter uniformly from the two colours that are not P's.

Public information never imposes hard constraints, so no rejection is needed. Optionally, weight the samples by an opponent action model, for example a likelihood that a Hold indicates a weak tile, using importance weights.

## Size estimate
- **Turns and decisions:** 20 turns × 2 decisions = **40 decisions** per game, always.
- **Branching:** 3 at the Sweep and 5 at the Log, so 15 per turn.
- **Distinct action ids: 8.**
  - 0-2: steps 1-3
  - 3: Hold
  - 4-7: Swap 0-3
- **State:** 15 tile locations, the face-up flags, the beam position, 2 charters, the turn counter, and each player's knowledge mask. That is a very small state.

## Mechanics tags
hidden-hand, swap-and-reveal, shared-pointer, positional-tempo, deduction, secret-objective, majority-scoring, information-management
