# Millrace Writs

## Pitch (2 sentences)
Grain flows through eight silos of different lengths like a conveyor: each round a hidden sack enters the top of every silo and the oldest sack is milled out of the bottom, revealed, up to 288 rounds later. Players strike sealed forward writs on what a silo will mill in a future window, and steer the timing with shunts. Each writ is valued with harvest reports and mill results that appeared once, long ago, and only make sense when combined.

## Components
- 8 silos A–H (4 at load 0). Silo *s* has a fixed length L_s and a lead time D_s = L_s/2.
- Face-down sacks holding 0, 1, 2 or 3 bushels, drawn independently with probabilities 3/10, 3/10, 2/10, 2/10.
- Numbered writ envelopes, one score track, and a round counter.

## Rules
**Setup.** All silos start empty and both scores start at 0. Player 1 is active in odd rounds and Player 2 in even rounds. Player 1 receives a komi of 1.5 points. Positions inside a silo count from the bottom, where position 1 is the next sack to be milled.

**Round r = 1…R** (R is even):
1. **Harvest.** One new sack (a chance draw) goes face-down on top of every silo. **Public report:** four different silos are drawn at random (two at load 0), and the total of their new sacks is announced.
2. **Private reports.** This step is done once for each player. Two different silos are drawn and announced to both players. One of their two new sacks is chosen at random, and its value is told only to that player. The player is not told which of the two silos the sack is in.
3. **Market.** The active player takes exactly one action:
   - **Write on s.** This is legal only if silo *s* mills in each of rounds r+D_s, r+D_s+1 and r+D_s+2, and all three rounds are ≤ R. The writer chooses a strike K from 0 to 9. The opponent then chooses Long or Short, and the writer holds the other side. The opponent immediately pays the writer 1 point. The writ goes into a numbered sealed envelope beside *s*, marked with its three window rounds.
   - **Shunt s.** Allowed if the silo holds at least 2 sacks. Move the bottom sack of *s* to its top without anyone seeing it. Every other sack in *s* now mills one round earlier.
   - **Survey s.** Pay the opponent 1 point. A random position in *s* is drawn. You alone learn the value of that sack, and the opponent learns only the position.
4. **Mill.** Every silo holding more than L_s sacks reveals its bottom sack to both players and removes it. Without shunts, each sack mills exactly L_s rounds after entering.
5. **Settle.** For each writ whose window ended this round, let T be the total of the three sacks milled from its silo during its window.
   - If T > K, Short pays Long min(T−K, 3).
   - If T < K, Long pays Short min(K−T, 3).
   - If T = K, nothing is paid.

**End.** After round R every writ has settled. The higher score wins (+1/−1). Scores are integers and the komi is a half point, so draws are impossible.

