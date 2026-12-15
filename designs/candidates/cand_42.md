# Canary Ledger

## Pitch (2 sentences)
Two mine foremen sign secret ore contracts with public sizes and deadlines, then race each other through a descending shaft to fill them while starving, burying and "canary-testing" the rival's hidden orders. Every pick, signature and failed guess leaks information, and late-game play rewards whoever kept the best tally of what came out of the mountain.

## Components
- 44 ore cards: 4 types (Coal, Tin, Copper, Silver), 11 of each.
- The Lift: 4 slots per round (slots A, B face-up; slots C, D face-down).
- Per player: a Ledger with 3 contract slots; 12 face-down contract chits (3 of each type); a score track.
- A face-down Spoil heap.

## Rules
**Setup.** Shuffle the ore into the Shaft (deck). Deal 2 ore to each player as a hidden hand. Scores 0. Play 10 rounds; P1 is Start player in odd rounds, P2 in even rounds.

**Round structure.**
1. *Lift.* Draw 4 ore: A and B face-up, C and D face-down.
2. *Draft* (snake order: Start, Other, Other, Start). Each pick is one of:
   - **Take** any Lift slot into your hand. A face-down card is seen only by its taker.
   - **Bury** a face-up slot (A/B): it goes face-down to the Spoil.
   Face-down slots cannot be buried, so all 4 cards leave the Lift.
3. *Ledger* (order: Start, Other, Start, Other). Each turn is one of:
   - **Sign**: put a chit of type T face-down in an empty Ledger slot, publicly choosing size n in {2,3,4}. Deadline = current round + n.
   - **Deliver**: name one of your open contracts signed in an earlier round; reveal its chit and discard n ore of that type from hand (shown, then placed face-down in the Spoil). Score: n=2: +3, n=3: +5, n=4: +8 (minus 2 if Exposed). Slot empties.
   - **Canary**: name an opponent's unexposed open contract and a type not previously named for it. Correct: the chit is flipped face-up (Exposed) and you score +1. Wrong: you score -1 (the miss is public).
   - **Pass**.
4. *Settle.* Any open contract whose deadline is this round fails: owner scores -2/-3/-4 (n=2/3/4); its chit is revealed and the slot empties. Hand limit 7: discard excess ore face-up (then face-down to Spoil), owner's choice.

**Information.** Public: face-up Lift cards and who took/buried them; which face-down slot each player took; signed sizes, deadlines, slots; Exposed and delivered/failed chit types; canary guesses; delivered and discarded ore (at the moment they occur); hand sizes; scores. Private: your hand, face-down cards you took, your chit types. The Spoil is never re-examined.

**End.** After round 10's Settle, all open contracts fail. Highest score wins. Tie: more ore delivered wins; otherwise draw.

## Hidden information and chance
Hidden from the opponent: the ore in each hand (initial 2 cards plus every face-down Lift card taken) and the type of every unexposed contract. Chance decides the deal and the order of the Shaft, i.e. which ore is visible versus blind each round. Because every card eventually passes through a public Lift slot or a hand, and every type is limited to 11 copies, careful play converts chance into knowledge: the face-up half of each Lift is shared, contract types are revealed gradually by drafting patterns, canary probes, deliveries and failures, and there is no single end-game reveal. Points come only from contracts the players themselves chose to sign, so randomness shifts opportunities but not the scoring rule.

