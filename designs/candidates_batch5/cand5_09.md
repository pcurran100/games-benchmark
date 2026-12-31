# Ransom Assize

## Pitch (2 sentences)
Two border houses swap blocks of hooded hostages at a fair. Each receiver must unhood one received hostage, which fixes that crossing's weight and may ransom the hostage home, while random writs later judge long-forgotten crossings by who holds most of their members now.

## Components
- N hostage cards. The back shows a number and the birth house (Ash: 1…N/2, Briar: the rest). Each hostage has a hidden **rank** 1–4, rolled by chance and known only to its birth house.
- Two face-down rows, one per house, on the table.
- Writ cards (number, cited crossing, due turn), a score track and a log.

## Rules
**Setup.** Chance rolls every hostage's rank (uniform 1–4). Only the birth house sees the rank. Each house lays its own born hostages face-down in a row, in random order (chance). Backs are public: number and birth. Scores start at 0, and Briar has komi 0.5.

**Turns.** Turns 1…T alternate, with Ash on odd turns. On turn t the active house does the following:

1. **Unhood** (skipped on turn 1). The crossing the other house sent last turn lies before it.
   - It chooses one member as that crossing's **Witness** and shows its rank to both houses. The crossing's **weight** is that rank.
   - If the Witness was born to the sender, it is **ransomed**. It returns to its birth row and is **re-hooded**: chance rolls a fresh rank, seen only by the birth house.
   - Every other member, and a non-ransomed Witness, enters the active house's row one at a time, in announced order, each at a uniformly random gap (chance). A ransomed Witness enters its birth row the same way.
2. **Send.** The house chooses a block of B consecutive hostages in its own row, starting at one of the first 25 positions. If the row holds fewer than B hostages, the whole row is sent. The block crosses face-down to the other house as **crossing t**, and its members are announced in row order.
3. **Writs.** Chance issues two writs. Each cites a crossing chosen uniformly among crossings made at least A turns earlier (no writ if none exists). Each is due at the end of turn t+D.
4. **Rulings.** Each writ due now rules on its cited crossing.
   - The house whose row holds more than half of the crossing's members scores the crossing's weight, doubled if its row also holds that crossing's Witness.
   - Otherwise nobody scores.
   - The writ is then discarded.

**End.** After turn T, the other house unhoods crossing T (step 1 only), and all pending writs rule. The higher score wins; the komi prevents ties.

**Legal actions.** Unhood: member 1…B in announced order. Send: start position 1…min(25, row−B+1). This gives 34 action ids.

**Position shown.** The turn number, both rows (numbers, births, order), your own born hostages' current ranks, the members of the crossing awaiting you, pending writs (number, cited crossing, due turn) and both scores.

**Not shown.** The members, Witnesses and weights of past crossings; ranks shown at earlier unhoodings; ransom history; past rows; past rulings.

**Log lines** (one event each):
- "T73: Ash sends crossing 73 to Briar: 4, 19, 22, 9, 27, 31, 2, 40, 17."
- "T74: Briar unhoods 22 (Ash-born), rank 3, witness of crossing 73; 22 is ransomed and re-hooded."
- "T74: Writ 141 cites crossing 38, due T86."
- "T74: Writ 117 on crossing 12: Briar holds 6 of 9 and the witness, scores 6."

## Load parameter

| load | N | B | turns T | min age A | delay D | decisions (2T) |
|---|---|---|---|---|---|---|
| 0 | 32 | 5 | 60 | 8 | 6 | 120 |
| 1 | 48 | 9 | 250 | 24 | 12 | 500 |
| 2 | 56 | 9 | 500 | 48 | 16 | 1,000 |
| 3 | 64 | 9 | 1,000 | 96 | 20 | 2,000 |

**Tokens per turn.**
- Send line ≈ 36 tokens.
- Unhood line ≈ 26 tokens.
- Two writ issues ≈ 32 tokens.
- About two rulings ≈ 36 tokens.
- Total ≈ 130 tokens per turn, about 65 per decision, in roughly 3 lines of about 22 tokens each. Every line is mostly words and small numbers; digit strings are short.

**History at the last decision.**
- Load 0: 60 × ~110 ≈ 7k tokens.
- Load 1: 250 × 130 ≈ 32k tokens.
- Load 2: 500 × 132 ≈ 66k tokens.
- Load 3: 1,000 × 134 ≈ 134k tokens (4-digit crossing ids).

**What grows with load.** The number of citable crossings doubles at each step (250 → 500 → 1,000). The hostage pool grows, so more faces must be tracked. The citation age and delay grow, so the facts that matter grow with load, not only the length.

## Hidden information and chance
**Hidden.** Each house privately knows the current ranks of its own born hostages. The opponent learns a rank only when that hostage is unhooded. The knowledge stays valid only until the hostage is next ransomed and re-hooded.

**Chance decides:**
- initial ranks and row orders;
- the insertion gap of every arriving hostage;
- re-hood rolls;
- which crossings writs cite.

