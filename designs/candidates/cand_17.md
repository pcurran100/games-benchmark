# Fogbound Peal

## Pitch (2 sentences)
Two bands of monks share one tower of five bells on a foggy night. They take turns ringing "changes" (swaps of adjacent bells) under the change-ringer's law that no row may ever repeat, and each band secretly waits for its own bells to land in the right places so it can toll them together in one chord.

## Components
- A public "row": an ordering of 5 bells (1-5) in 5 places. It starts as rounds, 1-2-3-4-5.
- A record of every row rung so far (public).
- 20 Call cards, one per (bell b, place p) with b != p. The 5 "rounds" cards are left out. A card is *satisfied* when bell b is in place p.
- A score track.

## Rules
**Setup.** Shuffle the 20 Call cards. Deal 4 face down to each player as a private hand. The other 12 form the face-down deck. The row is rounds and the record holds only rounds. P1 rings first.

**Turn structure.** The game has 16 changes in total, rung alternately (P1 rings changes 1, 3, ..., 15 and P2 rings 2, 4, ..., 16). Every turn is a Toll phase followed by a Change. P1's first turn has no Toll phase, because no card can be satisfied by rounds. After change 16, P1 takes one last Toll phase and the game ends. This gives each player exactly 8 Toll phases and 8 Changes.

**Toll phase.** The active player does exactly one of these:
- **Toll a chord:** reveal any non-empty set of hand cards that are all satisfied right now. Score T(k) = 1, 3, 6, 10 for k = 1, 2, 3, 4 cards. Tolled cards stay face up. Then draw back to 4 cards from the deck, as far as the deck allows.
- **Recast:** discard one hand card face down and draw one card. You can only do this if the deck is not empty.
- **Keep silence:** do nothing.

(Encoding: the player picks cards one at a time with "toll card c", then "ring". "Recast c" and "silence" are each a single action.)

**Change.** The active player chooses a non-empty set of *disjoint* adjacent pairs among (1-2), (2-3), (3-4), (4-5) and swaps each pair. There are 7 possible sets: the four single pairs plus {12,34}, {12,45} and {23,45}. **The new row must not appear in the record.** It is then added to the record. Because of this rule you can never undo the opponent's last change, and the bells can never cycle. If no change is legal, the player skips the change. If both players skip in a row, the game goes straight to the final Toll phase (taken by whoever did not take the most recent Toll phase) and then ends.

**Information.** Each player sees the row, the record, all tolled cards, both scores, both hand sizes, the deck size and the number of face-down discards. Each player sees their own hand and their own discards. Nobody sees the deck or the opponent's hand or discards.

**Scoring and end.** The game ends after the final Toll phase, which comes at most 16 changes plus 1 Toll phase after the start. The higher score wins. On a tie, the player whose largest single chord was bigger wins. If that is also equal, the game is a draw. Cards left in hand score nothing.

## Hidden information and chance
- **Hidden:** each player's 4-card hand of targets, the face-down discards and the order of the deck.
- **Chance:** the deal and the refills. That is the only randomness.
- **Why chance mostly shapes knowledge, not the result:**
  - Every card is equally reachable in principle, since any bell can reach any place in a few changes. What decides a card is whether the shared row gets there and stays there through the opponent's change.
  - Recasting lets a player get rid of awkward cards.
  - Points come in steadily over 8 Toll phases each, and every point is revealed as soon as it is scored. There is no end-of-game reveal or swing: hidden hands are only uncovered bit by bit as cards are tolled.

## Why it is strategically deep
- **Tolling once vs. building a chord (beats greedy play).** Tolling a satisfied card now earns 1 point. Holding it while you arrange a second and third card earns 3 or 6. But a held card has to survive the opponent's change, which can move up to 4 bells. A one-step greedy player tolls singles and loses to a player who builds chords.
- **Fog and denial.** You toll at the start of *your* turn, so a setup must survive one opponent change. The opponent can only break what they can guess. Your changes leak your targets: repeatedly pushing bell 4 toward place 2 gives it away. Strong players:
  - make changes that serve several possible hands at once;
  - set up targets that a single change cannot all break (for example, satisfied bells spread across places 1, 3 and 5);
  - use double swaps that help themselves while also wrecking the configuration they suspect the opponent is building.
- **Shared row, conflicting or aligned goals.** One row serves both players. A change that helps you may also satisfy hidden cards in the opponent's hand. The opponent's tolls and silences are evidence about which cards they hold.
- **The true-peal rule.** Because rows cannot repeat, every change permanently removes some future rows. The rule kills ping-pong, gives each position a one-way history and rewards planning paths through the space of 120 rows.
- **Tempo of information.** Recasting gives up a turn's scoring for better cards, and you are discarding while the opponent watches what you toll. Keeping silence hides how close you are.
- **No dominant strategy.** Pure denial gives up your own progress. Pure building gets punished by a reader who disrupts you. Tolling early gives up chord value, and tolling late risks disruption.

## Closest existing game and how this differs
The closest is the bell-ringing "method" puzzle (change ringing, a solo pattern art), and among games, abstract permutation sliders such as *Ricochet*-style goal puzzles and target-card games like *Ticket to Ride* (secret objectives on a shared map).
- **Unlike change ringing:** Fogbound Peal is adversarial, and the opponent's targets are hidden.
- **Unlike Ticket to Ride:** there is no private board property. Both players act on a *single shared permutation* that neither owns. Scoring needs satisfied cards to survive an opponent's move (toll at the start of your own turn). The no-repeat rule makes the state space one-directional.
- **Not a betting, auction, bluff-calling or trick-taking game:** the only interaction is moving a shared state and reading the opponent's intentions from their moves.

## Determinization sampler
From player i's view, the unseen cards are the 20 cards minus i's own hand, i's own discards and all tolled cards. The opponent's hand size h and face-down discard count d are public, and so is the deck size. Shuffle the unseen cards uniformly and deal h to the opponent's hand, d to the opponent's discards and the rest to the deck in random order.

Every such deal is legal and consistent. Passing, silence and recasting are always legal whatever the hand, and tolled cards are already public, so no rejection step is needed. A better agent can weight its samples by how likely the opponent's actions were under each hand (for example, from repeated pushes of particular bells), but that belongs to the policy, not to correctness.

## Size estimate
- **Decisions:** 16 changes plus 16 Toll phases, at roughly 1-3 actions each. That is about 35-50 decisions per game.
- **Branching:**
  - Change: at most 7, usually 5-7 after excluding repeated rows.
  - Toll phase: 1 silence + up to 4 recasts + 0-4 tolls, so about 2-9 options.
- **Distinct action ids:** 20 (toll card c) + 1 (ring) + 20 (recast card c) + 1 (silence) + 7 (changes) = **49**.
- **State:** the row, a record of up to 17 rows (out of 120), hands, deck and scores. This is small and MCTS-friendly.

## Mechanics tags
shared-state-manipulation, permutation, secret-objectives, set-collection-chords, denial, intention-reading, tempo, no-repeat-history
