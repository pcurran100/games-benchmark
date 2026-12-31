# Seedline

## Pitch (2 sentences)
Two rival hybridisers cross hermaphrodite plants drawn from a shared, ever-growing seed book, and fill public orders for exact hidden genotypes. Each sprouting, trial and delivery quietly re-weights the genotypes of every relative, living or long composted.

## Components
- **Loci** A, B, C, … (count set by load). The first few are *exterior*: phenotype always visible on the table. The rest are *latent*. Each locus holds two alleles, dominant (X) or recessive (x). Phenotype is "dom" if the plant has at least one X, otherwise "rec". Loci are inherited independently.
- **Plant cards**: unique id, location (P1 bed, P2 bed, or Exchange), age.
- **Orders**: 3 open at a time. Each lists 2–4 loci with a requirement per locus: pure (XX), split (Xx) or recessive (xx). Each also shows a value and seasons left.
- **Scores**: one counter per player.

## Rules
**Setup.** Each bed receives 6 founders and the Exchange receives 4. For each founder and locus, chance draws XX (¼), Xx (½) or xx (¼). Founders are announced like seedlings, with no parents. Draw 3 orders.

**Orders.** Chance draws the tier (I 50%, II 35%, III 15%), which sets 2/3/4 distinct loci and a value of 3/6/10. Loci are drawn one at a time. Each locus then gets a requirement (pure/split/recessive). Recessive is never drawn for an exterior locus. An order expires after 6 seasons.

**Season** (repeat S times; S depends on load). P1 starts odd seasons and P2 starts even seasons.

1. **Sprouting.** Each cross declared last season yields 4 seedlings, resolved in declaration order. For each seedling:
   - For each locus, chance picks one allele from the seed parent and one from the pollen parent, uniformly.
   - Chance then picks 2 latent loci whose phenotypes are shown at debut.
   - The seedling goes to the seed parent's owner's bed. If that bed is full, it goes to the Exchange. If the Exchange is full, its oldest plant is composted (removed).
2. **Trial.** For every plant of age ≥1, chance picks one latent locus, and that plant's phenotype there is announced.
3. **Actions.** Players alternate, starter first, 3 actions each:
   - **Cross**: choose a seed parent in your bed (age ≥1, not yet a seed parent this season), then a pollen parent from your bed or the Exchange (age ≥1, a different plant).
   - **Test** (−1 point): choose a plant in your bed or the Exchange, then a locus. You privately learn its genotype there. The opponent sees only which plant and which locus.
   - **Deliver**: choose an order, then a plant in your bed. For each listed locus, "meets" or "fails" is announced; the genotype itself is not.
     - If all loci meet, you score the order's value and it is replaced.
     - Otherwise you lose 2 points.
     - The plant leaves the table either way.
   - **Buy** (−1 point): move an Exchange plant into your bed, if there is space.
   - **Cull**: move a plant from your bed to the Exchange. If the Exchange is full, its oldest plant is composted.
   - **Pass.**
4. **Upkeep.** Every plant ages by 1, and plants reaching age 5 leave. Orders count down, and expired orders are replaced. Scores may be negative.

**Observations.** Everything is public except Test results, which only the tester sees. Every event is one log line, for example: "S12: #214 (P1 bed 7) of #160 x #171: A dom B rec C dom | debut E rec G dom."

**Position shown:**
- season, scores, starter and actions left;
- open orders;
- each plant on the table, with id, location, age and exterior phenotypes.

**The position does NOT show:**
- parents or any pedigree link;
- any latent phenotype, even if shown before;
- any delivery result;
- your own past test results;
- the opponent's tests;
- departed plants;
- past or expired orders;
- who culled which Exchange plant.

**End.** The game ends after season S. The higher score wins. Ties go to the player with fewer failed deliveries, then to the seat-2 player (komi ½).

**Bound.** The game lasts S seasons × 6 actions × ≤3 decisions.

## Load parameter

| load | loci (ext+latent) | seasons | beds/Exchange | decisions (15.6/season) | chars/season | history tokens |
|---|---|---|---|---|---|---|
| 0 | 5 (2+3) | 8 | 8/5 | ≈125 | ≈2,800 | ≈5.6k |
| 1 | 8 (3+5) | 32 | 13/8 | ≈499 | ≈3,660 | ≈30k |
| 2 | 12 (4+8) | 60 | 14/10 | ≈936 | ≈4,080 | ≈62k |
| 3 | 16 (5+11) | 120 | 14/10 | ≈1,872 | ≈4,320 | ≈130k |

