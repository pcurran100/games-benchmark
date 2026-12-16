<!-- system: You are a world-class games strategist and writer. You write concise, general strategy guides for newly invented games. -->
Write a STRATEGY BOOK for the game below: the conventional wisdom a strong player would pass on to a capable newcomer.

Sources: the one-page rules, and a digest of self-play games by a strong search agent (move frequencies by phase, the largest value swings with the position from the mover's view, and complete example games with the agent's value estimates). Distil general lessons from them; do not narrate specific games.

Requirements
- Keep it GENERAL: principles that hold against any competent opponent. Do not include anything specific to particular opponents or to the search agent's quirks.
- Sections, in order (markdown headings exactly):
  ## Core principles        (5-8 bullet points, each with a one-line why)
  ## Openings               (typical good first moves / plans and why)
  ## Key situations         (5-8 recurring situations: how to recognise them, what to do)
  ## Reading the opponent   (what the opponent's actions reveal about their hidden info, and what yours reveal)
  ## Common mistakes        (5-8 mistakes and the correction)
  ## Endgame                (how play changes near the end)
- Concrete and actionable: refer to the game's own terms (moves, phases, pieces) so a player can tell whether a given move follows the advice.
- 600-1000 words. No preamble.

# RULES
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


# SELF-PLAY DIGEST
# Annotated self-play digest: saros_seals
12 games of the strongest agent against itself. Seat-0 wins 4, draws 1, seat-1 wins 7. Mean decisions per game: 66.8.

## Most frequent moves by phase (move description: count)
- opening: Scout: spend a Lantern, then choose a Day to look at: 26, Rest (do nothing): 18, Claim type: number 6: 16, Claim type: number 2: 14, Veil: spend a Veil, then choose two adjacent unclaimed Days: 14, Claim type: number 5: 13, Claim type: number 4: 13, Claim type: number 3: 10, Swap the two veiled cards: 10, Claim Day 7 (choose the type next; Value 2 colour / 4 number, +1 early bonus): 10, Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus): 9, Claim type: number 1: 9
- middlegame: Rest (do nothing): 73, Scout: spend a Lantern, then choose a Day to look at: 44, Scout Day 9: 12, Scout Day 6: 9, Claim type: number 4: 7, Scout Day 11: 7, Claim type: number 2: 7, Claim Day 6 (choose the type next; Value 2 colour / 4 number): 6, Scout Day 10: 6, Scout Day 12: 4, Claim type: number 6: 4, Claim Day 11 (choose the type next; Value 2 colour / 4 number, +1 early bonus): 4
- endgame: Rest (do nothing): 191, Back the opponent's claim on Day 11 (number 4, Value 5): 3, Back the opponent's claim on Day 12 (number 1, Value 5): 3, Scout Day 12: 2, Back the opponent's claim on Day 12 (number 4, Value 5): 2, Back the opponent's claim on Day 10 (number 6, Value 5): 2, Back the opponent's claim on Day 9 (number 3, Value 5): 2, Back the opponent's claim on Day 9 (number 5, Value 5): 2, Back the opponent's claim on Day 10 (number 2, Value 5): 2, Scout: spend a Lantern, then choose a Day to look at: 2, Scout Day 9: 2, Claim Day 9 (choose the type next; Value 2 colour / 4 number): 1

## Critical moments (largest value swings), with the mover's view
### game 9001, ply 23, player 1: swing +1.43 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Pending: choose the Day to Scout.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 6.
You: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Scout Day 6 (root value 0.626). Top alternatives: Scout Day 6 (v=0.655, n=427); Scout Day 4 (v=0.615, n=124); Scout Day 12 (v=0.635, n=117); Scout Day 11 (v=0.598, n=108)

### game 9001, ply 22, player 1: swing +1.41 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 6.
You: 1 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Scout: spend a Lantern, then choose a Day to look at (root value 0.608). Top alternatives: Scout: spend a Lantern, then choose a Day to look at (v=0.641, n=571); Claim Day 4 (choose the type next; Value 2 colour / 4 number) (v=0.656, n=163); Challenge the opponent's claim on Day 9 (Moon, Value 3) (v=0.577, n=106); Challenge the opponent's claim on Day 5 (number 1, Value 4) (v=0.482, n=38)

### game 9009, ply 15, player 0: swing +1.38 (vs_opponent_view)
Situation:
You are Player 0.
Round 2 of 12 (Player 1 leads; Day 2 dawns at the end of this round). Turn 4 of 4; Player 0 to act (you).
Pending: choose the type for the claim on Day 12.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: face-down
  Day 3: face-down
  Day 4: face-down, claimed by Player 0 (you): number 2, Value 4; no response yet
  Day 5: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 6: face-down
  Day 7: face-down
  Day 8: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 11: face-down, claimed by Player 0 (you): Moon, Value 3; no response yet
  Day 12: face-down
