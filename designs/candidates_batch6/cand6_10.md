# Escapement Rolls

## Pitch (2 sentences)
Two clockmakers' houses register escapement patents that must cite earlier patents. Every licence, fill and trial sends crowns up the citation chains, and every fill or trial also exposes hidden merit through public market rules. Guild Assizes, drawn at random, later re-try arbitrary slices of the roll's trading history and hand patents to whichever house the old ledger favours.

## Components
- **Families**: six escapement families on a ring: Verge–Anchor–Detent–Lever–Fusee–Remontoire–Verge. Neighbours on the ring are "adjacent".
- **Mechanism cards**: each draw is a chance node with 24 equally likely outcomes (family × merit 0–3). The drawing player sees the card privately.
- **Patent Roll** (public table): one row per patent showing number, family, parent, current holder, tariff (1–9) and a "tried" seal. Merit is face-down. The registrant knows it, and so does anyone who later held the patent.
- **Root patents #1–#6**: one per family. Each starts held by the Guild at tariff 3, with a chance merit that neither player sees.
- **Houses** (public demand): Harrow, Mercer, Quill, Tolland.
- **Crowns**: each player starts with 15. The bank is unlimited.

## Rules
**Terms.** Merit m ∈ {0..3}. A root is its own parent. The rating of a patent is s(X) = m(X) + m(parent X), in 0–6. The lineage of S is S plus every patent that descends from it by citations. Any "tariff +n" stops at 9. A payment a player cannot afford makes that action illegal.

**Setup.** The roll holds the six roots. Each player draws 3 mechanisms.

**Round r = 1..R.** P1 leads odd rounds and P2 leads even rounds.
1. *Draw.* Each player draws one mechanism. A player already holding 5 cards skips the draw.
2. *Assize* (start of rounds 3, 6, 9, …). Chance draws:
   - a subject: the lineage of a random patent with at least 2 descendants (probability 2/3), or else a random family;
   - a metric: **fills** (unfiltered, one house only, or tariff ≥ 4 only), **royalties received**, **licence fees paid**, or **trial ratings**;
   - an attribution: each event credits the holder *then* or the holder *now*;
   - a window start a, uniform on 1..r−w.
   The Assize counts events touching the subject in rounds a..a+w−1 and in rounds r and r+1. The lead declares *Contest* or *Yield*. Yielding pays 2 crowns to the rival and dismisses the Assize. If the lead contests, the other player then declares the same way.
3. *Turns.* Six turns alternate, lead first. Each turn is one action:
   - **Register**: play a hand card as the next-numbered patent. It cites a parent of the same or an adjacent family. If you do not hold the parent, pay its tariff to its holder (a licence). The bank pays 1 crown royalty each to the holders of the parent's parent and grandparent; the Guild receives nothing. The parent's tariff goes up by 1. The new patent is yours, at tariff 3.
   - **Trial**: choose an untried patent you hold. Pay the tariff of its parent and of its grandparent if you do not hold them (licences, each tariff +1). s(X) is published, the bank pays you s(X) crowns, and the patent is sealed as tried.
   - **Buy out**: take a rival-held or Guild-held patent that has not changed hands this round. Pay 4 × tariff to its holder. Its tariff goes up by 2, and you privately see its merit.
   - **Reprice**: set the tariff of one of your patents to any value 1–9.
   - **Pass**.
4. *Fair.* Chance draws K orders one at a time. Each order has a house and a family (24 outcomes), then a cap 2–7 and a floor 0–4 (30 outcomes). The order is filled by the patent of that family with tariff ≤ cap and s ≥ floor that has the lowest tariff (ties go to the lowest number). The bank pays the holder the tariff, pays 1 royalty each to the holders of the filler's parent and grandparent, and the filler's tariff goes up by 1. If no patent qualifies, the order goes unfilled.
5. *Hearing.* This settles an Assize announced in the previous round that both players contested. Tallies:
   - fills: number of orders filled;
   - royalties: crowns received by royalty-earning patents in the subject;
   - fees: licence crowns paid, credited to the payer;
   - ratings: published ratings, credited to the trialler.
   The higher tally takes one rival-held patent in the subject of their choice, and privately sees its merit. If the rival holds none there, the winner takes 5 crowns from the rival. A tie settles nothing.

**Observations.** Every event is public except card draws and merit inspections.

**End.** After round R all merits are revealed. Score = crowns + 3 × merit of every patent held. The higher score wins. A tie goes to P1, because P2 leads the last round.

## Load parameter
| load | R | K orders/round | window w | Assizes | decisions | tokens at end |
|---|---|---|---|---|---|---|
| 0 | 8 | 8 | 2 | 2 | ~115 | ~4k |
| 1 | 32 | 20 | 3 | 10 | ~470 | ~30k |
| 2 | 64 | 20 | 4 | 21 | ~935 | ~60k |
| 3 | 128 | 20 | 6 | 42 | ~1,870 | ~120k |

