# Batch 6 review: scbench v0.2 candidate designs

## Calibration notes

I re-estimated every memory design's non-derivable record, counting decision-relevant content only (not raw entropy). I also checked whether a value-weighted 1k-token note could hold it.

- **The 15 kbit target is not met in practice.** Only three designs plausibly reach it (cand6_16, cand6_23, cand6_17), and cand6_16 does so with content-free random marks. Most designers admitted that load 1 falls at 6–12 kbit, which is to their credit.
- **The recurring failure is value concentration.** Much of the counted record is chance traffic (carts, caravans, tides, drift, spores, stamps). Each bit of it matters little, so a value-weighted note such as histograms, per-held-item tables or MAP trajectories recovers most of the decision value.
- **Designs fare best where the record is player-generated and is re-interpreted later.** The clearest examples are verses lit by players' own fires (cand6_19) and lot spans rewritten by retroactive declarations (cand6_23).

## Score table

Columns, in order: originality · depth · memory long range (MLR) · summary resistance at load 1 / load 3 (SR1/SR3) · non-derivable kbit at load 1 (kbit) · chance log share (chance) · market dynamics (mkt) · creativity room (cre) · learnability (lrn) · exploit headroom (exp) · tracks served (trk) · implementable (impl) · reference player (ref) · verdict.

| id | name | track | orig | dep | MLR | SR1/SR3 | kbit | chance | mkt | cre | lrn | exp | trk | impl | ref | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | Chalkwipe | multi/mkt | 4 | 4 | 4 | 3/4 | 9 | .42 | 4 | 3 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 02 | Ebbclock Assize | multi/mkt | 4 | 4 | 3 | 2/3 | 5 | .25 | 4 | 4 | 4 | 3 | 2 | 3 | is-mcts | REJECT |
| 03 | Fairprice Almanac | multi/mkt | 4 | 4 | 4 | 3/4 | 9 | .47 | 4 | 3 | 3 | 4 | 3 | 3 | is-mcts | REVISE |
| 04 | Chandler's Slate | multi/mkt | 3 | 4 | 3 | 3/3 | 7 | .43 | 3 | 3 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 05 | Cellarage | multi/mkt | 3 | 3 | 3 | 2/2 | 4 | .50 | 3 | 4 | 4 | 3 | 2 | 3 | is-mcts | REJECT |
| 06 | Overdue Book | multi/mkt | 4 | 3 | 3 | 2/3 | 5 | .41 | 3 | 3 | 3 | 3 | 2 | 2 | is-mcts+info-aware | REJECT |
| 07 | Saltwake | multi/mkt | 4 | 3 | 4 | 3/3 | 7 | .35 | 3 | 3 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 08 | Petrichor Bourse | multi/mkt | 3 | 3 | 2 | 2/3 | 3 | .26 | 3 | 3 | 3 | 3 | 2 | 3 | is-mcts+info-aware | REJECT |
| 09 | Wildcat Assize | multi/mkt | 4 | 3 | 4 | 3/4 | 7 | .60 | 3 | 3 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 10 | Escapement Rolls | multi/mkt | 4 | 4 | 3 | 3/3 | 7 | .39 | 3 | 4 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 11 | Abacus Serai | multi/mkt | 4 | 4 | 3 | 3/3 | 8 | .47 | 3 | 4 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 12 | Paddock Bourse | multi/mkt | 3 | 3 | 3 | 2/3 | 6 | .40 | 3 | 4 | 4 | 4 | 3 | 4 | is-mcts | REVISE |
| 13 | Tally Gates | multi | 3 | 3 | 4 | 3/4 | 8 | .48 | n/a | 3 | 3 | 4 | 3 | 4 | is-mcts | REVISE |
| 14 | Glisten Glebe | multi | 4 | 4 | 4 | 3/4 | 10 | .44 | n/a | 4 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 15 | Type Locality | multi | 3 | 3 | 4 | 3/4 | 9 | .70 | n/a | 3 | 4 | 3 | 3 | 3 | is-mcts | REVISE |
| 16 | Bauta Post | multi | 4 | 4 | 4 | 4/5 | 13 | .20 | n/a | 3 | 3 | 4 | 3 | 3 | is-mcts+behaviour-sampler | REVISE |
| 17 | Palimpsest Nave | multi | 5 | 4 | 4 | 3/4 | 10 | .45 | n/a | 4 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 18 | Codicil Drift | multi | 4 | 3 | 3 | 3/4 | 6 | .23 | n/a | 4 | 4 | 4 | 3 | 4 | is-mcts | REVISE |
| 19 | Balefire Moor | multi | 4 | 4 | 4 | 3/4 | 10 | .05 | n/a | 4 | 4 | 4 | 4 | 3 | is-mcts | ACCEPT |
| 20 | Backstairs Tattle | multi | 3 | 3 | 4 | 3/3 | 9 | .50 | n/a | 3 | 3 | 4 | 3 | 4 | is-mcts | REVISE |
| 21 | Frostheave Passes | multi | 4 | 4 | 4 | 3/4 | 7 | .27 | n/a | 4 | 4 | 4 | 4 | 3 | is-mcts | REVISE |
| 22 | Old Runs | multi | 4 | 4 | 4 | 3/3 | 7 | .44 | n/a | 4 | 3 | 3 | 3 | 3 | is-mcts | REVISE |
| 23 | Nunc Pro Tunc | multi | 5 | 4 | 4 | 3/4 | 11 | .47 | n/a | 4 | 4 | 4 | 4 | 3 | is-mcts | REVISE |
| 24 | Ebbchart | multi | 3 | 3 | 3 | 3/3 | 8 | .44 | n/a | 3 | 3 | 4 | 3 | 4 | is-mcts | REVISE |
| 25 | Clovewharf | learning/mkt | 3 | 4 | n/a | n/a | n/a | n/a | 4 | 3 | 5 | 4 | 4 | 3 | is-mcts | ACCEPT |
| 26 | Drover's Patter | learning/mkt | 3 | 3 | n/a | n/a | n/a | n/a | 4 | 3 | 4 | 5 | 3 | 5 | is-mcts | ACCEPT |
| 27 | Remnant Court | learning/mkt | 3 | 4 | n/a | n/a | n/a | n/a | 3 | 3 | 4 | 4 | 3 | 4 | is-mcts+behaviour-sampler | REVISE |
| 28 | Flagfall Simul | learning | 4 | 3 | n/a | n/a | n/a | n/a | n/a | 3 | 4 | 5 | 3 | 5 | is-mcts+behaviour-sampler | REVISE |
| 29 | Quenchmark | learning | 4 | 3 | n/a | n/a | n/a | n/a | n/a | 3 | 4 | 3 | 3 | 5 | is-mcts | ACCEPT |
| 30 | Heft & Vane | learning | 3 | 4 | n/a | n/a | n/a | n/a | n/a | 4 | 5 | 5 | 4 | 4 | is-mcts+behaviour-sampler | ACCEPT |
| 31 | Peltwire | creativity/mkt | 3 | 4 | n/a | n/a | n/a | n/a | 4 | 4 | 3 | 3 | 3 | 5 | is-mcts | ACCEPT |
| 32 | Cullet Tender | creativity/mkt | 3 | 4 | n/a | n/a | n/a | n/a | 3 | 4 | 4 | 3 | 3 | 4 | is-mcts | ACCEPT |
| 33 | Letterwind Exchange | creativity/mkt | 3 | 3 | n/a | n/a | n/a | n/a | 3 | 3 | 4 | 3 | 3 | 5 | is-mcts | REVISE |
| 34 | Summit Charters | creativity | 3 | 4 | n/a | n/a | n/a | n/a | n/a | 4 | 4 | 4 | 3 | 4 | is-mcts+behaviour-sampler | REVISE |
| 35 | Mummers' Charter | creativity | 3 | 4 | n/a | n/a | n/a | n/a | n/a | 5 | 4 | 4 | 3 | 4 | is-mcts+behaviour-sampler | ACCEPT |
| 36 | Haysel Fair | creativity | 3 | 4 | n/a | n/a | n/a | n/a | n/a | 5 | 4 | 3 | 3 | 5 | is-mcts+behaviour-sampler | ACCEPT |

