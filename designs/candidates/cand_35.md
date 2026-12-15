# Saros Seals

## Pitch (2 sentences)
Two caravanserai astrologers stake wax Seals on predictions about a face-down calendar of twelve coming skies; each prediction can be ignored, backed for a share of the profit, or challenged for a reversal. Each player has secretly seen part of the calendar and can secretly shuffle it, and each dawn's sky is shown once and then shrouded again, so the winner is the one who best remembers what has been seen, swapped, spent and claimed.

## Components
- 12 Sky cards: Sun 1-6 and Moon 1-6 (every card unique).
- A calendar row of 12 Day spaces (Days 1-12) in three Seasons: Days 1-4, 5-8, 9-12.
- Per player: 4 Seals, 3 Lanterns, 3 Veils, and a score track (scores may go negative).
- A face-down "Past" pile.

## Rules
**Setup.** Shuffle the Sky cards face-down onto Days 1-12. Each player secretly looks at one random Day in each Season. The two players never see the same Day. Each player takes 4 Seals, 3 Lanterns and 3 Veils. Scores start at 0.

**Turn structure.** There are twelve rounds, and round r ends with the Dawn of Day r. Player 1 leads odd rounds and Player 2 leads even rounds. Each round has four turns in the order leader, other, leader, other. On each turn a player takes exactly one action. The game therefore lasts exactly 48 turns.

**Actions.**
- *Claim:* place a free Seal on an undawned, unclaimed Day d with d >= r. Name Sun, Moon, or a number 1-6. A number claim ignores colour, so two cards match it. The claim's Value is 2 for a colour or 4 for a number. Add +1 if d - r >= 4 at the moment of claiming.
- *Back* or *Challenge:* place a free Seal on an opponent's claim that has no response yet. Each claim can receive at most one response.
- *Scout:* spend a Lantern to look privately at the card on any undawned Day.
- *Veil:* spend a Veil and choose two adjacent unclaimed Days that are both > r. Secretly either swap their cards or leave them as they are. The opponent learns only which two Days were veiled.
- *Rest:* do nothing.

**Dawn.** Reveal Day r's card to both players. If the Day holds a claim, score it:
- Correct claim: claimant +Value; a backer scores +2; a challenger scores -Value.
- Wrong claim: claimant -2; a backer scores -3; a challenger scores +Value.

All Seals on that Day return to their owners. Then place the card face-down on the Past pile and remove the claim: neither is shown again.

**Information.** Both players see every action and its target, including claim types and which Days were veiled. They also see each Dawn card at the moment it is revealed, the scores, and all resource counts. Only you know your Season looks, your Scout results and your Veil choices.

**Scoring and end.** After Day 12's Dawn, the player with the higher score wins. If scores are tied, the player with more correct number claims wins. If that is also tied, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:** your three Season looks (both which Days and which cards), your Scout results (they see where you scouted but not what you saw), and whether each of your Veils swapped. Both players know nothing about six Days at the start.
- **Chance decides only the knowledge each player starts with:** the card layout and which Day in each Season each player looks at. Cards have no value of their own. A Sun 6 scores no more than a Moon 1, so being "dealt" a good card does not exist. What counts is knowing a card that the opponent does not know you know. The deal is symmetric: each player gets exactly one look per Season. Season 1 looks can never earn the early bonus, and Season 3 looks always can, for both players alike.
- **Information is uncovered gradually.** One Day dawns per round, and claims are scored in small amounts (2-5, or at most a 10-point swing when challenged) across roughly 10-16 claims per game. No single final reveal swings the result. Skill compounds over all 48 turns.

## Why it is strategically deep
- **Claim timing is a three-way trade-off.** Claiming early earns +1 and locks the Day against Veils. It also ties up one of only 4 Seals for many rounds. Above all, it gives the opponent many turns to Scout the Day and then Back the claim (which takes some of your profit) or Challenge it (which punishes a guess). Claiming on the last turn of a round (lead 0) can never be answered, but it earns no bonus, and you risk that the card was Veiled away or the Day was claimed first. Each player gets that last turn in six rounds.
- **The response calculus depends on belief, not on the board.** For a claim with Value 5 and probability p of being correct, the claimant's net result is about 7p-2 if ignored, 2p+1 if backed, and 17p-7 if challenged. So the opponent should Back when p > 0.6, Challenge when p < 0.5, and otherwise ignore it. Everything therefore turns on estimating p, which is hidden information. Was this Day plausibly the claimant's Season look? Was it Veiled since then? Did they Scout it?
- **No dominant strategy.**
  - Claiming every look at once wastes Seals and invites cheap Backs.
  - Waiting invites Veils that turn your certainty into a 50/50.
  - Bluff number claims lose to Challenges.
  - Always challenging loses 2 Value to every informed claim.
  - Always backing feeds bait claims (a deliberately wrong claim that is backed still nets the claimant +1).
