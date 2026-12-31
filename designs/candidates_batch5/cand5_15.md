# Stainwater

## Pitch
Two survey guilds place catch-stations over a karst whose hidden drainage they can probe only with scarce dye and with the rain. Every report names the old water event whose stain it found, and a court keeps re-running arbitrary old water through today's stations, so rain that fell long ago decides where tomorrow's stations belong.

## Components
- V valleys with word names (Ash, Birch, Cedar…). Each valley has caverns 1–8 (e.g. Ash-5) and a rising.
- One secret drain card per cavern.
- Blue and Red each have S station markers, D dye flasks and a score marker.
- 5 shaft markers and an event counter.

## Rules
**Setup.** Chance secretly deals each cavern *n* a drain, uniformly among the *n* places below it: caverns 1…*n*−1 of its valley, or the rising. A cavern's **path** is the caverns its water passes: itself, its drain, that drain's drain, and so on until the rising. Every cavern starts *clean*. Each player takes S stations and D flasks. Water events are numbered 1, 2, 3… in the order they happen.

**Water event.** A water event from spring *s* first produces its report. It then writes its number as the new **stain** on every cavern of *s*'s path, overwriting older stains.

**Round** (R rounds; Blue starts odd rounds, Red starts even rounds):
1. **Shafts.** Chance opens 5 distinct caverns, one at a time (valley, then cavern), uniformly among all caverns. This is public.
2. **Picks.** The starter, then the other player, takes one open shaft and chooses one option:
   - **Build:** place a station there. Legal only if the cavern has no station and you have a station left.
   - **Trace:** spend a flask. Your dye is a water event from that cavern. The public line reads "R118: Red traces Ash-6 (event 471)". Only the tracer receives the report: the stains on the path in order from the spring, e.g. "Event 471 met: 430, 430, 88, clean". This also reveals the path length.
   - **Cap:** nothing happens. The shaft is simply blocked.
3. **Rain.** Each of the 3 untaken shafts, in draw order, is a **spate**, which is a water event. Its public report gives the stain found on the spring, and the first station on its path (the spring itself counts), whose owner scores 1. Example: "Spate 472 at Moss-5: stain 130; caught by Red at Moss-2." If no station is on the path, the report says "no station".
4. **Court** (from round 3 on). Chance picks one earlier water event uniformly, spate or trace (round first, then event within that round). Its water runs again from its spring through today's stations. The first station on the path scores 1 for its owner. The report names only the event number and the outcome, e.g. "Court recalls 217: caught by Blue at Cedar-3" or "Court recalls 217: unclaimed." Stains do not change.

**End.** After round R, the higher score wins. Red adds 0.5, so there are no draws. The game is finite: R rounds, 2 decisions per round.

**Observation.** Both players see every public line. Trace reports go only to the tracer.

**Position shown:** the valley map, all stations with their owners, each side's remaining stations and flasks, the scores, the round number, this round's five shafts, and the next event number.

**Not shown:** drains, stains, past shafts, where any past event rose, which events were traces, any past report, past court picks, your own trace results, and how often each cavern has been a spring.

## Load parameter
| load | V | caverns | R | S | D | decisions | water events |
|---|---|---|---|---|---|---|---|
| 0 | 6 | 48 | 60 | 5 | 8 | 120 | ~190 |
| 1 | 28 | 224 | 250 | 14 | 40 | 500 | ~820 |
| 2 | 48 | 384 | 500 | 24 | 80 | 1,000 | ~1,650 |
| 3 | 80 | 640 | 1,000 | 40 | 160 | 2,000 | ~3,300 |

Load scales three things together: rounds on the same hidden world, the number of tracked caverns, and the age of the events that court picks and stain reports refer to. Each cavern is a shaft about 5.6–7.8 times per game at every load. When V > 30, the shaft draw picks a valley group (≤8) and then a valley.

**Tokens per round, from one player's view:**
- Shaft line: ~24 tokens.
- Two pick lines: ~19 tokens.
- Own trace report: ~16 tokens, on about 60% of own turns at load 1, so ~6 per round.
- Three spate lines at ~18 each: 54 tokens.
- Court line: ~13 tokens.
- Total: about 116 tokens per round, which is about 58 tokens per decision.

**History at the last decision:**
- Load 1: 250 × 116 ≈ 29k, plus ~1.5k for rules and position ≈ 31k.
- Load 2: ≈ 60k.
- Load 3: ≈ 118k.
- Load 0: ≈ 7k.

Lines are words plus short numbers, e.g. "Spate 472 at Moss-5: stain 130; caught by Red at Moss-2."

