# Tidewatch Manifest

## Pitch (2 sentences)
Two smugglers ship spice crates past each other's lighthouse. Every crate goes out under an honest but two-way manifest ("Clove or Saffron"), and the watching rival can seize it by naming the true spice, at a cost equal to the value they name. Whoever keeps the best count of what the other side has already shipped wins the night.

## Components
- Two identical crate sets, one per player with its own back colour. Each set has 12 crates: 3 Pepper (value 1), 3 Clove (2), 3 Mace (3) and 3 Saffron (4).
- Mark tokens: a bank, plus 6 per player at the start.
- 2 Lamp tokens per player.
- A Quay with one space per player, and a Cellar area per player.

## Rules
**Setup.** Each player shuffles their own 12 crates face down as their Bag and draws 3 into a hidden hand. Player A takes the first turn. Players alternate turns, 12 turns each (24 in total).

**Turn.** The active player X does three steps in order (Y is the opponent):
1. **Land.** If X's crate is still on the Quay, it moves face down into X's Cellar. X takes back its staked marks plus the same number again from the bank.
2. **Watch.** If Y has a crate on the Quay, X must choose exactly one of these:
   - *Pass.*
   - *Challenge:* name one of the two spices on that crate's manifest, with value v. The crate's stake is s. X must be able to pay v+s marks.
     - If the named spice is right, the crate is revealed and goes face up into X's Cellar. X also takes its staked marks.
     - If it is wrong, X pays v+s marks to Y. The crate stays face down and unrevealed, and it will land normally.
   - *Lamp* (spend one Lamp token): Y shows X one crate chosen at random from Y's hand. Only X sees it. Y's Quay crate is safe this turn.
3. **Ship.** If X has crates in hand, X places one face down on X's Quay space and announces a manifest: its true spice plus one different decoy spice, given as an unordered pair. X also stakes 0, 1 or 2 marks from supply on it. Manifests must be truthful. X then draws 1 crate if the Bag is not empty.

**Dawn.** After B's 12th turn, A gets one final Watch step on B's last crate. Then all crates left on the Quay land.

**Information.** Public information:
- every manifest and stake
- every Watch choice and its result
- which crate a Lamp showed: only the two players involved know its spice, and the public sees only that a Lamp happened
- mark totals, Lamps remaining, Cellar sizes and captured crates.

Hands, Bags and landed crates stay hidden. The current display shows only the manifest of the crate now on the Quay. Manifests of landed crates exist only in the history.

**Scoring and end.** The game ends after Dawn (at most 24 turns plus 1 Watch). Score:
- the sum of crate values in your Cellar
- plus 1 per mark you hold
- plus 3 for each spice of which your Cellar holds at least 3 crates.

The higher score wins. On equal scores, the player who made more correct challenges wins. If that is also equal, the game is a draw.

## Hidden information and chance
- **Hidden from the opponent:**
  - your hand of up to 3 crates and the order of your Bag
  - the true spice of every crate of yours that landed unchallenged; it is known only as a pair
  - what your Lamp showed you.
- **What chance decides:** only the draw order of each player's identical set, and which crate a Lamp shows.

Both players own exactly the same 12 crates, and all 12 are shipped every game, so chance never changes the material either side has. It changes only when each crate is available and how ambiguous it is. Points move only through challenges and stakes, and both are decided by inference. Final scores are almost fully computable from public events, so there is no final reveal swing.