**Decisions per round**:
- 6 turns × ~2.3 decisions each. The pieces are action type, card, parent family, parent index, and tariff or target.
- About 0.8 Assize decisions per round.
- Total ≈ 14.6 per round.

**Tokens per round at load 1** (real-tokenizer rates for lines with digits):
- 6 action lines ≈ 180 ("R7 P1 registers #34 Lever citing #19 (P2): licence 4 to P2; royalties P2 via #12, P1 via #5; #19 tariff 5.");
- 20 order lines × 16 = 320 ("R7 order 11: Tolland wants Lever, cap 6, floor 3.");
- 20 fill lines × 18 = 360 ("R7 fill 11: #34 (P2) at 4; royalties P1 #19, P2 #12.");
- Assize lines ≈ 30;
- private draw ≈ 12.

That is ≈ 900 tokens per round, or ≈ 61 tokens per decision.

**Chance share**: order, draw and Assize-draw lines ≈ 347 of 900 tokens ≈ **39%**. Fill lines are consequences of the players' tariffs and hidden merits.

Load adds more of everything that must be remembered: more patents (~75 / 150 / 300), deeper lineages, more fills, and wider windows reaching further back.

## Hidden information and chance
- **Hidden**: each side's merits (known to the registrant and later holders), root merits (known to nobody until inspected), and hand cards.
- **Uncovered gradually**:
  - Fills give s(filler) ≥ floor.
  - Every cheaper eligible patent, judged by the tariffs at that moment, gets s < floor.
  - Unfilled orders give s < floor for every eligible patent.
  - Trials give s exactly.
  - Buyouts and Assize prizes reveal one merit privately.
- **What chance decides**: mostly what is known. A patent of merit 0 still earns on low-floor orders and through royalties. Crown income over ~450 fills averages out luck.
- **Residual luck**: merit draws. The settlement weight of 3 per merit point is modest next to ~1,000 crowns of income per player.

## Market dynamics
**Prices.** Every tariff is a posted price set by its holder, and buyers' demand pushes it upward:
- each licence and each fill raises it by 1;
- each buyout raises it by 2.
Holders can only cut prices by spending a turn.

**Third side: the Fair.** This is public, non-player demand. Orders arrive with random cap and floor, and fill mechanically by price then quality. The Guild's roots compete at a fixed price of 3 with unknown quality.

**Pricing trade-offs.**
- Undercutting wins fills.
- A low tariff also makes a Harberger-style buyout cheap (4 × tariff), so pricing is a hidden-valuation problem. Price a good patent low and the rival takes it. Price it high and demand and citations go elsewhere.

**Other market elements.**
- **Speculation**: buying upstream positions (roots, busy parents) whose royalties come from future descendants the rival will register.
- **Pricing of information**: a buyout includes an inspection, and a trial sells crowns for a public reveal.
- **Inventories**: hand cards and patents.
- **Settlement**: Assizes, plus merit at the end.

**Zero-sum limits.** Licences and buyouts are pure transfers between the players. They happen only because of:
- private merit (lemons: the seller knows the patent);
- different positions (a patent is worth more to the holder of its ancestors, or to the side leading an Assize);
- forced use (citing requires a licence).

No single equilibrium price exists, because each patent's value depends on its floor-qualifying rating, its lineage position, buyout threats and pending Assizes.

**Hard constraints the sampler sees**: fills, non-fills, fees, ratings, inspections and tallies.

## Why it is strategically deep
**Tensions.**
- Price low to win demand, or high to avoid buyout and capture licences.
- Cite your own mediocre line (no fee, your own royalties), or the rival's high-rating patent (pay them, but your child clears high floors).
- Trial for cash, which reveals a rating to the rival and marks targets.
- Spend turns on the Fair or on an Assize gap.

**Plans.** Landlord, undercutter, quality line and raider (see Creativity). They coexist because royalties reward upstream ownership whoever wins the price war below.

**Reading the opponent** happens through hard facts: which of its patents failed which floors at which prices.

## What a player must remember
- **Fill records**: order, filler, price and holder then. Appear anywhere and are used by Assizes up to ~29k tokens later (load 1).
- **Licence payments**: payer, patent, fee, round. Used by fee Assizes.
- **Trial ratings and fill/non-fill floor outcomes**, interpreted with the tariffs of that moment. They constrain merit for buyouts, prize choice, parent choice and pricing until the end.
- **Ownership history**: needed for "holder then" versus "holder now" attribution.

**What forgetting costs.** You contest Assizes you are losing, yield ones you are winning, pour gap actions into lost causes, pick the wrong prize, and buy out lemons.