- **Several plans are about equally strong.** These include:
  - an "almanac" plan of early informed claims;
  - a "shroud" plan of Veils on the opponent's likely look-Days followed by late safe claims;
  - a "broker" plan that spends Lanterns on the opponent's claims and profits from Backs and Challenges;
  - a "count" plan of late colour and number claims based on the Past.
  Strong players mix them according to the position.
- **Greedy play is exploitable.** A player who maximises immediate expected score claims looks at once, never Veils, and responds only on certain information. The opponent can then predict all of that player's knowledge, Back every claim (which takes almost half the value), and Veil around the remaining looks.
- **Managing what you reveal.** Where you Scout, which Days you avoid, and which pairs you Veil all leak what you know. Veiling a pair where you know neither card is a pure bluff that only costs a token.

## What a player must remember
The visible position shows only: the face-down undawned Days, open claims with their type and Value, response Seals, scores, resource counts and the round. It does NOT show any of the following.
1. **Your own Season looks and Scout results.** They are seen once and never displayed again. Forgetting them throws away all your informed claims (about 12-20 points, which usually decides the game).
2. **The Veil history and your own swap choices.** You need them to work out where each known card is now. When the opponent Veils across one of your known Days, that card is 50/50 between two Days. Losing track turns certain claims into coin-flips (about 4-8 points lost) and makes you challenge or back the wrong claims.
3. **Every Dawn card.** The Past pile is face-down. Counting which of the 12 unique cards remain is what makes late colour and number claims, and judgements of the opponent's claims, profitable. Forgetting costs about 3-6 points over the last four rounds.
4. **The opponent's claim history, including resolved claims, and which of their Season looks are "spent".** For example, an early correct number claim on Day 6 almost certainly used their Season-2 look. A later unscouted number claim in Season 2 is therefore likely a guess, and you should Challenge it. A player who forgets this backs bluffs and challenges informed claims (about 5-10 points).
5. **The opponent's Scout targets and Veils, and what they did afterwards.** A Scout that is followed by no claim and no response suggests a card they do not like. A Veil next to a Day suggests they know one of the two cards.
6. **The current values of p for open claims.** These depend on all of the above, and nothing on the board records them.

## Closest existing game and how this differs
The closest game is **Mascarade**, which has secret swap-or-not of face-down cards, public claims and challenges. Celestia, where players stake on a hidden outcome, is more distant. Saros Seals differs in several concrete ways:
- Claims are predictions about a shared calendar that resolves on a fixed public schedule, one Day per round. They are not claims about your own role used to trigger powers.
- A challenge never forces an immediate reveal. It is a stake that pays off at that Day's Dawn.
- Opponents may *back* a claim to share in its profit, so the claimant must manage how credible they look, not just whether they are telling the truth.
- Claim timing has explicit tempo costs: an early bonus, limited Seals, and locking the Day against Veils.
- Revealed cards are shrouded again, so the game turns on counting and memory rather than on swap tracking alone.

There is no hand ranking, no bidding for a pot, no claim that must be "raised", and no truth-check triggered by a challenge, so it is not a Liar's Dice, Coup or poker structure.

## Determinization sampler
The unknowns are the initial layout (a permutation of the 12 cards), the opponent's three look-Days, and the opponent's swap bits (at most 3, so at most 8 combinations).
1. Sample the opponent's look-Days: one per Season, chosen uniformly from the Days in that Season that I did not look at (3 options each). Optionally reweight these by how plausible the opponent's claims and responses are given the sampled looks.
2. For each of the at most 8 combinations of opponent swap bits, replay all Veils (I know my own bits) to get the full sequence of permutations. Map every observation back to a constraint "card X was initially on Day y". The observations are my looks, my Scouts (each mapped from the time it was taken) and every Dawn card. Reject a combination if two constraints conflict.
3. Weight each surviving combination by (number of unconstrained cards)!, which is uniform over completions. Pick one combination, assign the unconstrained cards to the unconstrained initial Days uniformly at random, and replay the Veils to get the current layout.

This is exact, needs no rejection loop beyond at most 8 checks, and costs microseconds.

## Size estimate
- **Decisions:** exactly 48 turns, plus about 10-16 claim-type sub-choices and up to 6 swap/keep sub-choices. That is about 60-70 decisions per game.
- **Action ids (70 in total):**
  - 0-11: Claim Day d (followed by a sub-choice of type)
  - 12-19: claim type (Sun, Moon, 1-6)
  - 20-31: Back Day d
  - 32-43: Challenge Day d
  - 44-55: Scout Day d
  - 56-66: Veil pair (d, d+1)
  - 67-68: Keep / Swap
  - 69: Rest
- **Branching:** 15-30 first-step options early, falling to 5-12 in the late game. Claim-type steps have 8 options and Veil steps have 2.
- **State:** a 12-card permutation, claims and responses on 12 Days, small resource counters and two scores.

## Mechanics tags
staking, challenges, backing, prediction, hidden-information, secret-swap, deduction, card-counting, memory, tempo, bluffing, resource-management
