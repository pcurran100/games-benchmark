# Moot Roll

## Pitch (2 sentences)
Two reeves take turns bringing grievances to a village moot and ruling on them. Every ruling joins an unseen Roll of precedents: the most specific matching ruling governs a new case, and among equally specific ones the latest wins. Many holdings stay sealed, and random petitions re-hear arbitrary old cases under the present law, so a ruling made today can reverse dozens of forgotten verdicts.

## Components
- **Facts:** four attributes with four values each, so 256 case types.
  - Parish: Fen, Mill, Wold, Ford.
  - Matter: Land, Beast, Debt, Water.
  - Season: Sow, Hay, Reap, Frost.
  - Standing: Kin, Neighbour, Stranger, Lord.
- **Grievance:** four facts, a plaintiff (holder or rival) and a stake of 1–3. Grievances are drawn with replacement, one fact at a time.
- **Seals:** each player starts with S seals.
- **Other:** a score track, and the Roll. The Roll is the Clerk's closed book and is never shown.

## Rules
**Setup.** Each player privately draws 3 grievances and takes S seals. Scores start at 0. The game lasts R rounds (see Load parameter).

**The Roll.** The case heard in round t becomes **ruling t**. A ruling records:
- its facts, plaintiff and stake;
- its verdict, FOR or AGAINST the plaintiff;
- its holding, a non-empty set of the case's own fact values;
- its citation (Follows only);
- its status, standing or struck.

Key definitions:
- A holding **matches** a case if every value in it is one of the case's facts.
- The **governing ruling** of a case is the standing matching ruling with the largest holding. Ties go to the latest ruling.
- **FOR** pays the stake to the plaintiff's player. **AGAINST** pays it to the other player.
- A holding is **sealed** until it is read out. Its values are logged once, at that moment. Later read-outs give only the ruling number and verdict.

**Round t.** North is Bringer in odd rounds and South in even rounds. The other player is Reeve.
1. **Gloss (chance).** Draw one standing sealed ruling uniformly and one attribute uniformly. Log publicly: "Gloss: ruling k's holding names / does not name its Season."
2. **Petition (chance).** Draw one standing ruling at least A rounds old, uniformly. Log: "Petition: case k."
3. **Bringer decides.** Pick one hand grievance, and choose whether to appeal case k. An appeal costs 1 seal and is legal whoever won the case.
4. **Appeal.** Case k is re-heard with ruling k ignored, and its governing ruling is read out.
   - If one exists with the opposite verdict, ruling k is **reversed**. Its former winner loses the stake, the other player gains it, ruling k is struck, and the seal is refunded.
   - Otherwise ruling k is **affirmed** and the seal is lost.
   - Either way, ruling k's holding is read out.
   - **Cascade:** each standing ruling citing a struck ruling is re-heard in number order, ignoring itself. If its verdict changes, it is reversed and struck likewise, which cascades further. If not, it now cites its new governing ruling.
5. **Hearing.** The grievance becomes public as case t. Its governing ruling g is read out, or the Clerk announces "no precedent".
6. **Reeve rules.**
   - *No precedent:* choose a verdict and a holding of 1 or 2 of the case's values. The holding is sealed.
   - *Follow* (free): take g's verdict and holding and cite g. The holding is public.
   - *Distinguish* (1 seal): opposite verdict, with a sealed holding that strictly contains g's holding and lies within the case's values.
   - *Overrule* (2 seals): opposite verdict, with g's holding. The holding is public.
   - The stake is then paid.
   - If Follow is the only legal option, it is applied automatically and is not a decision.
7. **Draw.** The Bringer draws a grievance privately.

**End.** After round R, each player adds 1 point per unspent seal. South adds 0.5 komi. The higher total wins, so there are no draws.

**Observations.** Both players see every line above except grievance draws, which only the drawer sees. Each player knows their own sealed holdings.

**Position shown:**
- round, roles, both scores and both seal counts;
- your hand, and your own sealed rulings (number and holding);
- the current petition number;
- the current case and its governing ruling's number and verdict.