Scores: you 2, opponent 4.
You: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Claim type: number 5 (root value 0.752). Top alternatives: Claim type: number 5 (v=0.778, n=868); Claim type: Moon (v=0.685, n=90); Claim type: number 4 (v=0.492, n=12); Claim type: Sun (v=0.485, n=10)

### game 9009, ply 16, player 0: swing +1.37 (vs_opponent_view)
Situation:
You are Player 0.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 1 of 4; Player 0 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down
  Day 4: face-down, claimed by Player 0 (you): number 2, Value 4; no response yet
  Day 5: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 6: face-down
  Day 7: face-down
  Day 8: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 11: face-down, claimed by Player 0 (you): Moon, Value 3; no response yet
  Day 12: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
Scores: you 2, opponent 4.
You: 0 free Seals (of 4), 3 Lanterns, 3 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Scout: spend a Lantern, then choose a Day to look at (root value 0.741). Top alternatives: Scout: spend a Lantern, then choose a Day to look at (v=0.742, n=382); Rest (do nothing) (v=0.746, n=374); Veil: spend a Veil, then choose two adjacent unclaimed Days (v=0.732, n=243)

### game 9005, ply 25, player 0: swing +1.36 (vs_opponent_view)
Situation:
You are Player 0.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 2 of 4; Player 0 to act (you).
Pending: choose the type for the claim on Day 5.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down, claimed by Player 1 (opponent): number 1, Value 4; backed by Player 0
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (opponent): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (you): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 10: face-down
  Day 11: face-down, claimed by Player 1 (opponent): number 3, Value 5; no response yet
  Day 12: face-down, claimed by Player 1 (opponent): number 1, Value 5; no response yet
Scores: you 4, opponent 0.
You: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Opponent: 0 free Seals (of 4), 1 Lanterns, 3 Veils.
Chosen: Claim type: number 2 (root value 0.789). Top alternatives: Claim type: number 2 (v=0.819, n=878); Claim type: Sun (v=0.67, n=56); Claim type: Moon (v=0.651, n=22); Claim type: number 1 (v=0.541, n=12)

### game 9001, ply 21, player 1: swing +1.35 (vs_opponent_view)
Situation:
You are Player 1.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 4 of 4; Player 1 to act (you).
Pending: choose the type for the claim on Day 8.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down, claimed by Player 1 (you): number 2, Value 4; no response yet
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 0, opponent 6.
You: 1 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Claim type: number 6 (root value 0.552). Top alternatives: Claim type: number 6 (v=0.579, n=916); Claim type: Moon (v=0.395, n=51); Claim type: Sun (v=0.273, n=10); Claim type: number 1 (v=0.008, n=6)

### game 9001, ply 26, player 1: swing +1.35 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 3 of 4; Player 1 to act (you).
Pending: choose the type for the claim on Day 6.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 6.
You: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Claim type: number 6 (root value 0.77). Top alternatives: Claim type: number 6 (v=0.799, n=898); Claim type: Sun (v=0.65, n=55); Claim type: Moon (v=0.517, n=12); Claim type: number 2 (v=0.408, n=9)

### game 9009, ply 17, player 0: swing +1.35 (vs_opponent_view)
Situation:
You are Player 0.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 1 of 4; Player 0 to act (you).
Pending: choose the Day to Scout.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down
  Day 4: face-down, claimed by Player 0 (you): number 2, Value 4; no response yet
  Day 5: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 6: face-down
  Day 7: face-down
  Day 8: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 11: face-down, claimed by Player 0 (you): Moon, Value 3; no response yet
  Day 12: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
Scores: you 2, opponent 4.
You: 0 free Seals (of 4), 2 Lanterns, 3 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Scout Day 7 (root value 0.719). Top alternatives: Scout Day 7 (v=0.753, n=228); Scout Day 9 (v=0.734, n=220); Scout Day 6 (v=0.731, n=185); Scout Day 12 (v=0.729, n=103)

### game 9001, ply 20, player 1: swing +1.34 (vs_opponent_view)
Situation:
You are Player 1.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 4 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down, claimed by Player 1 (you): number 2, Value 4; no response yet
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 0, opponent 6.
You: 1 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Claim Day 8 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (root value 0.54). Top alternatives: Claim Day 8 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.582, n=864); Challenge the opponent's claim on Day 12 (number 2, Value 5) (v=0.278, n=33); Rest (do nothing) (v=0.467, n=27); Claim Day 4 (choose the type next; Value 2 colour / 4 number) (v=0.372, n=13)

### game 9005, ply 23, player 1: swing +1.32 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down, claimed by Player 1 (you): number 1, Value 4; backed by Player 0
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (opponent): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (opponent): number 5, Value 5; no response yet
  Day 10: face-down
  Day 11: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 12: face-down, claimed by Player 1 (you): number 1, Value 5; no response yet
Scores: you 0, opponent 4.
You: 0 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Rest (do nothing) (root value 0.567). Top alternatives: Rest (do nothing) (v=0.575, n=535); Scout: spend a Lantern, then choose a Day to look at (v=0.558, n=464)

