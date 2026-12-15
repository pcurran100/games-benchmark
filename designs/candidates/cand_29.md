# Barker's Quarry

## Pitch (2 sentences)
Quarried gemstones sit face-down under a row of eight carnival cups. Players peek under cups, stake claims and run shell-game shuffles that may or may not really swap anything, so the winner is the player who best remembers what they saw, where it has moved since, and what each of the opponent's touches meant.

## Components
- 8 cups in a row, positions 1-8.
- 24 stones (face-down tokens): Cracked -3 x4, Rubble 0 x4, Agate 1 x4, Jasper 2 x4, Topaz 3 x3, Opal 4 x3, Diamond 6 x2 (total 33).
- A bag for the 24 stones.
- 2 stake markers per player.

## Rules
**Setup.** Shuffle all stones into the bag and draw 8 of them face-down, one under each cup. Nobody sees them. Scores start at 0 and score piles are kept face-down.

**Rounds.** The game has 4 rounds of 10 turns each, with players alternating turns. P1 starts rounds 1 and 3, and P2 starts rounds 2 and 4. Each player begins every round with 2 stake markers.

**Turn.** A turn is two decisions, made in this order:
1. **Look** (mandatory): choose any cup, including a staked one. You privately see its stone. The opponent sees only which cup you chose.
2. **Act**: choose one of these:
   - **Stake** an unmarked cup by placing one of your markers on it. Markers never move.
   - **Touch** an adjacent pair (k, k+1), with a secret choice of **Swap** (exchange the two stones) or **Feint** (leave them in place). The opponent sees only the pair. Markers stay on their cups, so stones slide under them. You may not touch the exact pair the opponent touched on their immediately preceding turn.

   If the number of turns you have left this round equals the number of markers you have left, you must Stake. This means every marker gets placed.

**Round end.** After 10 turns, the staked cups are flipped one at a time from left to right. Both players see each stone, its owner scores its value, and the stone goes face-down onto that player's score pile. Markers return to their owners. Cups emptied this way are refilled from the bag, face-down and left to right. Stones that were not staked stay where they are, still face-down.

**Information.** Each player observes:
- their own Look results;
- both players' Look cup indices;
- all stakes;
- all touched pairs;
- their own Swap/Feint choices;
- all round-end reveals.

The board shows only face-down cups, the markers placed this round, and the round and turn number. It does not show past Looks, touches, revealed stones or scores.

**End.** After round 4 the higher total wins, and equal totals are a draw. The game always lasts exactly 40 turns, which is 80 decisions.

## Hidden information and chance
- **Hidden from the opponent:** the value of every stone you have looked at, and the real Swap/Feint bit of each of your touches. Each player therefore holds a private and growing map of the row, which degrades every time the opponent touches a pair whose bit they cannot see.
- **Hidden from both players:** stones nobody has looked at, and the 4 stones that stay in the bag at the end (8 + 3x4 = 20 stones enter play).
- **What chance decides:** only the order of the bag, which means which stone lies under which cup and what each refill brings. Every stone reaches the scores only through a deliberate stake. Values can be learned in advance by Looks, which cost no tempo, and every player gets one Look per turn, 20 per game. The round-end flips are small and happen four times. Before a flip, a good player usually knows the value under their own stakes, or has deliberately accepted a known risk. The outcome is therefore driven by who knows more at the moment of staking and touching, not by the draws.

## Why it is strategically deep
- **Stake timing.** Staking a known Diamond early tells the opponent that this cup is good, because they saw you Look there and then stake it. An opponent who knows where a Cracked stone is and has an adjacent stake can swap the Diamond into their own cup and the -3 into yours. Staking late is safer but can leave you forced onto poor cups. Two plans are viable here: "stake early and guard" and "stake last and pounce".
- **Your touches as bluffs.** Touch (4,5) right after looking at 4 and the opponent must guess whether you moved the stone or are feinting. Their only test is to spend future Looks re-checking, which is a Look not spent on new information.
- **Their touches as inference.** When the opponent touches near your stake, does that mean they know something under it is bad, or are they setting up? Their Look history shows which stones they could know about.
- **The no-undo rule and limited turns.** These stop ping-pong. A war over one cup has to route through other pairs, which costs tempo and shows intent.
- **Greedy play is exploitable.** "Stake the best stone you know now" walks into adjacent swap traps. "Never touch" leaves the opponent's knowledge intact. "Always swap" makes you predictable. Feinting is valuable only because real swaps happen, so there is no dominant pure policy.
- **Perfect information matters.** Seeing the opponent's Swap/Feint bits and Look results would reveal exactly which cups are traps and which are prizes, so hidden information changes the right move constantly.
- **Seat balance.** Alternating the start player balances the last-mover advantage over the 4 rounds.