**Not shown:**
- any past case's facts, plaintiff, stake, verdict or winner;
- any holding that has been read out;
- glosses;
- citations;
- which rulings are struck or affirmed;
- the opponent's hand and sealed holdings.

## Load parameter

| load | R | S | A (min petition age) | decisions | history tokens |
|---|---|---|---|---|---|
| 0 | 64 | 6 | 20 | ≈125 | ≈7.7k |
| 1 | 256 | 18 | 76 | ≈500 | ≈31–33k |
| 2 | 512 | 32 | 152 | ≈1,000 | ≈62–65k |
| 3 | 1024 | 56 | 304 | ≈2,000 | ≈124–130k |

**Lines per round, with real-tokenizer estimates:**

| line | tokens | how often |
|---|---|---|
| gloss | ~14 | every round |
| petition | ~6 | every round |
| Bringer's choice | ~10 | every round |
| case facts | ~23 | every round |
| governing read-out | ~10 | every round |
| ruling + payout | ~18 | every round |
| private draw | ~18 | every round |
| appeal result | ~22 | ~35% of rounds |
| unsealed holding | ~10 | ~0.6 per round |
| cascade line | ~16 | ~0.2 per round |

That is about 7.3 lines and ≈120 tokens per round. Each round has ≈1.95 decisions (forced Follows are skipped), so a decision carries about 62 tokens.

At load 1: 256 × 120 ≈ 30.7k tokens, plus headers, ≈ 32k. Higher loads double the rounds on the same Roll. The Roll itself doubles: more rulings, more sealed holdings, older petitions and longer citation chains. So what must be remembered grows with load, not just the length. The rules do not change.

## Hidden information and chance
**Hidden per player:**
- the 3-card hand;
- every sealed holding they created by a fresh ruling or a Distinguish. At load 1 that is roughly 40–50 per player.

**How sealed holdings are uncovered**, gradually and only by hard events:
- read-out when the ruling governs a hearing, an appeal or a cascade re-hearing;
- read-out when the ruling's own case is appealed;
- one-bit glosses;
- negative evidence: "ruling 41 governs case 130" means every other sealed ruling either fails to match case 130, is less specific, or is equally specific and older.

**Chance decides:**
- which grievances you hold;
- which old case is petitioned, and which holding is glossed.

These shape what players know and which old cases come back. Outcomes are decided by the law the players wrote.

## Why it is strategically deep
- **Retroactive law.** Appeals apply the current Roll to old cases. Every holding you write wins today's stake, but it also silently re-decides every old case it matches more specifically or more recently than before.
  - A broad "Water: AGAINST" may win 2 now while exposing five of your old Water wins to the next petition.
  - A narrow holding can be aimed at a cluster of your past losses, ready to be appealed.
- **Sealed traps.** A sealed size-2 holding beats the opponent's public size-1 rules. You can steer your own grievances into it, while the opponent brings cases straight into it. Overusing a trap reads it out.
- **Seal economy.**
  - Each seal is a point at the end.
  - Distinguishing swings 2× stake now and plants a hidden rule.
  - Overruling is public and costs 2.
  - Appeals risk a seal, but read out the opponent's holding even when they fail. This makes appeals an information purchase.
- **Docket steering.** The Bringer chooses, from a hidden hand, which case the Reeve must face. That choice needs a prediction of the governing ruling, which needs the whole Roll plus inference about the opponent's sealed holdings.
- **Viable plans:**
  - early codification with broad rules;
  - late specific trap-setting;
  - appellate play that banks seals for reversals;
  - defensive affirmation: writing rulings that re-decide your old wins the same way.
- **Reading the opponent** is done through hard evidence only: governance announcements and glosses prune their sealed holdings.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Each case's facts, plaintiff, stake, winner | its hearing | any later petition (≥76 rounds ≈ 9k+ tokens later; median ~120 rounds ≈ 14k) and every new holding that matches it | cannot judge appeals; writes holdings that reverse own wins (≈2× stake each) |
| Holdings when read out | once | every later hearing, appeal and Bringer choice | mispredicts governors; the read-out repeats only the number |
| Citation links (Follow) | the ruling line | cascades, possibly hundreds of rounds later | misses chain reversals worth many stakes |
| Ruling dates among equal holdings | implicit in the numbers | tie-breaks forever | wrong governor |
| Glosses and negative governance evidence | scattered across the game | inferring opponent traps | brings cases into hidden adverse rulings |
| Struck / affirmed status | appeal lines | petition pool and governance | ghosts or missing rulings in the law |

