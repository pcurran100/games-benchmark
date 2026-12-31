# Sealwheel Quay

## Pitch
Two harbour clerks load crates onto shared ships bound for ports. Every crate is logged under a seal from a rotor cipher whose setting is revealed only many watches later, so each player has to keep the opponent's raw manifests until the key arrives, then decide which contracts to contest and which old shipments to denounce.

## Components
- **Kinds**: Salt 0, Tea 1, Wool 2, Rum 3, Iron 4. Strides: Salt 1, Tea 2, Wool 3, Rum 4, Iron 1. Supply is unlimited.
- **Seals**: A–E, standing for 0–4.
- **Ports**: P port cards. Each has a public tariff (2–5) and a secret pair of wanted kinds.
- **Letters**: two private sheets. Each names one wanted kind of every port.
- **Rotor wheels**: one per player, with positions 0–4.
- **Quay**: 3 berths.
- **Warrants**: W/4 per player.

## Rules
**Setup** (chance, one item per node). For each port, draw a tariff (4 outcomes), then a wanted pair of distinct kinds (10 outcomes), then which kind of the pair goes in Player 1's letter (2 outcomes). The other kind goes in Player 2's letter. Each player draws 4 crates, each kind with probability 1/5.

**Watches.** The game lasts W watches of 6 rounds each. At the start of watch w:
1. Each player's rotor is set to a secret uniform value 0–4. Only its owner is told.
2. If w ≥ 3, a **Board** line is published: "Watch w−2: N wanted crates accepted". N counts both players together and ignores voids.
3. If w > D, an **Archive** line is published: both players' opening rotors for watch w−D.

**Round.**
1. Each of the three berths docks a ship bound for a uniformly random port. Repeats are allowed.
2. The start player, then the other player, each choose secretly. The second chooser does not see the first's choice. The options are:
   - **Route**: keep one hand crate and load the other three, one per berth.
   - **Claim** (only with a warrant left; the warrant is spent). Then choose a port, a completed watch (first a block of 8, then the watch within it), and a kind.
3. **Routes resolve** in berth order 1, 2, 3. A crate of kind k loaded with rotor r shows seal (k+r) mod 5. Then the rotor advances by stride(k), mod 5. The ship sails and the crate counts as delivered.
4. **Claims resolve**, start player first. Every non-void crate of the named kind that either player delivered to that port during that watch becomes void. The void counts for each player are announced. If no opponent crate became void, the claimant loses 2 points.
5. Each player who routed draws 3 crates.

The start player alternates every round.

**Observations.** Each event is one line:
- "Round 37: berth 2 docks, bound for Cove."
- "Round 37: Player 2 loads seal B at berth 1 (Ash)." The owner's version also names the kind.
- Own draws are shown by kind. Opponent draws appear as "Player 2 draws 3 crates."
- Own rotor setting.
- Board and Archive lines.
- Claim lines with the void counts and any penalty.

**Position shown.** Watch and round, the three berths' ports, your hand, your current rotor, your letter, all tariffs, and each player's remaining warrants.

**Not shown.** Any past seal, delivery, kind, berth, Board figure, Archive rotor, claim or void. Also no contract count, score, or past rotor of your own.

**End and scoring.** The game ends after round 6 of watch W. Each (port, wanted kind) pair is a contract. The player with more non-void crates of that kind delivered to that port scores the port's tariff. On a tie, nobody scores it. Subtract claim penalties. The higher score wins. If scores tie, the player with more non-void wanted crates in total wins. If that also ties, the game is a draw.

**Bound.** There are exactly 6W rounds, and each has at most 10 decisions.

## Load parameter

| load | W | ports P | archive delay D | warrants each |
|---|---|---|---|---|
| 0 | 8 | 4 | 4 | 2 |
| 1 | 36 | 4 | 18 | 9 |
| 2 | 72 | 6 | 36 | 18 |
| 3 | 144 | 8 | 72 | 36 |

**Log per round.** One round produces about 13 lines and about 139 tokens:
- 3 dock lines × 12 tokens
- 6 load lines × 13 tokens
- 3 own draw lines × 6 tokens
- 1 opponent draw line × 9 tokens

**Log per watch.** 6 rounds × 139 = 834 tokens, plus about 36 tokens of rotor, Board and Archive lines, plus about 12 tokens of claims. That is roughly **880 tokens per watch**.

**History at the last decision.**
- Load 0: 8 × 880 ≈ 7k tokens.
- Load 1: 36 × 880 ≈ 31.7k, plus about 200 tokens of setup ≈ **32k**.
- Load 2: 72 × 880 ≈ **63k**.
- Load 3: 144 × 880 ≈ **127k**.

**Decisions.** Routing gives 2 × 6W = 12W decisions. A claim adds 4 sub-decisions; with about 75% of warrants used, claims add about 1.5W. That gives about 13.5W in total:

| load | decisions | tokens per decision |
|---|---|---|
| 0 | ≈108 | |
| 1 | ≈486 (≤500) | ≈66 |
| 2 | ≈972 | |
| 3 | ≈1,944 (≤2,000) | |

