# Judge Report: Original Game Candidates (cand_01 to cand_10)

Reviewer stance: strict board-game historian and game theorist. I named the closest known games myself and did not rely on the designers' claims. Every candidate passed the reject rules (originality <= 2, implementable <= 2, or chance_ok = no), but originality is moderate overall. Seven of the ten use some version of "secret objective over shared public pieces, revealed through bluffing by action." The scores below separate the designs mainly by how new their *core loop* is, not by that common shell.

## Per-candidate review

### cand_01: Lamplight Ledger
- **Closest known:** Cabo / Golf (swap into a hidden personal grid, peek); Lost Cities-style per-colour majorities; secret-objective weighting similar to the Ticket to Ride / Castillo family.
- **Originality 3.** The swap-and-peek hand is well known. What is new is the shared beam pointer, which both selects the tile you inspect and limits the opponent's reach, and the fact that discards land face-up where the opponent can take them.
- **Depth 4.** Every sweep is also a denial move, every swap leaks information, and the secret charter weighting rewards decoys. Majorities across 3 colours with 4 slots force trade-offs.
- **Chance OK: yes.** Only the deal is random, and each player gets 10 swaps across 4 slots.
- **Implementable 5.** Fixed 40 decisions, 8 action ids, and a trivial exact sampler.
- **Verdict: ACCEPT.** Core: swap-and-reveal hidden hand accessed through a shared rotating pointer.

### cand_02: Umbra Orchard
- **Closest known:** Heimlich & Co. / Top Secret Spies (secret ownership of shared pieces); Mancala-like harvest on a ring.
- **Originality 3.** The hidden-ownership-of-shared-objects core is Heimlich's. The tend/prune counters and the steered harvest shadow are good twists but not a new structure. Its scout-the-unowned-pool idea also appears in cand_07.
- **Depth 4.** Timing tends just before the penumbra, choosing between the two harvest trees each step, and spending tempo on scouts all make real decisions.
- **Chance OK: yes.** The only chance is a symmetric deal.
- **Implementable 5.** Exactly 24 decisions, 34 action ids, and an enumerable sampler (10 pairs x 6 arrangements).
- **Verdict: ACCEPT.** Not selected: it overlaps the Heimlich family with cand_08 and the hidden-ownership-plus-scout loop with cand_07.

