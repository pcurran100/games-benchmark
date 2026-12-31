# Reprise Cellar

## Pitch (2 sentences)
Two perfumers share a row of vats. They pour stocks whose potencies only their owner knows, rack and decant blends, and bottle flacons while random seepage and evaporation keep changing every vat. At regular salons a judge compares submitted flacons, and the most valuable briefs are Echoes: a reprise of some arbitrary vat as it stood dozens of turns ago, so the whole blending ledger stays live until the last salon.

## Components
- **Vats:** V1–V6 in a row, each with a capacity of 12 measures. Load scales the number of vats.
- **Libraries:** P1 owns stocks A–J and P2 owns K–T, in unlimited supply.
  - Each stock has two potencies, Amber and Verdant, each from 0 to 4.
  - For each player and each facet, the potencies are a random permutation of {0,0,1,1,2,2,3,3,4,4}.
- **Flacon tokens:** F1, F2, … Each shows its owner, the turn it was bottled and its measure count.
- **Score track:** a public points total for each player.
- **Chance:** explicit chance nodes, listed in the Rules.

## Rules
**Setup.** For each player and each facet, chance deals the multiset {0,0,1,1,2,2,3,3,4,4} to that player's ten stocks one stock at a time. Each player sees only their own values. Chance then fills each vat with 4 measures, each a uniformly random stock out of the 20. These fills are logged.

**Ledger.** Every change to a vat or flacon is logged with its full resulting contents, for example: `T41 seep: 1 K V5→V6. V5: B1 K1 Q3 (5). V6: A2 K1 M3 (6).`

**Profile.** The profile of a vat or flacon on a facet is Σ(measures × potency) / total measures.

**Turns.** There are 208 turns. Players alternate, and P1 moves first. A turn is one action, made in two decisions:
1. Pick one of your stocks or a vat.
2. If you picked a **stock**, pick a vat: **Pour** adds 3 measures of that stock (the vat needs room).
3. If you picked a **vat X**, pick one of:
   - **Rack X→Y** (any other vat):
     - If Y is empty, **Decant**: move floor(n/2) of each stock in X to Y. At least 1 measure must move.
     - Otherwise, **Combine**: move all of X into Y. Y needs room.
   - **Bottle:** X must hold at least 3 measures. It becomes your flacon, and X is emptied. If you now hold 5 flacons, you immediately choose one to pour away.
   - **Assay Amber / Assay Verdant:** you privately learn floor(profile of X) on that facet. Your opponent sees only which vat and which facet.

**Fresh vats.** A vat you pour into is *fresh for you* until the end of your next turn. While it is fresh, your opponent may not Bottle it or Rack from it. If they pour into it, it becomes fresh for them instead.

**Angels' share (chance, after every turn).**
- **Two seeps.** Each picks a uniformly random non-empty vat, then a random measure in it (weighted by count). That measure moves to a uniformly chosen adjacent vat. Nothing happens if that vat is full.
- **One evaporation.** A uniformly random vat holding at least 5 measures loses one random measure (weighted by count).

**Salons.** A salon follows every 8th turn. Chance draws a facet (each with probability ½) and a brief:
- **Echo (½), worth 2.** Chance draws, uniformly among eligible pairs, a state "Vk at end of turn t", where t ≤ now−24 (t = 0 is the initial fill) and the vat then held at least 3 measures. The flacon whose profile is closest to that state's profile wins. If no state is eligible, the brief becomes Bold.
- **Bold (¼), worth 1.** The highest profile wins.
- **Taint (¼), worth 1.** Chance names one of the 20 stocks, which counts as potency 0. The highest profile wins.

**Salon procedure.**
- P1 submits first at odd salons and P2 at even salons.
- Each player holding a flacon submits one by id. The second submitter sees the first submission.
- The verdict line names only the winner. On an exact tie, nobody scores.
- A player with no flacon loses the salon if the other player submits.
- Both submitted flacons are poured away.

**Position shown.** The position shows:
- the turn number and both scores;
- each vat's measure count and fresh marker;
- each player's flacon ids, bottling turns and measure counts;
- your own potencies.

It does **not** show:
- any composition (current or past);
- past assay results;
- past briefs or verdicts beyond the score totals;
- opponent potencies.

**End.** The game ends after salon 26. The higher score wins. Ties go to P2 (komi ½). The game is finite: 208 turns plus 26 salons.