**What grows with load.**
- The archive delay grows from about 16k tokens (load 1) to about 32k (load 2) and about 63k (load 3).
- Contracts grow from 8 to 12 to 16.
- Claimable (port, watch, kind) cells grow from 720 to 2,160 to 5,760.
- Warrants grow from 9 to 18 to 36.

## Hidden information and chance
**Private to each player:**
- their hand;
- their rotor for every watch;
- half of every port's demand, via their letter.

**Hidden from both players:** nobody knows the full demand pair of any port.

**Chance** (every node has at most 10 outcomes):
- setup: tariffs, wanted pairs, letter splits;
- berth destinations;
- crate draws;
- rotor settings.

Each player's seal stream is public, but undecodable until the opening rotor of that watch is learned. Within a watch only 5 hypotheses exist, but every hypothesis yields a completely different kind sequence. The stride chain makes each crate's decoding depend on all earlier crates in that watch.

**How rotors get learned:**
- the Archive, D watches later;
- claim results, which pin the kind of specific crates;
- the Board totals, combined with your own deliveries and your inferred opponent letter.

Draws and docks are spread evenly over hundreds of rounds, and both players load onto the same ships. So chance mainly shapes what each player can decode, not who wins.

## Why it is strategically deep
**Plans:**
- **Letter push.** Feed the contracts you know about. They are sure value, but once archived they reveal your letter, which invites contests and claims.
- **Shadowing.** Decode the opponent's routing to infer their letter, then contest high-tariff contracts you could not otherwise see.
- **Claim sniping.** Late in the game, void the old cells where the opponent's margin is concentrated and yours is absent.
- **Intelligence claims.** Spend a warrant on a suspicious watch mainly to pin its rotor. This decodes 18 crates at once, but you risk the −2 penalty.

**Tensions:**
- **Keeping a crate.** The kept crate is your only flexibility, so keeping it for a better berth means dumping two others.
- **Dumping.** You must load three crates every round. Where you dump junk is both camouflage and accidental contribution, because you do not know the other half of each port's demand.
- **Claiming.** A claim costs a whole round's delivery.
- **Conceding.** Over-feeding a race you have already won, or one you cannot win, wastes crates.

**Reading the opponent.** A decoded route has meaning only in context. Which ports were docked, what they kept while a Cove berth was open, and when they stopped feeding Rum to Cove (often after your claim) all tell you what they believe.

## What a player must remember
One watch is about 880 tokens; "later" distances below use that figure.