## Why it is strategically deep
- **The cost makes a coin-flip challenge break even.** A wrong guess costs v+s and a right guess captures value v plus the stake. A challenge at a true 50/50 is therefore roughly neutral. All profit comes from shifting the odds through deduction. Naive challengers bleed marks to the other side, while good counters capture with near certainty.
- **Choosing the decoy is the main skill.** The decoy must be a spice the opponent still believes you might hold. A decoy you have publicly or deducibly exhausted makes the manifest certain. Good shippers send crates while their ambiguity is high and save good decoys for Saffron.
- **Stakes are a signal and a bait.** Each staked mark you land earns 1, but it raises the challenger's risk and their reward. Big stakes can protect Saffron or lure a wrong guess onto a Pepper.
- **Lamp versus Challenge is a tempo choice.** A Lamp gives up this turn's challenge, which is a free landing for the opponent, in exchange for a fact that sharpens later counts. The opponent knows exactly what you saw, and adjusts by delaying that crate or by using it as a decoy.
- **Set bonuses create several plans.** The first capture in a spice denies the opponent's +3, and a captured crate can rebuild your own broken triple. A player can play to deny, to repair, to farm marks with stakes, or to hoard Lamps for an endgame of certain captures. These are different routes to similar value.
- **Greedy play is exploitable.** A player who challenges the higher-value spice every time is milked by low crates shipped with high decoys. A player who never challenges hands over free landings and stake bonuses.

## What a player must remember
- **Every manifest pair for each opponent crate that has landed.** For example: "turn 4: Mace or Saffron, landed". Together with the fixed 3-of-each set, these pairs decide which spices can still be in the opponent's hand. The display shows none of them.
- **Wrong challenges, yours and theirs.** Each one fixes a landed crate's identity, but the crate stays face down.
- **Lamp sightings.** "On turn 7 their hand held a Saffron" stays a constraint until a later manifest that includes Saffron could account for it.
- **What you have revealed about yourself.** You need to know which of your spices the opponent can already count as used up, so that you never choose a decoy they know is impossible. The same goes for the crate their Lamp saw.
- **Patterns in the opponent's stakes and decoys,** for example "stakes 2 only on low crates".

Over the last 4–6 crates on each side, perfect counting often reduces a manifest to a single possibility. Each such crate is a sure capture worth about 2v plus any set swing, which is 6–11 points of margin. A player who forgets the history guesses at 50% there and also gives away decoys. That costs an estimated 10–20 points in a game where a typical score is about 40.

## Closest existing game and how this differs
The closest game is **Cockroach Poker**, where a card is passed face down with a claim and the receiver calls it true or false. Tidewatch Manifest differs in five ways:
- Claims can never be false. Each claim is a truthful two-spice disjunction, so there is no bluff-calling.
- The watcher names an identity, and the price of the guess equals the value named.
- Both players hold the same known multiset of crates and must ship all of it, which turns the game into cumulative constraint deduction over a long history.
- Shipments carry stakes and pay a landing bonus.
- Spice set bonuses link captures across the whole game.

It also resembles the Guard in Love Letter, but there is no elimination, no deck of powers and no hand limit of one.

## Determinization sampler
For the opponent's set of 12 crates:
1. Fix the crates whose identity is known: captures, wrong challenges, and your own knowledge.
2. Backtrack over the 2 options of each unresolved shipped crate. Keep only assignments where no spice is used more than 3 times. There are at most 2^12 assignments.
3. Pick one uniformly. The leftover multiset is the hand plus the Bag.
4. Sample a random draw order of all 12 crates: the first 3 are the initial hand, then one draw per turn. Reject the sample unless every shipped crate was in hand on its turn and every Lamp-shown spice was in hand on its turn.

Acceptance is high, because each player has only 12 crates.

## Size estimate
- **Decisions:** 24 ships plus 24 Watch choices, about 48 per game.
- **Branching:**
  - Ship: up to 3 spices in hand × 3 decoys × 3 stakes, so at most 27 options.
  - Watch: up to 4 options (pass, 2 names, Lamp).
- **Distinct action ids:** 42 (36 ship ids for 4 spices × 3 decoys × 3 stakes, plus 6 watch ids: pass, Lamp and 4 spice names).
- **Chance:** shuffles, plus the random pick for a Lamp.
- **State:** small, namely 24 crates, marks and the history.

## Mechanics tags
staking-and-challenges, disjunctive-claims, deduction, counting, hidden-hand, set-collection, information-management, tempo