### game 9003, ply 44, player 1: swing +1.32 (vs_opponent_view)
Situation:
You are Player 1.
Round 8 of 12 (Player 1 leads; Day 8 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: face-down, claimed by Player 1 (you): number 4, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): Sun, Value 3; challenged by Player 1
  Day 11: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
  Day 12: face-down, claimed by Player 0 (opponent): number 4, Value 5; no response yet
Scores: you 14, opponent 11.
You: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Chosen: Back the opponent's claim on Day 11 (number 2, Value 5) (root value 0.843). Top alternatives: Back the opponent's claim on Day 11 (number 2, Value 5) (v=0.853, n=393); Back the opponent's claim on Day 12 (number 4, Value 5) (v=0.852, n=386); Rest (do nothing) (v=0.84, n=196); Challenge the opponent's claim on Day 11 (number 2, Value 5) (v=0.635, n=14)

### game 9001, ply 25, player 1: swing +1.31 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 3 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down, claimed by Player 0 (opponent): number 1, Value 4; no response yet
  Day 6: face-down
  Day 7: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 9: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 10: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 6.
You: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Chosen: Claim Day 6 (choose the type next; Value 2 colour / 4 number) (root value 0.727). Top alternatives: Claim Day 6 (choose the type next; Value 2 colour / 4 number) (v=0.768, n=873); Challenge the opponent's claim on Day 9 (Moon, Value 3) (v=0.498, n=33); Back the opponent's claim on Day 5 (number 1, Value 4) (v=0.505, n=22); Claim Day 4 (choose the type next; Value 2 colour / 4 number) (v=0.507, n=20)

### game 9002, ply 24, player 1: swing +1.31 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Pending: choose the type for the claim on Day 12.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down, claimed by Player 1 (you): Moon, Value 2; no response yet
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (opponent): number 3, Value 5; no response yet
  Day 8: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down
Scores: you 4, opponent 2.
You: 1 free Seals (of 4), 2 Lanterns, 2 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Claim type: number 2 (root value 0.672). Top alternatives: Claim type: number 2 (v=0.698, n=840); Claim type: Moon (v=0.633, n=119); Claim type: number 3 (v=0.465, n=14); Claim type: number 6 (v=0.302, n=8)

### game 9003, ply 41, player 1: swing +1.30 (vs_opponent_view)
Situation:
You are Player 1.
Round 7 of 12 (Player 0 leads; Day 7 dawns at the end of this round). Turn 2 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: face-down, claimed by Player 0 (opponent): number 5, Value 5; backed by Player 1
  Day 8: face-down, claimed by Player 1 (you): number 4, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 3, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): Sun, Value 3; no response yet
  Day 11: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
  Day 12: face-down, claimed by Player 0 (opponent): number 4, Value 5; no response yet
Scores: you 12, opponent 6.
You: 1 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 0 free Seals (of 4), 0 Lanterns, 3 Veils.
Chosen: Challenge the opponent's claim on Day 10 (Sun, Value 3) (root value 0.823). Top alternatives: Challenge the opponent's claim on Day 10 (Sun, Value 3) (v=0.842, n=460); Back the opponent's claim on Day 12 (number 4, Value 5) (v=0.828, n=235); Back the opponent's claim on Day 11 (number 2, Value 5) (v=0.814, n=173); Rest (do nothing) (v=0.813, n=118)

### game 9009, ply 14, player 0: swing +1.30 (vs_opponent_view)
Situation:
You are Player 0.
Round 2 of 12 (Player 1 leads; Day 2 dawns at the end of this round). Turn 4 of 4; Player 0 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: face-down
  Day 3: face-down
  Day 4: face-down, claimed by Player 0 (you): number 2, Value 4; no response yet
  Day 5: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 6: face-down
  Day 7: face-down
  Day 8: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 11: face-down, claimed by Player 0 (you): Moon, Value 3; no response yet
  Day 12: face-down
Scores: you 2, opponent 4.
You: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (root value 0.669). Top alternatives: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.734, n=662); Rest (do nothing) (v=0.612, n=84); Scout: spend a Lantern, then choose a Day to look at (v=0.607, n=81); Challenge the opponent's claim on Day 10 (number 4, Value 5) (v=0.515, n=47)

### game 9004, ply 23, player 1: swing +1.29 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (opponent): number 1, Value 5; backed by Player 1
  Day 7: face-down, claimed by Player 1 (you): number 2, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 4, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): number 5, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 2.
You: 0 free Seals (of 4), 2 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 2 Veils.
Chosen: Scout: spend a Lantern, then choose a Day to look at (root value 0.713). Top alternatives: Scout: spend a Lantern, then choose a Day to look at (v=0.728, n=788); Rest (do nothing) (v=0.655, n=211)