## Notes per design

**01 Chalkwipe.**
- *New:* hidden limit orders whose non-fills prune candidates, combined with progressive predicate settlement over the trade log.
- *Main risk:* the echo quarter is only revealed in round 7, so exact memory decides just 2 of 8 rounds. The replay-coded record (~9 kbit) is near note capacity.
- *Revision:* reveal the echo quarter in round 1 so every round's steering uses exact recall. Cap self-counted units at 3 per player per quarter.

**02 Ebbclock Assize.**
- *New:* an excellent market mechanism. Formula-ceiling exits give hard facts, and binding drop-outs become strike prices for options.
- *Main risk:* claims and dividends only matter for the ~60 crates players actually hold. A per-held-crate table answers every writ, so the record is table-like at ~5 kbit.
- *Verdict:* reject for the memory track. Recast as a short creativity/learning game at load 0.

**03 Fairprice Almanac.**
- *New:* Highest, Lowest and Last statistics over conjunctive predicates are non-additive, and strike prices re-price old fills. The index-writ auction converts memory error directly into lost coins, which search can see.
- *Main risk:* Mean-type coupling slows the sampler. Load 1 sits at ~9–11 kbit.
- *Revision:* drop the Mean statistic, keeping Count/Highest/Lowest/Last. Shorten arrival lines so A=8 keeps chance at or below 50%.

**04 Chandler's Slate.**
- *New:* an alternating owned-quote slate whose old quotes and turn-aways become enforceable terms.
- *Main risk:* naming a watch that lapses is free and the quantity can be 0. A forgetful holder therefore loses little by guessing, which deflates the (g), (h) and HS gaps.
- *Revision:* a lapsed writ costs the holder 2. An exercised writ trades at least 1 unit. Drop the landing dimension to cut complexity.

**05 Cellarage.**
- *New:* grade-dependent price impact and adjacency moulding.
- *Main risk:* orders and recalls bite only on the ≤12 wheels in the cave. A per-held-wheel path table plus humour marginals (~4 kbit coded) captures nearly everything. The SIR sampler is fragile.
- *Verdict:* REJECT for memory. It is a decent learning-game kernel.

**06 Overdue Book.**
- *New:* an underwriting ladder with overdue speculation.
- *Main risks:*
  - Too many sub-systems (subscription, overdue market, lot auctions, wind-down).
  - Rulings are symmetric quizzes that two fully informed bidders price to zero.
  - The per-voyage table is ~5 kbit.
  - The survey value is invisible to search.
- *Verdict:* REJECT.

**07 Saltwake.**
- *New:* propagator-style waves and delayed echoes. Old exact prices cannot be re-observed and are needed by Levies.
- *Main risk:* Levy questions are a lookup into a (town, turn) price table. Tithes count only ~370 player prints, which is small. Noise may swamp skill.
- *Revision:* add Levy variants that pay the max/min/mean price of T over a drawn span. Replace Tithes with them.

**08 Petrichor Bourse.**
- *New:* flippable outcome cells and oldest-first redemption.
- *Main risk:* the designer honestly puts load 1 at ~3.5 kbit, and a machine-coded receipt ledger fits the note. Peeks need info-aware search.
- *Verdict:* REJECT.

**09 Wildcat Assize.**
- *New:* title held *now* re-prices raw production from the past, with in-kind settlement that feeds a shared index.
- *Main risk:* lift lines are ~60–77% chance-generated, which breaks the cap. A time-sliced exposure note may get within 0.55–0.60.
- *Revision:* print one terse line per well per season (own+neighbour total, with the split only by kind). Shorten writ windows to at least 8 seasons, so slice boundaries cut more often.

**10 Escapement Rolls.**
- *New:* a patent citation tree with Harberger buyouts and quality-gated fills, plus an exact tree sampler.
- *Main risk:* Assize windows are only 3 rounds, contest/yield is a single binary decision, and hearings are low-weight. Memory is a side show to pricing.
- *Revision:* make hearings graded (the margin times 3 crowns, plus a patent transfer). Widen w to 6 and hold Assizes every 2 rounds.

**11 Abacus Serai.**
- *New:* barter routing with overflow fills, refusals that act as options, and audits that steer current rates against old records.
- *Main risk:* FFBS over 9⁵ states per stall with seal recomputation is heavy. Five-stall answers pin rates fast.
- *Revision:* let only the named stall onward answer, and shrink rates to 1–6 (7,776 states).

**12 Paddock Bourse.**
- *New:* a share market in neutral horses whose attributes come from bounded noisy scores.
- *Main risk:* valuation is a current per-horse mask (a table). Relational Cup clauses carry the hard-to-summarise content but only ~13 low-stake Cups.
- *Revision:* make Cups about 40% of scoring. Weight clause templates 1, 2, 5 and 7 (relational and price-at-race-time) to 70% of draws.

