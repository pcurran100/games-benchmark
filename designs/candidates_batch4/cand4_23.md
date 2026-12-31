# Dead Letter Rack

## Pitch (2 sentences)
Sealed letters circulate along a postal route. Each letter shows its town on the envelope, so it is public, and its value inside is private. Letters pass between the two satchels by forced exchanges, are buried under a long face-down rack, and resurface dozens of rounds later, while the mail coach delivers one town per round.

Reconstructing which value sits in each of your opponent's envelopes, and which buried letter will surface for whom, requires the whole circulation history. Clues come from sums, partial weighings and the opponent's choices in context.

## Components
- **Letters:** T towns × values {−2, −1, +1, +2, +3, +4} × k copies. The back shows the town and the face shows the value. Letters of the same town and value are indistinguishable.
- **Route:** a public cyclic order of the T towns, with one coach token.
- **Satchels:** two ordered rows of slots, one per player, with a capacity cap.
- **Rack:** one face-down queue of letters.
- **Seal cards:** one per town.
- **Other:** 2 score tracks and wax-seal markers.

## Rules
**Setup.** Chance deals each player a secret Seal card naming a town; the two seals are distinct. It then deals 5 letters into each satchel, slots 1–5. All remaining letters form the rack in random order. Rack letters are dealt lazily: a letter's identity is drawn only when it reaches the top. The coach starts at the first town on the route. Player 1 (P1) starts odd rounds and Player 2 (P2) starts even rounds.

**Visibility.**
- You see the faces of your own satchel. Both players see the backs, and therefore the towns, of every satchel slot.
- Satchel order is fixed. Arriving letters go to the right end. When a letter leaves, the letters to its right shift left.
- Wax-seal markers are public. Rack contents are hidden; only the rack size is visible.

**Round** (the coach is at town X; S is the start player and O is the other player):
1. **Draw.** S, then O, takes the top rack letter into their right end, unless their satchel is at cap. The town is public; the value is seen only by the drawer.
2. **Inspection.** For each non-empty satchel, chance picks a slot uniformly. That slot is announced as *heavy* (+2..+4) or *light* (−2..+1).
3. **Post.**
   - S, then O, each secretly chooses one unsealed letter to send. O does not see S's choice. A player with no unsealed letters sends nothing.
   - Both letters then move to the right end of the receiving satchel.
   - The announcement gives each letter's origin slot, its town and its landing slot. The receiver sees the value.
4. **Action** (S only; skipped in the final round). S chooses exactly one:
   - **Extra draw:** take the top rack letter, as in step 1.
   - **Bury:** one of your unsealed letters goes under the rack. Its town and resulting depth are announced.
   - **Switch:** pay 1 point. Pick one of your unsealed letters and an unsealed opponent letter of the same town. The two letters swap slots, both players see both values, and both letters become sealed.
   - **Pass.**
5. **Stop.**
   - Each player delivers every X-letter in their satchel, including sealed ones; those seals are removed.
   - For each player, the delivered slots, the count and the sum are announced. The sum is added to that player's track.
   - The delivered letters go under the rack in a fixed order: S's letters in slot order, then O's.
   - The coach advances to the next town.

**End.** The game ends after exactly R rounds.
- Seals are revealed. Each player gains +1 for every letter of their seal town that they delivered during the game.
- P2 adds 0.5 komi. The higher total wins, and the komi means there are no draws.

**Observations.** Every step above emits one event line, for example: "Round 37: Player 2 posts slot 3 (C) to Player 1; it lands in slot 7 (C +3)." The value in brackets appears only in the receiver's log.

**Position shown to a player:**
- round number, coach town and route;
- own satchel with values;
- the opponent's satchel as a row of towns, with wax-seal markers;
- rack size;
- both score tracks;
- own seal.

## Load parameter
| load | towns T | copies k | letters | cap | rounds R (circuits) |
|---|---|---|---|---|---|
| 0 | 4 | 1 | 24 | 8 | 36 (9) |
| 1 | 6 | 3 | 108 | 10 | 144 (24) |
| 2 | 8 | 3 | 144 | 12 | 280 (35) |
| 3 | 8 | 5 | 240 | 12 | 560 (70) |