## Hidden information and chance
- **Hidden from both players:** the drain forest (8! = 40,320 equally likely shapes per valley) and the stain register, which is fully determined by the forest and the springs of all events.
- **Hidden per player:** their own trace reports.
  - The rival learns a trace's spring and number, never its stains.
  - That trace later surfaces as "stain 471" in public spate reports and as court catches, so a private result is uncovered gradually.
- **What chance decides:**
  - which caverns become shafts (who may build where),
  - which old event the court recalls,
  - the forest itself.
- **Luck in scoring:** each point is a uniform spring passing through a station. Over ~1,000 scoring events at load 1, station quality, which is knowledge plus judgement, dominates luck.

## Why it is strategically deep
**Viable plans:**
- **Trunk sitting:** build early on low caverns, which have large expected catchments, and accept being intercepted.
- **Interception:** trace above a rival station, then build just upstream of it on its heavy branch. Water is caught by the first station on the path, so the upstream station steals the flow.
- **Court farming:** build under valleys where much rain has already fallen. Plant traces directly above your own stations, because each trace becomes a recallable right.
- **Denial:** cap shafts that would rain into rival stations.

**Concrete tensions:**
- Building now gains tempo, but on a cavern chance offered and with little knowledge.
- Tracing costs a scarce flask and forgoes the cap you might need this round.
- A trace above a rival's station seeds the rival's future court points.
- The first pick gets the best shaft. The second pick sees what the first chose.
- Late stations catch less live rain but can still catch court recalls of decades of old water.

**Reading the opponent:** their builds reveal which branches they believe are heavy, and their traces reveal which valleys they are unsure about.