## Load parameter
| load | vats | stocks/player (potency multiset) | turns | salons | flacon cap | Echo age D |
|---|---|---|---|---|---|---|
| 0 | 4 | 6 {0,1,2,2,3,4} | 56 | 7 | 4 | 16 |
| 1 | 6 | 10 {0,0,1,1,2,2,3,3,4,4} | 208 | 26 | 4 | 24 |
| 2 | 8 | 11 (adds a 2) | 416 | 52 | 5 | 32 |
| 3 | 10 | 12 (adds two 2s) | 832 | 104 | 6 | 40 |

**Tokens per turn (real tokenizer; composition strings like "C4" cost 2 tokens each):**
- action line ≈ 32
- two seep lines (both vats printed) ≈ 2 × 38
- evaporation ≈ 0.9 × 28
- private assay results ≈ 3
- salon, amortised ≈ (brief 22 + 2 × 12 + verdict 16) / 8 ≈ 8
- **total ≈ 150 tokens per turn**

**Decisions and history length:**
| load | decisions | tokens/decision | history at last decision |
|---|---|---|---|
| 0 | 112 + 14 + ~4 ≈ 130 | — | ~56 × 120 ≈ 6.7k |
| 1 | 416 + 52 (submissions) + ~15 (pour-aways) ≈ 483 | ≈ 65 | 208 × 150 + ~250 setup ≈ 31.5k |
| 2 | ≈ 966 | — | 416 × 155 ≈ 64k |
| 3 | ≈ 1,930 | — | 832 × 155 ≈ 129k |

What grows with load:
- old vat states and Echo salons;
- flacons held, and for longer;
- the hidden library space: 113k, then 416k, then 1.25M permutations per facet.

## Hidden information and chance
- **Hidden:** each player's 20 potencies (two permutations), known only to their owner, and each player's assay results.
- **Public:** compositions are public as raw events, but are never shown in the position.
- **Chance decides:**
  - potencies (balanced multisets, so no library is stronger);
  - the initial fill;
  - seeps and evaporation;
  - briefs, Echo targets and Taint stocks.
- **How the libraries are revealed:** only through 1-bit verdicts and private assay bands. Both are deterministic functions of potencies and of the public compositions at that moment.

## Why it is strategically deep
**Plans:**
- **Specialist:** build extreme flacons for Bold.
- **Archivist:** keep flacons resembling distinctive past states; decanting makes twins whose sister state enters the archive.
- **Spoiler:** pour your low stocks into the rival's fresh build, or seize it by pouring last.
- **Assayer:** spend tempo to pin down the rival library.

**Tensions:**
- Every pour is exposed: a vat stays yours only while it is fresh.
- Bottling empties a vat and grabs both players' measures.
- Taint punishes flacons concentrated in one stock, while Bold rewards concentration.
- Assays cost a whole turn and announce which vat interests you.
- The flacon cap forces you to pour away items you might want later.

**Reading the opponent (hard information):**
- When the opponent submits first, the second submitter recalls that flacon's composition and estimates its profile from the library posterior.
- They then either contest with their best fit or sacrifice their weakest flacon.
- The first submitter must anticipate this.
- The opponent's inventory composition, known from old bottling lines, tells you which briefs they are strong in.

## What a player must remember
1. **Bottling snapshots of every flacon, both players'.**
   - Logged once; flacons are often held for 50–150 turns (8–25k tokens).
   - Forgetting means you cannot value your own inventory or the opponent's submission. That costs every salon.
2. **Every vat state (the archive).**
   - Echo targets are at least 24 turns old and uniform over history, on average ~12k tokens back at load 1.
   - Forgetting means picking an Echo flacon blind: half of all salons, worth 2 points each.
3. **Salon verdicts, together with the compositions involved** (including old Echo targets).
   - These are permanent constraints on the rival library. Forgetting gives a wrong posterior for all later valuations.
4. **Your own assay bands on past states.**
   - They are evidence about potencies, and they are directly decisive if an Echo later draws that state or a near-twin.
5. **Which stocks dominate which flacons.** This matters for Taint and can be derived from item 1.

**Re-observation:**
- A current vat's composition reappears whenever the vat is touched (about every 1–2 turns), so current vats are cheap to re-observe.
- Flacon contents are never re-shown.
- Past states are never re-shown.
- Potencies are never revealed; only one bit per verdict and one band per assay.