Chance therefore decides what is known and what is judged. Custody, meaning who holds which members, is decided entirely by the players' sends and unhoods.

## Why it is strategically deep
- **Row-mass plan.** Unhooding your own-born hostage keeps all B members (+1 hostage) and denies the sender the ransom. Each such choice is a swing of 2 hostages in row size, and row size raises your share of every majority.
  - So senders try to keep receiver-born hostages out of their blocks.
  - Your row's birth mix therefore decides how bad your future blocks will be.
- **Docket plan.** About 24 writs are pending, and each names a crossing whose 9 members are scattered across both rows. Each turn you choose one block of about 16 possible. You want it to take away only members of crossings you have already won or already lost, and to keep members of close crossings.
- **Weight plan.** The Witness sets a weight from 1 to 4, doubled with the Witness, for every future citation of that crossing. An early crossing is cited about 7 times over a load-1 game.
  - You choose a high Witness when you expect to keep the crossing's members.
  - You choose a low one when you know your next blocks must scatter them.
- **Tensions.**
  - Ransoming costs a hostage, but ransoming a known-high sender-born hostage gives a heavy crossing that you hold 8 of 9.
  - Exposing your own rank gives free information to the opponent.
  - A block that protects pending writs may hand the opponent an own-born Witness.
- **Reading the opponent.** Their row is visible, so you can enumerate their next blocks and anticipate both what they can return to you and what they must give you.

## What a player must remember
1. **Members of every crossing (9 numbers).** Logged at turn k; used whenever a writ cites crossing k, up to about 225 turns (~30k tokens) later at load 1, and in every block choice through the expected custody of future citations.
   - Forgetting one crossing makes every writ citing it a blind gamble worth about 3–4 points.
   - It also hides that crossing's custody effects from all block decisions.
2. **Witness and weight of each crossing.** Logged at the unhood; used at the same times as item 1. The weight cannot be re-derived later, because the Witness may since have been re-hooded.
3. **Ranks shown at unhoodings, and whether that hostage has been ransomed since.** Used whenever the hostage arrives in a received block (Witness choice) or sits in your row (send choice). That can be tens to hundreds of turns later.
4. **Which pending writ needs which members.** The writ card shows only the crossing id; the members must be remembered (item 1).
5. **Past ruling counts.** Minor consistency checks.

**Re-observation.** Crossing membership is never shown again; a ruling shows only a count and one witness bit. A rank is re-shown only if that hostage is unhooded again. That happens only when it arrives in a block and the receiver chooses it, and a ransom invalidates the knowledge.

## Late-reference mechanism
Two writs per turn cite crossings drawn uniformly from all crossings at least A turns old. When a send line is logged, nobody can know which of its 9 members, or which crossing, will matter, or when. With per-hostage random insertion, every crossing's membership is effectively a random 9-subset of a scrambled row. The note writer must keep every crossing or lose exactly the writs that land on dropped ones.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary.**
- A crossing ledger: 9 members + Witness + weight, about 11 small numbers per crossing.
- A valid-rank table: at most N/2 entries.

**Sizes.**
- Load 1: 250 × 11 ≈ 2,750 numbers, about 3,000 tokens in the densest encoding and about 4,000 in a readable one.
- Load 2: about 6k tokens.
- Load 3: about 13k tokens.

**Why it does not shrink further.**
- **Replaying actions does not help.** Memberships depend on about 9 random insertion gaps per crossing, so the action list plus chance costs as much as the ledger itself.
- **Per-hostage scores do not work.** Custody is a strict majority of a 9-set held jointly by the current partition, and one send changes that majority for many sets at once.
- **The ledger is not a current-state table.** It is append-only, and each entry is read through the nonlinear majority against the current locations.

**Best 1,000-token note at load 1.**
- Members of crossings cited by pending writs (about 260 tokens).
- The valid-rank table (about 60 tokens).
- The roughly 55 heaviest other crossings.

It drops about 70% of citable crossings. About 70% of new writs then cite crossings the note cannot reconstruct: 12 turns of planning lost each time, and block choices that ignore most custody effects. The estimated result is that the full-history player wins about 65–70% (to be measured).

**Printed memory aid.** It would list exactly this ledger. Honestly, a ledger captures almost everything decision-relevant, but it is about 3× the budget at load 1 and grows linearly with load.

## Memory value under a uniform opponent model
All memory value sits in public hard facts: announced members, Witnesses, shown ranks, ransom events and writ citations. Nothing requires inferring intent from the opponent's choices. A sampler that treats past choices as uninformative still needs crossing memberships to evaluate custody, and gains from them exactly as much.

## Forced reveal: what the choice does
The unhood:
- sets a permanent weight, so you choose how much this crossing is worth in every later citation;
- decides whether a hostage is ransomed, which is a swing of 2 in row size plus custody shifts in every crossing containing that hostage;
- places the witness bonus;
- either exposes your own rank (valid until its next ransom) or briefly shows a sender-born rank before it is re-rolled.

