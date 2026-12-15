# Wreck Almanac

## Pitch (2 sentences)
Nine wrecks lie on a reef, and the drowned almanac that ranked their cargoes (1 to 9) is lost: two salvors take pairwise soundings in secret and race to name each wreck's exact rank. Every correct claim scores that cargo but lays its value on the table for your rival, so the game is about what you know, what your questions give away, and when you cash knowledge in.

## Components
- 9 wreck spaces (W1-W9) on a reef board.
- 9 cargo tiles numbered 1-9, dealt face down one per wreck (a hidden random permutation).
- A score track; 2 dive tokens per player.
- A private logbook per player (in the digital version, this is only the game history).

## Rules
**Setup.** Shuffle the cargo tiles face down onto W1-W9. Nobody looks. The referee gives North (first player) 2 private soundings and South 3. Each is a different random pair of wrecks, along with which wreck of the pair holds the higher cargo. Each player sees only their own. Each player takes 2 dive tokens. Scores start at 0.

**Turn structure.** Players alternate turns, North first. On your turn, take exactly one action:

1. **Sound (a, b).** Choose two different wrecks, at least one of them unrevealed. Your opponent hears which pair you sounded. You alone learn which of the two holds the higher cargo. You may repeat a pair you have sounded before.
2. **Dive (w).** Spend a dive token on an unrevealed wreck. You alone learn its exact cargo. The game publicly announces whether it is *high* (6-9) or *low* (1-5).
3. **Claim (w, v).** This takes two decisions: first choose an unrevealed wreck w, then choose a value v that is not yet revealed anywhere. Then flip the tile.
   - If the cargo equals v, you score v points and the tile stays face up. The wreck is now revealed.
   - If it does not, you lose 2 points and the tile goes back face down. The fact "w is not v" is announced, but it is not marked on the board. You may later claim the same wrong pair again (it will fail again).

**Information.** Both players see:
- every action's type and target
- every dive's high/low result
- every claim and its outcome
- the face-up tiles

Only the acting player sees sounding results and dive values. The board shows only the face-up tiles, the scores, the dive tokens left and the turn counter. Soundings, dive announcements and failed claims are not recorded on it. Players must keep them in their logbook (that is, in their memory of the history).

**End.** The game ends right away when all 9 wrecks are revealed, or after 60 turns in total (30 each), whichever comes first. Unrevealed wrecks score nothing.

**Scoring.** The higher score wins. If scores tie, the player who salvaged the single highest cargo wins. If neither player salvaged anything, the game is a draw.

## Hidden information and chance
- **Hidden world state:** the permutation of cargo values 1-9 over the 9 wrecks (9! = 362,880 states). Both players narrow it down. It is revealed only gradually, one tile per correct claim.
- **Hidden from the opponent:**
  - which pairs you were dealt at setup, and their results
  - the results of all your soundings
  - the exact values of your dives
  - therefore your whole set of "certain facts" and the set of worlds you still consider possible
- **What chance decides:** the permutation and the 2-3 starting soundings, about 2-3 bits out of 18.5. Chance does not decide who wins. Everything afterwards is deterministic: every bit of information is bought with a turn, and every point is earned with a claim. Luck only shapes which comparisons are cheap for you early.
- **Seat balance:** South gets a third starting sounding to offset North's first move.
- **No final swing:** nothing is revealed at the end. Points come only from claims during play, so there is no closing reveal that flips the result.

## Why it is strategically deep
- **Knowledge versus tempo.** A sounding gives at most 1 private bit. A dive gives about 3 private bits but leaks about 1 bit publicly, and each player has only two. A claim scores but spends a turn that gathers no information. Fully sorting 9 items needs about 19 comparisons, so neither player can learn everything alone. Each must choose which parts of the order to learn: the high end (big points) or a cheap chain that pins down several low wrecks.
- **Cashing in leaks information.** A correct claim publishes a value. That collapses the opponent's possible worlds, often handing them a claim. For example, suppose I know W4=9 and W7=8. Claiming W4 tells my rival that W7 is the 8 if they already know "W7 beats everything except W4". Good players claim the fact that leaks least, or claim just before the opponent would deduce it anyway. Greedy "claim whenever certain" gives away free points.
- **Holding versus sniping.** Unclaimed knowledge can be stolen. If the opponent's soundings keep circling W3, they are probably closing in on it. Inferring how close they are, from which pairs they chose and in what order, decides when you must cash in.
- **Questions reveal plans.** Sorting is adaptive: a player chasing the maximum re-sounds the winner of each comparison. So the sequence of pairs tells the opponent which wreck you believe is high. You can sound from different angles (threshold soundings against revealed tiles, or low-end chains) to hide your target. That costs some efficiency.
- **Gambles.** A 50/50 claim on a 9 has an expected value of +3.5, but a failure publishes "w is not 9" to both players. Sometimes the right move is to sound once more. Sometimes it is to gamble before the rival can.
- **No dominant plan.** The high end and the low end, an early dive and a held dive, claiming and waiting each beat the others depending on what the opponent seems to know. Many positions have several good soundings that serve different plans. Endgame tempo also matters, because the player to move takes the best remaining fully known wreck.