The core rules are identical at every load.

**Decisions per round.** There are 2 posts and 1 action per round. A switch adds a second decision about 30% of the time, giving about **3.3 decisions per round**.

**Log per round (one player's view).** About 10 lines at about 23 tokens each, so about **230 tokens per round**:
- 2 draw lines;
- 2 inspection lines;
- 2 post lines;
- 1 action line;
- 2 delivery lines;
- 1 "under the rack, depths a–b" line.

That is about **70 tokens per decision**.

| load | decisions | history at last decision |
|---|---|---|
| 0 | 36 × 3.3 ≈ 119 | 36 × ~200 ≈ 7k tokens |
| 1 | 144 × 3.3 ≈ 475 (≤500) | 144 × 230 ≈ **33k tokens** |
| 2 | 280 × 3.3 ≈ 924 | ≈ **64k tokens** |
| 3 | 560 × 3.3 ≈ 1,848 (≤2,000) | ≈ **129k tokens** |

**What grows with load beyond length:**
- **Rack return delay.** This is the rack size divided by about 2.1 pops per round.

  | load | rack size | delay | tokens back |
  |---|---|---|---|
  | 1 | ~96 | ~46 rounds | ≈ 10.5k |
  | 2 | ~128 | ~61 rounds | ≈ 14k |
  | 3 | ~224 | ~107 rounds | ≈ 24.5k |

  A buried letter therefore resurfaces beyond an 8k window at every load ≥ 1.
- **Tracked items and live constraints.** More towns mean more satchel slots and more simultaneous sum constraints. More copies mean more ambiguous identities.
- **Circuits of seal evidence.** The number of circuits grows from 24 to 35 to 70.

## Hidden information and chance
**Hidden from the opponent:**
- your letter values;
- your seal;
- the values of letters you buried;
- the composition of your deliveries; only their sum is announced.

**Partially exposed:**
- inspections give heavy or light;
- delivery sums;
- the receiver of a post learns that letter exactly;
- a switch exposes both letters.

**Chance nodes:**
- the seal deal (≤8 outcomes);
- satchel deals and lazy rack reveals, split into a town node (≤8 outcomes) and then a value node (≤6, weighted by remaining copies);
- inspection slot picks (≤12 outcomes).

Chance decides what is known: what you drew and which slots get weighed. Who wins is decided by routing, timing and inference.

## Why it is strategically deep
**Forced posts.** Every round you must give the opponent a letter. Sending your lowest letter is natural but readable, and the best choice depends on context:
- a negative letter of a town 1–2 stops ahead cannot easily be returned before it scores;
- the same letter sent far from its stop just comes back to you;
- sending your seal-town letters leaks your seal.

**Rack engineering.** The rack is a deterministic queue, so a full-memory player knows which physical letter reaches the top in each round.
- Burying a −2 now aims it about 46 rounds ahead.
- Draw order alternates with the start player, and *Extra draw* shifts the parity. A player can therefore steer a remembered bad letter onto the opponent, or dodge one.
- *Extra draw* is positive on average (+7/6), but it can be a trap when the rack top is a letter your opponent buried.

**Switch.** A switch costs a point and gives up information: both values become known to both players. It pays only when you are confident which opponent slot is high. That confidence comes from inspections and tracking, which slot shifts make difficult.

**Seal.** Hoarding your seal town earns +1 per letter delivered, even for mildly negative letters. Hoarding is visible in the per-stop delivery counts, so it costs you value and concealment.

**Distinct plans:**
- the hoarder, who fights with switches;
- the dumper, who uses timing pressure on posts;
- the rack engineer, who uses burials and parity;
- the lean satchel, who buries aggressively and has less exposure.

**Reading the opponent.** What they send, bury or choose not to draw is evidence only relative to their satchel and the coach position at that moment.

## What a player must remember
1. **Letters you held and where they went.** This appears when you draw or receive a letter. It is used whenever that letter is posted back, inspected, delivered (it explains part of a sum) or resurfaces from the rack. That is often 40–100 rounds later at load 1 (10–25k tokens). Forgetting costs mis-valued draws and wasted switches; this is the largest effect.
2. **The rack entry order.** Every burial and delivery batch is announced once with its depths. It is used when those letters reach the top about 46 rounds later, and drives the extra-draw and parity decisions and the read of each opponent draw. Forgetting it turns a deterministic queue into blind luck.
3. **Delivery sums as joint constraints.** For example, "P2's three C-letters summed to +2". The individual letters later scatter through the rack and both satchels, and each later exact sighting pins down the others. This is used one to several circuits later.
4. **Inspections tied to physical letters.** For example, "slot 4 heavy in round 37". After arrivals and departures, slot 4 has become slot 2. The fact is useful only together with the slot-shift history.
5. **The opponent's choices in context.** Which town they posted given their satchel and the coach position; when they buried; when they declined to switch. This is reinterpreted later, when sums or switches reveal what they actually held.
6. **Per-town delivery counts.** These identify the opponent's seal, which matters for the endgame margin estimate. The evidence spans the whole game.

**What the current position does NOT show:**
- any opponent value;
- past inspections, sums or posts;
- who originally owned any letter;
- rack composition or order;
- burial depths;
- per-town delivered counts;
- seal-bonus progress;
- the opponent's seal.

## Why it is hard to summarise
**The best note** (about 1,500 tokens):
- a rack ledger: each depth range with its known value, or a batch constraint such as "depths 80–82: P2 C-batch, sum +2";
- a per-slot belief for each opponent satchel slot;
- per-town delivered counts for the seal;
- the open sum constraints.

**Budget by load.**
- At load 1 the rack has about 96 entries, so a run-length ledger costs about 500–700 tokens. The whole note fits, but only with marginals.
- At loads 2–3 the rack alone has 128–224 entries, about 1,000–1,800 tokens. The writer must drop precision, and cannot know which entries will matter. The matter depends on future parity shifts and on which letters the opponent later posts or switches.

**What the note loses:**
- **Joint structure.** A per-letter marginal discards the correlation between letters of one batch, which share a sum. Several overlapping sums from different circuits jointly fix values that no single sum implies.
- **Soft evidence.** "P2 posted a C at round 61 rather than their E" means something only once a round-90 switch reveals the E was a −1. A note written at round 61 has no reason to store the full context.
- **Order and timing.** Slot-shift history decides which physical letter an old inspection refers to. Compressing it to "P2 has one heavy C" fails once a second C arrives.

**A printed memory aid** (rack ledger plus per-slot beliefs plus counts) would capture most of the hard-fact advantage, perhaps 60–75% of it, especially at load 1. It still loses the joint constraints, the contextual choice evidence and the re-interpretation of old events. Honestly, load 1 is the weakest case; loads 2–3 are where summary resistance should be clear.

## Seat balance
- **Start player.** The start player alternates every round and R is even, so each player starts R/2 rounds.
- **Posts.** Posts are effectively simultaneous; O does not see S's choice.
- **Last word.** The final round has no action phase, so there is no last-word switch.
- **Draw order.** The start player draws first each round, so draw order is symmetric over the game; parity shifts are an equal-access tool.
- **Komi.** Player 1 makes the first, zero-information action. The 0.5 komi goes to P2 purely as a tie-breaker; scores are integers. It should be retuned (±1) if strong self-play falls outside 45–55%.

## Why simple play loses
- **Greedy one-move lookahead:**
  - never switches, because a switch costs a point now;
  - always takes the extra draw, because it is positive on average, so it walks into engineered rack traps;
  - posts its lowest letter regardless of timing, so it is predictable and gets the same letter dumped back before its stop;
  - buries only when that pays immediately, never for parity.
- **Random play:**
  - posts high letters away;
  - switches blindly, losing a point and exposing information.
- **First-legal-move play:**
  - always posts slot 1, its oldest letter, so the opponent knows exactly what it receives;
  - its action is always Extra draw, so it is trivially trapped.

Search exploits all three through timing: a negative letter posted one stop ahead, rack letters routed by parity, and switches on letters confirmed heavy.

## Closest existing games and how this differs
- **Old Maid / Black Peter (dumping bad cards on the opponent).** There, cards are drawn blind from a hand with no visible town, and there is no queue, scoring route or delayed return. Here posts are chosen, partially public and timed against a moving stop, and bad cards come back through a deterministic rack.
- **Gin Rummy (discard tracking).** Here the discard is face-down; only its town and position are public. It returns in order and resurfaces dozens of turns later, and scoring is per-town delivery, not melding.
- **Sushi Go / drafting (passing).** There, hands rotate and are never reconstructed. Here there is one forced, timed exchange per round.
- **Hanabi (visible but unknown information).** That is forbidden, and the inversion here is deliberate. You see your opponent's backs, not your own faces, and there is no cooperation or clueing.

## Determinization sampler
Every movement of every physical letter is public at slot level: draws, posts, burials, switches, and rack entries in a fixed order. Only identities are hidden, so a determinization is an assignment of values to physical letters.

1. **Fixed letters.** Letters you have seen keep their known values. Each letter that has appeared on the table has a known town. Never-revealed rack positions draw from the undealt pool.
2. **Unknown letters per town.** For each town X, the unknown set U_X is the letters of town X whose value you never saw. The available values are the remaining copies, shared with the undealt pool.
3. **Constraints within a town:**
   - linear sums over sets of physical letters, one per opponent delivery;
   - heavy or light results as unary constraints;
   - exact values from switches.

   Towns are independent, because every constraint involves letters of a single town.
4. **Exact or near-exact sampling.**
   - Typical at loads 0–1: when |U_X| ≤ 12, enumerate value multisets with memoised counting over the constraints and sample uniformly.
   - Otherwise, at loads 2–3: run a Metropolis pair-swap chain, swapping the values of two letters in U_X ∪ undealt and accepting only if all constraints hold. Warm-start it from the previous turn's sample and run about 300 swaps.

   The cost is under 1 ms per town at load 3.
5. **Undealt rack positions** get leftover identities in uniform random order.
6. **Opponent seal.** Sample uniformly over towns other than your own. Optionally weight it by the likelihood of the observed per-town delivery counts.

**Forgetting.** Dropping forgotten events simply removes their constraints. Forgotten chance outcomes are replayable because they come from explicit nodes: town and value nodes, and inspection slots. Forgotten opponent moves can be redrawn because they are slot-level action ids, after which the sampler re-solves.

## Size estimate
| load | decisions per game |
|---|---|
| 0 | ~119 |
| 1 | ~475 |
| 2 | ~924 |
| 3 | ~1,848 |

**Branching.**
- Post: 1–12 options, about 6 on average.
- Action: Draw, Pass, Bury k and Switch-from i, about 12 on average.
- Switch target: 1–4 options.

**Action ids: 50.**
- send slot 1–12;
- bury slot 1–12;
- switch-from 1–12;
- switch-to 1–12;
- extra draw;
- pass.

**Events.** About 3 per decision.

**Playout cost at load 1.** About 475 decisions and about 600 chance nodes (lazy reveals and inspections), on list-based state of fewer than 150 small integers. That is about 1,100 transitions at roughly 15–20 µs each, so about **20 ms**.

## Risks
1. **Load-1 summary resistance may be moderate.** A disciplined rack ledger with per-slot marginals could recover most of the full-memory edge at load 1. The strongest separation is expected at loads 2–3.
2. **Posts could be too formulaic.** If "send your lowest letter, prefer the soonest town" is near-optimal, greedy play may exceed 35%. The mitigations are the seal bonus and parity traps; the cap and Switch cost may need tuning.
3. **Draw luck in the early rack.** The first ~46 rounds draw from an undealt, uniformly random rack, so luck may dominate short games. It matters less once buried letters dominate the rack, but the load-0 screen may look noisier than the full game.

## Mechanics tags
hand reconstruction; forced exchange; ordered hidden hands; visible backs / hidden faces; deterministic recycling queue; delayed resurfacing; sum-only reveals; chance inspections; costly mutual-reveal swap; secret objective (seal); parity manipulation; zero-sum; fixed length.