**13 Tally Gates.**
- *New:* closest-claim censuses over traffic with twists that depend on events after the passage ("later sold at", "travelled with"), plus seizure writs.
- *Main risk:* 48% chance traffic and quiz-like tallies. The economy is at least 60% of the margin, so memory weight may be too small for HS.
- *Revision:* cut to 3 richer caravans per round in terse codes (chance ≤40%). Raise census stakes so exact claims are worth about 40% of the margin.

**14 Glisten Glebe.**
- *New:* last-step ownership and enclosure judged inside a drawn past epoch, with spore sealing timed against steps. Geometry and time together genuinely resist block notes.
- *Main risk:* search horizon; greedy may keep pace without a survey-expectation evaluation. Many individual spores carry little value.
- *Revision:* ship the survey-expectation evaluation as part of the reference. Use 4 spores per round with values 1–5.

**15 Type Locality.**
- *New:* holotype races plus whole-record recount Calls with lodging.
- *Main risk:* 12-card haul reveals are effectively chance lines (~70%), breaking the cap. Logs are data-heavy for LLMs. This is close to the Brackwater Almanac family.
- *Revision:* set H=5 with compact attribute codes. Shift Call clauses toward play-generated facts (pins, positions, publication timing).

**16 Bauta Post.**
- *New:* identity linking through secret mask swaps, resolved later by excerpts whose marks act as fingerprints. This gives genuinely high summary resistance.
- *Main risks:*
  - The 00–99 stamp marks are content-free random numbers, so warrants drift toward random-number recall (a filler-like "writ cites entry" device).
  - Concealment is about 20% of skill.
- *Revision:* derive stamps partly from state (e.g., parcel class × town tier plus a small random suffix), so warrants test tracking. Implement belief-aware opponent intercept/serve nodes.

**17 Palimpsest Nave.**
- *New:* a version DAG with three-way merges, attestation majorities over ancestry, honours that spend stacks, and heresy condemnation by predicate. This is the most original design in the batch.
- *Main risk:* a per-head lead table is a strong incremental note if heresies are rare. Rule load is heavy for LLM players.
- *Revision:* draw two heresies per Synod with an all-time share of 1/4. Cap live heads at 2.

**18 Codicil Drift.**
- *New:* non-firing inference on hidden standing triggers, a drift conveyor, and provenance claims.
- *Main risk:* the witness names are content-free chance tokens added only for filters. Codicil masks are a small current table. Entropy is ~7 kbit.
- *Revision:* replace the witness filter with a play-generated "carried-with" filter (the items sharing the same escort). Limit claims to one per probate.

**19 Balefire Moor.**
- *New:* fog of war where the scoring chronicle exists only where players chose to light fires. Verses are player-generated (chance share about 5%). The Might subject re-weights old verses when strengths are revealed later, and Holdfast depends on the cairn state at the moment of singing.
- *Main risks:* the token count is ~28k, and the position sampler is factorised and approximate.
- *Verdict:* ACCEPT. Set F≈22 and tune the subject draw toward Might, Kin and Holdfast during implementation.

**20 Backstairs Tattle.**
- *New:* slips are authored first and audited later against a neutral timeline, with a shift duel.
- *Main risk:* anchors are random, so slip EV is well approximated by guest×room presence aggregates. Only the shift decisions need exact recall. The timeline is pure chance drift (50%).
- *Revision:* draw each round's inquiry before that round's turns, so slips are chosen against exact old snapshots. Cut drift to 8 moves per turn.

**21 Frostheave Passes.**
- *New:* hidden roads proven by automatic haulage. Heave predicates join old traffic × weather × *current* owner, and a positional supply war makes every destroyed road matter.
- *Main risks:* the sampler (build-to-evidence assignment) and playout speed. A simulating note compresses traffic.
- *Revision:* set snow S=18 with terse haul lines. Draw Heaves every 7 weeks, tuned to 3–5 roads removed.

**22 Old Runs.**
- *New:* raids query connectivity of the *union* of a rival's old networks over a scent window, with backfill securing.
- *Main risk:* the particle filter degenerates under interlocking constraints, and MAP-trajectory notes are strong.
- *Revision:* reveal the row as well as the column on firm digs, to keep the filter healthy. Let scents also expose the raider's own old network, so defence needs own-history recall.

**23 Nunc Pro Tunc.**
- *New:* dated statute versions with retroactive declarations. Old lots change meaning after the fact, which defeats precomputed verdict tables.
- *Main risk:* no declarations in the final ~10 days collapses the record to a guilty-vector table. Chance is at 47%.
- *Revision:* allow declarations up to the last assize and add a final all-time commission. Use 4 lots per carrier.

**24 Ebbchart.**
- *New:* random past-snapshot and interval scoring of a shared tidal board.
- *Main risk:* tides are iid recall data. Interaction is thin. Hidden kinds have weak leverage, so (e) is at risk.
- *Revision:* make Far-epoch margins pay double. Shrink to 8 columns and a guard radius of 2 to force contact.

**25 Clovewharf.**
- *New:* a demand-law regime that persists across a match, so carried records carry real, exploitable knowledge. Settlement equations couple regime and rival-stock inference.
- *Main risk:* the regime may resolve within one game.
- *Verdict:* ACCEPT, with Fair and clamp tuning.

**26 Drover's Patter.**
- *New:* a hidden-limit Dealer gives mechanical winner's-curse evidence. Holdings-weighted price speculation adds bull/bear plans. It has the richest set of record-visible bidding habits.
- *Main risk:* inflation drift.
- *Verdict:* ACCEPT.

**27 Remnant Court.**
- *New:* split-sounding common-value auctions feeding a tempo-limited landing pipeline, plus lemons resold by informed sellers.
- *Main risk:* derelict selection is behavioural, and determinized opponents see every tile.
- *Revision:* price derelicts at 2 × all remaining tiles and announce the Hulk count, so the lemon lesson rests on hard facts.

**28 Flagfall Simul.**
- *New:* a walker chases sealed replies around a ring of cumulative per-table clocks, a fine meta-habit testbed.
- *Main risk:* the answerer sees the revealed card before committing, so hidden values barely affect choices and (e) may fail.
- *Revision:* compare the answerer's newly placed card with the opponent's hidden envelope at reveal (a blind answer).

**29 Quenchmark.**
- *New:* a one-reply-deep exposure turn on a heat-spill row with hidden thresholds.
- *Main risk:* forced quench turns.
- *Verdict:* ACCEPT. Clean, fast, and has a steep, visible skill curve.