### game 9004, ply 24, player 1: swing +1.29 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Pending: choose the Day to Scout.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (opponent): number 1, Value 5; backed by Player 1
  Day 7: face-down, claimed by Player 1 (you): number 2, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 4, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): number 5, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 2.
You: 0 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 2 Veils.
Chosen: Scout Day 12 (root value 0.711). Top alternatives: Scout Day 12 (v=0.753, n=373); Scout Day 5 (v=0.704, n=131); Scout Day 9 (v=0.715, n=120); Scout Day 4 (v=0.697, n=108)

### game 9005, ply 24, player 0: swing +1.29 (vs_opponent_view)
Situation:
You are Player 0.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 2 of 4; Player 0 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down, claimed by Player 1 (opponent): number 1, Value 4; backed by Player 0
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (opponent): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (you): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 10: face-down
  Day 11: face-down, claimed by Player 1 (opponent): number 3, Value 5; no response yet
  Day 12: face-down, claimed by Player 1 (opponent): number 1, Value 5; no response yet
Scores: you 4, opponent 0.
You: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Opponent: 0 free Seals (of 4), 1 Lanterns, 3 Veils.
Chosen: Claim Day 5 (choose the type next; Value 2 colour / 4 number) (root value 0.724). Top alternatives: Claim Day 5 (choose the type next; Value 2 colour / 4 number) (v=0.769, n=776); Claim Day 8 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.651, n=44); Rest (do nothing) (v=0.646, n=34); Scout: spend a Lantern, then choose a Day to look at (v=0.637, n=31)

### game 9002, ply 23, player 1: swing +1.28 (vs_opponent_view)
Situation:
You are Player 1.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down, claimed by Player 1 (you): Moon, Value 2; no response yet
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (opponent): number 3, Value 5; no response yet
  Day 8: face-down, claimed by Player 0 (opponent): Moon, Value 3; no response yet
  Day 9: face-down
  Day 10: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down
Scores: you 4, opponent 2.
You: 1 free Seals (of 4), 2 Lanterns, 2 Veils.
Opponent: 2 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (root value 0.649). Top alternatives: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.691, n=847); Rest (do nothing) (v=0.592, n=37); Scout: spend a Lantern, then choose a Day to look at (v=0.51, n=28); Claim Day 5 (choose the type next; Value 2 colour / 4 number) (v=0.447, n=17)

### game 9011, ply 36, player 1: swing +1.28 (vs_opponent_view)
Situation:
You are Player 1.
Round 6 of 12 (Player 1 leads; Day 6 dawns at the end of this round). Turn 1 of 4; Player 1 to act (you).
Pending: choose the type for the claim on Day 6.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: face-down
  Day 7: face-down, claimed by Player 0 (opponent): number 4, Value 5; no response yet
  Day 8: face-down, claimed by Player 0 (opponent): number 4, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 6, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
  Day 11: face-down, claimed by Player 0 (opponent): number 5, Value 5; challenged by Player 1
  Day 12: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
Scores: you 9, opponent 6.
You: 1 free Seals (of 4), 1 Lanterns, 3 Veils.
Opponent: 0 free Seals (of 4), 1 Lanterns, 2 Veils.
Chosen: Claim type: number 1 (root value 0.512). Top alternatives: Claim type: number 1 (v=0.541, n=884); Claim type: Sun (v=0.401, n=60); Claim type: number 3 (v=0.262, n=12); Claim type: number 2 (v=0.235, n=10)

### game 9000, ply 17, player 0: swing +1.27 (vs_opponent_view)
Situation:
You are Player 0.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 1 of 4; Player 0 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down
  Day 4: face-down, claimed by Player 1 (opponent): number 3, Value 4; no response yet
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 7: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down
  Day 10: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 11: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 12: face-down
Scores: you 6, opponent 0.
You: 2 free Seals (of 4), 3 Lanterns, 2 Veils.
Opponent: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Scout: spend a Lantern, then choose a Day to look at (root value 0.829). Top alternatives: Scout: spend a Lantern, then choose a Day to look at (v=0.87, n=507); Veil: spend a Veil, then choose two adjacent unclaimed Days (v=0.846, n=97); Challenge the opponent's claim on Day 4 (number 3, Value 4) (v=0.83, n=96); Challenge the opponent's claim on Day 11 (number 2, Value 5) (v=0.749, n=57)

### game 9005, ply 16, player 0: swing +1.27 (vs_opponent_view)
Situation:
You are Player 0.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 1 of 4; Player 0 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down, claimed by Player 0 (you): Moon, Value 2; no response yet
  Day 4: face-down, claimed by Player 1 (opponent): number 1, Value 4; no response yet
  Day 5: face-down
  Day 6: face-down, claimed by Player 1 (opponent): number 6, Value 5; no response yet
  Day 7: face-down, claimed by Player 0 (you): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 10: face-down
  Day 11: face-down, claimed by Player 1 (opponent): number 3, Value 5; no response yet
  Day 12: face-down