### cand_03: Index Fossil
- **Closest known:** Ticket to Ride (hidden goals, face-up vs blind draw); Ultimate Tic-Tac-Toe (your move restricts the opponent's legal region); loosely, sequence-building games like Hanabi or Lost Cities.
- **Originality 4.** Scoring comes from bottom-to-top *stacking order* in shared columns against a secret permutation. Each new top can serve either player, and the Relay limits where the opponent can play. I know of no direct precedent.
- **Depth 4.** Choosing between covering and extending under the Relay, the information cost of market draws, and the visible giveaway of long runs combine well.
- **Chance OK: yes.** Species are symmetric, the lineage structure is identical for everyone, and the market smooths out bad draws. Random tile draws add some noise.
- **Implementable 4.** About 38 decisions and 28 action ids, with a clean sampler. The 120-lineage hidden space and the run-parsing rules need careful coding. One rule to pin down: a "maximal run" scores only once, by its total steps.
- **Verdict: ACCEPT.** Core: stacking order in shared columns, with Relay-restricted placement.

### cand_04: Tideloom
- **Closest known:** Battle Line / Schotten Totten (number cards into contested lines); Heimlich & Co. (hidden colour allegiance); Coloretto / Lost Cities colour-run scoring.
- **Originality 3.** This is lane majority with hidden colour ownership. The three-row sliding tide and quadratic bands are fresh, but the core loop (play a card into a contested row whose colour majority scores for a hidden owner) is familiar.
- **Depth 4.** Choosing between near and far rows, the neutral-colour inference needed to block, and band-breaking with ties are all good.
- **Chance OK: yes.** The tile draws matter somewhat, but any tile can block or bluff.
- **Implementable 5.** 30 decisions, branching up to 12, and a trivial sampler.
- **Verdict: ACCEPT.** Not selected: its hidden-owner majority loop overlaps cand_09 and cand_07, and those two do it in more distinctive ways.

### cand_05: Rumour Rose
- **Closest known:** tug-of-war influence tracks (Twilight Struggle, Hanamikoji-style contests); face-down plays as in Air, Land & Sea; guess-the-identity bonus as in social-deduction games.
- **Originality 4.** The tug-of-war happens on a ring with secret targets, and the face-down rumours are *signed by the final needle position*, which is an unusual delayed-resolution mechanism. The explicit lodestar guess is a bolt-on.
- **Depth 3.** The decisions are interesting, but the game is short (19 decisions) with ±1 steps. The +3 guess bonus is large compared with distance scores of 0-8, so it may dominate. When the lodestars are adjacent the game becomes nearly cooperative.
- **Chance OK: yes, but borderline.** Random 8-card hands from 32 with 16 boxed affect how much each player can push. Neutral-timing disposal mitigates this.
- **Implementable 5.** Tiny state and a simple sampler. The simultaneous guess is modelled as sequential with hidden information.
- **Verdict: ACCEPT.** Core: tug-of-war on a circular track with delayed hidden rumours and identity guessing.

### cand_06: Calving Season
- **Closest known:** Modern Art's fixed-price auction (the auctioneer must buy if nobody accepts); the ultimatum game / I-cut-you-choose; split-value hidden information games like Kuhhandel.
- **Originality 4.** Each lot's value is split between the two players (each knows one half, drawn from a public fixed pool), and every turn is a take-it-or-leave-it price with a forced fallback. That makes a new deduction-pricing duel. Adjacency shelves and calving add more.
- **Depth 5.** The game theory checks out. With full knowledge the responder buys iff V > 1.5p, so the optimal price is about 2V/3. Every price, choice of lot and response therefore signals private halves, and card counting over the public pool makes these signals useful. There is no dominant policy: always refusing or always buying can each be exploited.
- **Chance OK: yes.** Both players face the same split uncertainty and the roles alternate.
- **Implementable 5.** At most 24 decisions, 31 action ids, and a trivial exact sampler.
- **Verdict: ACCEPT.** Core: split-information fixed-price auction with forced purchase. It is the most mechanically distinct candidate.

### cand_07: Combcipher
- **Closest known:** hidden-objective area control (El Grande's Castillo, Heimlich-style hidden allegiance); the scout-the-pool mechanic of cand_02.
- **Originality 3.** Arrival-priority control and the once-per-game Recode objective swap are nice. Underneath, it is placing pieces on a map to claim cells that score for a hidden colour.
- **Depth 4.** Racing to claim first, the double meaning of blocks and decoys, and the Recode threat all add depth.
- **Chance OK: yes.** The glyph layout is symmetric.
- **Implementable 5.** 20 decisions, 33 action ids, and exact enumeration of at most 360 histories.
- **Verdict: ACCEPT.** Not selected: it overlaps cand_02 (hidden ownership plus pool scouting) and cand_04/cand_09 (hidden-owner majority).

### cand_08: Mirror Locks
- **Closest known:** Heimlich & Co. (shared pawns, secret allegiance); water/pressure puzzles (lock and sluice logic-puzzle families).
- **Originality 4.** Players mostly act on a *coupled conserved environment*, where mirror pumps and sluices create level-equality gates, rather than on the pieces. Directional charters can agree or conflict. That is a new spin on the Heimlich family.
- **Depth 4.** Every gate you open also opens for the opponent, and mirror coupling links both ends of the canal. Pushes test whether a barge is contested. A parity fight decides the endgame.
- **Chance OK: yes.** Only the deal is random, and every hand starts with equal value.
- **Implementable 5.** 24 decisions, 21 player action ids, and enumeration of 15 hands. Watch for possible mutual-Moor stalling, which ends in a symmetric draw, so this is acceptable.
- **Verdict: ACCEPT.** Core: manipulating a coupled conserved resource network to enable the movement of shared pieces.

### cand_09: Turning Point
- **Closest known:** El Grande's Castillo and Condottiere (face-down strength in regions, area majority); simultaneous-impulse programming (e.g. hidden-bid steering).
- **Originality 4.** The region that scores is chosen by a shared, *decaying dynamic system* (the pendulum's amplitude and alternating sides), nudged by scarce simultaneous Gusts. Face-down placements wait across swings.
- **Depth 4.** Placements are bets on how the pendulum will be steered later, the 0 flock is a decoy, Nest inference matters, and counting the opponent's remaining Gusts gives late-game control.
- **Chance OK: yes.** Resources are identical, and only the Nest deal is random.
- **Implementable 5.** Exactly 24 decisions, 45 action ids, and at most 4320 hidden states. The simultaneous Gust is a standard hidden sequential move.
- **Verdict: ACCEPT.** Core: steering a shared decaying pendulum that selects which region scores, plus face-down area majority.

### cand_10: Cinder Stacks
- **Closest known:** Ticket to Ride hidden destinations (hidden objectives); flood or spread games (Forbidden Island, Flash Point); Hex/Go-style walling and forks.
- **Originality 4.** Both players steer one monotonically spreading hazard on a grid. Hidden catalogs affect only scoring, and salvage serves as protection, a wall or a bluff pass. Forced "Lost" reveals add hard inference. I know of no direct precedent.
- **Depth 4.** Forks, zugzwang once tokens run out, and the triple-purpose salvage are strong. Ignitions leak information in both directions.
- **Chance OK: yes.** The stratified deal gives every hand equal value.
- **Implementable 5.** At most 24 decisions, about 10 actions on average, and a constrained sampler that is exactly enumerable (<= 1365 hands).
- **Verdict: ACCEPT.** Core: steering a shared spreading hazard on a grid, with ambiguous sealing.

## Selection and diversity

I grouped the core loops into families and kept at most one representative per loop:

| Rank | id | Core loop | Why it is distinct |
|---|---|---|---|
| 1 | cand_06 | Split-information take-it-or-leave-it auction | The only economic/pricing game. The signals come from prices, not placements. |
| 2 | cand_09 | Steered decaying pendulum selects scoring region; face-down majority | Simultaneous impulses and a dynamic shared system. |
| 3 | cand_10 | Shared spreading hazard on a grid with sealing | Spatial graph game with forks and zugzwang. |
| 4 | cand_03 | Stacking order in shared columns with a move-restricting Relay | Sequence/order scoring with a positional constraint on the opponent. |
| 5 | cand_08 | Coupled conserved resource network enabling shared-piece moves | Players mostly act on the environment, not the pieces. |
| 6 | cand_01 | Swap-and-reveal hidden hand via a shared pointer | Hidden-hand management. Discards become public resources. |
| 7 | cand_05 | Ring tug-of-war with delayed signed rumours and a guess | Delayed resolution and explicit deduction scoring. |

Accepted but left out because of overlap: cand_02 (Heimlich-style hidden ownership, which overlaps cand_08 and cand_07), cand_04 (hidden-owner lane majority, which overlaps cand_09), and cand_07 (hidden-goal area control with pool scouting, which overlaps cand_02 and cand_04).

```json
{"candidates": [
{"id": "cand_01", "name": "Lamplight Ledger", "closest_known": "Cabo / Golf (swap-and-peek hidden grid); Lost Cities-style colour majorities", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "swap-and-reveal hidden hand accessed via shared rotating pointer", "reason": "Familiar swap/peek core lifted by a shared reach-denial pointer and face-up discards the opponent can take; clean, fixed 40 decisions."},
{"id": "cand_02", "name": "Umbra Orchard", "closest_known": "Heimlich & Co. / Top Secret Spies", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "hidden ownership of shared counters harvested by a steered clock", "reason": "Solid, tiny and enumerable, but hidden ownership of shared pieces is Heimlich's core; not selected because it overlaps cand_08 and cand_07."},
{"id": "cand_03", "name": "Index Fossil", "closest_known": "Ticket to Ride (hidden goals, open/blind draw); Ultimate Tic-Tac-Toe (move restriction)", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "stacking order in shared columns vs secret permutation with relay-restricted placement", "reason": "Novel order-in-stack scoring where every top serves either player; the 120-lineage space and run parsing need care."},
{"id": "cand_04", "name": "Tideloom", "closest_known": "Battle Line / Schotten Totten; Heimlich & Co.; Coloretto", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "hidden-colour lane majority with sliding lock window and band scoring", "reason": "Good tide timing, but the core is lane majority with hidden colours; not selected because it overlaps cand_09/cand_07."},
{"id": "cand_05", "name": "Rumour Rose", "closest_known": "Tug-of-war influence tracks (Twilight Struggle, Hanamikoji); Air, Land & Sea face-down plays", "originality": 4, "depth": 3, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "circular tug-of-war with delayed position-signed hidden rumours and identity guess", "reason": "Unusual delayed-sign rumours; short, with a guess bonus that may dominate and some hand luck, so it is ranked last of the selection."},
{"id": "cand_06", "name": "Calving Season", "closest_known": "Modern Art fixed-price auction; ultimatum game / cut-and-choose", "originality": 4, "depth": 5, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "split-information take-it-or-leave-it auction with forced purchase", "reason": "Split private valuations from a public pool make every price, lot choice and response a signal; sound game theory and the most distinct loop."},
{"id": "cand_07", "name": "Combcipher", "closest_known": "El Grande Castillo / hidden-objective area control; Heimlich & Co.", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "hidden-glyph area control with arrival priority, scouting and objective swap", "reason": "Recode and arrival priority are nice, but it is hidden-goal area control; not selected because it overlaps cand_02 and cand_04."},
{"id": "cand_08", "name": "Mirror Locks", "closest_known": "Heimlich & Co.; lock/water-level logic puzzles", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "manipulating a coupled conserved water network to enable shared-piece moves toward hidden directional goals", "reason": "Acting on the environment, not the pieces, with mirror coupling makes every gate you open usable by the opponent; small and enumerable."},
{"id": "cand_09", "name": "Turning Point", "closest_known": "El Grande Castillo; Condottiere", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "steering a shared decaying pendulum that selects the scoring region, with face-down area majority and simultaneous impulses", "reason": "The scored region comes from a jointly steered decaying system; persistent face-down bets and counting scarce Gusts give depth."},
{"id": "cand_10", "name": "Cinder Stacks", "closest_known": "Ticket to Ride hidden destinations; Forbidden Island / Flash Point spread; Hex-style walling", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "steering a shared spreading hazard on a grid with ambiguous sealing", "reason": "Shared fire with forks, zugzwang and triple-purpose salvage; the stratified deal is fair and the sampler is exact."}
],
"selected_ranked": ["cand_06", "cand_09", "cand_10", "cand_03", "cand_08", "cand_01", "cand_05"],
"diversity_notes": "One game per core loop: pricing/auction (06), dynamic-system region selection with simultaneous impulses (09), spreading hazard on a grid graph (10), stacking order with move restriction (03), coupled resource network acting on shared pieces (08), hidden-hand swap via shared pointer (01), delayed-resolution circular tug-of-war (05). Excluded accepted games 02, 04 and 07 repeat the hidden-owner-of-shared-pieces / majority loop already covered by 08 and 09."}
```
