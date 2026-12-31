# Leat Assize

## Pitch (2 sentences)
Two millers share eight hidden irrigation leats. Each turn a miller secretly digs a leat (a little water and a lot of licence) or draws from one (much water and a debit). The bailiff's gauges report only noisy changes in pairs of leats, and sealed noise slips from random old seasons are later unsealed. Petitions win or lose on whether you can reconstruct the opponent's lifetime ledger at one leat.

## Components
- **Leats A–H.** They form a ring, A–B–C–D–E–F–G–H–A. A–D are the north bank and E–H the south bank. Each leat holds a hidden integer amount of water.
- **Twelve gauges**, each watching a pair of leats:
  - ring pairs AB, BC, CD, DE, EF, FG, GH, HA;
  - cross pairs AE, BF, CG, DH.
  - The pairs form a Möbius ladder, which is non-bipartite, so pair sums determine individual leats.
- **Noise slips.** Values −2, −1, 0, +1, +2 with weights 1, 2, 3, 2, 1 out of 9.
- **Private licence books.** Each player has one balance per leat, plus a private harvest store.

## Rules
**Setup.**
- Every leat starts with 3 water.
- All balances start at 0, and harvests start at 0.
- The game lasts N seasons. N is 8, 32, 64 or 128 at load 0, 1, 2 or 3.
- Player 1 starts season 1. The start player alternates each season.

**Season.** A season has twelve turns, alternating between players and beginning with the start player. Each turn has three steps.

1. **Rain (chance, uniform leat).** That leat gains 2 water, and each player's balance there gains 1. Rain is public.
2. **Act.** The acting player secretly chooses a leat and one of three actions:
   - **Dig:** the leat gains 1 water; your balance there gains 3.
   - **Draw:** request 2.
   - **Gorge:** request 4.
   - For Draw or Gorge, you receive min(request, water in the leat). The leat loses that water, your harvest gains it, and your balance there loses it. Balances may go negative.
   - The actor privately learns the amount received. The opponent learns only the bank (north or south).
3. **Gauges.** Each gauge publicly reports the change in its pair's total water during this turn (rain included) plus its own noise slip. The slips stay sealed.

**Assize.** At the end of each season, in this order:

1. **Roll.** For each player, the number of Digs and the total water received this season are announced.
2. **Unsealing.** The start player, then the other player, names a gauge. Chance picks, uniformly, a completed season whose slips for that gauge are still sealed. Those 12 slips are published. If no sealed season remains for that gauge, nothing happens.
3. **Petitions.** The start player, then the other player, either names a leat or passes.
   - If the opponent's balance at that leat is negative, with deficit d: the opponent loses 2d harvest and their balance there becomes 0. The result is announced as "upheld, deficit d".
   - Otherwise the petitioner loses 3 harvest, and the result is announced as "denied".
   - At the final assize each player has three petitions, alternating.

**End and scoring.** The game ends after assize N, a fixed bound of 12N turns plus N assizes. The higher harvest wins. Ties go to Player 2 (komi 0.5).

**Observations.** Every event above is logged as one line, for example:
- "S9T5: P2 worked the south bank."
- "S9T5 gauges AB+1 BC−2 … DH0."
- "Assize 9: gauge CG, season 4 slips: 0 +1 −2 …"
- "Assize 9: P1 petitions F — upheld, deficit 3."

**The position shows:** season, turn, mover, your harvest, your eight balances, the most recent gauge line (the gauges currently show it), and your petitions left.

**The position does NOT show:**
- leat water levels;
- the opponent's balances, harvest, digs or actions;
- any earlier gauge line;
- rain history;
- unsealed slips;
- rolls;
- petition history;
- your own past actions, including your dig counts per leat.

## Load parameter
Only N changes. A longer game means more opponent digs feeding the lifetime ledgers, more unsealable seasons further back, and more upheld deficits that persist in the ledger identity (see below). The rules are the same at every load.