**Harmless reveal is situational.** A "harmless" reveal would be a low-rank own-born hostage whose rank is already public. It exists only if the sender put one in the block, and the sender chooses the block.
- An all-sender-born block forces a ransom.
- An all-high own-born block forces a heavy commitment on a crossing that you may soon have to scatter.

**What the opponent learns.** By hard constraint: the exposed rank. By "why that one?" inference: only weak hints about your custody plans.

## Reference player
IS-MCTS values the reveal through its mechanical effects (weights, ransom, custody). Rollouts simulate future citations and rulings, and exposed ranks are hard constraints that the sampler respects.

- Pure concealment or signalling share: about 10% or less of the value of a reveal decision. This covers hiding your own ranks and senders hinting rank through which own-born hostages they include.
- No CFR is needed. For a check, a micro version (N=8, B=3, T=8, ranks 1–2) has roughly 10^5–10^6 information sets and is CFR-feasible.
- The memory filters run unchanged with search.

## Seat balance
Ash opens with a send and no unhood, while Ash also makes the final unhood. Rulings happen after every turn, so half follow each house's own move. Citations are seat-independent. Writs begin only after A turns, which dampens the opening asymmetry. The komi of 0.5 is a tie-break and can be tuned to within ±2 by self-play if Ash or Briar exceeds 55%.

## Why simple play loses
- **Greedy one-move play** maximises the roughly 2 writs ruling this turn. It ignores about 22 pending writs, weight-setting and row birth mix, and it often hands over own-born Witnesses.
- **First-legal play** always sends the leftmost block. That is predictable: the opponent can arrange custody and weights against it.
- **Random play** throws away weight control and ransom decisions.

All three should fall well below 35% against deep search.

## Closest existing games and how this differs
**Published games.**
- *Hanamikoji*: offer cards, opponent chooses. There the opponent splits a public offer; here the receiver keeps a hidden block and must expose one card, which sets a weight or causes a ransom.
- *Hearts* card pass: blind passing only, with no reveal and no history scoring.
- *Sheriff of Nottingham*: closed bags, but its core is bluff and inspection. Here every reveal is truthful.
- *Bohnanza*: forced giving, but with no custody of past trades.

**Benchmark games.**
- *Dead Letter Rack*: forced exchange into a deterministic queue with coach delivery. This design has no queue and no delivery; scoring is majority custody of old crossing sets.
- *Spurious Hands* and *Leat Assize*: the late-reference idea is shared, but their cores are provenance chains and noisy gauges.
- *Weighbridge Night*: no comparators, and your own items are not routed to stalls.
- *Homing Season*: no timed returns.
- *Barker's Quarry*: no swaps or feints.
- *Writ & Tithe*: no contracts or audits of fulfilment.

## Determinization sampler
**Full view.**
- Opponent-born hostages whose current rank you do not know get independent uniform 1–4 rolls. This is exact: ranks are i.i.d. and re-rolled on ransom.
- Everything else (rows, crossings, Witnesses) is public.
- Cost: about 30 die rolls, a few microseconds.

**Partial view** (present only, last 8k tokens, or a summary).
- Rows are visible now.
- For each forgotten crossing that is cited or relevant, sample members as a uniform 9-subset (factorised per crossing). Condition on any remembered ruling counts, reconstructing the rows at the ruling time from in-window crossings, using local rejection within one crossing.
- Witness and weight are sampled uniformly. Forgotten ranks are treated as unknown.
- This is consistent with the retained observations but uses a uniform prior rather than the true block process.
- Cost: under about 50 µs per sample.

## Size estimate
- **Decisions:** 120 / 500 / 1,000 / 2,000 at loads 0–3.
- **Branching:** send about 16 (range 2–25), unhood 9 (5 at load 0).
- **Action ids:** 34.
- **Events:** about 3 log lines per decision.
- **Chance nodes:** about 15 per turn (insertions, split into two stages when a row exceeds 29; re-hood roll; two-stage writ draws).
- **Random playout at load 1:** about 4k chance nodes plus 500 decisions, roughly 20–30 ms in lean Python.

## Risks
1. **Custody of old, scattered 9-sets may be near coin-flips.** Steering power per block might be too small, which would weaken both the skill and memory margins. Tuning levers: B, D, witness doubling, or citing only crossings with at least 3 members still in each row.
2. **Row-mass dominance.** "Favour own-born Witnesses, keep the row big" might swamp the docket and weight decisions. A possible fix is a row-size cap or a stronger ransom penalty.
3. **Compressibility margin.** The ledger is about 3k tokens, so a clever note keeping pending and heavy crossings may cost less than estimated. The 1,000-token test needs to measure this. If it fails, raise B to 11 or add a second chance-stamped attribute per member.

## Mechanics tags
face-down exchange; forced reveal of a received item; ransom and re-hooding; majority custody over a hypergraph of past crossings; random late-reference writs; per-item random insertion; re-rolled hidden ranks; append-only ledger memory