**Decisions per action.** The first decision is the action type (Cross, Test, Deliver-1/2/3, Buy, Cull, Pass). The expected mix is Cross 45% (3 decisions), Test 20% (3), Deliver 15% (2), Buy 8% (2), Cull 7% (2), Pass 5% (1). That averages 2.6 decisions per action, or 15.6 per season.

**Load-1 season, in characters:**
- header: 120
- 12 seedling lines × 115: 1,380
- ~34 trial lines × 42: 1,428
- 6 action lines × 65: 390
- own test result lines: 40
- delivery and refill: 160
- upkeep/departures: 150

That totals ≈3,660 chars ≈ 915 tokens. Over 32 seasons this is 29.3k, plus 0.6k of setup, giving ≈30k. At load 1 that is ≈60 tokens per decision.

**Scaling.** Load 2 and 3 add loci, which lengthens seedling lines and adds tracked items, and add seasons, which deepens pedigrees and lengthens delays. Orders then draw from more loci, so the share of history that may become relevant grows with load, not just its length.

## Hidden information and chance
- **Hidden from both players:** all genotypes. Phenotypes cannot separate XX from Xx, and latent phenotypes appear only as scattered one-off lines.
- **Private to each player:** their own test results.
- **Opponent's knowledge:** visible only through which plants and loci they test, and what they do next (buy, cull, cross, deliver).
- **What chance decides:**
  - founder genotypes and Mendelian transmission, which decide what plants are;
  - debut and trial loci, which decide *what is learned*;
  - orders, which decide *which loci later matter*.
- **Luck in outcomes:** about 30–40 deliveries per game average out individual results. A player who infers well fails rarely and breeds toward what is in demand.

## Why it is strategically deep
**Viable plans:**
- **Line breeding.** Fix pure lines on a few loci through back-crosses and test-crosses against known recessives, then take tier-III orders.
- **Scavenging.** Test Exchange plants, buy the opponent's discarded siblings of good lines, and use free Exchange pollen.
- **Sprinting.** Cash founders and seedlings on tier-I orders with calibrated risk.
- **Racing.** Read the opponent's tests to see which order they are building toward, and deliver first.

**Tensions:**
- A test costs a point and an action, but blind delivery risks −2 and loses the plant.
- Every delivery publishes meets/fails, which also tells the opponent about the relatives they hold.
- Culling leaks your private verdict and hands the opponent material.
- Crossing with a full bed dumps your line into the Exchange for the opponent.
- Orders expire, which forces timing.

**Reading the opponent:** a test followed by a cull says something only *relative to the orders open at that moment*.

## What a player must remember
1. **Parentage of every plant.** Appears at sprouting and is never shown again. It is used whenever a relative is crossed, tested or delivered, typically 5–25 seasons later (4–22k tokens at load 1). Forgetting it collapses inference to population priors, and delivery failures roughly double.
2. **Debut and trial latent phenotypes.** Each appears once per event, and most concern plants composted soon after. A rec phenotype in a grandparent at season 6 can make a season-20 plant's "dom" a likely carrier. Usually it is used once an order on that locus appears, which may be 20+ seasons later.
3. **Delivery meets/fails lines.** These are ambiguous when they appear: a "fails pure" means Xx or xx. Later siblings or debuts resolve them, which re-interprets the whole family.
4. **Own test results.** Re-testing costs a point and an action.
5. **Opponent tests and culls, with timing.** Which plant and locus, under which open orders, followed by which action. This signals which Exchange plants are bad and what the opponent is building.
6. **Which plants were alive and where at each trial.** This determines what was observed, and is not recoverable from the current position.

A player with an 8k-token window remembers about 9 seasons. That covers almost no grandparents and hides the whole background of any newly drawn order locus.

## Why it is hard to summarise
**The best ≤1,500-token note** keeps, for the ~34 living plants:
- their parents;
- per locus a 3-class marginal (e.g. "F:Xx.6");
- own tests;
- the current opponent's targets.

At load 1–3 this fits, around 600–900 tokens. What it loses:

- **Correlations.** Siblings, half-siblings and cousins share alleles through dead ancestors. When a delivery reports "fails split at F", the full-history posterior moves a whole clan jointly. A marginal note can only adjust the plant itself and perhaps its listed parents. Updating marginals as if they were independent is systematically wrong. Line breeding, the strongest plan, lives on exactly these correlations.
- **Re-interpretation.** Ambiguous fails and early dom phenotypes stay uninterpretable until later sprouting. A note that discarded them, or kept only marginals, cannot redo the update.
- **Relevance is unknown at write time.** Orders arrive later and name loci the note writer compressed away.
- **Soft evidence needs context.** Opponent behaviour is informative only together with the orders open at the time, and those orders are history-only.