**Re-observation is capped:**
- Case facts are shown exactly once.
- A holding's values are shown exactly once.
- Each gloss is a single bit about a random ruling. A given sealed ruling gets ~1 gloss per 40 rounds.
- Payout lines appear only after decisions.

## Late-reference mechanism
- Every round, chance names one arbitrary standing ruling at least A rounds old. Its re-hearing depends on its raw facts and on the law at that moment, which did not exist when the case was logged. It may also cascade through the rulings that cited it.
- Glosses also hit arbitrary sealed rulings.
- When a case is logged, nobody can know whether it will be petitioned, which future holding will capture it, or whether its citation chain will matter. A note-writer cannot pre-select. Whether a case is "safe" changes every time anyone writes a holding.

## Sufficient statistic and the 1,000-token note
**Minimal sufficient statistic.** One row per ruling (id, four facts, plaintiff, stake, verdict, holding or citation, status), plus candidate masks for the opponent's sealed holdings. About 20 bits per ruling.

| load | readable size |
|---|---|
| 1 | ~250 standing rows × ~12–13 tokens ≈ 3,100 tokens, + ~150 for masks ≈ 3,300 |
| 2 | ≈ 6,500 |
| 3 | ≈ 13,000 |

**Honest admission: the raw table is a row table updated incrementally.** What is not incremental are the quantities a player actually decides with:
- "Which of my lost cases would flip on appeal now?"
- "Which old wins does this candidate holding endanger?"
- "What governs each card in my hand?"

Each new ruling can change these answers for dozens of old rows at once. A precomputed answer list goes stale every round, so the note must keep the raw rows.

**Best ~1,000-token note at load 1:**
- the "live law": the top ruling per distinct holding with its verdict and date, about 70 holdings × 7 tokens ≈ 500 tokens;
- ~40 high-stake case rows, chosen from own losses and exposed own wins.

**What it drops:**
- about 80% of petitionable rows;
- most citation edges, so cascades are invisible;
- shadowed same-holding rulings, which become live again when the top ruling is struck;
- most gloss constraints.

**Expected cost of the note at load 1:**
- ≈128 petitions per player-as-Bringer, of which ~30% are profitable appeals. A full-memory player wins ≈4 points per reversal and avoids failed appeals.
- The note-player recognises ~20% of profitable appeals. It also writes ~10–15 holdings that expose unremembered own wins.
- The estimated swing is 25–40 points against typical margins of 10–20.

A printed "memory aid" table would simply be the Roll. It captures essentially everything, and the defence is purely its size. An exotic dense encoding near the entropy floor (~4,800 bits) could approach ~700 tokens; see Risks.

## Memory value under a uniform opponent model
Every memory-bearing fact is a hard public event: case facts, verdicts, read-out holdings, governance announcements, glosses, appeal results and citations.

The opponent's choices of hand card and holding are treated as uninformative. Their sealed holdings are sampled uniformly within the hard constraints. Appeal evaluation and exposure checks need no opponent modelling at all. Honest play does not neutralise memory: even with all holdings public, the Roll is still unseen and must be remembered.

## Seat balance
- Roles alternate every round, and R is even, so each player brings R/2 times.
- South is the first Reeve and writes the first rule. North is the last Reeve and has the last word.
- Petitions and glosses are symmetric.
- A 0.5 komi to South removes draws. If self-play deviates from 50% ± 5, it will be retuned to a value from {−1.5 … +1.5}.

## Why simple play loses
- **Greedy:**
  - distinguishes whenever the stake beats a seal, so it is broke by mid-game;
  - writes the first legal holding, which carelessly exposes its own wins;
  - never appeals because appeals pay later.