## Late-reference mechanism
- **Echo draws** a uniformly random old (turn, vat) pair at least D turns old. At logging time, nobody can know which of ~1,250 states (load 1) will be drawn, or when.
- **Taint draws** a random stock and re-weights every held flacon by its old bottling composition.
- **Echo verdicts re-interpret the past:** a 1-bit result constrains the potencies through the composition of an old state. A state logged at turn 12 can become evidence at turn 190.
- **Seeps and evaporation make the archive irrecoverable.** Because they are random, the archive cannot be rebuilt from the players' choices or from the present.

## Sufficient statistic and the 1,000-token note
**Minimal decision-sufficient summary at load 1:**
- The archive needs the initial fill plus per-turn deltas in terse shorthand: action ≈ 4 tokens, two seeps ≈ 8, evaporation ≈ 3. That is ≈ 15 × 208 ≈ 3,100 tokens.
- Flacon snapshots are contained in it.
- The evidence list adds ~50 verdicts and assays × ~10 tokens ≈ 500.
- **Total ≈ 3,600 tokens at load 1, ≈ 7,500 at load 2, ≈ 15,000 at load 3.**

**Why this is not an incremental current-state table:**
- Echo needs states that the present cannot regenerate, because evaporation destroys information.
- Evidence is only interpretable with the composition at the time it was logged.
- The posterior over potencies is a joint over permutations, not marginals.

**Best 1,000-token note at load 1:**
- current vats (~110 tokens);
- all live flacons (~150);
- the most informative constraints, or posterior marginals (~200);
- one anchor snapshot plus ~35 turns of deltas (~540).

**What the note drops, and what that costs:**
- It covers ~20% of eligible Echo targets, and it cannot know which span to keep.
- It also loses the exact joint posterior.
- About 13 Echo salons are worth 26 of the ~39 points. Blind Echo choices win perhaps 40% instead of 60%, a swing of ≈ 5 points.
- This should be decisive (expected ≥ 0.62 win rate for full memory).

**A printed "memory aid" table** (current vats, flacons, marginals) is exactly the note above minus the delta log, so it does worse.

**Honest caveat:** an adversarial bit-packing encoder could squeeze the delta log, which has an entropy of roughly 26 bits per turn, to under 1,000 tokens. Readable notes cannot.

## Memory value under a uniform opponent model
All the memory value comes from:
- public raw events (compositions and random seeps);
- chance outputs (Echo targets, Taint stocks);
- deterministic verdicts;
- your own assays.

None of it requires inferring anything from which stocks the opponent chose to pour. No concealment strategy helps, because compositions are public anyway; only their values are hidden.

## Seat balance
- Salons fall after equal turn counts for both players (4 each).
- The informational edge of submitting second alternates by salon.
- The fresh rule removes the "last pourer bottles" edge from whoever acts later.
- P1's opening tempo is offset by komi ½ (P2 wins ties, which happen in roughly 8% of games). If self-play shows P2 stronger, the komi flips to P1.
- The last salon follows an even turn count.

## Why simple play loses
- **Greedy (no immediate points outside salons):**
  - Its action phase is effectively random: it never protects builds with fresh pours, never assays, and never curates its inventory for Echo or Taint.
  - At salons it never sacrifices, so it burns its best flacons on lost salons.
- **Random play:** it wastes turns, bottles mixed junk and forfeits salons.
- **First-legal-move play:** it always pours stock A into V1 and then bottles one identical-profile flacon type. That is fatal against Echo and Taint.

## Closest existing games and how this differs
- **Alchemists** deduces fixed ingredient properties from pairwise potion results recorded in a lab table.
  - Here, each player knows half the ingredients.
  - Mixtures are long, linear and many-ingredient, on shared vats changed by random seepage.
  - Information comes from 1-bit competitive verdicts.
  - Scoring references archived historical states. There is no pairwise result grid.