**Kinds of decision memory informs.**
1. Contest/Yield, and gap actions (which lineage to feed, whom to undercut, which buyout flips a "holder now" tally).
2. Which patent to take, buy, cite or price low.

**Re-observation is expensive.** Only a buyout (4 × tariff) or one trial per patent reveals merit. The ledger itself can never be re-observed.

**The current position does not show**: registrants, round of registration, any merit not yours, ratings, past tariffs, fill, licence and royalty history, past holders, old orders, or past tallies.

## Questions drawn at use time
Each Assize draws one predicate from these choices, with example counts at load 1, round 30:
- subject: ~45 lineages plus 6 families;
- metric variant: fills × {any, 4 houses, tariff ≥ 4}, royalties, fees, ratings (9 variants);
- attribution: then/now;
- window start: ~27 values.

That gives ≈ 51 × 9 × 2 × 27 ≈ **25,000** predicates. Answers change as events arrive and whenever ownership changes ("holder now"), so no precomputed table of answers or per-entry verdicts stays valid. Such a table would also be about 75 kbit. The smallest answer-sufficient object is the raw ledger of (patent, round, house, price, payer, holder then), because lineage filters cut patents arbitrarily.

## Non-derivable record and the 1,000-token note
Coding cost of the minimal sufficient ledger at load 1:

| Item | Count | Bits each | Total |
|---|---|---|---|
| Fills (round 5, patent-in-family 4, house 2, price 2.5) | ~450 | 13.5 | 6.1 kbit |
| Licences (round 5, patent 6, fee 3, payer 1) | ~80 | 15 | 1.2 kbit |
| Trials | ~50 | 14 | 0.7 kbit |
| Ownership changes | ~30 | 15 | 0.45 kbit |
| Merit bounds on s per patent | ~130 | 3 | 0.4 kbit |
| **Total** | | | **≈ 8.9 kbit** |

- Royalties are derivable from the rest.
- Load 2 ≈ 18 kbit; load 3 ≈ 38 kbit.

**Honest shortfall at load 1.** This misses the 15 kbit target. With ≤ 500 decisions, choice entropy is at most ~2.3 kbit. Readable chance lines carry ~0.65 bit per token, and chance is capped at 50% of ~32k tokens. So ~12 kbit is roughly the ceiling for any readable load-1 log. Reaching 15 kbit would need terser chance lines.

**The best note.** A dense 5–8 kbit note can keep merit bounds, licences, trials and ownership (~2.8 kbit), plus roughly half of the fill records. The best choice is to drop house and price fields first. It then misjudges house-filtered or price-filtered fill Assizes, and "holder now" tallies after later buyouts. I estimate it misjudges ~25% of contested Assizes, giving a win rate against full memory of about 0.58–0.62 at load 1. Loads 2–3 clear the bar comfortably. Realistic LLM notes (~2–3 kbit) fare much worse.

The merit part *is* a small current-state table; the ledger part is not.

## Memory value under a uniform opponent model
Everything useful is mechanical:
- chance orders;
- fills and non-fills decided by public rules from hidden merits and tariffs;
- fees actually paid;
- published ratings;
- inspections;
- binding Contest/Yield declarations and hearing tallies.

No value comes from reading the opponent's choices.

## Reference player and the value of information
IS-MCTS fits well:
- **Sampling**: merits are sampled exactly (see below), and tallies are deterministic functions of history.
- **Information as a by-product**: it comes from trials (which pay crowns), buyouts (which acquire income), fills (which pay) and Assize prizes. Search credits each through its mechanical payoff.
- **What search misses**: the value of *hiding* information (not trialling, pricing to avoid signalling). I estimate ~10–15% of skill is there.
- **No better reference player needed**, though rollouts need a sensible tariff heuristic, because random tariffs make Fair outcomes noisy.

## Creativity: competing plans and the strategy book
**Plans.**
- **Landlord**: buy roots early, own early parents, earn royalties from the rival's registrations.
- **Undercutter**: flood two adjacent families at tariffs 1–2 to win volume.
- **Quality line**: chain high-merit cards into high ratings, price near the cap, win high-floor orders, trial late.
- **Raider**: buy out under-priced rival patents that non-fills prove strong.

**Open positions (two moves about equally good).**
- Register a Lever citing the rival's rating-5 parent, or buy out a root.
- Reprice your own patent from 2 to 5 to stop a raid, or spend that turn feeding a pending Assize.
- In a hearing, take the rival's high-merit leaf or its mid-merit busy parent.

**Book principles, each with a situation where it is wrong.**
1. *Never price a merit ≥ 2 patent below 3.* Wrong when the rival is cash-starved, or in the last 2 rounds.
2. *Cite your own lines.* Wrong when floors demand a high-rating parent, or when a fee Assize on the rival's lineage is pending.
3. *Yield Assizes you trail.* Wrong under "holder now" attribution, when one buyout during the gap flips the tally.
4. *Trial known high ratings early for cash.* Wrong when the trial exposes an under-priced patent to raiding, or reveals your parent's merit.
5. *Buy Guild roots early.* Wrong once non-fills show a root failing floor 2 (merit 0).