Scores: you 6, opponent 0.
You: 1 free Seals (of 4), 3 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Back the opponent's claim on Day 4 (number 1, Value 4) (root value 0.705). Top alternatives: Back the opponent's claim on Day 4 (number 1, Value 4) (v=0.732, n=255); Back the opponent's claim on Day 11 (number 3, Value 5) (v=0.726, n=188); Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.73, n=181); Claim Day 10 (choose the type next; Value 2 colour / 4 number, +1 early bonus) (v=0.722, n=155)

### game 9000, ply 18, player 0: swing +1.27 (vs_opponent_view)
Situation:
You are Player 0.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 1 of 4; Player 0 to act (you).
Pending: choose the Day to Scout.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down
  Day 4: face-down, claimed by Player 1 (opponent): number 3, Value 4; no response yet
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 7: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 8: face-down
  Day 9: face-down
  Day 10: face-down, claimed by Player 0 (you): number 6, Value 5; no response yet
  Day 11: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 12: face-down
Scores: you 6, opponent 0.
You: 2 free Seals (of 4), 2 Lanterns, 2 Veils.
Opponent: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Chosen: Scout Day 8 (root value 0.825). Top alternatives: Scout Day 8 (v=0.846, n=282); Scout Day 11 (v=0.845, n=196); Scout Day 9 (v=0.827, n=126); Scout Day 5 (v=0.824, n=112)

### game 9004, ply 22, player 1: swing +1.27 (vs_opponent_view)
Situation:
You are Player 1.
Round 3 of 12 (Player 0 leads; Day 3 dawns at the end of this round). Turn 4 of 4; Player 1 to act (you).
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: face-down
  Day 4: face-down
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (opponent): number 1, Value 5; no response yet
  Day 7: face-down, claimed by Player 1 (you): number 2, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (you): number 5, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (you): number 4, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (opponent): number 5, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (opponent): number 2, Value 5; no response yet
Scores: you 4, opponent 2.
You: 1 free Seals (of 4), 2 Lanterns, 3 Veils.
Opponent: 1 free Seals (of 4), 3 Lanterns, 2 Veils.
Chosen: Back the opponent's claim on Day 6 (number 1, Value 5) (root value 0.689). Top alternatives: Back the opponent's claim on Day 6 (number 1, Value 5) (v=0.738, n=338); Scout: spend a Lantern, then choose a Day to look at (v=0.721, n=323); Challenge the opponent's claim on Day 12 (number 2, Value 5) (v=0.66, n=137); Challenge the opponent's claim on Day 6 (number 1, Value 5) (v=0.658, n=52)

### game 9004, ply 26, player 0: swing +1.27 (vs_opponent_view)
Situation:
You are Player 0.
Round 4 of 12 (Player 1 leads; Day 4 dawns at the end of this round). Turn 2 of 4; Player 0 to act (you).
Pending: choose the Day to Scout.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: face-down
  Day 5: face-down
  Day 6: face-down, claimed by Player 0 (you): number 1, Value 5; backed by Player 1
  Day 7: face-down, claimed by Player 1 (opponent): number 2, Value 5; no response yet
  Day 8: face-down, claimed by Player 1 (opponent): number 5, Value 5; no response yet
  Day 9: face-down, claimed by Player 1 (opponent): number 4, Value 5; no response yet
  Day 10: face-down, claimed by Player 0 (you): number 5, Value 5; no response yet
  Day 11: face-down
  Day 12: face-down, claimed by Player 0 (you): number 2, Value 5; no response yet
Scores: you 2, opponent 4.
You: 1 free Seals (of 4), 2 Lanterns, 2 Veils.
Opponent: 0 free Seals (of 4), 1 Lanterns, 3 Veils.
Chosen: Scout Day 11 (root value 0.559). Top alternatives: Scout Day 11 (v=0.593, n=432); Scout Day 7 (v=0.562, n=165); Scout Day 12 (v=0.575, n=134); Scout Day 5 (v=0.547, n=113)

## Example complete games (move list with values)
### game 9000 result [-1.0, 1.0]
 0 P0: Claim Day 6 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.198)
 1 P0: Claim type: number 5  (v=0.231)
 2 P1: Claim Day 11 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.07)
 3 P1: Claim type: number 2  (v=0.066)
 4 P0: Claim Day 10 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.387)
 5 P0: Claim type: number 6  (v=0.397)
 6 P1: Claim Day 4 (choose the type next; Value 2 colour / 4 number)  (v=0.1)
 7 P1: Claim type: number 3  (v=0.155)
 8 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.246)
 9 P1: Scout Day 9  (v=0.325)
