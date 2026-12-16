# Saros Seals

(The players are Player 0, who moves first, and Player 1.)

## Components
- 12 Sky cards: Sun 1-6 and Moon 1-6 (every card unique).
- A calendar of 12 Days (Days 1-12) in three Seasons: Days 1-4, 5-8, 9-12.
- Each player has 4 Seals, 3 Lanterns, 3 Veils and a score (scores may go negative).
- A face-down Past pile.

## Setup
The Sky cards are shuffled face-down onto Days 1-12. Each player secretly looks at one random Day in each Season; the two players never look at the same Day. Player 0 starts with 2 points and Player 1 with 0 (compensation for moving first).

## Turn structure
There are 12 rounds. Round r ends with the Dawn of Day r. Player 0 leads odd rounds, Player 1 leads even rounds. Each round has four turns in the order leader, other, leader, other, so the game lasts exactly 48 turns. On each turn a player takes exactly one action. Some actions take several consecutive decisions (for example "Claim Day 7", then "type: Sun").

## Actions (r = current round)
- **Claim:** put a free Seal on an unclaimed Day d with d >= r (Day r itself may be claimed), then name Sun, Moon, or a number 1-6. A number ignores colour, so two cards match it. Value = 2 for a colour, 4 for a number, +1 if d - r >= 4 when claiming.
- **Back** or **Challenge:** put a free Seal on an opponent's claim that has no response yet. Each claim gets at most one response.
- **Scout:** spend a Lantern, then privately look at the card on any undawned Day (d >= r).
- **Veil:** spend a Veil, then choose two adjacent unclaimed Days that are both > r. Then secretly either swap their cards or leave them. The opponent learns only which two Days were veiled.
- **Rest:** do nothing.

A Seal is free if it is not on an open claim or response. Claimed Days can no longer be veiled.

## Dawn
At the end of round r, Day r's card is revealed to both players. If the Day holds a claim, it is scored:
- Correct claim: claimant +Value; a backer +2; a challenger -Value.
- Wrong claim: claimant -2; a backer -3; a challenger +Value.

All Seals on that Day return to their owners. The card then goes face-down onto the Past pile and the claim is removed: neither is shown again.

## Information
Both players see every action and its target, including claim types and Values and which Days were veiled. Both see each Dawn card when it is revealed, the scores, and all resource counts. Only you know your Season looks, your Scout results (the opponent sees where you scouted, not what you saw) and whether your Veils swapped.

The situation display shows only the table now (dawned Days, open claims and responses, scores, resources, round). Looks, Scout results, Veil choices, Dawn cards and past claims appear only once, in the history.

## End and scoring
After Day 12's Dawn the player with the higher score wins. If scores are tied, the player with more correct number claims wins. If that is also tied, the game is a draw.

## Hints
- A known card moves only when someone Veils its Day. After an opponent's Veil across a Day you know, the card is equally likely on either Day.
- The 12 cards are unique, so remembering the Dawn cards tells you which cards are still on the calendar.
- For a claim with Value v that is correct with probability p, Backing earns 5p - 3 and Challenging earns v(1 - 2p).