## What a player must remember
Not shown by the current position:
1. **Your own sounding results**, including the 2-3 starting ones.
   - The board shows none of them.
   - Forgetting them is crippling. Your private knowledge drops to what the face-up tiles imply. You then either waste turns re-sounding (about one turn per forgotten bit) or make wrong claims at -2 each that also help the opponent.
   - Typical late-game claims rest on 5-10 sounding results gathered over 20+ turns.
2. **Your dive values.** You may have learned them 30 turns before claiming.
3. **Failed claims** ("w is not v"), both yours and your opponent's. They are not marked on the board, and repeating one costs 2 points and a turn.
4. **Opponent dive announcements** (W5 is high, W2 is low). These are public facts that later restrict which values are possible.
5. **The opponent's sounding sequence.** Which pairs they chose, in what order, and against which revealed tiles. This is the only evidence of what they know and which wreck they are about to claim. It is what decides whether to cash in or keep building.
6. **The opponent's starting soundings.** Their pairs are hidden, but their early choices (which wrecks they skip or treat as settled) hint at them.

Estimated cost: a player who keeps only the current board (face-up tiles and scores) plays at random-claim level on unrevealed wrecks and should lose the large majority of games. A player who keeps their own results but forgets the opponent's sounding history loses the timing battle (claim versus hold) and gives up a few points per game.

## Closest existing game and how this differs
**Closest: Clue/Cluedo-style deduction, plus Mastermind-style querying.**

How Wreck Almanac differs:
- **The hidden state is a total order.** It is not a hidden tuple (Clue's murderer, weapon and room).
- **No one holds part of the solution in hand.** There is no refutation step in which opponents show cards.
- **Answers are single private bits about one pair.** They are not aggregate public feedback scores as in Mastermind.
- **Scoring is a race of claims on individual elements.** Each correct claim publicly reveals part of the solution and so feeds the opponent. Clue has a single final accusation, and Mastermind has a solo solve count.
- **The central tension is when to convert private knowledge into public, scoring facts.** That, plus reading the opponent's adaptive sorting path, is not present in either game.

## Determinization sampler
The world is a permutation π of 1-9 over W1-W9. Enumerate all 362,880 permutations once, or use backtracking. Keep the π that satisfy every constraint the sampling player has observed:
- face-up tiles
- all public failed claims (w is not v)
- all opponent dive announcements (high/low)
- the player's own sounding results (π(a) > π(b))
- the player's own dive values

Maintain this consistent set incrementally. It only shrinks, and it usually holds a few thousand worlds or fewer after the first ~10 turns.

To sample:
1. Draw π uniformly from the set.
2. The opponent's private information follows deterministically: their in-game sounding results and dive values are just π evaluated on the publicly known pairs and wrecks.
3. Draw the opponent's starting soundings as uniform random distinct pairs, then label their results using π.

Optionally, reweight the worlds by how well they explain the opponent's choices of pairs and claims. No rejection loop is needed.

## Size estimate
- **Decisions per game:** typically 45-75.
  - About 22-30 soundings in total.
  - Up to 4 dives.
  - About 9-13 claims (each 2 decisions, so 18-26 decisions).
  - Hard bound: 60 turns, so at most 120 decisions.
- **Branching:**
  - Sound: up to 36 options, falling as tiles are revealed. Pairs of two revealed wrecks are illegal.
  - Dive: up to 9 options.
  - Claim, first decision: up to 9 options. Typical first-decision branching is about 20-50, dropping below 20 by mid-game.
  - Claim, second decision: up to 9 options.
- **Distinct action ids:** 36 (sound pairs) + 9 (dive wreck) + 9 (claim wreck) + 9 (claim value) = 63.
- **State:** a permutation, plus up to 60 logged actions, plus 2 scores.

## Mechanics tags
deduction-race, pairwise-comparison-queries, private-query-results, hidden-permutation, claim-timing, information-leakage, tempo, inference-from-query-choice, memory