## Why it is strategically deep
- **Commit early vs. commit safely.** Ledger turns are scarce (20 per player) and delivery must come in a later round than signing, so waiting until you hold the ore wastes tempo, and signing early risks penalties and lets the opponent deny you.
- **Size and deadline.** Size 4 pays 8 but gives a long, visible window in which the rival can bury or hoard that type and canary it; size 2 is quick but low value. Mixing sizes is a real plan choice.
- **Drafting tension.** Each pick is your own progress (take a matching face-up card), concealment (a blind face-down card hides what you gained), or denial (take or bury the card the rival probably needs). Greedy taking telegraphs your contract types; burying costs you a card.
- **Canary economics.** A random guess is roughly break-even (1/4 x 3 vs 3/4 x 1); good inference makes it profitable, and exposure then makes denial precise. Using it costs a Ledger turn you could have spent signing or delivering.
- **Supply exhaustion.** With 11 copies per type, a contract can become impossible. Recognising that the rival's hidden size-4 contract can no longer be filled (so you can stop denying it), or that yours is doomed, depends on counting.
- **No dominant line.** Specialising in one type is efficient but easy to read and starve. Diversifying is harder to read but slower. Canary-heavy play trades tempo for information. Several moves are often close in value because they serve different plans.

## What a player must remember
- **Every face-up card each player took or buried, and when.** The board shows only hand sizes. Taking patterns just before or after a Sign are the main evidence for chit types.
- **Contents of the Spoil.** Buried, delivered, failed-contract and discarded ore all go face-down. Only history tells how many of each type are left in the Shaft and hands, which decides whether a contract (yours or the rival's) can still be filled.
- **Your own blind draws versus the rival's.** You know your face-down cards. Remembering which face-down slots the rival took, and in which rounds, bounds what they can hold.
- **Canary misses per slot.** Excluded types are not shown once the round passes. Forgetting them wastes guesses and points.
- **Revealed types of past contracts.** A player who has already used 3 chits of a type cannot sign that type again. Players also tend to reuse a type they collected.
- **The rival's hand-limit discards.** These show which types they valued least.
A player who forgets loses the ability to make accurate canary guesses (about 1-3 points per game), denies the wrong types (letting large contracts land, a swing of 8+ points), and signs contracts in exhausted types (-3 to -4 per failure). The current position does NOT show spoil composition, remaining counts per type, the rival's pick history, or past canary misses.

## Closest existing game and how this differs
The closest is **Ticket to Ride** (secret destination tickets fulfilled by drafting from a market with face-up and blind draws, with penalties for failure). The differences:
- Contracts here are signed during play, with public size and deadline and hidden type.
- There is no map. Scoring comes only from discharging contracts by spending cards in a later round.
- Direct interference (burying, denial drafting) is central.
- An explicit inference action (Canary) exposes and devalues rival contracts.
- The draft is snake-ordered and strictly finite: 40 cards over 10 rounds, with the chit supply limited by type.
It is not a bluffing or bidding game: no wagers, no challenges of claims, no simultaneous bids.

## Determinization sampler
From the observer's history:
1. Build the unseen pool: 44 cards minus everything the observer has seen (their own hand and blind draws, all face-up Lift cards, all delivered or discarded ore).
2. Unknown slots are the rival's initial 2 cards, the rival's face-down picks, and the remaining Shaft. Shuffle the pool into these slots.
3. Replay the rival's history: every Deliver, discard and failure exit must have been available in their hand at that moment. Reject and resample if not (rare; a few tries suffice). Known face-up picks are fixed.
4. For each unexposed rival contract, sample a chit type uniformly from types not excluded by canary misses and not exhausted (3 chits per type, counting revealed ones). Optionally weight by the rival's matching picks.
Spoil contents from Buries are known to the observer (seen face-up) and need no sampling.

## Size estimate
- **Decisions:** 10 rounds x (4 draft + 4 ledger) = 80, plus occasional hand-limit discards (about 80-85 total).
- **Branching:** draft 2-6 (Take A-D, Bury A/B). Ledger up to about 1 + 12 Sign + 3 Deliver + 12 Canary, typically 5-20.
- **Distinct action ids:** Take x4, Bury x2, Sign 4 types x 3 sizes = 12, Deliver x3 slots, Canary 3 slots x 4 types = 12, Pass x1, Discard x4 types = 38.
- **State:** 44 cards, 6 ledger slots, scores, round counter.

## Mechanics tags
commitments-and-contracts, hidden-allocation, snake-draft, denial, deduction, card-counting, tempo, set-collection