## What a player must remember
| Fact | Appears | Used | Cost of forgetting |
|---|---|---|---|
| Spring of every event (shaft lines, trace lines) | once, when logged | every court report on that event, and every stain report naming it; uniform age, median ~half the game (~15k tokens at load 1) | cannot decode the court line or the stain; cannot value court rights when building |
| Order of events per valley | as logged | "stain m at s" also means no event after m passed s; this needs every later spring in that valley | loses all negative ancestry information |
| Own trace stain sequences | once, private | every build, cap or trace in that valley, often 100+ rounds later | loses depths and the event-to-path links |
| Spate and court catches (station X is the first on spring s's path) | once | interception decisions in that valley for the rest of the game | ancestry relative to stations is lost |
| Spring frequencies per cavern | accumulates | court valuation of every build | court income (≈25% of points) is misplaced |

**Re-observation is capped.** A cavern's drain is never shown. Its stain is seen only when it is a spring (about every 45 rounds ≈ 5k tokens at load 1) or lies on one of your traces. Stains of small-catchment caverns are typically 30–150 rounds old, so about half of late stain reports name events from before the last 8k tokens.

**Window test.** A player who remembers only the last 8k tokens sees ~200 spates, but cannot decode reports naming pre-window events. They also cannot use pre-window traces, catches or spring counts.

## Late-reference mechanism
There are two mechanisms, both driven by rules or chance.

1. **The court** recalls a *uniformly random old event*. Its line omits the spring, so only a player who remembers that event's spring can interpret it, or know in advance which recalls a new station could catch.
2. **Every stain report** names whichever event last touched that cavern. That event is set by the hidden forest and the whole event order. It can be an event from 200 rounds earlier that nobody thought important.

When a spate or trace is logged, no one can know whether it will be recalled, or whether it will survive as the stain that a later spate reports. A note writer therefore cannot know in advance which raw springs to keep.

## Sufficient statistic and the 1,000-token note
**The exact sufficient statistic** is, per valley:
- the set of forests consistent with all reports, each carrying its own deterministic stain register;
- plus spring counts for court valuation.

Written as text, this is the residual constraints per valley (~60–120 tokens), plus the uncertain stains, plus counts for ~200 caverns. That gives:
- about **4,000 tokens at load 1** (28 × ~110 + ~900),
- ~8,000 at load 2,
- ~16,000 at load 3.

**It cannot be kept incrementally as a current-state table.** When a new report fixes one drain, it re-interprets every old stain report whose event's path ran through that cavern. It also changes which stains each cavern currently holds. The stain column of any table is only correct once the drains are known.

**The best 1,000-token note at load 1** would keep:
- a best-guess forest per valley with ambiguity marks (~500 tokens),
- spring counts for ~40 caverns near contested stations (~200),
- guessed stains for ~50 caverns (~200),
- a little slack.

It must drop:
- the ordered spring list, so future reports naming unlisted events become undecodable, which is about half of late reports;
- alternative forests;
- most counts.

Expected result: the full-memory player wins about 62–68%.

**Printed memory-aids table.** One row per cavern listing drain candidates, depth, spring count and current stain comes to about 2,500 tokens. To be honest, such a table, if exactly maintained, captures perhaps 80–90% of the decision value. But it is 2.5× the note budget, and maintaining it exactly requires the raw history.

## Memory value under a uniform opponent model
All memory value comes from hard constraints:
- stain reports,
- catch and court outcomes,
- own trace reports,
- the public springs of the opponent's traces, whose dye physically overwrote stains.

None of these require inferring intent. Treating every opponent pick as uninformative loses nothing that the memory tests measure.

## Seat balance
- The start player alternates each round, and R is even.
- The first pick in a round takes the best shaft, while the second pick reacts with more information. These partly offset each other, and alternation cancels the rest.
- Spates and the court resolve after both picks, so neither seat acts last on scoring.
- Komi of 0.5 goes to Red, who picks second in round 1. It is sized only to break ties, because the per-round asymmetry is symmetric across the game.
- Target: 45–55% for the first player in self-play.

## Why simple play loses
- **Greedy one-move lookahead:** builds and traces score 0 now, so greedy always caps the shaft that would rain on a rival station. It never builds and loses badly.
- **Random play:** wastes flasks and builds on leaves.
- **First legal move:** always takes slot 1, then builds until it runs out of stations, then traces until it runs out of flasks. It builds blind on random caverns and is intercepted.
- **Deep search:** values information, interception and court seeds.

## Closest existing games and how this differs
**Published games:**
- *Black Box*: probes reveal constraints on several hidden atoms. Here the probes are dye and rain, the reports refer to earlier events rather than to the board, and scoring is competitive flow interception.
- *Kingdomino*-style drafting from a random market. Here the untaken items become scoring rain.

**Benchmark games:**
- *Monsoon Ropewalk*: rain on sheds comes from a seeded hidden queue. Here there is no queue; rain lands on undrafted shafts and follows a hidden forest.
- *Hagmoss*: walks are reconstructed from overwritten footprints left by hidden gangs. Here the marks are numbered water events on a fixed drainage forest, and scoring is station interception.
- *Firn Line* and *Glacier March*: players claim edges over hidden terrain grades. Here nothing is claimed except station sites, and the hidden object is a relation (drains), not grades.
- *Spurious Hands* and *Leat Assize*: late registry or slip references exist, but there are no noise slips here. The court re-runs physical water through current stations.
- *Crevasse & Splay*: a public deterministic cascade. Here drainage is hidden.

## Determinization sampler
**Precompute once:** all 40,320 forests, with each cavern's path as an ordered list and as a bitmask.

**Per valley, maintain:**
- a mask over forests,
- an int16 stain array (40,320 × 8).

**Per event in that valley:**
1. Filter the mask by the report. Stain equality, first-station-on-path, and the full trace sequence are all vectorised checks.
2. Overwrite the stains along the path.

Each event costs ~0.3 ms. Valleys are independent given public springs, and player choices carry no likelihood under the uniform model. Sampling a forest uniformly from each mask therefore gives the exact posterior; the stains follow deterministically.

**Cost per sample:** 28 index draws plus state assembly ≈ 50 µs. A full rebuild at load 1 takes ≈ 0.3 s and is needed once per decision only for forgetful views.

**Subset views:**
- Springs of forgotten events are unknown.
- Report constraints are coarsened to what remains evaluable:
  - "stain m at s" with forgotten later events becomes "s lies on m's path";
  - lines naming forgotten events are dropped.
- This gives exact filtering on the coarsened evidence.
- Per sample, forgotten springs are drawn from the shaft law, and the current register is replayed for those events (~1 ms).
- A present-only view uses the prior over forests and a fully sampled register.
- Facts from a summary are applied as the same constraint types.

## Size estimate
- **Decisions:** 120, 500, 1,000 and 2,000 at loads 0–3.
- **Branching:** ≤15 options (5 shafts × Build/Trace/Cap, minus illegal builds).
- **Action ids:** 15.
- **Chance nodes:** ≤30 outcomes each (drain ≤8, valley ≤30, cavern 8, court round and event in two steps).
- **Log volume:** about 2.5 lines per decision.
- **Playout cost:** about 12 path walks of ≤8 steps per round, about 15 ms per random playout at load 1.

## Risks
1. **The forest gets pinned too early.** Heavily sampled valleys could become near-certain, so a forest-plus-counts table would approach sufficiency. Tuning knobs: fewer flasks, more valleys, or spate reports without the catch.
2. **Memory's edge is too thin.** Court income (~25%) and stain inference may give the full-memory player less than 0.60 against a strong summary. The court rate can be raised to 2 per round.
3. **Shaft luck.** Good build sites are dealt by chance, which could blunt skill at load 0. Five shafts, capping and ~5–8 appearances per cavern mitigate this. Watch the 1000-versus-10 simulation gap.

## Mechanics tags
hidden relational structure; drainage forest deduction; event-referencing overwritten stains; shared-market drafting; flow interception; late-reference court recall; private probes; deterministic propagation