- **Random:**
  - wastes seals on failed appeals;
  - writes self-reversing law;
  - brings cases into adverse governance.
- **First-legal:** never appeals, always plays the first card and always Follows, so the opponent's traps and reversals harvest it.
- **Short search vs deep search:** 10-simulation search misses retroactive and cascade consequences that 1,000 simulations reach.

## Closest existing games and how this differs
- **Zendo / Eleusis** (inducing a hidden rule from examples). Here rules accumulate from both players, are ordered by specificity and date, compete adversarially, and retroactively re-judge old examples.
- **Nomic** (self-amending rules). Moot Roll has no voting. It has a fixed matching engine whose content is written by play.
- **Benchmark games:**
  - *Spurious Hands*: shares the random-old-item late reference, but its core is provenance chains against a hidden forgery ledger.
  - *Turncoat Chancery*: secret mandates for endorsement.
  - *Leat Assize*: unsealed noise slips about flow deficits.
  - *Lamproom Inquest*: testimony proven false.
  - *Belated Salon*: a critic judges a past epoch of the hanging history.
  - None of these has a growing precedent lattice with specificity/date governance, retroactive appeals and citation cascades.
- **Not forced-reveal:** holdings are revealed by governance, appeals and glosses, never chosen by their owner.

## Determinization sampler
**Full view.**
- For each opponent sealed ruling, keep a 15-bit candidate mask: the subsets of its case values, restricted to size ≤2 if fresh or strict supersets of g if a Distinguish.
- The mask is filtered by:
  - each later hearing or re-hearing with announced governor g (whose holding is always public by then): exclude h if h matches and is larger than g, or equal in size and later;
  - "no precedent" announcements: exclude h if it matches;
  - glosses.
- All constraints are unary given public governors, so the sample is exact and factorised. Draw each holding uniformly from its mask.
- Opponent hand: 3 i.i.d. uniform grievances. Future chance: fresh.
- Cost: ~45 draws, under 0.1 ms. Masks are updated incrementally in O(#sealed) bit operations per hearing.

**Partial view** (present only / last 8k tokens / summary):
- Forgotten rulings are generated forward-filtered:
  - rulings named as governors in retained lines are sampled first, in date order, with facts and holding constrained to match the cases they governed;
  - remaining forgotten rulings are sampled with unary constraints given those governors, or uniformly when nothing constrains them.
- Score totals are known directly and are not used to constrain past verdicts.
- Cost: ~250 rulings × ~16 checks ≈ 1–2 ms.

## Size estimate
- **Decisions:** ≈125 / 500 / 1,000 / 2,000.
- **Branching:** Bringer 3 or 6; Reeve ≤9 with a governor, 20 when fresh.
- **Action ids:**
  - 6 for the Bringer;
  - 1 Follow + 1 Overrule;
  - 15 Distinguish masks;
  - 20 fresh (verdict × holding);
  - 43 in total.
- **Chance nodes:**
  - ≤4 outcomes per fact;
  - petition: block then item, ≤30 outcomes, proportional weights.
- **Events:** ≈7.3 lines per round.
- **Playout cost:** governance is an O(15) lookup over the case's subsets in a dict of per-holding standing stacks. A random load-1 playout takes ≈5–10 ms.

## Risks
1. **Note compressibility.** Dense non-readable encodings near the ~20-bit-per-row floor could fit load 1 into ~1,000 tokens. Also, if most petitions are obvious "let lie" cases, the appeal value may be smaller than estimated. Tuning knobs: raise R or A, or make the reversal swing 1.5× stake.
2. **Law saturation.** Mid-game may become Follow-dominated with trivial Reeve decisions. Tuning knobs: the seal budget S and the size cap on fresh holdings.
3. **Petition luck.** Large cascades at random times could decide games. Cascade depth could be capped at 3 if variance is high.

## Mechanics tags
case law / precedents; specificity and recency matching; retroactive appeals; citation cascades; sealed hidden rules; hard-constraint inference; hand steering; resource seals; late random reference; alternating roles; komi.