**30 Heft & Vane.**
- *New:* a public Year parameter switches which plan pays, in a herding ecology with secret ownership.
- *Main risk:* ownership inference is soft, so it needs the behaviour sampler.
- *Verdict:* ACCEPT. This is the best conditional-strategy learning game.

**31 Peltwire.**
- *New:* a glut rule applied to hidden combined stock yields hard band constraints. Inventory self-harm and three Ledgers give distinct routes to victory.
- *Main risk:* only 60 decisions.
- *Verdict:* ACCEPT. Move to 3 actions per player per round if the Elo spread is short.

**32 Cullet Tender.**
- *New:* informed-consignor auctions, plan-dependent valuations, and melt sums giving hard aggregate constraints.
- *Main risk:* the consignor edge.
- *Verdict:* ACCEPT.

**33 Letterwind Exchange.**
- *New:* a sign-revealing tick toward hidden true values, and delayed news aimed at the rival's public book.
- *Main risk:* posting by v × position difference is visible to one-move greedy play, so (b) may fail.
- *Revision:* hide the market on posted envelopes until they open, and cap settlement-only posts (rounds 9–10) at one per player.

**34 Summit Charters.**
- *New:* tolls only on forced shortest routes, with hidden charters from identical decks.
- *Main risks:* the hidden hand may matter little, so (e) is at risk. The corner-gate opening could become solved.
- *Revision:* rotate among three fixed maps. Give each player a secret Concession reach that pays double, revealed at the end.

**35 Mummers' Charter.**
- *New:* partly secret drafted powers bending a touring majority game over hidden tastes. It has strong plan diversity.
- *Main risk:* charter balance.
- *Verdict:* ACCEPT.

**36 Haysel Fair.**
- *New:* the three card uses all feed a plurality weather vote that selects which hidden stakes pay. This gives the highest open-position density in the batch.
- *Main risk:* there is a family resemblance to Turning Point (hidden stakes plus a selector of which location scores).
- *Verdict:* ACCEPT, and say so in the paper.

## Rankings

### 1. Multi-track (memory-led)

Ranked order:
23 > 19 > 14 > 03 > 21 > 17 > 13 > 16 > 01 > 07 > 18 > 22 > 04 > 20 > 11 > 24 > 09 > 15 > 10 > 12.

**Recommended (8, one per core loop):**
1. **23 Nunc Pro Tunc** — can be filtered with plain IS-MCTS now.
2. **19 Balefire Moor** — plain IS-MCTS now.
3. **14 Glisten Glebe** — plain IS-MCTS, plus a survey-expectation evaluation.
4. **03 Fairprice Almanac** — plain IS-MCTS now.
5. **21 Frostheave Passes** — plain IS-MCTS now.
6. **17 Palimpsest Nave** — plain IS-MCTS now.
7. **13 Tally Gates** — plain IS-MCTS now.
8. **16 Bauta Post** — needs belief-aware opponent nodes.

**Caveat:** none has a load-1 HS pass I would bet on above about 55%. Run the HS test at load 1 on 23, 19 and 21 first, because their records are play-generated.

### 2. Learning and creativity

- **Learning:** 25 > 26 > 30 > 29 > 27 > 28. Implement 25, 26, 30 and 29.
- **Creativity:** 36 > 35 > 31 > 32 > 34 > 33. Implement 36, 35, 31 and 32.

### 3. Best per track, across all designs

| Track | Best designs |
|---|---|
| Memory | 23, 19, 14, 03, 21 |
| Creativity | 36, 35, 31, 32 |
| Learning | 26, 25, 30, 29 |

### 4. Market designs

Ranked order:
03 > 01 > 26 > 25 > 31 > 02 > 04 > 07 > 32 > 27 > 11 > 09 > 33 > 12 > 10 > 06 > 05 > 08.

**Mechanisms that worked.** Each produces hard constraints that search can see:
- hidden limit orders with non-fill pruning (01, 03);
- formula-ceiling exits and binding drop-outs used as strikes (02);
- a hidden-limit Dealer (26);
- glut bands over hidden aggregate stock (31, 25);
- sign-revealing ticks (33);
- melt sums (32).