**Tokens per turn (own log):**

| Line | Tokens |
|---|---|
| Bank line | ~10 |
| Rain line | ~9 |
| Gauge line (12 signed values) | ~50 |
| Private result line (own turns only) | ~12 × ½ = 6 |
| **Total per turn** | **≈75** |

**Tokens per assize:**

| Line | Tokens |
|---|---|
| Roll | ~25 |
| Two unsealing lines | ~80 |
| Two petition lines | ~30 |
| **Total per assize** | **≈135** |

**Per season:** 12 × 75 + 135 ≈ 1,035 tokens over 16 decisions (12 actions, 2 unseals, 2 petitions). That is about 65 tokens per decision.

| Load | N | Decisions | History at last decision |
|---|---|---|---|
| 0 | 8 | 8×16+4 ≈ 132 | ≈ 8.3k |
| 1 | 32 | 516 | ≈ 33k |
| 2 | 64 | 1,028 | ≈ 66k |
| 3 | 128 | 2,052 | ≈ 132k |

## Hidden information and chance
**Private to each player:**
- own actions (leat and type);
- amounts received, so a shortfall reveals that the leat hit exactly 0 at that moment;
- own balances and harvest.

**Hidden from both players:**
- water levels;
- sealed slips.

**Chance controls:**
- rain location, which grants rights symmetrically;
- slip noise, which affects knowledge;
- which old season gets unsealed, which affects knowledge.

No chance event transfers points between players. Points come only from choices: draws, digs, petitions.

## Why it is strategically deep
**Ledger identity.** Since water and rights move together except for Dig's +2 extra rights and the petition resets, the opponent's balance at leat c is:

B_opp(c) = L(c) − 3 − B_own(c) + 2·(D_own(c) + D_opp(c)) + U_own(c) + U_opp(c)

- L(c) is the current level.
- D(c) counts digs at c.
- U(c) sums upheld deficits at c.

A strong player therefore needs three things:
- the current level, which can only be inferred;
- every dig ever made at c by both players, where opponent digs show only as faint +1 flows;
- every upheld deficit at c.

**Plans:**
- **Licensed gorger:** dig about twice a season and gorge legally. Legal yield is about 16 per season, against 12 for plain draws.
- **Borrower:** gorge where water is, run deficits, and dig to repay just before you expect petitions.
- **Drainer:** strip water from leats where the opponent holds credit, which makes their licence worthless and creates dryness anchors for you.
- **Prosecutor:** spend petitions and unseal choices to extract fines.

**Tensions:**
- Digging scores 0 now, and its +1 water may feed the opponent.
- Gorging scores now but may fall short, and it creates debt that never lapses.
- A false petition costs 3, while an upheld one can cost the opponent 2d, which is often 6–20.
- Water is scarce: about 28 per season supply against about 32 of legal demand, so rights without water are common and honesty has a price.

**Reading the opponent:**
- Their bank choices relative to recent rain show where they claim rights.
- Their unseal choices reveal which leats they suspect you at.
- Their petitions expose their estimate of your ledger, which tells you whether to repay or keep borrowing.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Gauge lines of opponent turns, especially the faint +1 pattern of digs | every opponent turn | every later petition at that leat, up to the final assize (load 1: up to ~30k tokens later) | each misplaced dig puts B_opp off by 3, causing denied petitions (−3) or missed deficits (2d) |
| Gauge lines of *all* turns of season s | season s | when chance unseals a gauge for season s; mean lag is half the game (~16k tokens at load 1, ~64k at load 3) | without the old readings the unsealed slips are useless; with them they turn soft dig guesses into certainties |
| Rolls (dig count and received total per season) | each assize | constrain which turns were digs; summed totals give the opponent's harvest, which decides endgame risk | wrong classification of dig/draw turns; wrong final-assize aggression |
| Upheld deficits per leat (U terms) and denials (B ≥ 0 at that time) | assizes | forever, in the identity | systematic bias at that leat |
| Your own digs per leat (D_own), not shown | own turns | forever | bias of 2 per dig |
| Your shortfalls (L = 0 at time t) | own turns | anchor L(c), which is re-propagated through every later inferred action | level drift; wrong gorge choices; wrong B_opp |
| Order of events within seasons | throughout | shortfalls depend on level at that moment, so re-assigning one dig changes later received amounts | inconsistent reconstructions |