10 P0: Veil: spend a Veil, then choose two adjacent unclaimed Days  (v=0.558)
11 P0: Veil Days 8 and 9  (v=0.619)
12 P0: Swap the two veiled cards  (v=0.627)
13 P1: Claim Day 7 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.402)
14 P1: Claim type: number 4  (v=0.447)
15 P0: Claim Day 2 (choose the type next; Value 2 colour / 4 number)  (v=0.573)
16 P0: Claim type: number 2  (v=0.562)
17 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.829)
18 P0: Scout Day 8  (v=0.825)
19 P1: Veil: spend a Veil, then choose two adjacent unclaimed Days  (v=0.224)
20 P1: Veil Days 8 and 9  (v=None)
21 P1: Swap the two veiled cards  (v=0.169)
22 P0: Rest (do nothing)  (v=0.852)
23 P1: Claim Day 5 (choose the type next; Value 2 colour / 4 number)  (v=0.186)
24 P1: Claim type: Moon  (v=0.173)
25 P1: Rest (do nothing)  (v=0.233)
26 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.805)
27 P0: Scout Day 12  (v=0.791)
28 P1: Rest (do nothing)  (v=0.305)
29 P0: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.776)
30 P0: Claim type: number 4  (v=0.814)
31 P0: Rest (do nothing)  (v=0.737)
32 P1: Rest (do nothing)  (v=0.238)
33 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.72)
34 P0: Scout Day 12  (v=0.722)
35 P1: Rest (do nothing)  (v=0.339)
36 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.177)
37 P1: Scout Day 6  (v=0.207)
38 P0: Claim Day 8 (choose the type next; Value 2 colour / 4 number)  (v=0.359)
39 P0: Claim type: number 3  (v=0.467)
40 P1: Back the opponent's claim on Day 6 (number 5, Value 5)  (v=-0.163)
41 P0: Rest (do nothing)  (v=None)
42 P0: Back the opponent's claim on Day 7 (number 4, Value 5)  (v=0.368)
43 P1: Back the opponent's claim on Day 10 (number 6, Value 5)  (v=-0.11)
44 P0: Rest (do nothing)  (v=None)
45 P1: Challenge the opponent's claim on Day 8 (number 3, Value 4)  (v=-0.147)
46 P1: Scout: spend a Lantern, then choose a Day to look at  (v=-0.062)
47 P1: Scout Day 12  (v=-0.086)
48 P0: Claim Day 9 (choose the type next; Value 2 colour / 4 number)  (v=0.33)
49 P0: Claim type: number 3  (v=0.323)
50 P1: Rest (do nothing)  (v=-0.197)
51 P0: Rest (do nothing)  (v=None)
52 P0: Back the opponent's claim on Day 11 (number 2, Value 5)  (v=-0.342)
53 P1: Back the opponent's claim on Day 9 (number 3, Value 4)  (v=0.484)
54 P0: Rest (do nothing)  (v=None)
55 P1: Back the opponent's claim on Day 12 (number 4, Value 5)  (v=0.521)
56 P1: Rest (do nothing)  (v=None)
57 P0: Rest (do nothing)  (v=None)
58 P1: Rest (do nothing)  (v=None)
59 P0: Rest (do nothing)  (v=None)
60 P0: Rest (do nothing)  (v=None)
61 P1: Rest (do nothing)  (v=None)
62 P0: Rest (do nothing)  (v=None)
63 P1: Rest (do nothing)  (v=None)
64 P1: Rest (do nothing)  (v=None)
65 P0: Rest (do nothing)  (v=None)
66 P1: Rest (do nothing)  (v=None)
67 P0: Rest (do nothing)  (v=None)
Final position:
history=[4, 7, 0, 2, 6, 10, 3, 5, 8, 11, 1, 9, 0, 3, 5, 6, 9, 10, 5, 18, 10, 15, 9, 19, 3, 16, 70, 52, 71, 63, 68, 6, 17, 1, 15, 70, 51, 71, 63, 68, 69, 4, 13, 69, 70, 55, 69, 11, 17, 69, 69, 70, 55, 69, 70, 49, 7, 16, 25, 69, 26, 29, 69, 39, 70, 55, 8, 16, 69, 69, 30, 28, 69, 31, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69]
P0 view:
You are Player 0.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 27, opponent 28.
You: 4 free Seals (of 4), 0 Lanterns, 2 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 2 Veils.
P1 view:
You are Player 1.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 28, opponent 27.
You: 4 free Seals (of 4), 0 Lanterns, 2 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 2 Veils.

### game 9001 result [-1.0, 1.0]
 0 P0: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.228)
 1 P0: Claim type: number 2  (v=0.259)
 2 P1: Claim Day 10 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.2)
 3 P1: Claim type: number 3  (v=0.238)
 4 P0: Claim Day 2 (choose the type next; Value 2 colour / 4 number)  (v=0.427)
 5 P0: Claim type: number 4  (v=0.431)
 6 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.209)
 7 P1: Scout Day 9  (v=0.163)
 8 P1: Claim Day 7 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.158)
 9 P1: Claim type: number 5  (v=0.205)
