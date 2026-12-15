# Parched Presses

## Pitch (2 sentences)
Two rival print shops fill commissions across five issues of a drought-stricken gazette. They build orders from face-down type, and every press costs scarce water. Type that you press is shown once and then goes back into your secret case, so over the season each shop is really trying to remember what the other is holding.

## Components
- 30 type tiles: 5 typefaces (A, B, C, D, E), 6 of each.
- 15 order cards (fixed list; length = water cost):
  - Two-tile, 2 pts: AB, BC, CD, DE, EA
  - Three-tile, 4 pts: AAC, BBD, CCE, DDA, EEB
  - Four-tile, 7 pts: BCDE, ACDE, ABDE, ABCE, ABCD
- Water tokens and a score track for each player.
- 3 order slots (0, 1, 2), each with one side for each player.

## Rules
**Setup.** Shuffle the tiles. Deal each player 7 tiles face-down as a private *case*. The other 16 form the face-down *foundry*. Shuffle the orders into a face-down deck. Both players start with 0 water and 0 points. Player 1 starts odd issues and Player 2 starts even issues.

**Issue (5 issues).**
1. *Refill:* each player gains water (issue 1-5: 5, 5, 4, 4, 3). The player moving second this issue gains +1 more. Unused water carries over.
2. *Commission:* reveal 3 orders into slots 0-2.
3. *Work:* players alternate turns, starting with the issue's start player. Each turn you take exactly one action:
   - **Set (kind, slot):** place one tile of that kind from your case face-down on your side of an unpressed slot. Your side may hold at most as many tiles as the order's length. Tiles that don't match the order are allowed (bluffing).
   - **Press (slot):** legal only if the multiset of tiles on your side exactly equals the order and you have water ≥ its length. Pay the water, reveal the tiles and score the order's points. The tiles go face-up to your *drying rack*. The opponent's tiles on that slot return to their case without being revealed. The slot is now closed.
   - **Lift (slot):** return all your tiles on that slot to your case without revealing them.
   - **Draw:** pay 1 water and take the top tile of the foundry into your case. You may not draw if your case holds 9 or more tiles or the foundry is empty.
   - **Peek:** pay 1 water. The opponent's case is shuffled and one random tile from it is shown to you only. Limit: once per issue.
   - **Pass.**
4. The issue ends when both players pass in a row, all 3 slots are closed, or 14 turns have been taken (7 each).
5. *Cleanup:* unpressed orders are discarded face-up. All tiles still set, and all drying-rack tiles, return face-down to their owners' cases.

**Information.** Public: all actions (the kind chosen in a Set is hidden), slot counts, revealed orders, pressed tiles, water, scores, case sizes and foundry size. Private: your own case and the tiles you set, your draws, and your peek results. The victim of a peek learns that a peek happened, but not which tile was shown.

**End.** After issue 5, the higher score wins. If scores are tied, the player with more water wins. If still tied, the player with more tiles in their case wins. Otherwise the game is a draw. The game always ends after at most 70 turns.

## Hidden information and chance
Hidden: each case (initial deal, draws and recycled type), the kinds of face-down set tiles, peek results, and the foundry and deck order.

Chance decides three things: the deal, the order in which commissions arrive, and which tile a draw or a peek yields. All of these mainly shape knowledge. Scoring is fully deterministic: an order scores only through actions you choose, and you always know your own tiles. No end-of-game reveal decides the result. Over 50-70 turns, information comes out gradually through presses, peeks, races and lifts. A misjudged order costs one race, not the game.

## Why it is strategically deep
- **Tempo vs. efficiency:** four-tile orders give 1.75 pts per water and two-tile orders give 1.0. A big order takes 5 of your 7 turns and broadcasts your intent through the slot count. Grabbing small orders greedily drains water that the drought makes irreplaceable, because late issues refill less.
- **Races:** both players can build on the same order and only the first press scores. You have to judge whether the opponent's 2 face-down tiles on "AAC" are real. That depends on whether they can actually hold two A's, given everything you have seen.
- **Bluff and cover:** you can set wrong tiles to fake interest and pull the opponent into a race, but lifting them back costs a turn.
- **Denial and economy:** each kind has only 6 tiles, so hoarding the kinds the remaining deck demands starves the opponent. Draws and peeks trade water, the scoring currency, for tiles or for information.
- **No dominant plan:** there are at least three viable lines: a small-order tempo grind, a water-saving big-order plan, and a denial/bluff plan. The best one depends on the opponent's case and water. Several moves are often about equally good, because they work toward different orders or set up later issues.
- Balance comes from alternating start players plus the +1 water for the second mover.

## What a player must remember
- **Opponent's recycled type:** every tile the opponent pressed was shown once and is now back in their case, but nothing on the board shows it. Example: "They pressed AAC in issue 2 and have not set an A since, so they hold ≥2 A."
- **Peek results** from your own peeks. These are seen once and never shown again.
- **Abandoned builds:** which slots the opponent set on and then lifted, or lost in a race. This hints at the kinds they hold, and it is invisible after cleanup.
- **Discarded and pressed orders:** these show which of the 15 orders remain in the deck, and so which kinds future issues will demand. The board only shows the current 3.
- **Tile counting:** 6 of each kind. Count your own tiles plus every tile the opponent has revealed. What remains unseen tells you how scarce each kind is in the foundry.
- **Opponent's draw count per issue:** this tells you how much unknown type they have added to their case.

A player who forgets these is effectively guessing the opponent's case from a uniform prior every issue. They misread races, lose bluff wars and hoard the wrong kinds. We expect this to cost most of the gap between strong and medium play. The current position shows only slot counts, case sizes, water and scores.

## Closest existing game and how this differs
The closest game is **Ticket to Ride**: you collect hidden coloured cards to claim public routes. The differences:
- Claims here are built incrementally, face-down, on contested slots. You can see the race, and you can bluff it.
- Spent type is revealed and then recycled back into the secret hand. Memory therefore replaces a visible discard pile.
- A separate depleting resource (water) is what limits scoring.
- The structure is a 5-issue campaign with a fixed, countable order deck.

There is no bidding and no majority. Hidden tiles are never compared, only matched exactly against public patterns.

## Determinization sampler
The unknown pool is: 30 tiles minus your case, minus your set and rack tiles, minus tiles currently face-up. To sample, simulate the opponent's hidden history forward:
1. Deal their initial 7 tiles and each of their draws from the unknown pool.
2. At each of their Set actions, assign a kind from their simulated case. If that slot was later pressed by them, the kinds are forced to complete the order's multiset.
3. Lifts and failed races return the tiles to the case.
4. Reject the sample if any of these is false:
   - every press matches;
   - the tile you saw in each of your peeks was in their simulated case at that moment;
   - case sizes match.

Assign the remaining unknown tiles to the foundry at random. Use constraint-guided choices at each step (prefer kinds that later reveals need) to keep rejection rates low. The state is small, so this takes about 100 simple steps.

## Size estimate
- Decisions: 5 issues × about 10-14 turns, so about 50-70 decisions in total (hard cap 70).
- Branching: about 6-20. Set offers up to 15 options; Press, Lift, Draw, Peek and Pass are usually 3-6 legal moves.
- Distinct player action ids: 24.
  - Set(kind, slot): 15
  - Press(slot): 3
  - Lift(slot): 3
  - Draw: 1
  - Peek: 1
  - Pass: 1
- Chance outcomes: tile identity (5) and order card (15).

## Mechanics tags
multi-round campaign, hidden hand, set collection, race, bluffing, deduction, card counting, resource depletion, tempo, recycled information