A player who keeps only the last ~8k tokens sees about the last 7–8 seasons. At load 1 that player misses about 75% of opponent digs and every older anchor.

## Why it is hard to summarise
**The core decision quantity is a small table.** Per leat it holds L, D_opp, D_own and U. A note can hold that table, and I am not claiming otherwise. **What the note cannot hold is the evidence behind D_opp and L.**

**Best ~1,500-token note:**
- per-leat posteriors (mean and sd) for L and D_opp, about 150 tokens;
- exact D_own, U and denials, about 100 tokens;
- the opponent's harvest, about 10 tokens;
- the opponent's petition and unseal tendencies, about 100 tokens;
- room for about 30 unresolved dig turns, each with its candidate leats and the gauge values that discriminate them, about 1,100 tokens.

**What it loses:**
1. **Unknown relevance.** Any of the ~384 turns (load 1) may later be unsealed, chosen by chance after the fact. Exploiting an unseal requires that season's raw readings: exact flow = reading − slip.
   - Storing all 12-value lines for opponent dig turns alone needs about 2,500 tokens at load 1 and about 10,000 at load 3.
   - Draw turns also matter, because a gorge at a nearly dry leat looks like a dig.
2. **Joint state.** Each season's k digs are distributed over leats with correlated uncertainty. Marginals per leat cannot propagate an anchor ("deficit 4 at C") into "so that 50/50 dig in season 6 was at D, not C".
3. **Order.** Re-assigning one old action changes later levels, shortfalls and received amounts. Only a replayable history can do this consistently.

**Memory-aid table.** A table of remembered facts would list rains per leat, rolls, petition outcomes, unsealed slips, own digs and own shortfalls. It recovers the public aggregates exactly. It does not recover the 12-value gauge lines, and a table holding those *is* the history.

**Honest estimate:** a skilled note keeps perhaps half of the full-memory edge at load 1, and much less at loads 2–3, where unresolved uncertainty compounds and unseal lags grow.

## Seat balance
**Sources of seat advantage:**
- first access to fresh rain each season;
- order of unsealing and petitions;
- the final turn being the last chance to poach unrepaid.

**Neutralisers:**
- The start player alternates every season, and N is even, so each player starts N/2 seasons.
- Assize order follows the season's start player.
- The final assize gives three petitions each, so a last-turn poach is exposed to heavy scrutiny.

**Komi.** Komi is 0.5 for Player 2, purely as a tie-break: integer harvests tie in roughly 3% of games. If testing shows an edge, swap the final-assize petition order rather than enlarging komi.

## Why simple play loses
- **Greedy (maximise water now).**
  - It gorges the fullest leat and never digs, taking about 18 per season against 12 of rights.
  - Its deficits grow about 6 per season and never lapse.
  - A competent prosecutor hits the deepest leat every assize, with fines of 2d, plus three petitions at the end.
  - Expected net is about 6–9 per season, against about 15 for licensed play.
- **Random.** It pays 3 for most petitions and wastes about a third of its turns on random digs.
- **First-legal (Dig A every turn).** It harvests 0.

Search matters because every gain trades against long-tail fine risk, repayment timing, and inference of a 16-variable ledger.

## Closest existing games and how this differs
**Sheriff of Nottingham** (smuggling and inspection):
- It has per-turn declarations, bribery and immediate bag checks.
- Here there are no declarations. Inspection targets a *lifetime per-leat balance*, and the evidence is noisy aggregate flows plus delayed exact slips.