1. **Opponent seal lines (seal, berth, port, order).** These appear every round. They are used when the Archive arrives D watches later (16k / 32k / 63k tokens), and again for claims and contest decisions up to the end (up to 125k tokens back). The order matters because of the stride chain. Forgetting them makes Archive lines useless: your estimate of the opponent's total in each contract becomes about ±5 crates, which flips about half the close contest/concede decisions.
2. **Your own deliveries per (port, watch, kind).** These are never shown again. They are needed for Board inference (2 watches later), to avoid voiding your own crates in a claim, and for your contract totals at the end. Forgetting them makes claims about 30% self-destructive.
3. **Board totals.** Each appears 2 watches after its watch. Its meaning becomes clear only once the opponent's letter for each port is pinned down, often 10+ watches later, at which point it re-pins old rotors.
4. **Archive rotors.** Each is published once. It is useless without item 1.
5. **Claim results (both players').** Each is published once. It voids cells permanently, so totals must be adjusted, and it pins one watch's rotor, so the other 17 crates of that watch decode.
6. **Context and timing of opponent routes.** This means the docked ports and when the opponent's pattern changed. It is soft evidence about their letter and their estimate of each race.

## Why it is hard to summarise
**The best note** for a careful player would hold:
- **(a)** running totals per (port, kind) for both players, about 100 tokens;
- **(b)** a posterior over the opponent's letter for each port, 4 values per port;
- **(c)** raw compact strings for every watch not yet decoded, about 40 tokens per watch (opponent seal+port and own kind+port, in order);
- **(d)** decoded per-cell counts for old watches, kept only to find claim targets.

**Where it breaks:**
- **Backlog.** Decoding mostly arrives through the Archive after D = W/2 watches, so (c) alone costs about D × 40 tokens: 720 / 1,440 / 2,880 at loads 1 / 2 / 3. Item (d) adds about 35 tokens per watch over the whole game. Above 1,500 tokens the note must drop raw watches. A dropped watch stays undecodable forever, and when its Archive line arrives it is worthless.
- **Relevance is unknown in advance.** Which cells matter depends on contracts that become close, and on opponent letters that are pinned down, only late.
- **Soft evidence is lost.** Docking context (item 6) is almost always dropped from the note.

**Honest assessment:**
- At **load 1**, a perfectly disciplined note-writer storing raw ciphertext could fit roughly 80–90% of the useful information. The deficit there comes mainly from lossy claim-target lists and lost context.
- At **loads 2–3**, the backlog alone exceeds the budget, so the note loses clearly.

**A memory-aid table** listing every remembered fact (raw seal strings in order, Board, Archive, claims, own deliveries) would be essentially a compressed full history. It would lose only the docking context. This game's resistance comes from **volume plus delayed keys**, not narrative subtlety.

## Seat balance
- Routing is simultaneous: the second chooser sees nothing of the first's choice. Rotors, letters, Archive and Board are symmetric.
- The only ordered element is claim resolution, and the start player for that alternates every round.
- **Komi is 0**, because no structural edge remains for it to offset.
- Ties are broken by total wanted crates delivered, which ties less than 1% of the time.

## Why simple play loses
- **Random and first-legal players** send wanted crates to the wrong ports, never claim, and keep arbitrary crates. They lose almost every contract.
- **Greedy one-move players** have no immediate points to chase, because scoring happens only at the end. Maximising estimated current leads makes them pile into races they already lead. They also ignore camouflage, never spend tempo on intelligence claims, and never save crates for future berths. Deep search contests close races and lets lost or locked ones go.
- **Skill depth.** Search with 1,000 simulations samples rotor and letter hypotheses consistent with the log. Search with 10 simulations misjudges race margins and claim value.

## Closest existing games and how this differs
- **Decrypto.** It shares the idea of reconstructing coded intent from history. But Decrypto's codes come from human clue-giving with immediate guessing. Here the code is a mechanical, order-dependent rotor whose key arrives D watches later, and the game is about delivery majorities.
- **Area-majority games (El Grande, Hansa Teutonica).** These share contract majorities. But in them every placement is public; here the majorities are counted over ciphertext, with retroactive voiding of old cells.
- **Enigma-style puzzles** are solitary. This is a two-player contest in which decoding is a by-product of play and of priced claims.

## Determinization sampler
**State sampled from one player's view:**
- the opponent's letter kind L_p for each port (4 options, must differ from your letter);
- the opponent's opening rotor r_w for each watch (5 options);
- the opponent's hand.

**Precomputation.** When a watch closes, compute for each r ∈ 0–4 the decoded opponent counts c[w][r][port][kind]. This is 5 short chain decodes.

**Constraints:**
- Archive lines fix r_w.
- Claim counts give equalities on c.
- Each Board line requires: your wanted count under (your letter, L) + opponent wanted count under (r_w, L) = N_w.

**Sampling: block Gibbs over a persistent particle set.**
1. Sample each r_w uniformly among the rotors consistent with L.
2. Sample each L_p given all rotors, checking the Board equality for every watch (O(W) each).
3. When a new observation arrives, repair particles locally, re-sampling only the watches it touches. Fall back to backtracking over L if needed.

The cost per sweep is about W×5 + P×4×W checks, at most about 5k even at load 3, which is well under a millisecond with cached tables. The sampler is near-exact: the opponent's policy is treated as uniform, and equality constraints can slow mixing, so several particles are kept.

**Hand and draws.**
- The opponent's current hand is i.i.d. uniform (kept crate plus fresh draws). This is exact under uniform draws.
- Past draws are rebuilt backwards: each kept crate is placed inside the next round's decoded load, so the opponent's hand always contains what they loaded.

**Forgetful sampler.** For forgotten watches, it redraws rotor and draw chance nodes. It also redraws opponent loads as uniform kinds, encoded with the sampled rotor. Board totals are then recomputed. All chance is explicit and replayable.

## Size estimate
| quantity | load 0 | load 1 | load 2 | load 3 |
|---|---|---|---|---|
| decisions | ≈108 | ≈486 | ≈972 | ≈1,944 |
| history tokens | ≈7k | ≈32k | ≈63k | ≈127k |

**Action ids.**
- Player actions, 64 ids: routes 24 (keep-slot × berth permutation), Claim 1, port 8, block 18, watch-in-block 8, kind 5.
- Chance outcomes reuse ids 0–9.

**Branching.**
- Routing: up to 25 options, about 14 after collapsing duplicate kinds.
- Claim sub-steps: 4–18 options.

**Events.** About 7 lines per decision.

**Playout cost (load 1).** About 490 decisions plus about 2,050 chance nodes (648 docks, 1,296 draws, 72 rotors, setup), at roughly 6 µs per node ≈ **15–20 ms**.

## Risks
1. **The load-1 note may nearly suffice.** Raw ciphertext compresses to about 40 tokens per watch, so the memory gap at load 1 may be modest. Tuning: increase D, or reduce the Board's precision.
2. **Decoding difficulty may be mis-tuned.** If the Board plus inferred letters pin rotors within 2 watches, the backlog shrinks and so does the memory value. If decoding is too hard, opponent totals stay unknowable and memory matters little. The levers are Board granularity, D and the warrant count.
3. **Shallow routing.** If most routes are obvious matches, contracts lock early and late decisions stop mattering. Late claims are meant to keep races open. Test that the greedy win rate is at most 35% at load 0.

## Mechanics tags
late decoding; rotor cipher with order-dependent chain; delayed key archive; simultaneous routing; hidden split demand (letters); majority contracts; retroactive voiding claims; joint constraint inference; hand management