## Learning: skill curve and records
**First-timer errors**, each costing 30–60 crowns:
- pricing good patents cheaply and being bought out;
- citing the rival's roots and paying their royalties;
- contesting on a gut feel;
- ignoring non-fill inferences.

**Lessons from 3–10 games that transfer across deals**, because deals only reshuffle merits and orders:
- tariff ≈ buyout payback;
- upstream beats downstream;
- tally before you contest;
- read floors from non-fills.

**A load-0 record** (~4k tokens) shows prices, buyouts, inspections and hearing outcomes, so lessons can be traced.

**Scripted opponent habits.**
- **Always contests.** Records show it losing hearings. Exploit: yield only when trailing by more than the gap can swing, and pump close gaps. Worth ~15 crowns per Assize.
- **Buys out any patent at tariff ≤ 2.** Records show its inspections followed by merit-0 reveals. Exploit: seed merit-0 bait at tariff 2 to collect 8 crowns per bait.

## Tracks served
- **Memory: 3.** A rich, combinatorial ledger, but ~9 kbit at load 1 makes the 1,000-token note test borderline; strong at loads 2–3.
- **Creativity: 4.** Four plans that stay viable, with close pricing and citation choices.
- **Learning: 4.** A clear pricing and Assize discipline curve with exploitable habits.

## Seat balance
- The lead alternates each round and R is even.
- The lead moves first but also declares first at Assizes (an informational disadvantage).
- The tie goes to P1 to offset P2 leading the last round.
- A setup komi of c crowns to P2 (default 0) is tuned in self-play to reach 40–60%.

## Why simple play loses
- **Greedy with a correct posterior** maximises crowns now: it trials at once (revealing), never buys or reprices down, and lets tariffs drift up until fills stop. It loses upstream royalties and Assize prizes.
- **Random play** prices arbitrarily and gets raided.
- **First-legal** always cites patent #1's family and passes on pricing.
- Each should score ≤ 30%.

## Closest existing games and how this differs
- **Innovation and Progress: Evolution of Technology**: tech trees without citation royalties, licensing or markets.
- **Brass**: selling into demand, but with no priced citation graph and no hidden quality.

This design's core loop is different: posted-price Harberger buyouts, royalties up a patent tree, and quality-gated public demand.

Benchmark relatives:
- **Seedline** (pedigree deduction): no market, prices or Assizes.
- **Usance Fair** (endorsement chains of notes): no invention tree or demand fills.
- **Moot Roll** (precedent citations): no pricing.
- **Ferryman's Assay**: price impact without lineages.

## Determinization sampler
**Variables**: merits not known to the viewer. Prior: uniform on 0–3.

**Constraints**: each is a bound on s(X) = m(X) + m(parent). Fills and non-fills are converted to intervals when observed, using the tariffs of that moment. Trials give equalities.

**Method**: all constraints lie on edges of the parent forest (6 roots), so the sampler is an exact tree pass.
1. Upward messages, 4×4 per edge.
2. Downward sampling.

Rival hand cards are drawn i.i.d., and future chance is drawn fresh.

**Cost**: ~150 nodes × 16 operations ≈ 0.5 ms in Python.

**Forgetful views**:
- Use only the constraints stated within retained lines: filler s ≥ floor, and trial equalities.
- Regenerate forgotten Fair rounds from the public order distribution, filled against the current table, to estimate forgotten tally contributions.
- This is fast but approximate, with no whole-history inference.

## Size estimate
- **Decisions**: 115 / 470 / 935 / 1,870 by load.
- **Branching**: 2–24 (parent choice is split into family, then block of 24, then index).
- **Action ids**: ≈ 62 (5 action types, 5 hand slots, 6 families, 24 indices, 11 blocks, 9 tariffs, 2 declarations).
- **Events**: about 2.9 per decision at load 1.
- **Playout cost**: load 1 ≈ 32 × (20 fills × ~15 scans + 6 actions) ≈ 12k operations, ~15 ms; load 0 ~2 ms.

## Risks
1. At load 1 the record is ~9 kbit, so a perfect dense note may stay above 0.60; the memory claim is firm only at loads 2–3.
2. Fair volume can make pricing skill dominate, shrinking the weight of Assizes. Tune the prize (a patent plus 5 crowns) and K.
3. Buyout churn or degenerate tariff-1 floods. Watch the raise of +2 per buyout and the 4× multiplier in tuning.

## Mechanics tags
citation tree, royalties, posted prices, Harberger buyout, quality-gated public demand, hidden merit, lemons, speculation, random ledger Assizes, contest/yield, tree-exact determinization