**The Resistance** (individuals inferred from anonymous aggregate outcomes):
- That is team voting.
- Here there are two players, a quantitative water economy, and continuous accumulation.

**Commons simulations** (Fishbanks) and **inspection games** (Avenhaus):
- These supply the economics.
- Neither has hidden deposits, pair gauges, or a sealed-noise audit.

No bidding, bluff-calling or forced reveals are involved.

## Determinization sampler
**Unknowns from player P's view:**
- each opponent turn's leat (4 candidates in the known bank) and type, at most 12 hypotheses;
- everything else follows deterministically: levels, received amounts, and slips (slip = reading − flow).

**Hard constraints:**
- every implied slip lies in [−2, 2];
- unsealed slips match exactly;
- roll counts and received totals match;
- petition outcomes match (exact deficit, or ≥0);
- P's own received amounts match the particle's levels.

**Procedure:**
1. **Persistent particles.** Maintain 32 particles online.
2. **Each new opponent turn.** Extend each particle by sampling the turn ∝ the product of 12 slip probabilities, given that particle's levels.
3. **At each assize, roll constraints.** Enforce the season's dig count and received total by re-sampling the season's 6 opponent turns sequentially. Each step uses a lookahead DP over (remaining turns, digs left, water left), which makes the sum constraints exact.
4. **Rejuvenation.** Run block-Gibbs sweeps: pairs of same-season turns are resampled jointly, preserving the sums, with full conditionals checked against petition and shortfall constraints via cached per-leat prefix sums.
5. **Determinization.** Pick a particle and apply about 100 Gibbs updates.

**Cost and accuracy.** Cost is about 5–10 ms. The method is near-exact: MCMC with an exactly-initialised online chain, and no whole-game rejection.

**Forgetful sampler compatibility.** Forgotten lines simply drop their likelihood terms or constraints. Forgotten rain or slips are redrawn from their explicit chance distributions and replayed. All chance is explicit:
- rain: 8 outcomes;
- slip pairs: 25 outcomes for 2 gauges, 6 nodes per turn;
- unseal season: a block (≤8, weighted by size) then a season within the block (≤16), giving an exactly uniform choice.

## Size estimate

| Item | Value |
|---|---|
| Decisions per game | 132 / 516 / 1,028 / 2,052 at load 0 / 1 / 2 / 3 |
| Turn action options | 24 (8 leats × 3) |
| Unseal options | 12 |
| Petition options | 9 |
| Distinct action ids | 45 |
| Events per turn | 3–4 lines |
| Events per assize | 5 lines |
| Tokens per decision | ≈65 |
| Nodes per load-1 playout | ≈3,300 (384 turns × 8 nodes + assizes) |
| Load-1 playout time | ≈15–25 ms in flat-array Python |

## Risks
1. **Honest equilibrium.** If detection is too easy, both players stop poaching, petitions become passes, and memory stops mattering. If detection is too hard, petitions become coin flips.
   - Tune the fine multiplier (2d), the false-petition cost (3) and the noise width.
   - Check that strong self-play keeps deficits in about 20–40% of leat-seasons.
2. **Summary resistance at load 1 may be modest.** The marginal table (L, D_opp per leat) is the dominant statistic. If the dig evidence is too sharp, the table captures nearly everything.
   - Keep the +1 dig signal faint relative to the noise.
   - Check that unseals routinely flip petition decisions.
3. **Playout and sampler cost.** About 3,300 chance-heavy nodes per playout, plus MCMC rejuvenation, could exceed the budget.
   - Fallback: merge rain and one slip pair into a single node (8 × 3 coarse outcomes), or move to 10 turns per season with the same token density.

## Mechanics tags
hidden contributions · shared pools · noisy aggregate audits · delayed exact disclosure · inspection game · lifetime ledger inference · commons scarcity · borrowing and repayment · pair-sum sensing · petition risk
