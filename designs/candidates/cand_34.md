# The Weir Clock

## Pitch (2 sentences)
Two clockmakers post bonds forecasting whether each hour released by a flooding weir-clock will Ebb or Surge, while secretly tampering with the hour-cards and striking rival bonds they believe are doomed. Every tamper moves a card someone once saw into a hand nobody can see, so the winner is whoever best tracks where the water went.

## Components
- 24 Tide cards: values 1-8, three of each. Values 1-4 are **Ebb**, 5-8 are **Surge**.
- A row of 14 Hour spaces.
- Per player: 4 Bonds (values 1, 2, 2, 3), 4 Wrench markers, Ebb/Surge claim tokens, a score track.

## Rules
**Setup.** Shuffle the Tide cards. Deal 14 face-down as Hours 1-14, 3 to each player's hand, and set the last 4 aside unseen (the Deep). Each player privately views 4 Hours chosen at random (independently per player; overlap allowed); the numbers of the viewed Hours, not their values, are announced once. Scores start at 0.

**Turn structure.** Round r has a Starter: P1 if r is odd, P2 if even. Each round has four turns: Starter, other, Starter, other. Then the **Tide** resolves the lowest-numbered unresolved Hour. (Whoever ends a round starts the next, so each round boundary gives one player two turns in a row.) The game ends when every Hour is resolved: at most 14 rounds.

**Actions** (one per turn):
- **Stake**: choose an unresolved Hour without your Bond on it, then a claim (Ebb/Surge) together with one of your free Bonds. The Bond is placed face-up; the claim token face-down. If at least 3 unresolved Hours lie before that Hour, the Stake is **Long** (worth double).
- **Tamper**: choose an unresolved Hour you have not tampered, then one of your hand cards; spend a Wrench (it stays on the Hour as a public mark) and swap that card with the Hour's card. You see the card you take.
- **Strike**: choose an unresolved Hour holding an opponent Bond and none of yours. It resolves at once; additionally you gain that Stake's worth if its claim is wrong, or lose it if right.
- **Pass.**

**Resolving an Hour.** Reveal its card and every claim on it. A Stake's worth is its Bond value, doubled if Long; the owner gains the worth if the claim matches the card's band, otherwise loses it. Bonds return to their owners. The card goes face-down into the Silt and is never viewed again.

**Information.** Public: every action choice (which Hour was staked, with which Bond, Long or not; which Hour was tampered or struck), every revealed card and claim, scores. Private to you: your hand, your claims, the values of Hours you viewed, cards you inserted or took. Hidden from you: the opponent's hand, their unrevealed claims, the card any opponent Tamper inserted, unviewed Hours, the Deep. Wrench marks do not show the order of tampers.

**Scoring and end.** After the last Hour resolves, the higher score wins. If tied, the higher hand total wins; if still tied, the game is drawn.

## Hidden information and chance
- **Hidden from the opponent:** your 3 hand cards; the values of your 4 viewed Hours; the direction of every open claim you hold; which card you inserted when tampering; the card you removed when tampering, unless they had viewed it themselves.
- **Hidden from both:** unviewed Hours and the 4 Deep cards, so counting never fully closes.
- **What chance decides:** the shuffle decides card values, starting hands, and which 4 Hours each player gets to view. It decides who knows what, not who wins. Unknown Hours are coin flips for everyone. Points come from knowing more than the opponent, and that edge is built and lost by play: tampering creates knowledge, a later opposing tamper destroys it, and inference recovers it.
- **Gradual reveals:** exactly one Hour (plus any struck Hours) is revealed per round, together with the claims on it. There is never a large final reveal. Every reveal also updates both players' models of hands, inserted cards and remaining bands.
- An uninformed Stake has expected value 0. A badly informed one gets Struck for a double swing. Luck therefore cannot carry a weak player.

## Why it is strategically deep
- **Long versus safe.** A Long Stake doubles the payout. It also locks a Bond for many rounds and leaves the Stake exposed to Tamper and Strike the whole time. Staking at the last moment is safe but single value. A rushed Long Stake on a viewed Hour tells the opponent which Hour you know, and the Bond size shows how sure you are.
- **Sabotage needs inference.** To ruin a Stake you must guess its hidden direction and insert a card of the opposite band, choosing that card before you see the one you take out. If you also viewed that Hour, or can work out the owner's claim from the cards they are known to hold, sabotage is strong. Otherwise it is a coin flip that may even strengthen their Stake, and it hands them knowledge of the card you inserted.
- **The double turn.** The player who ends a round starts the next one. A Tamper on the 4th turn followed by a Strike on the next turn leaves the victim no chance to repair. Both seats get this every other round, and Strikes shift which Hour resolves in which round. Players fight over timing: who holds the last unspent Tamper on an Hour as it reaches the front.
- **One Tamper per player per Hour.** If your Stake is sabotaged and you still have your Tamper on that Hour, you can repair it, and then you have the final word. Spending your Tamper early to gain knowledge gives up that defence.
- **Wrenches and hand cards are scarce.** You have 4 Wrenches, and you can sabotage a Surge claim only by holding an Ebb card. Inserting your high cards also weakens the tie-break. Every Tamper leaks to the opponent that you now know that Hour's value.
- **No dominant plan.** Viable approaches include: Long-staking the Hours you viewed early; hoarding Wrenches and hunting Strikes; and tampering for knowledge first and then making safe short Stakes. Each has a counter. Long-stakers feed Strikes, Strike-hunters bleed tempo on Passes, and knowledge-tamperers reveal which Hours they control. Greedy play, which Long-stakes everything it knows at once with maximum Bonds, is predictable and gets exploited by double-turn sabotage.