**Memory-aid table.** A table printing, per plant ever, its parents, all phenotype lines and meets/fails results, plus own tests, would capture most *hard* public evidence. Honestly, it would close perhaps 60–70% of the gap. It would also run 3k tokens at load 1 and over 12k at load 3. It still omits the opponent's test-then-act sequences and the order context, so a residual gap remains, but a modest one.

## Seat balance
- **Start player alternates each season** over an even number of seasons. Within a season, starter and responder alternate single actions.
- **Starter edge:** first shot at orders refilled since the last action.
- **Responder edge:** the season's last action, for sniping.
- **Tie-break:** ties are rare because scoring is integer and varied. Komi ½ goes to seat 2, since seat 1 begins with the first refreshed order row. Its size is a tie-break only, to be re-tuned from load-0 self-play toward 40–60%.

## Why simple play loses
- **Greedy (points now):**
  - never tests (−1) and never crosses (0 now);
  - delivers its best-looking founder blind, which fails often;
  - soon has no plants matching tier II/III orders.
- **Random:** many −2 failures, purposeless buys and tests, and dumped lines.
- **First-legal (always Cross with the first slots):** never delivers and scores 0.

Search with posterior sampling beats all three because the points come from deliveries made *after* investment in crosses and tests.

## Closest existing games and how this differs
- **Genotype: A Mendelian Genetics Game.** Worker placement with *public* Punnett outcomes. Seedline has no visible genotypes: the core is deduction over a growing, shared, inbred pedigree, plus racing for orders.
- **Clue/Mastermind-style deduction.** Those fix one secret. Here the secret grows every season through Mendelian chance.
- **Breeding simulators.** Those use known stats rather than hidden inheritance and have no opponent inference.

There is no betting, bluff-calling, or per-turn forced reveal. Deliveries are occasional reveals by choice.

## Determinization sampler
**Variables.** Hidden variables are founder alleles plus each seedling's per-locus transmission choices, which are exactly the explicit chance outcomes. Everything else, including trial loci, debut loci and orders, is observed.

**Per-locus sampling.** Loci are independent, so each is sampled separately:
1. Build the pedigree graph and choose a small loop cutset (inbreeding creates loops).
2. Gibbs-sample the cutset genotypes.
3. Exactly peel the remaining forest: compute likelihoods bottom-up over 4 ordered genotypes, then sample top-down, including transmissions.
4. Condition on phenotypes, meets/fails constraints and own tests.

**Opponent's private results** need no conditioning: they are functions of the sampled genotypes.

**Cost.**
- Load 1 has about 400 plants × 8 loci.
- With numpy vectorised by generation, this is ≈5 ms per determinization.
- Keep a persistent chain per player and run one sweep per MCTS iteration.

**Forgetful sampler.** Forgotten lines are simply dropped as constraints, and their chance outcomes are resampled by the same routine. Every chance node has ≤30 outcomes: 4 for transmission (or 16 for a batched locus pair), ≤11 for a trial locus, two sequential nodes for debut loci, and 3/≤16/3 for orders.

## Size estimate
- **Decisions:** load 0 ≈125, load 1 ≈499, load 2 ≈936, load 3 ≈1,872.
- **Branching:** 2–24 options. The largest choices are pollen (bed + Exchange ≤24) and test target (≤24). Single-option decisions are auto-skipped.
- **Action ids:** 8 types + 24 slots + 16 loci = 48.
- **Events:** ≈3.5 lines per decision at load 1.
- **Playout:**
  - Load 1 has ≈2.3k chance nodes (loci batched in pairs) plus 500 decisions.
  - With flat arrays that is ≈25–40 ms in Python.
  - Load 3 is ≈150 ms.

## Risks
1. **Memory gap smaller than hoped.**
   - *Cause:* trials keep re-showing living plants' latent loci, and exterior loci are visible, so recent history may suffice.
   - *Fix:* show one trial for only half the plants, or drop trials at load ≥2 in favour of more debut loci.
2. **Sampler mixing and cost.**
   - *Cause:* heavy line breeding inflates loop cutsets, which slows or biases determinizations.
   - *Fix:* cap repeated self-lineage crosses (e.g. a seed parent may not be crossed with its own parent or offspring).
3. **Founder luck and snowballing.**
   - *Cause:* a lucky pure founder line could decide games.
   - *Fix:* tune tier mix and order expiry, or deal founders as genotype-mirrored pairs (hidden per player).

## Mechanics tags
hidden inheritance; pedigree deduction; Mendelian chance; private testing; public orders/race; shared exchange; soft-evidence opponent modelling; long-delay re-interpretation; alternating start