10 P0: Claim Day 9 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.621)
11 P0: Claim type: Moon  (v=0.672)
12 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.208)
13 P1: Scout Day 8  (v=0.258)
14 P0: Rest (do nothing)  (v=0.615)
15 P0: Claim Day 5 (choose the type next; Value 2 colour / 4 number)  (v=0.738)
16 P0: Claim type: number 1  (v=0.795)
17 P1: Claim Day 3 (choose the type next; Value 2 colour / 4 number)  (v=0.264)
18 P1: Claim type: number 2  (v=0.304)
19 P0: Rest (do nothing)  (v=0.8)
20 P1: Claim Day 8 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.54)
21 P1: Claim type: number 6  (v=0.552)
22 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.608)
23 P1: Scout Day 6  (v=0.626)
24 P0: Rest (do nothing)  (v=0.579)
25 P1: Claim Day 6 (choose the type next; Value 2 colour / 4 number)  (v=0.727)
26 P1: Claim type: number 6  (v=0.77)
27 P0: Back the opponent's claim on Day 7 (number 5, Value 5)  (v=0.453)
28 P0: Rest (do nothing)  (v=0.474)
29 P1: Rest (do nothing)  (v=None)
30 P0: Rest (do nothing)  (v=0.425)
31 P1: Rest (do nothing)  (v=None)
32 P1: Rest (do nothing)  (v=None)
33 P0: Back the opponent's claim on Day 6 (number 6, Value 4)  (v=0.36)
34 P1: Rest (do nothing)  (v=None)
35 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.306)
36 P0: Scout Day 11  (v=0.312)
37 P0: Claim Day 11 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.208)
38 P0: Claim type: number 4  (v=0.271)
39 P1: Challenge the opponent's claim on Day 9 (Moon, Value 3)  (v=0.577)
40 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.232)
41 P0: Scout Day 9  (v=0.242)
42 P1: Rest (do nothing)  (v=None)
43 P1: Back the opponent's claim on Day 12 (number 2, Value 5)  (v=0.645)
44 P0: Back the opponent's claim on Day 8 (number 6, Value 5)  (v=-0.614)
45 P1: Rest (do nothing)  (v=None)
46 P0: Scout: spend a Lantern, then choose a Day to look at  (v=-0.58)
47 P0: Scout Day 12  (v=-0.588)
48 P0: Back the opponent's claim on Day 10 (number 3, Value 5)  (v=-0.632)
49 P1: Back the opponent's claim on Day 11 (number 4, Value 5)  (v=0.649)
50 P0: Rest (do nothing)  (v=None)
51 P1: Rest (do nothing)  (v=None)
52 P1: Rest (do nothing)  (v=None)
53 P0: Rest (do nothing)  (v=None)
54 P1: Rest (do nothing)  (v=None)
55 P0: Rest (do nothing)  (v=None)
56 P0: Rest (do nothing)  (v=None)
57 P1: Rest (do nothing)  (v=None)
58 P0: Rest (do nothing)  (v=None)
59 P1: Rest (do nothing)  (v=None)
60 P1: Rest (do nothing)  (v=None)
61 P0: Rest (do nothing)  (v=None)
62 P1: Rest (do nothing)  (v=None)
63 P0: Rest (do nothing)  (v=None)
Final position:
history=[0, 3, 7, 8, 6, 5, 10, 11, 4, 2, 9, 1, 1, 2, 4, 6, 11, 9, 11, 15, 9, 16, 1, 17, 70, 52, 6, 18, 8, 13, 70, 51, 69, 4, 14, 2, 15, 69, 7, 19, 70, 49, 69, 5, 19, 26, 69, 69, 69, 69, 69, 25, 69, 70, 54, 10, 17, 40, 70, 52, 69, 31, 27, 69, 70, 55, 29, 30, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69]
P0 view:
You are Player 0.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 26, opponent 30.
You: 4 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 3 Veils.
P1 view:
You are Player 1.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 30, opponent 26.
You: 4 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 3 Veils.

### game 9002 result [-1.0, 1.0]
 0 P0: Claim Day 1 (choose the type next; Value 2 colour / 4 number)  (v=0.239)
 1 P0: Claim type: number 4  (v=0.283)
 2 P1: Claim Day 6 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=-0.034)
 3 P1: Claim type: number 6  (v=0.008)
 4 P0: Claim Day 7 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.404)
 5 P0: Claim type: number 3  (v=0.458)
 6 P1: Claim Day 3 (choose the type next; Value 2 colour / 4 number)  (v=0.077)
 7 P1: Claim type: number 2  (v=0.069)
 8 P1: Claim Day 10 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=-0.047)
 9 P1: Claim type: number 6  (v=0.021)