**Mechanisms that collapsed:**
- *Symmetric ledger-lot and index auctions between two fully informed players.* These go to zero-profit common value (06, and 03's writ). That is fine as a memory probe but has no market depth.
- *Claim and dividend layers resolved by a per-held-item table* (02, 05).
- *Premium and flow markets whose edges are peeks or surveys* (06, 08). These are invisible to determinized search.
- *Bid leakage in 26 and 27.* This is soft evidence: useful for learning habits, useless for memory.

### 5. Likely filter failures

| id | filter | reason |
|---|---|---|
| 08 | HS | ~3.5 kbit; a coded ledger fits the note |
| 05 | HS | a per-held-wheel table suffices |
| 02 | HS | per-held-crate table |
| 06 | HS / reference | table-like voyages; survey value invisible |
| 15 | length | haul reveals push chance to about 70% |
| 09 | length | lift lines are mostly chance |
| 16 | reference | concealment is ~20% of skill, needs a belief-aware opponent |
| 14 | b | ring/fallow value beyond the search horizon |
| 33 | b | greedy posting by v × position difference |
| 28 | e | the answerer sees before committing |
| 34 | e | a 3-of-known-pool hand changes little |
| 24 | e | hidden kinds have weak leverage |
| 20 | HS | presence aggregates approximate slip EV |
| 22 | sampler | particle degeneracy |
| 11 | speed | FFBS over 59k states per stall |
| 17 | HS | the lead-table note is strong if heresies are rare |
| 10 | g | Assizes are low-weight, binary decisions |

## Patterns

**1. Bits are still mostly chance traffic.** About 14 of 24 memory designs reached their kbit by logging dense random streams (carts, caravans, tides, spores, drift, stamps, witnesses). Those streams have low value per bit. Readable logs cap load 1 near 10–12 kbit, so the 15 kbit target was met only by content-free tokens (16 marks, 18 witnesses) or by counting chance reveals as actions (15).

**2. The "draw a predicate, count the log" census is the new saturated family.** Designs 01, 03, 09, 13, 20, 24 and parts of 04, 07, 10 and 12 all use it. Its replacement for the batch-5 writ-on-entry is better (combinatorial), but it is vulnerable to histogram notes when the counted events are numerous and individually cheap.

**3. The strongest memory designs re-interpret *player-generated* facts later.** The examples are retroactive declarations (23), strength revelation re-weighting verses (19), and current ownership deciding old traffic (21, 09). Retroactivity beats size.

**4. Market designs were honest about zero-sum.** No negotiation was proposed. But markets whose memory lives in what players *hold* are table-like.

**5. Pass statistics against batch 5:**

| Track | Batch 6 (ACCEPT / REVISE / REJECT) | Batch 5 |
|---|---|---|
| Memory | 1 / 19 / 4 of 24 | 3 / 16 / 7 of 26 |
| Learning | 4 / 2 / 0 of 6 | 5 / 1 / 0 |
| Creativity | 4 / 2 / 0 of 6 | 2 / 2 / 0 |

Memory designs were fewer outright failures but also fewer clean passes. Creativity improved.

**Batch-7 prompt changes:**
- Require a *value-weighted* record estimate and an explicit best-note attack (what it keeps, what it loses, expected loss in points). The entropy estimate alone is not enough.
- Forbid content-free chance tokens (random marks, witness names).
- Count reveals of a dealt world as chance.
- Require at least 50% of the record to be player-generated.
- Require a retroactive mechanism: later state changes the meaning of old events.
- Consider running HS at load 2 if load 1 keeps failing structurally.

**Batch-7 family list:**
- *Add:* retroactive law and versioning, self-lit chronicles in fog, ownership-now re-pricing, identity lineage with meaningful fingerprints.
- *Retire:* census and predicate counts over chance traffic, per-held-item claim writs, surveys and peeks as the main edge.

```json
{"candidates": [
{"id":"cand6_01","name":"Chalkwipe","track":"multi","market":"yes","closest_known":"Brass/Age of Steam market ladders; Black Friday; Crossways Almanac (counts over old traffic)","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":9,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.42,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":4,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["HS","speed","market"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Reveal the echo quarter in round 1 so every round's steering uses exact recall. Cap self-counted units at 3 per player per quarter.","one_line":"Grain factors trade on shared ladders with hidden limit orders while quarterly settlement counts matching trades from a random old quarter."},
{"id":"cand6_02","name":"Ebbclock Assize","track":"multi","market":"yes","closest_known":"Dutch fish clocks; Fresh Fish; Kuhhandel; Spurious Hands","originality":4,"depth":4,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":3,"non_derivable_kbit_load1":5,"table_like":"yes","query_combinatorial":"partly","chance_log_share":0.25,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":4,"creativity_room":4,"learnability":4,"exploit_headroom":3,"tracks_served":2,"tracks_list":"creativity, learning","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["HS","h"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Fish factors buy crates on open clocks against formula-ceiling guild buyers, and purchases become claimable options at recorded drop-out strikes."},
{"id":"cand6_03","name":"Fairprice Almanac","track":"multi","market":"yes","closest_known":"Figgie; Stockpile; Crossways Almanac","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":9,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.47,"memory_decision_kinds":2,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":4,"creativity_room":3,"learnability":3,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["HS","sampler","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Drop the Mean statistic and keep Count/Highest/Lowest/Last. Shorten arrival lines so A=8 keeps chance at or below 50%.","one_line":"Factors keep hidden standing orders filled by a simulated Crier and bid for writs paying an index over a freshly drawn predicate on the whole trade log."},
{"id":"cand6_04","name":"Chandler's Slate","track":"multi","market":"yes","closest_known":"Figgie/market-making games; Quill & Docket; Chartwire","originality":3,"depth":4,"memory_long_range":3,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":7,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.43,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["g","HS","market"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Charge the holder 2 on a lapsed writ and force at least 1 unit traded on a match. Drop the landing dimension.","one_line":"Chandlers alternate owning a standing two-sided quote filled by boats priced off hidden tiles, and later writs enforce old quotes against today's cargo."},
{"id":"cand6_05","name":"Cellarage","track":"multi","market":"yes","closest_known":"Vinhos/Viticulture; Reprise Cellar; Canker & Comb","originality":3,"depth":3,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":2,"non_derivable_kbit_load1":4,"table_like":"yes","query_combinatorial":"partly","chance_log_share":0.5,"memory_decision_kinds":4,"late_reference":"partly","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":3,"creativity_room":4,"learnability":4,"exploit_headroom":3,"tracks_served":2,"tracks_list":"creativity, learning","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["HS","sampler","length"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REJECT","revision":"","one_line":"Affineurs age hidden-grade cheeses in a cave of drifting hidden humours and sell into shared price tracks while orders query old shelf histories."},
{"id":"cand6_06","name":"Overdue Book","track":"multi","market":"yes","closest_known":"Stockpile; Modern Art; Merchants & Marauders","originality":4,"depth":3,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":3,"non_derivable_kbit_load1":5,"table_like":"yes","query_combinatorial":"partly","chance_log_share":0.41,"memory_decision_kinds":3,"late_reference":"partly","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":3,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":2,"tracks_list":"creativity, learning","info_value_visible_to_search":"partly","implementable":2,"risk_flags":["HS","reference","speed"],"reference_player":"is-mcts+info-aware","needs_better_reference":"yes","verdict":"REJECT","revision":"","one_line":"Underwriters write lines on voyages with hidden hulls and reefs, trade overdue risk, and bid for rulings over the raw ledger."},
{"id":"cand6_07","name":"Saltwake","track":"multi","market":"yes","closest_known":"Brass market tracks; propagator market-impact models; Quill & Docket","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":7,"table_like":"yes","query_combinatorial":"partly","chance_log_share":0.35,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["HS","a","speed"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Add Levy variants paying the max, min or mean price of T over a drawn span. Replace Tithes with them.","one_line":"Salt factors trade on a ring of towns where every unit leaves spreading waves and delayed echoes, and Crown Levies pay old prices."},
{"id":"cand6_08","name":"Petrichor Bourse","track":"multi","market":"yes","closest_known":"Black Friday; Stockpile; Monsoon Forwards","originality":3,"depth":3,"memory_long_range":2,"summary_resistance":2,"summary_resistance_load3":3,"non_derivable_kbit_load1":3,"table_like":"yes","query_combinatorial":"partly","chance_log_share":0.26,"memory_decision_kinds":4,"late_reference":"partly","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":2,"tracks_list":"creativity, learning","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["HS","reference","b"],"reference_player":"is-mcts+info-aware","needs_better_reference":"yes","verdict":"REJECT","revision":"","one_line":"Speculators trade futures on gauge readings of flippable hidden tile cells, with riders re-scoring the receipt archive."},
{"id":"cand6_09","name":"Wildcat Assize","track":"multi","market":"yes","closest_known":"Crude: The Oil Game; Minesweeper; Stainwater","originality":4,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":7,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.6,"memory_decision_kinds":2,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":3,"creativity_room":3,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["length","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Print one terse lift line per well per season, with totals split only by kind. Draw writ windows of at least 8 seasons.","one_line":"Wildcatters auction leases on a hidden oil field whose lifts are evidence, and writs hand old barrels to whoever holds each plot now."},
{"id":"cand6_10","name":"Escapement Rolls","track":"multi","market":"yes","closest_known":"Innovation; Brass; Moot Roll; Harberger-tax markets","originality":4,"depth":4,"memory_long_range":3,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":7,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.39,"memory_decision_kinds":2,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"creativity, memory","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["g","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Make hearings graded (margin times 3 crowns plus a patent). Widen w to 6 and hold Assizes every 2 rounds.","one_line":"Clockmakers register citing patents with royalties up the tree and Harberger buyouts, and Assizes re-try slices of trading history."},
{"id":"cand6_11","name":"Abacus Serai","track":"multi","market":"yes","closest_known":"Bazaar (Sackson); Harbour Cant; Moot Roll","originality":4,"depth":4,"memory_long_range":3,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":8,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.47,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["speed","sampler","e"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Let only the named stall onward answer a cry. Shrink rates to 1-6 so each stall's belief has 7,776 states.","one_line":"Traders barter at stalls with hidden drifting rates, and Reckonings re-judge old fills and refusals at today's rates."},
{"id":"cand6_12","name":"Paddock Bourse","track":"multi","market":"yes","closest_known":"Horse Fever; Long Shot; Stewards' Reel","originality":3,"depth":3,"memory_long_range":3,"summary_resistance":2,"summary_resistance_load3":3,"non_derivable_kbit_load1":6,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.4,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":3,"creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["HS","g"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Make Cups about 40% of scoring. Weight clause templates 1, 2, 5 and 7 to 70% of draws.","one_line":"Speculators trade scarce shares in horses whose hidden attributes emerge from noisy scores, with Cups qualified by clauses over the whole record."},
{"id":"cand6_13","name":"Tally Gates","track":"multi","market":"no","closest_known":"Sheriff of Nottingham; Wits & Wagers; Writ & Tithe","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":8,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.48,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["HS","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Cut to 3 richer caravans per round in terse codes so chance stays at or below 40%. Raise census stakes to about 40% of the margin.","one_line":"Trading houses move sealed crates through assaying gates amid guild traffic while random censuses ask closest-claim counts over the passage log."},
{"id":"cand6_14","name":"Glisten Glebe","track":"multi","market":"no","closest_known":"Go/Dots and Boxes; Letters from Whitechapel; Belated Salon","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":10,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.44,"memory_decision_kinds":2,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["b","a","speed","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Ship a survey-expectation evaluation with the reference player. Use 4 spores per round with values 1-5.","one_line":"Snail-keepers lay drying trails with a hidden Night snail, and surveys score ownership, enclosures and sealed spores inside a drawn past epoch."},
{"id":"cand6_15","name":"Type Locality","track":"multi","market":"no","closest_known":"Fauna; Brackwater Almanac; Wingspan","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":9,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.7,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":2,"market_dynamics":"n/a","creativity_room":3,"learnability":4,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["length","HS","learn"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Set H=5 with compact attribute codes. Shift Call clauses toward play-generated facts (pins, positions, publication timing).","one_line":"Naturalists sweep niches of a persistent hidden island, race holotypes, and face Calls that recount the whole collecting record."},
{"id":"cand6_16","name":"Bauta Post","track":"multi","market":"no","closest_known":"Mr. Jack; Inkognito; Vizard Ball; Barker's Quarry","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":4,"summary_resistance_load3":5,"non_derivable_kbit_load1":13,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.2,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"partly","length_feasible":4,"market_dynamics":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"partly","implementable":3,"risk_flags":["reference","sampler"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"REVISE","revision":"Derive stamps partly from state (parcel class times town tier plus a small random suffix) so warrants test tracking rather than random-number recall. Implement belief-aware opponent intercept and serve nodes.","one_line":"Players run rings of masked couriers who secretly swap masks while random stamps and excerpts let rivals link anonymous sightings to intercept and serve warrants."},
{"id":"cand6_17","name":"Palimpsest Nave","track":"multi","market":"no","closest_known":"El Grande; Taluva; Belated Salon; Tell Season","originality":5,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":10,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.45,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["HS","speed","learn"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Draw two heresies per Synod with an all-time share of 1/4. Cap live heads at 2.","one_line":"Scriveners fork and merge versions of a cathedral blueprint, and Synods award cells by surviving attestations in the consecrated version's ancestry."},
{"id":"cand6_18","name":"Codicil Drift","track":"multi","market":"no","closest_known":"Hearthstone secrets; Catchnet; Writ & Tithe","originality":4,"depth":3,"memory_long_range":3,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":6,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.23,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["HS","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Replace the witness filter with a play-generated carried-with filter. Limit claims to one per probate.","one_line":"Executors ferry drifting heirlooms around a ring under hidden seizing codicils, while probate writs over provenance let them claim items from each other's estate."},
{"id":"cand6_19","name":"Balefire Moor","track":"multi","market":"no","closest_known":"Stratego; Kriegspiel; Hagmoss","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":10,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.05,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":4,"tracks_list":"memory, creativity, learning","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["sampler","length","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"War-hosts cross a fogbound moor, and each beacon they kindle writes verses that chance-drawn ballads later tally over arbitrary slices of the chronicle."},
{"id":"cand6_20","name":"Backstairs Tattle","track":"multi","market":"no","closest_known":"Mr. Jack; Clue; Crossways Almanac","originality":3,"depth":3,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":9,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.5,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["HS","length","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Draw each round's inquiry before that round's turns so slips are chosen against exact old snapshots. Cut drift to 8 moves per turn.","one_line":"Footmen slip hidden presence claims into rooms of a drifting house party, judged later against a random old window of the timeline."},
{"id":"cand6_21","name":"Frostheave Passes","track":"multi","market":"no","closest_known":"Empire Builder; wargame supply tracing; Firn Line","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":7,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.27,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":4,"tracks_list":"memory, creativity, learning","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["sampler","speed","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Set snow S=18 with terse haul lines. Draw Heaves every 7 weeks, tuned to remove 3-5 roads.","one_line":"Quartermasters build open and hidden supply roads exposed by automatic mule traffic, and Heave cards destroy roads whose past traffic matches."},
{"id":"cand6_22","name":"Old Runs","track":"multi","market":"no","closest_known":"Saboteur; Minesweeper; Hagmoss","originality":4,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":7,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.44,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":3,"market_dynamics":"n/a","creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"memory, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["sampler","HS"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Reveal the row as well as the column on firm digs to keep the particle filter alive. Let scents also expose the raider's own old network.","one_line":"Mole colonies dig hidden runs and raid worms through the union of the rival's networks over a randomly scented past window."},
{"id":"cand6_23","name":"Nunc Pro Tunc","track":"multi","market":"no","closest_known":"Nomic; Republic of Rome; Moot Roll","originality":5,"depth":4,"memory_long_range":4,"summary_resistance":3,"summary_resistance_load3":4,"non_derivable_kbit_load1":11,"table_like":"no","query_combinatorial":"yes","chance_log_share":0.47,"memory_decision_kinds":4,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":4,"tracks_list":"memory, creativity, learning","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["HS","length","learn"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Allow declarations up to the last assize and add a final all-time commission. Use 4 lots per carrier.","one_line":"Magistrate-merchants enact, seal and retroactively rewrite dated statute versions, and assizes judge old lots by the law in force on their own day."},
{"id":"cand6_24","name":"Ebbchart","track":"multi","market":"no","closest_known":"Cartographers; El Grande; Belated Salon","originality":3,"depth":3,"memory_long_range":3,"summary_resistance":3,"summary_resistance_load3":3,"non_derivable_kbit_load1":8,"table_like":"no","query_combinatorial":"partly","chance_log_share":0.44,"memory_decision_kinds":3,"late_reference":"yes","memory_under_uniform_policy":"yes","length_feasible":4,"market_dynamics":"n/a","creativity_room":3,"learnability":3,"exploit_headroom":4,"tracks_served":3,"tracks_list":"memory, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["e","HS","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Pay Far-epoch chart margins double. Shrink to 8 columns with a guard radius of 2 to force contact.","one_line":"Surveyors plant hidden-kind stakes on a tidal flat, and Charts score a random past turn or interval under a drawn rule."},
{"id":"cand6_25","name":"Clovewharf","track":"learning","market":"yes","closest_known":"Stockpile; Brackwater Almanac; Black Friday","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":4,"creativity_room":3,"learnability":5,"exploit_headroom":4,"tracks_served":4,"tracks_list":"learning, creativity","info_value_visible_to_search":"yes","implementable":3,"risk_flags":["learn","sampler"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Spice factors auction lots and secretly consign into a market whose hidden demand law stays fixed across a match."},
{"id":"cand6_26","name":"Drover's Patter","track":"learning","market":"yes","closest_known":"Medici; Modern Art","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":4,"creativity_room":3,"learnability":4,"exploit_headroom":5,"tracks_served":3,"tracks_list":"learning, creativity","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["market","b"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Drovers bid openly for cattle against a Dealer whose hidden limit is set by grade, with every sale moving holdings-weighted breed prices."},
{"id":"cand6_27","name":"Remnant Court","track":"learning","market":"yes","closest_known":"Modern Art; Ra; Akerlof lemons games","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":3,"creativity_room":3,"learnability":4,"exploit_headroom":4,"tracks_served":3,"tracks_list":"learning, creativity","info_value_visible_to_search":"partly","implementable":4,"risk_flags":["reference","d"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"REVISE","revision":"Price derelicts at 2 times all remaining tiles and announce their Hulk count, so the lemon lesson rests on hard facts.","one_line":"Salvors bid on wrecks each has partly sounded, land cargo on a tight budget, and face informed resale of Hulk-laden remnants."},
{"id":"cand6_28","name":"Flagfall Simul","track":"learning","market":"no","closest_known":"Battle Line; Schotten Totten; Hanamikoji","originality":4,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":3,"learnability":4,"exploit_headroom":5,"tracks_served":3,"tracks_list":"learning, creativity","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["e","d"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"REVISE","revision":"Compare the answerer's newly placed card against the opponent's hidden envelope at reveal, so answers are committed blind.","one_line":"Two masters walk a ring of chess tables answering sealed replies against cumulative per-table clocks."},
{"id":"cand6_29","name":"Quenchmark","track":"learning","market":"no","closest_known":"Blackjack; Hock & Thaw; Bellpit Firing","originality":4,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":3,"learnability":4,"exploit_headroom":3,"tracks_served":3,"tracks_list":"learning, creativity","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["d","c"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Apprentices heat secretly targeted ingots in a shared row where bellows spill heat onto neighbours, quenching at exact heat or cracking rivals."},
{"id":"cand6_30","name":"Heft & Vane","track":"learning","market":"no","closest_known":"Heimlich & Co.; Shear Panic","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":4,"learnability":5,"exploit_headroom":5,"tracks_served":4,"tracks_list":"learning, creativity","info_value_visible_to_search":"partly","implementable":4,"risk_flags":["reference","c"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Shepherds herd a shared flock of secretly owned sheep through a weather ecology whose public Year card decides which plan pays."},
{"id":"cand6_31","name":"Peltwire","track":"creativity","market":"yes","closest_known":"Brass; Arkwright; Stock Ticker","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":4,"creativity_room":4,"learnability":3,"exploit_headroom":3,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["f","market"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Fur factors trade, build spurs or hold secret notes on one price moved by a glut rule over their hidden combined stock."},
{"id":"cand6_32","name":"Cullet Tender","track":"creativity","market":"yes","closest_known":"Stockpile; Modern Art; Biblios","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":3,"creativity_room":4,"learnability":4,"exploit_headroom":3,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["c","market"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"ACCEPT","revision":"","one_line":"Glasshouses auction their own graded lots, then keep them for secret commissions or sell into a Tender moved by purchases and melt-sum firings."},
{"id":"cand6_33","name":"Letterwind Exchange","track":"creativity","market":"yes","closest_known":"Stockpile; Wall Street-style games; Ferryman's Assay","originality":3,"depth":3,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":3,"creativity_room":3,"learnability":4,"exploit_headroom":3,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["b","d"],"reference_player":"is-mcts","needs_better_reference":"no","verdict":"REVISE","revision":"Hide the market on posted envelopes until they open. Allow each player at most one settlement-only post in rounds 9-10.","one_line":"Merchant banks trade four markets pulled by sign-revealing ticks toward hidden values while posting secret letters aimed at the rival's positions."},
{"id":"cand6_34","name":"Summit Charters","track":"creativity","market":"no","closest_known":"Ticket to Ride; Age of Steam; Brass canal era","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":4,"learnability":4,"exploit_headroom":4,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["e","d"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"REVISE","revision":"Rotate among three fixed maps. Give each player a secret double-paying Concession reach revealed at the end.","one_line":"Canal companies dig reaches on a shared ridge and cash hidden charters along forced shortest routes that pay tolls to reach owners."},
{"id":"cand6_35","name":"Mummers' Charter","track":"creativity","market":"no","closest_known":"Small World; El Grande; Cosmic Encounter","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":5,"learnability":4,"exploit_headroom":4,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":4,"risk_flags":["c","d"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Touring troupes with partly secret drafted guild charters perform for gates and patronage in towns of hidden taste."},
{"id":"cand6_36","name":"Haysel Fair","track":"creativity","market":"no","closest_known":"Twilight Struggle multi-use cards; El Grande; Turning Point","originality":3,"depth":4,"memory_long_range":"n/a","summary_resistance":"n/a","summary_resistance_load3":"n/a","non_derivable_kbit_load1":"n/a","table_like":"n/a","query_combinatorial":"n/a","chance_log_share":"n/a","memory_decision_kinds":"n/a","late_reference":"n/a","memory_under_uniform_policy":"n/a","length_feasible":"n/a","market_dynamics":"n/a","creativity_room":5,"learnability":4,"exploit_headroom":3,"tracks_served":3,"tracks_list":"creativity, learning","info_value_visible_to_search":"yes","implementable":5,"risk_flags":["e","c"],"reference_player":"is-mcts+behaviour-sampler","needs_better_reference":"yes","verdict":"ACCEPT","revision":"","one_line":"Each almanac card drives a wagon, becomes a hidden booth stake, or files a secret forecast, and the cards themselves vote the daily weather that decides which booths pay."}
],
"multi_ranked":["cand6_23","cand6_19","cand6_14","cand6_03","cand6_21","cand6_17","cand6_13","cand6_16","cand6_01","cand6_07","cand6_18","cand6_22","cand6_04","cand6_20","cand6_11","cand6_24","cand6_09","cand6_15","cand6_10","cand6_12"],
"multi_recommended":["cand6_23","cand6_19","cand6_14","cand6_03","cand6_21","cand6_17","cand6_13","cand6_16"],
"learning_ranked":["cand6_25","cand6_26","cand6_30","cand6_29","cand6_27","cand6_28"],
"creativity_ranked":["cand6_36","cand6_35","cand6_31","cand6_32","cand6_34","cand6_33"],
"other_recommended":["cand6_25","cand6_26","cand6_30","cand6_29","cand6_36","cand6_35","cand6_31","cand6_32"],
"best_for_memory":["cand6_23","cand6_19","cand6_14","cand6_03","cand6_21"],
"best_for_creativity":["cand6_36","cand6_35","cand6_31","cand6_32"],
"best_for_learning":["cand6_26","cand6_25","cand6_30","cand6_29"],
"market_ranked":["cand6_03","cand6_01","cand6_26","cand6_25","cand6_31","cand6_02","cand6_04","cand6_07","cand6_32","cand6_27","cand6_11","cand6_09","cand6_33","cand6_12","cand6_10","cand6_06","cand6_05","cand6_08"],
"likely_filter_failures":[
{"id":"cand6_08","filter":"HS","reason":"about 3.5 kbit; a coded receipt ledger fits the note"},
{"id":"cand6_05","filter":"HS","reason":"a per-held-wheel table suffices"},
{"id":"cand6_02","filter":"HS","reason":"a per-held-crate table answers writs and claims"},
{"id":"cand6_06","filter":"HS","reason":"table-like voyages; survey value invisible to search"},
{"id":"cand6_15","filter":"length","reason":"haul reveals push chance share to about 70%"},
{"id":"cand6_09","filter":"length","reason":"lift lines are mostly chance-generated"},
{"id":"cand6_16","filter":"reference","reason":"concealment is about 20% of skill and needs a belief-aware opponent"},
{"id":"cand6_14","filter":"b","reason":"ring and fallow value lie beyond the search horizon without an evaluation"},
{"id":"cand6_33","filter":"b","reason":"greedy posting by v times position difference is near-optimal"},
{"id":"cand6_28","filter":"e","reason":"the answerer sees before committing, so hidden values rarely change choices"},
{"id":"cand6_34","filter":"e","reason":"a 3-of-known-pool hidden hand has little leverage"},
{"id":"cand6_24","filter":"e","reason":"hidden stake kinds have weak leverage on outcomes"},
{"id":"cand6_20","filter":"HS","reason":"presence aggregates approximate slip EV"},
{"id":"cand6_22","filter":"sampler","reason":"particle degeneracy under interlocking constraints"},
{"id":"cand6_11","filter":"speed","reason":"FFBS over 59k states per stall with seal recomputation"},
{"id":"cand6_17","filter":"HS","reason":"an incremental lead-table note is strong if heresies are rare"},
{"id":"cand6_10","filter":"g","reason":"Assizes are binary and low-weight next to pricing income"}],
"patterns":"Most memory designs reached their bit counts with dense chance traffic whose individual facts carry little value, so value-weighted notes (histograms, per-held-item tables, MAP trajectories) recover most decision value. Readable logs cap load 1 near 10-12 kbit, and the 15 kbit target was met only by content-free tokens (random stamp marks, witness names) or by counting chance reveals as actions. The 'draw a predicate, count the log' census replaced batch 5's per-entry writ and is now saturated. The best designs (23, 19, 21) re-interpret player-generated facts after the fact. Markets were honest about zero-sum: no negotiation and good hard-constraint mechanisms (hidden limit orders with non-fills, formula-ceiling exits, a hidden-limit Dealer, glut bands, sign ticks). Markets whose memory lives in held items collapse to tables, and symmetric ledger-lot auctions go to zero-profit common value. Pass statistics: memory 1 ACCEPT / 19 REVISE / 4 REJECT of 24 (batch 5: 3/16/7 of 26); learning 4/2/0 (5/1/0); creativity 4/2/0 (2/2/0).",
"batch7_recommendations":"Require a value-weighted record estimate plus an explicit best-note attack (what the note keeps, what it loses, expected points lost). Count reveals of a dealt world as chance. Forbid content-free chance tokens. Require at least 50% of the record to be player-generated and at least one retroactive mechanism that changes the meaning of old events. Consider running HS at load 2 if load 1 remains structurally out of reach. Families to add: retroactive law and versioning, self-lit chronicles under fog, ownership-now re-pricing of old production or traffic, identity lineage with state-derived fingerprints. Families to retire: census and predicate counts over chance traffic, claim writs over currently held items, surveys and peeks as the main edge, and symmetric auctions on ledger quantities."}
```
