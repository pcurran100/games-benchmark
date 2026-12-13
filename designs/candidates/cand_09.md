# Turning Point

## Pitch (2 sentences)
A pendulum swings across seven migration grounds, and its decaying amplitude decides where each swing turns: only the ground where it turns is "in season" and gets scored. Players leave face-down flocks waiting on grounds and secretly push or brake the swing, trying to make it turn where their hidden strength (and their secret Nest) lies.

## Components
- A track of 7 grounds labelled W3, W2, W1, C, E1, E2, E3 (signed -3..+3; C = 0 belongs to both sides).
- One pendulum marker and an amplitude track 0-3.
- Per player: 6 Flock cards with values 0,1,2,3,4,5, and 4 Gust cards: +1, +1, -1, -1.
- 7 Nest cards, one per ground (-3..+3).

## Rules
**Setup.** Pendulum at W3, amplitude A = 3. Shuffle the Nest cards and deal one face-down to each player (two different grounds). The other 5 are not used and stay hidden. Each player takes their own 6 Flocks and 4 Gusts. Scores start at 0. Player 1 starts.

**Turn structure.** The game lasts exactly 6 swings. Swing k heads East if k is odd and West if k is even. The start player alternates: P1 on odd swings, P2 on even swings. Each swing has three steps:

1. **Land.** The start player, then the other player, each place one Flock from hand face-down on a ground on the destination side (C or one of its three grounds on that side). Flocks stay where they are until scored.
2. **Gust.** The start player secretly picks one of: one unused Gust card, or Pass. Then the other player picks the same way without seeing that choice. Both choices are revealed. Used Gusts are discarded. New A = clamp(A - 1 + sum of gusts, 0, 3).
3. **Turn.** The pendulum moves to the turning point T = side × A (East = +, West = -; A = 0 means C). Every Flock on T is revealed. The player whose revealed values add up higher wins the ground and scores its value: C = 1, ±1 = 2, ±2 = 3, ±3 = 5. If T is the winner's Nest, the score is doubled. A tie scores nothing. All Flocks on T are then discarded face-up.

**Actions.** Land: (Flock value, ground). Legal choices are the Flocks still in hand and the 4 grounds on the destination side. Gust: Pass, +1 or -1. A Gust is legal only if the player still has that card.

**Information.** Public: every Flock's owner and ground (not its value), all revealed and discarded Flocks, revealed Gusts, A, the pendulum position and the scores. Private: your own Nest, and the values of your own hand and your own face-down Flocks. When a player chooses a Gust, they do not know the opponent's Gust choice for that swing. Nests are never revealed during play. They are revealed at the end only to check the doubling.

**Scoring and end.** The game ends after swing 6. That is always 24 decisions, so it is finite. Flocks never scored score nothing. The higher score wins. If the scores are equal, the player who won the most recent scored ground wins. If no ground was ever won, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your Nest ground, and which value sits under each of your face-down Flocks (and so which values are still in your hand).
- **What chance decides:** only the Nest deal. Flocks and Gusts are identical for both players, so nobody starts with a material advantage. The two Nests are always different, and each is equally likely to be any ground.
- **Why chance mostly affects knowledge:** both players have the same resources. A far-out Nest pays more when doubled but is harder to reach, while a central Nest is reached often but pays little. That roughly balances. What chance mainly changes is what each player has to infer about the other's goals. All of the scoring itself comes from the players' decisions about placement and steering.

## Why it is strategically deep
- **Shared, decaying clock.** The amplitude drops by 1 each swing unless someone spends a scarce Gust (2 pushes and 2 brakes each). Both players steer the same pendulum, and every Gust spent is publicly gone. Late in the game, the opponent's remaining Gusts are known exactly, so you can work out which turning points they can still force.
- **Commitment that persists.** Flocks wait on grounds across swings. A 5 placed on E3 early can score on any later East swing, but only if A is kept at 3. Placing it is a bet on how the pendulum will be steered later. The centre ground is reachable from both sides, so many flocks pile up there and fights over it get crowded.
- **Bluffing with values.** The 0 Flock is a decoy. Since the set of values is common knowledge, every reveal narrows down what is left, and each player keeps a belief about which value sits under each of the opponent's face-down cards.
- **Inferring the Nest.** Repeated pushing or braking, or heavy stacking on one ground, hints at a player's Nest. A doubled ±3 is worth 10 points, so working out the opponent's Nest decides when you should contest a ground and when you should steer away from it. Hiding your own Nest means sometimes playing against it.
- **No dominant strategy.** Always pushing burns your Gusts and gives up control at the end. Stacking high values on the outer grounds loses to braking. Spreading out loses majorities. Gust choices are simultaneous, but the payoffs depend on the whole board, so the decision is not a symmetric RPS cycle.

## Closest existing game and how this differs
The closest is El Grande's Castillo combined with general area-majority games that use face-down strength (such as Condottiere-style regions). In those games, players choose which region scores, or regions score on a fixed schedule. In Turning Point, the scored region is set by a shared, decaying dynamic system (the pendulum). Players can only nudge it with limited, simultaneously revealed impulses, and its two sides alternate. Placements wait across many swings instead of resolving right away. There is no betting, no bidding for cards, no tricks and no guessing of a hidden code. The skill is predicting where the pendulum will turn and inferring a secret goal.

## Determinization sampler
From player i's viewpoint:
1. **Opponent's Nest:** sample uniformly from the 6 grounds other than your own Nest. Optionally, weight the choice by how likely the opponent's past Gust and placement choices would be under each Nest.
2. **Opponent's Flocks:** take the opponent's unrevealed values U = {0..5} minus the values already revealed. Shuffle U uniformly and assign the values to the opponent's face-down Flocks (positions are public) and to their hand. Every permutation is consistent, because a ground's values are only revealed when that ground is scored.
3. **Opponent's Gusts:** these are deduced exactly from public reveals. There is nothing to sample.

No rejection is needed. The number of possible states is at most 6 × 6! = 4320.

## Size estimate
- Decisions per game: exactly 24 (6 swings × 2 Land + 2 Gust), plus 2 chance nodes for the Nest deal.
- Branching: Land has (cards in hand) × 4, so 24, 20, 16, 12, 8, 4 options as the hand empties. Gust has 1-3 options.
- Distinct action ids: 42 Land (6 values × 7 grounds) + 3 Gust (Pass, +1, -1) = 45. Nest-deal chance outcomes can reuse ids 0-6.
- State: 7 grounds × at most 12 Flocks, plus A, the swing number, the scores and the Gusts used. Very small.

## Mechanics tags
hidden-allocation, area-majority, shared-dynamic-system, simultaneous-impulse, secret-objective, deduction, tempo, bluffing-with-decoys