10 P0: Claim Day 8 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.737)
11 P0: Claim type: Moon  (v=0.755)
12 P1: Veil: spend a Veil, then choose two adjacent unclaimed Days  (v=0.081)
13 P1: Veil Days 11 and 12  (v=0.096)
14 P1: Swap the two veiled cards  (v=0.082)
15 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.691)
16 P0: Scout Day 12  (v=0.711)
17 P0: Challenge the opponent's claim on Day 3 (number 2, Value 4)  (v=0.672)
18 P1: Claim Day 4 (choose the type next; Value 2 colour / 4 number)  (v=0.411)
19 P1: Claim type: Moon  (v=0.486)
20 P0: Rest (do nothing)  (v=0.634)
21 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.507)
22 P1: Scout Day 12  (v=0.549)
23 P1: Claim Day 12 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.649)
24 P1: Claim type: number 2  (v=0.672)
25 P0: Scout: spend a Lantern, then choose a Day to look at  (v=-0.098)
26 P0: Scout Day 9  (v=-0.033)
27 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.713)
28 P1: Scout Day 11  (v=0.684)
29 P0: Claim Day 5 (choose the type next; Value 2 colour / 4 number)  (v=-0.056)
30 P0: Claim type: Moon  (v=0.029)
31 P0: Claim Day 9 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.065)
32 P0: Claim type: number 1  (v=0.074)
33 P1: Claim Day 11 (choose the type next; Value 2 colour / 4 number, +1 early bonus)  (v=0.643)
34 P1: Claim type: number 4  (v=0.704)
35 P0: Scout: spend a Lantern, then choose a Day to look at  (v=0.147)
36 P0: Scout Day 6  (v=0.159)
37 P1: Scout: spend a Lantern, then choose a Day to look at  (v=0.711)
38 P1: Scout Day 9  (v=0.714)
39 P1: Rest (do nothing)  (v=None)
40 P0: Back the opponent's claim on Day 6 (number 6, Value 5)  (v=-0.292)
41 P1: Rest (do nothing)  (v=None)
42 P0: Rest (do nothing)  (v=None)
43 P0: Rest (do nothing)  (v=-0.31)
44 P1: Back the opponent's claim on Day 7 (number 3, Value 5)  (v=0.727)
45 P0: Back the opponent's claim on Day 12 (number 2, Value 5)  (v=-0.529)
46 P1: Rest (do nothing)  (v=None)
47 P1: Back the opponent's claim on Day 8 (Moon, Value 3)  (v=0.764)
48 P0: Back the opponent's claim on Day 11 (number 4, Value 5)  (v=-0.404)
49 P1: Rest (do nothing)  (v=None)
50 P0: Rest (do nothing)  (v=None)
51 P0: Back the opponent's claim on Day 10 (number 6, Value 5)  (v=-0.759)
52 P1: Back the opponent's claim on Day 9 (number 1, Value 5)  (v=0.769)
53 P0: Rest (do nothing)  (v=None)
54 P1: Rest (do nothing)  (v=None)
55 P1: Rest (do nothing)  (v=None)
56 P0: Rest (do nothing)  (v=None)
57 P1: Rest (do nothing)  (v=None)
58 P0: Rest (do nothing)  (v=None)
59 P0: Rest (do nothing)  (v=None)
60 P1: Rest (do nothing)  (v=None)
61 P0: Rest (do nothing)  (v=None)
62 P1: Rest (do nothing)  (v=None)
63 P1: Rest (do nothing)  (v=None)
64 P0: Rest (do nothing)  (v=None)
65 P1: Rest (do nothing)  (v=None)
66 P0: Rest (do nothing)  (v=None)
Final position:
history=[3, 4, 1, 6, 8, 11, 2, 10, 0, 5, 7, 9, 0, 2, 6, 5, 10, 9, 0, 17, 5, 19, 6, 16, 2, 15, 9, 19, 7, 13, 71, 66, 68, 70, 55, 34, 3, 13, 69, 70, 55, 11, 15, 70, 52, 70, 54, 4, 13, 8, 14, 10, 17, 70, 49, 70, 52, 69, 25, 69, 69, 69, 26, 31, 69, 27, 30, 69, 69, 29, 28, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69, 69]
P0 view:
You are Player 0.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 25, opponent 32.
You: 4 free Seals (of 4), 0 Lanterns, 3 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 2 Veils.
P1 view:
You are Player 1.
The game is over.
Calendar (Seasons: Days 1-4, 5-8, 9-12):
  Day 1: dawned (card in the face-down Past pile)
  Day 2: dawned (card in the face-down Past pile)
  Day 3: dawned (card in the face-down Past pile)
  Day 4: dawned (card in the face-down Past pile)
  Day 5: dawned (card in the face-down Past pile)
  Day 6: dawned (card in the face-down Past pile)
  Day 7: dawned (card in the face-down Past pile)
  Day 8: dawned (card in the face-down Past pile)
  Day 9: dawned (card in the face-down Past pile)
  Day 10: dawned (card in the face-down Past pile)
  Day 11: dawned (card in the face-down Past pile)
  Day 12: dawned (card in the face-down Past pile)
Scores: you 32, opponent 25.
You: 4 free Seals (of 4), 0 Lanterns, 2 Veils.
Opponent: 4 free Seals (of 4), 0 Lanterns, 3 Veils.