**Observations.** Each event is one log line in both players' logs. The only difference is that private values appear only in their owner's log. Examples:
- "Round 41 harvest: new sacks in B, D, E, H total 7."
- "Round 41: your report, C or F received a 3."
- "Round 41: Player 2's report names A and G."
- "Round 41: Player 1 writes writ #23 on silo E, strike 4, window rounds 61–63; Player 2 takes Short."
- "Round 41: Player 2 shunts silo H."
- "Round 41: Player 1 surveys silo D, position 12: it holds 2." (The opponent's line omits the value.)
- "Round 41 mill: silo C releases a 1."
- "Round 41: writ #9 settles at 6; Player 2 pays Player 1 2."

**Position shown.** The round number, the active player, both scores, each silo's height, the open envelopes (number, silo and window rounds), and the legal actions.

**Not shown in the position:**
- any sack value;
- any public total or private report;
- any past mill result;
- shunt or survey history;
- the strike and sides of any open writ, including your own.

## Load parameter

| load | silos | L_s | D_s | R | public report covers |
|---|---|---|---|---|---|
| 0 | 4 | 6, 10, 14, 18 | 3–9 | 60 | 2 silos |
| 1 | 8 | 16, 24, …, 72 | 8–36 | 200 | 4 silos |
| 2 | 8 | 32, 48, …, 144 | 16–72 | 400 | 4 silos |
| 3 | 8 | 64, 96, …, 288 | 32–144 | 800 | 4 silos |

Raising the load doubles the silo lengths, the lead times and the number of rounds. The core rules stay the same. Sacks in transit grow from 352 at load 1 to 704 at load 2 and 1,408 at load 3. The delay between a sack's report and its use doubles each level, as does the number of open writs (about 13, then 26, then 52).

**Arithmetic.**
- **Decisions per round.** A write is 3 decisions (action and silo, strike, side). A shunt or survey is 1. With about 60% writes, that averages about 2.3 decisions per round.
- **Mill lines.** Σ(R − L_s) in total.
- **Other lines per round.** About 4.8: harvest, own report, opponent's report notice, the action, and about 0.8 settlements.
- **Line length.** About 15 tokens per line.

| load | decisions | lines | tokens at last decision | tokens/decision |
|---|---|---|---|---|
| 0 | 60 × 2.3 ≈ 140 | (240−48) + 288 = 480 | ≈ 7k | ≈ 50 |
| 1 | 200 × 2.3 ≈ 460 | 1,248 + 960 = 2,208 | ≈ 33k | ≈ 72 |
| 2 | ≈ 920 | 2,496 + 1,920 = 4,416 | ≈ 66k | ≈ 72 |
| 3 | ≈ 1,840 | 4,992 + 3,840 = 8,832 | ≈ 132k | ≈ 72 |

## Hidden information and chance
- **Chance draws:** sack values (4 outcomes each), public report silos (sequential picks of 8, 7, 6, 5), private report pairs (8, 7) and which member is reported (2), and survey positions (block ≤18, then offset ≤16).
- **Hidden from both players:** every sack value until it mills.
- **Private to each player:** their report values and their survey results. Report pairs and survey positions are public.
- **What chance decides:** chance decides what each player learns. Both players trade on the same sacks, and each payment is capped at 3. Over about 100 writs, the result depends on extracting and using information better than the opponent.

## Why it is strategically deep
- **Several viable plans:**
  - **Archivist:** reconstruct long-silo sacks from old totals and mill results, then write accurate strikes for the fee or exploit the chooser.
  - **Fresh trader:** work the short silos using recent reports.
  - **Timer:** shunt to slide a writ's window by one sack, pulling in a known 3 or pushing out a 0.
  - **Surveyor:** buy exact values on contested windows.
- **Writing leaks information.** The writer wants K at their own median. But K exposes that belief, and the opponent's next shunt can then shift the window against them.
- **Choosing a side leaks too.** The side reveals the chooser's belief to the writer, who acts again two rounds later.
- **Shunts hit every writ on a silo.** A shunt moves all windows on that silo, often helping one of your writs and hurting another.
- **Long-dated writs are speculative.** A writ on silo H at load 1 settles 36 rounds later. Both players may shunt H many times before then, so pricing it means predicting the opponent's future incentives.
- **Tempo is scarce.** Each player gets one action per two rounds. Surveys and shunts give up the writing fee.
- **Reading the opponent matters.** Their strikes, sides, survey positions and shunts are evidence about sacks they know about. This evidence only makes sense against their report pairs and their open writs at that moment.

## What a player must remember

| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Public 4-silo total for harvest round t | at entry | when that round's sacks reach windows, D_s to L_s rounds later (load 1: up to 72 rounds ≈ 12k tokens; load 3: ≈ 50k) | A long-silo sack is exactly deducible when it is in the report and its partners have milled. That happens for about half of silo-H sacks. Without the total, the player prices blind. |
| Mill results | each round | to tighten the residual of the same group up to L_max − L_min rounds later | Residual sums cannot be computed. |
| Own private report (pair + value) | at entry | resolved when the shorter silo of the pair mills, then applied to the longer one until it mills (8–56 rounds at load 1) | A disambiguated 3 or 0 is lost. |
| Own survey results | when made | until that sack mills | Paid information is lost. |
| Shunt history | each shunt | to map positions to entry rounds for every later decision | Every later inference is misaligned. |
| Strikes and sides of open writs (sealed) | at writing | up to D_s + 2 rounds later (38 at load 1, 146 at load 3) | The player shunts in the wrong direction against their own writs. |
| Opponent's strikes, sides, survey positions, shunts and report pairs, each with its context | when they occur | re-read whenever a related sack mills | Loses the inference about what the opponent knows. |

Which sack in silo E mills in round 120 depends on every shunt of E since that sack entered. A player who keeps only the last ~8k tokens (≈44 rounds at load 1) is blind on silos E–H and on its own long-dated writ terms. A player who sees only the present knows nothing beyond heights and envelopes.

## Why it is hard to summarise
**Best note at load 1.**
- One row per harvest round still in transit (up to 72 rows): the unmilled members of its public report, their residual sum, the unresolved own report, and the opponent's report pair. That is about 16 tokens per row, ≈1,150 tokens.
- The open writs' terms: ≈160 tokens.
- A shunt-offset map: ≈100 tokens.

That already reaches ≈1,400 tokens. There is no room left for soft evidence, and any bookkeeping slip in shunt offsets silently corrupts every later row.

**At loads 2–3.** The rows alone need ≈2,700 and ≈5,000 tokens, so the note must drop facts that will certainly matter later. Compressing a row to a marginal estimate per sack loses the joint pair-and-sum constraints. A later mill would collapse those constraints to an exact value, so the loss is not small.

**What only the full history keeps:**
- The context of the opponent's choices. For example: "P2 took Short at K=5 on writ #31 while holding a report naming E/F." When F later mills a 3, that past choice is re-read and says something about E.
- The opponent's tendencies, calibrated by every settled writ.

**Memory-aid table.** A printed table would list, for each in-transit sack: its entry round, its group residual, and own knowledge. It would also list writ terms. Honestly, such a table captures most of the hard-fact value. Full history beats it only through the soft evidence about the opponent, and that margin may be modest at load 1. The table itself exceeds any 1,500-token note from load 2 upward.

## Seat balance
- **Symmetric structure.** Active turns alternate, and both players act as writer and chooser equally often.
- **Opening.** The first action has the least information, but it is restricted to short silos either way.
- **Last-mover edge.** The main imbalance is that Player 2 makes the final shunt, which can alter the last open windows with no reply. That shunt is worth roughly one capped payment.
- **Komi.** Player 1 therefore receives 1.5 points. This value is provisional and should be tuned by self-play to give 40–60%. The half point also rules out ties.

## Why simple play loses
- **No immediate points from good moves.** The only immediate gain is the writing fee. A greedy player writes every turn with an arbitrary strike, and the chooser takes the obvious side, costing the writer about 2 points net per writ.
- **Greedy never invests.** It never surveys or shunts, because both cost now.
- **Greedy and random choosers pick blindly.** Their side choice is effectively random.
- **First-legal-move** always writes on silo A with strike 0. That hands the opponent Long and loses nearly 3 points per writ.
- **Search needs depth.** A search with 1,000 simulations sees how shunts interact with windows. A search with 10 does not.

## Closest existing games and how this differs
- **Stockpile:** private insider tips about price moves, with resolution after the round. Millrace Writs has no auctions and no prices. Its quantities are physical sacks on a FIFO conveyor with silo-specific delays. Tips are ambiguous between two silos, and they resolve when one of them mills.
- **Cake-cutting ("I cut, you choose"):** the writer sets the strike and the opponent picks a side. That is only the pricing step. The value comes from timing manipulation by shunts and from delayed settlement of sealed terms.
- **Homing Season:** cards return after delays. In Millrace Writs nothing ever returns. Items flow once, are never seen until milled, and are traded before then.
- **Ferryman's Assay:** that game has no price impact and no seals on goods. Here the knowledge is built from overlapping sums.

## Determinization sampler
1. Group in-transit sacks by harvest round. Groups are independent, because the prior is i.i.d. and every observation concerns a single group.
2. Within each group, the factors are:
   - fixed values from mills and own surveys;
   - the public sum over its report subset;
   - own report likelihood, ½[v_x = r] + ½[v_y = r].
3. Run an exact dynamic program over the group's sacks, with state equal to the partial report sum (≤ 12). The reported pair is treated as one joint variable with 16 values. Sample forward.
4. Backward tables are cached and recomputed only when the group gains a new fact.
5. The opponent's hidden information is sampled consistently with these values:
   - for each opponent report, sample which member was reported, uniformly among the members whose value matches;
   - opponent survey values are simply the sampled sack values.
6. Future sacks are drawn from the prior.

Cost: ≈2 ms at load 3 with cached tables. The sampler is exact.

**Forgetful redraws.** A forgotten total, mill result or report is simply dropped as a factor, and the dynamic program handles any subset of factors. A forgotten opponent shunt can be redrawn freely, because heights are identical under every shunt history. All chance is explicit and replayable.

## Size estimate
- **Decisions:** ≈140 / 460 / 920 / 1,840 at loads 0 / 1 / 2 / 3. Hard maximum: 3R.
- **Branching:** the first decision has ≤24 options (3 actions × 8 silos), strike 10, side 2.
- **Action ids:** 36 player ids. Chance outcome ids number under 60.
- **Events per decision:** ≈4.8 lines.
- **Playout:** about 22 steps per round. Sack values can be paired into 16-outcome nodes. A load-1 random playout takes ≈20–25 ms in Python.

## Risks
1. **Soft evidence too weak for search.** If memory value is dominated by the residual table, summary resistance at load 1 rests on note size alone.
2. **Dull equilibrium.** Fee-farming on exactly deducible long-silo windows could become a near-forced move. If so, the fixes are to lower the fee to a half point or to shrink public reports to 3 silos.
3. **Komi and payment cap mistuned.** These could skew seat balance or let one lucky settlement swing close games. Both need self-play calibration.

## Mechanics tags
delayed settlement; hidden quantities; FIFO conveyor; cut-and-choose forwards; sealed contracts; overlapping-sum deduction; ambiguous private reports; timing manipulation; paid surveys; opponent inference