## What a player must remember
The visible position does NOT show any stone value, any earlier Look, earlier touches or their bits, earlier reveals, or either score. All of this lives only in the history:
1. **Your own Look results (cup, value, turn).** Without them you are staking blind. The expected value of a blind stake is about +1.4, against +4 to +6 for a stake you know is good. Forgetting your Looks costs roughly 10-15 points per game, which is decisive.
2. **Every touched pair since each Look, and your own Swap/Feint bits.** A Diamond seen at cup 3 in turn 2 may be at cup 2, 3 or 4 by turn 7. You can track your own swaps exactly only if you remember them. Opponent touches turn each memory into a probability that you must keep updating.
3. **The opponent's Look indices and what they did next.** "They looked at 6, then touched (6,7), then staked 7" is strong evidence. The board shows only the final marker.
4. **Stones carried over between rounds.** Unstaked stones persist, so knowledge from round 1 is still valuable in round 3, if you can follow the touches in between.
5. **Retroactive decoding from reveals.** A round-end flip of a known stone in an unexpected cup proves which of the opponent's earlier touches were real swaps. That updates your map of every other stone those touches involved.
6. **Counting.** Track which stones have been revealed: whether both Diamonds are gone, and how many Cracked stones are still unaccounted for. This sets the value of blind stakes and of refills.
7. **Scores.** The score piles are face-down, so whether to gamble in round 4 or play safe depends on remembering the running totals.

A player who keeps only the current board plays at roughly the level of a random-staking player. A player who keeps their own Looks but drops touch tracking loses most of the swap-trap and bluff battles.

## Closest existing game and how this differs
The closest are **Concentration (Memory)** and the carnival **shell game**.
- **Concentration:** cards are flipped publicly and players remember them to find matching pairs. Here there is no matching. Information is gained privately, one cup per turn, and the opponent's Looks are visible but their results are not. Values are not fixed in place: they move under public-pair, private-bit shuffles.
- **Shell game:** one operator shuffles and one guesser follows. Here both players are operator and guesser at once. Claims (stakes) are fixed to positions while the contents keep moving underneath them, which creates a contest of trapping and protecting stakes that has no counterpart in either game.
- **Other families:** there is no betting, bidding, majority, trick or bluff-call structure.

## Determinization sampler
For player i, the unknowns are:
- the identity of each stone placed (8 at setup plus the refills of each round);
- the opponent's Swap/Feint bits, one per opponent touch.

Procedure:
1. Assign each stone placement a slot id.
2. Sample the opponent's bits one at a time in chronological order. Prior is 0.5, or use a policy model.
3. For a given set of bits, every cup at every turn maps to a known slot. So each of i's Look results and each reveal pins a value to a slot.
4. Reject the sample if one slot gets two different values, or if the pinned values exceed the stone multiset. Backtrack on the latest bit, so failures are caught early. Most bit vectors are consistent, because only Looks and reveals that are later contradicted constrain them.
5. Fill the unpinned slots, including the bag, with a uniform random permutation of the stones not yet accounted for.

The resulting state is fully consistent with i's observations. The opponent's past Look results are implicitly sampled, because they are just the values under the cups they looked at.

## Size estimate
- **Decisions:** exactly 80 (40 turns x Look + Act), plus 4 chance phases (the setup deal and three refills).
- **Branching:** Look has 8 options. Act has up to 8 stakes plus up to 6 legal pairs x 2 = up to about 20, typically 12-20 (fewer when stakes are forced).
- **Distinct action ids: 30.** Look 1-8 (8), Stake 1-8 (8), Touch pair (k,k+1) x {Swap, Feint} for k = 1-7 (14).
- **State:** 8 cup slots, a bag of at most 16, 4 markers, 2 scores and the history of bits.

## Mechanics tags
memory, hidden-shuffle, private-peek, position-tracking, bluffing-by-action, inference-from-actions, staking, counting, tempo