- **Viticulture** has public wine-blend orders with no hidden values and no history references.
- **Solera aging** is a real-world practice, not a game.
- **Muslin Wheel** (dyers, hidden seasonal hue permutations, colour orders): there, private experiments decode a cipher to fill orders. Here, compositions are public linear mixtures and potencies are owner-known. The scoring is head-to-head submission with Echoes, and there are no orders.
- **Heartnote:** a perfume theme with drafting and accord ladders, not mixing.
- **Seedline:** a pedigree with Mendelian inheritance and order filling. Here, mixing is linear, the vats are mutable and shared, and there is no pedigree tree.
- **Belated Salon:** players secretly choose the epoch, and critics judge the hanging. Here, chance draws arbitrary vat states, and judgement is closeness of hidden-value profiles.
- **Leat Assize and Spurious Hands** share only the general late-reference pattern. Their loops (gauges with noise slips; provenance chains) are different.
- **Forced reveals:** none. Assays are optional and only reveal information to the player who makes them.

## Determinization sampler
**Full view.** The only hidden world state is the opponent's two potency permutations, plus future chance.
- For each facet, precompute all M permutations as an int8 matrix: 113,400 × 10 at load 1, up to 1.25M × 12 at load 3.
- Keep a boolean mask over that matrix.
- Each observation is deterministic and touches a single facet:
  - Bold or Taint verdict: (known own part + n·v)/N compared across both flacons.
  - Echo verdict: |profile − target profile| compared, with the target's composition taken from the archive.
  - Your own assay: floor(profile) = band.
- Each observation becomes a vectorised filter, costing ≈ 1 ms at load 1 and ≈ 8 ms at load 3.
- Updates are incremental. A sample is a uniform pick from the cached flatnonzero index list (microseconds).
- This is exact Bayesian sampling under a uniform prior.
- Future chance (seeps, briefs) is sampled during playout.

**Subset view** (present only, last 8k tokens, or a summary):
1. **Compositions.** Every ledger line is a full snapshot. Use the latest snapshot of each vat or flacon found in the subset. For items with no snapshot, draw the shown measure count i.i.d. uniformly over stocks.
2. **Archive states for Echo.** If the subset contains the vat's last snapshot at or before t and covers the span up to t, use it. Otherwise draw lazily, i.i.d., when an Echo names the state.
3. **Library filter.**
   - Constraints whose compositions are known are filtered exactly.
   - Constraints involving sampled compositions are applied after sampling. If the mask empties, resample those compositions (at most 10 tries), then drop the constraint.

Cost: ≤ 2 ms per sample. Rebuilding from a window costs ≈ 10–40 ms.

## Size estimate
- **Decisions:** ≈ 130 / 483 / 966 / 1,930 at loads 0–3.
- **Branching:** ≤ 16 options at decision 1 and ≤ 8 at decision 2. Submissions have ≤ 4 options and pour-aways ≤ 5.
- **Action ids:**
  - stocks 10 + first-vat 6 + target-vat 6 + bottle 1 + assay 2 + flacon slot 5 = **30** at load 1;
  - **42** at load 3.
- **Chance nodes,** each with ≤ 30 outcomes:
  - potency (≤ 5), fill stock (≤ 24);
  - seep vat, measure and direction; evaporation vat and measure;
  - brief type and facet (6);
  - Echo block, turn and vat (≤ 30 each); Taint stock (≤ 24).
- **Events:** ≈ 4.5 log lines per turn, ≈ 2.3 per decision.
- **Playout cost:** a random load-1 playout is ≈ 2,000 steps on 20-stock count arrays, ≈ 15–25 ms in Python.

## Risks
1. **Vat homogenisation.** If heavy racking makes most states look alike, Echo targets become guessable as "average" and memory value shrinks. Mitigations: 3-measure single-stock pours, bottling resets vats, and the requirement of at least 3 measures. If needed, tune the pour size or restrict Echo to states whose profiles differ from the then-current mean.
2. **Compressibility judgment.** The shorthand delta log (~3.1k tokens) is the true sufficient statistic. A reviewer who credits bit-packing summarisers could call it compressible. Possible fixes: raise entropy per turn (three seeps) or weight Echo more heavily.
3. **Dynamics.** Fresh-vat pour wars or parasitic bottling could lead to stalemates where nobody pours. Conversely, chance seepage could swamp skill. The fresh rule, the pour size and the number of seeps per turn need tuning against the 1000-vs-10-simulation and greedy tests. A further risk: at load 3, a library that has fully converged makes the hidden information matter less late in the game.

## Mechanics tags
blending/mixing, hidden linear compositions, owner-known private values, shared mutable vats, random seepage/evaporation, archive late-reference (Echo), 1-bit verdict constraints, sequential submission with sacrifice, inventory cap, permutation-space exact sampling
