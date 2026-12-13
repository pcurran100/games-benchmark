# Rumour Rose

## Pitch (2 sentences)
Two navigators tug one compass needle around an eight-point rose, each steering toward a secret lodestar, using public plays that move the needle now and hidden "rumours" that all resolve together at the end. Each card you play openly tells your opponent where you might be heading, and a bonus for correctly naming the rival's lodestar pays you for reading theirs and for hiding yours.

## Components
- A compass rose with 8 bearings in a ring, numbered 0-7 clockwise (N, NE, E, SE, S, SW, W, NW), and one needle.
- 8 lodestar tiles, one per bearing.
- 32 rumour cards: 4 copies of each bearing.

## Rules
**Setup.** Shuffle the lodestar tiles and deal 1 face-down to each player. Shuffle the cards and deal 8 to each player as a hidden hand. The other 16 cards go back in the box unseen. P2 then places the needle on any bearing of their choice.

**Turn structure.** Starting with P1, players take turns until each has played all 8 cards (16 turns). Next comes the Guess phase, then Resolution.

**Actions (on your turn), playing one card of bearing b from your hand:**
- *Steer (face-up):* the needle moves one step toward b along the shorter way round. If the needle already points at b, or at the bearing directly opposite b, it does not move.
- *Rumour (face-down):* put the card in your personal rumour row. Each player may hold at most 3 rumours. Once you have 3, you must Steer.

**Guess phase.** P1 secretly names a bearing as P2's lodestar. Then P2 names a bearing as P1's lodestar without seeing P1's guess.

**Resolution.** Reveal all rumours and lodestars. Let N be the needle's position now. Each rumour card of bearing b adds +1 if b lies 1-3 steps clockwise of N, adds -1 if b lies 1-3 steps counter-clockwise of N, and adds 0 if b equals N or is opposite it. Add up all rumour values from both players into a net value S, then move the needle |S| steps (clockwise if S > 0, counter-clockwise if S < 0) to reach the final bearing F.

**Information.**
- *Public:* the needle's position, every Steer card, and how many rumours each player holds along with the turn each was placed.
- *Private:* your own lodestar, your hand and your rumour cards.
- *Never seen during play:* the 16 boxed cards.

**Scoring and end.** Let d be the ring distance (0-4) from F to your lodestar. Your score is 8 - 2d, plus 3 if you named the opponent's lodestar correctly. The higher score wins. If the scores are tied, P1 wins, because P2 chose where the needle starts. The game always ends after exactly 1 + 16 + 2 = 19 decisions.

## Hidden information and chance
- **Hidden:**
  - Each player's lodestar, which is the opponent's main deduction target.
  - Each player's remaining hand.
  - Each player's rumour cards.
  - The 16 boxed cards, hidden from both players, so the card count never pins down a hand exactly.
- **What chance decides:** which lodestar each player gets (always different from the opponent's) and which 8 cards each player receives.
- **Why chance mostly affects knowledge:**
  - Every hand contains cards that point the "wrong" way. Their cost depends on timing: a wrong card played as a Steer when the needle sits on its bearing or the opposite bearing does nothing. A weak hand is a timing puzzle, not a lost game.
  - The lodestar draw does not favour either player, because both lodestars are distinct and P2 sets the needle's start after seeing their own.
  - The outcome is decided by when you Steer, when and where you hide rumours, and how well you read your opponent.

## Why it is strategically deep
- **Revelation versus progress.** Steering toward your lodestar moves the needle now but tells your opponent where your lodestar is. That costs you the 3-point secrecy margin and tells them which way to pull back. Hiding your intent means Steering vaguely or Steering decoys.
- **Rumours are scarce, delayed and value-dependent.** A rumour's sign depends on where the needle ends up after all 16 turns, not where it is when you place it. A card that pulls "toward home" now can pull the wrong way if the needle later drifts past your lodestar. Good rumour play means predicting the final position, which depends on what the opponent intends.
- **Neutral timing.** Each player must eventually Steer at least 5 cards. Disposing of bad cards for free requires the needle to sit on that bearing or its opposite, which creates tempo fights over the needle.
- **Inference.** Rumour placement times are public, and a rumour placed right after a swing is a tell. Since the deck composition is known, an opponent who never Steers toward some arc probably holds cards there or has hidden them.
- **The start choice.** P2's needle placement trades the advantage of starting near their lodestar against the information it gives away.
- **No dominant strategy:**
  - Pure honesty concedes the guess bonus and invites counter-steering.
  - Pure deception wastes needle movement.
  - All-rumour play gets capped at 3 and can backfire.
  - All-Steer play becomes fully readable.

## Closest existing game and how this differs
The closest is the tug-of-war family: a single shared track that both players push, as in the influence tracks of card-driven games or the face-down plays of *Air, Land & Sea*. Rumour Rose differs in three ways:
1. **Circular track with secret goals.** Each player is not pushing toward a fixed end. Each has a secret target on a ring, so "toward me" is unknown to the opponent and the two targets may be close together or far apart.
2. **Delayed rumours, signed by the final position.** Hidden cards are not just face-down strength. Their direction is computed against the final needle position, so a rumour placed early is a bet on how the game will end.
3. **Explicit deduction scoring.** Deduction scores directly through the lodestar guess, rewarding concealment as a primary goal.

There is no betting, no bluff-calling, no bidding and no combat resolution.

## Determinization sampler
From player i's view, the following is known:
- i's own lodestar, hand and rumours.
- All Steer cards.
- The opponent's rumour count r and remaining hand size h, where h = 8 - (number of turns the opponent has taken).

To sample:
1. Build the unknown pool: 32 cards minus i's dealt 8 minus the opponent's public Steer cards. That leaves 24 - s cards, where s is the opponent's Steer count.
2. Deal r cards uniformly from the pool as the opponent's rumours and h cards as the opponent's hand. The rest are boxed.
3. Draw the opponent's lodestar uniformly from the 7 tiles other than i's own.

Every sample is consistent, because no observation restricts card identities beyond the counts, so no rejection is needed. For stronger play, weight samples by how likely an opponent model would have produced the observed Steer and rumour timings given that lodestar, using importance or rejection sampling.

## Size estimate
- **Decisions:** exactly 19 per game (1 needle placement, 16 card plays, 2 guesses).
- **Branching:**
  - Needle placement: 8 options.
  - Card plays: up to 16 (up to 8 distinct bearings x {Steer, Rumour}), typically 6-12, falling toward the end.
  - Guesses: 7-8 options.
- **Distinct action ids: 32.**
  - 0-7: Steer bearing b.
  - 8-15: Rumour bearing b.
  - 16-23: place the starting needle.
  - 24-31: guess bearing.
- **Chance:** deal the lodestars (8 x 7 outcomes), then deal the cards one at a time with card-type outcomes.
- **State:** needle position, two hands, two rumour rows, the Steer history, two lodestars and two guesses.

## Mechanics tags
hidden-goal, tug-of-war, delayed-resolution, deduction, signalling, tempo, hand-management, circular-track