## What a player must remember
The current board shows: unresolved face-down Hours, Bonds on them (owner, value, Long flag), Wrench marks (who has tampered where, not in what order), scores, and your own hand and claims. It does NOT show:
1. **The values of your 4 viewed Hours.** You see them once at setup. Forgetting them removes almost all of your informed-staking edge, which is roughly half of a strong player's points.
2. **Which 4 Hours the opponent viewed.** This is announced once. It is the main way to predict which of your Stakes they can sabotage or Strike, and to read their Stakes as informed or bluff.
3. **The card you inserted with each Tamper**, and therefore whether your Stakes on those Hours are safe.
4. **The opponent's hand as it changes.** When they tamper an Hour you had viewed, they now hold that known card. When an Hour they tampered is revealed, you learn which card left their hand. Tracking this decides whether they *can* sabotage a given band and what they probably inserted. Most good Strike decisions depend on it.
5. **The order of events on each Hour.** Whether the Stake came before or after each Tamper, and whose Tamper came last, decides who knows the current value. The board shows the marks but not the order.
6. **The contents of the Silt** (face-down after reveal). Counting how many Ebb and Surge cards are gone shifts priors on unviewed Hours and on the opponent's hand. For example, if 9 of the 12 Surge cards are gone, a blind Ebb claim is good.
7. **Revealed past claims, Bond sizes and timing.** These show how the opponent stakes (bluff baits, confidence signalling) and calibrate how to read their open Stakes.

Estimate: a player who forgets items 1-4 but otherwise plays well should lose clearly to an equal player with full memory, roughly 25-35% wins. Forgetting only item 6 costs less, about 5-10 percentage points.

## Closest existing game and how this differs
**Camel Up** is closest: players place bets on outcomes of a shared process that players can manipulate, and early bets pay more. The differences:
- **Information.** In Camel Up the race state is fully public and the process is driven by dice. In The Weir Clock every outcome is a fixed hidden card. Each player knows a different subset of the cards, and that knowledge is moved between players by tampering.
- **Claims and challenges.** Claims are face-down, so manipulating an opponent's bet requires inferring its direction. Strikes let a player challenge a specific rival bet for a double swing.
- **Card flow and memory.** Manipulation is a card swap, which transfers information. The card you remove goes into your hidden hand, and the opponent may know exactly what it is. No Camel Up decision depends on this.

The game is not Liar's Dice or bluff-calling. Claims are forecasts about a shared row that neither player controls alone, not statements about one's own holdings. There is no escalating bid ladder, and claims are never compared with each other.

## Determinization sampler
The sampler takes the observer's information (own hand history, viewed values, own inserted and taken cards, all public actions, revealed cards and claims). It then works as follows:
1. **Deal the unknown values.** Remove from the 24-card multiset every card whose original position the observer knows: their initial hand and their 4 viewed Hours. Shuffle the remaining 17 values into the 10 unviewed Hours, the opponent's initial hand (3) and the Deep (4). The opponent's viewed-Hour set is public, so it needs no sampling.
2. **Replay history forward.** At each opponent Tamper, choose which of their 3 current hand cards was inserted, uniformly or weighted by a simple policy (for example, the opposite band of the observer's claim if the observer has a Stake there). At each Tide or Strike, check that the replayed card on that Hour equals the revealed value, and reject the sample on a mismatch. The observer's own Tampers are known exactly.
3. **Sample open opponent claims.** Revealed claims are fixed. For each open opponent Stake, choose a direction: if the sample says the opponent currently knows that Hour (viewed it untouched, or was the last to tamper it), match its band with high probability; otherwise choose 50/50.
4. **Efficiency.** The state is tiny (at most 17 unknown values and at most 8 opponent Tamper choices). Rejection is cheap. A constraint-propagating backtracking deal is also simple: revealed values pin cards to Hours, so all but a few cards can be fixed before shuffling.

## Size estimate
- **Turns:** at most 14 rounds × 4 = 56 turns. Strikes shorten the game slightly, so 44-56 is typical.
- **Decisions:** Stake and Tamper each take two decisions (Hour, then claim+Bond or hand card). Typical games have about 60-90 decisions in total, with a hard maximum of 112.
- **Branching:** the first decision is Stake-Hour (at most 14), Tamper-Hour (at most 14), Strike-Hour (at most 4) or Pass. That is about 25-33 options early, falling below 15 as Hours resolve, Bonds lock and Wrenches run out. The second decision has at most 6 options (claim × available Bond values) or 3 (hand card).
- **Distinct action ids (52):** Stake-Hour 14, Tamper-Hour 14, Strike-Hour 14, Pass 1, claim×Bond 6, hand index 3 (hand sorted ascending).
- **State:** 24 card locations, 8 Bonds, 8 Wrench marks, 2 scores, and the round and turn counter.

## Mechanics tags
staking-and-challenges, hidden-claims, forecasting, hidden-hand, card-swap-tampering, information-transfer, deduction, card-counting, tempo, double-turn timing, memory
