# Tidepress

## Pitch (2 sentences)
Two printers set type face-down into the wet "tide pool" just ahead of a rolling press, which reveals one slot per turn and prints lines of type that rise and fall like the tide. A line keeps growing while each new tile follows the tide's direction, and when it finally breaks, the owner of the line's last tile (the "crest") banks the whole line. So the game is a fight over who is holding the crest when the wave breaks.

## Components
- 24 type tiles: values 1-12, two copies of each. Each player's tiles are marked with their colour when placed (ownership is public, value is not).
- A bed of 23 slots in a row, a press marker, and a tide marker (Rising / Falling).
- A score track.

## Rules
**Setup.** Shuffle the 24 tiles. Deal 10 to each player as a private hand. Set the remaining 4 aside face-down, unseen by both players. The press starts before slot 1. The tide is set to Rising and no line is open.

**Turn order.** The game has exactly 20 turns, played in snake order: A, B, B, A, A, B, B, A, ... (turn t belongs to A if t mod 4 is 0 or 1, otherwise to B). Each player takes 10 turns.

**A turn (turn t).**
1. *Set:* the active player must place one tile from their hand face-down, under their colour, into an empty slot among t, t+1, t+2, t+3 (the "pool"). At least one of these slots is always empty.
2. *Roll:* the press moves onto slot t and reveals it (see Printing).

After turn 20, the press rolls over slots 21, 22 and 23 in that order (no placements), and then the open line is printed.

**Printing (when a slot is revealed).**
- If no line is open, a revealed tile starts a new line of length 1.
- Otherwise, the tile *follows the tide* if it is strictly higher than the previously revealed tile (when the tide is Rising) or strictly lower (when the tide is Falling). A tile that follows joins the line (length +1).
- A tile that does not follow (lower when Rising, higher when Falling, or equal) *breaks* the line. The owner of the line's last tile (the crest) scores points equal to the line's length. The tide marker then flips, and the breaking tile starts a new line of length 1.
- An empty slot also breaks the line: the crest scores the length and the tide flips, but no new line opens until the next tile is revealed.
- At the end, the open line is printed and its crest scores its length.

**Information.** Both players always see every slot's owner, every revealed value, the tide, the scores and how many tiles each hand still holds. Each player privately knows their own hand and the values of their own face-down tiles. The 4 set-aside tiles are never revealed.

**End and winner.** The player with more points wins. If the scores are tied, the player who scored the single longest line wins. If that is tied too, the game is a draw. The game always ends after 20 turns and 3 final rolls.

## Hidden information and chance
- **Hidden from the opponent:** your remaining hand, and the values of your face-down tiles in the pool (up to 3 at a time).
- **Chance:** only the initial deal, which decides each hand and which 4 values are absent.
- **Why chance mostly affects knowledge:** the set-aside tiles are never revealed and score nothing. They only blur card-counting. Every placed tile is revealed within at most 3 turns, so hidden information drains away steadily: there is never more than 3 tiles' worth of unknown value on the board, and no big final reveal (the end rolls cover at most 3 slots that were set during the last 3 turns). A bad hand (for example, many middle values) limits your options, but scores come from placing tiles relative to each other and from timing, so careful counting and positioning beat raw tile values.

## Why it is strategically deep
- **Crest timing beats greedy breaking.** The obvious greedy move is to break the line right after your own tile, which cashes a short line now. The alternative is to let a line grow and fight for the crest later. Short cash-ins give away tempo and flip the tide in a direction that may suit the opponent's hand.
- **Placing ahead is both commitment and bluff.** Setting a tile 2-3 slots ahead claims a future position (a likely crest or a planned break). But it shows the opponent where you plan to act, and it can be undercut: they can fill the slots in between and change what your tile will be compared against when it is revealed.
- **Counting cards and inference.** The tide pushes values upward or downward, so the highest (Rising) or lowest (Falling) tiles are natural crests. Whether a 12 is still out, or among the 4 unseen tiles, matters. Where an opponent places a tile (right under the press, or far ahead) and when they do it hints at its value.
- **Steering the tide.** Every break flips the tide. Breaking with a tile near the middle leaves a long possible run in either direction. Breaking with an extreme tile (for example, a 1 that starts a Rising line) sets up a long line the opponent may be the one to finish.
- **No dominant strategy.** Always breaking, always extending, always placing near and always placing far each lose to an opponent who reacts to it: extenders get their crest stolen, breakers bank only 1-2 points per line, and far placement gets undercut.
- **Seat balance.** The snake order gives both players 10 turns and the same mix of single and double turns. A takes the first and last turns, and B gets the tie-break advantage from the order-neutral longest-line rule.

## Closest existing game and how this differs
The closest are higher/lower chain games such as "The Game" (Steffen Benndorf) and the "Hi-Lo" card guessing games. Those are cooperative or solitaire, or are pure guessing against a random deck. In Tidepress, both players build the sequence adversarially, filling a hidden buffer ahead of a moving reveal point. Points go only to whoever owns the last tile of a run when it breaks, and every break reverses the direction. Positioning in a sliding window with delayed reveals has no counterpart in those games. It is also not a sealed-bid or majority game: no pools are compared by sums and nothing is bid.

## Determinization sampler
From player P's point of view, the unseen tiles are all 24 tiles minus P's hand, minus P's placed tiles, minus every revealed tile. Shuffle these and assign them uniformly: first to the opponent's face-down slots, then to the opponent's hand (its size is public), and the remainder to the 4 set-aside tiles. Any assignment is consistent with everything P has observed, because placements carry no value constraint, so no rejection step is needed. A stronger sampler can weight assignments by a placement model of the opponent, but this is optional.

## Size estimate
- **Decisions:** exactly 20 per game (10 per player). Chance happens once, at the deal.
- **Branching:** distinct values in hand (at most 10, falling to 1) times empty pool slots (1-4, usually 1-2), so typically 5-20 options.
- **Distinct action ids:** 12 values x 4 pool offsets = 48.
- **State:** 23 slots, two hands, the tide, the open line's length and crest, and the scores. This is very small and well suited to MCTS or ISMCTS.

## Mechanics tags
sliding-window placement, delayed reveal, run-building, crest capture, card counting, tempo, direction reversal, hidden placement
