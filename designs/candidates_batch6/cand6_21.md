# Frostheave Passes

## Pitch (2 sentences)
Two quartermasters fight for mountain peaks. Their supply runs through roads they build openly or in secret, and their mule trains haul automatically along those roads, so every move of a train shows where a road lies. At each thaw a randomly drawn Heave card destroys every road whose past traffic (who crossed it, loaded or empty, uphill or down, in what snow, in which weeks) matches the card, so half-forgotten traffic decides which supply lines break now.

## Components
- A grid map of sites named by column letter and row number (load 1: A–F × 1–5, 30 sites, 49 edges). Each site has a public altitude: Valley 1, Col 2 or Peak 3. The layout is point-symmetric with 6 Peaks. West Base is the middle-left site and East Base the middle-right.
- Per player: T trains (load 1: 5), 6 companies, open-road markers, a private map sheet for hidden roads and mines, and cache markers with private crate counts.
- Score track, calendar, snow markers and a Heave card generator.

## Rules
**Setup.** Each player has 4 companies on their Base and 2 in reserve. All trains start laden on the Base, with the Base as their target. There are no roads yet. A Base counts as part of its owner's network and holds unlimited crates.

**Visibility.** Public: open roads, trains (position, laden or empty), companies, cache markers, scores, this week's snow and any pending Heave card. Private to the owner: hidden roads, mines, train targets, crate counts and reserves. At most one road may stand on an edge.

**Week.** Weeks alternate which player is "first": West is first in week 1, East in week 2, and so on.

1. **Snow (chance).** S distinct edges are drawn, each deep or light. Snow lasts one week.
2. **Haul.** Trains move alternately, first player's train 1 first. Each train moves one edge along the shortest path of its own side's roads toward its destination: its target if laden, its Base if empty. Ties go N, then E, S, W. A train does not move if the next edge is deep-snowed, if the next site holds an enemy company, or if no path exists ("stalls"). Each move is one public line giving the edge, the direction and laden/empty. A laden train reaching its target drops 1 crate into its side's cache there and turns empty. An empty train reaching its Base turns laden. A train entering an edge with an enemy mine is blown up: the road and the mine are removed and the train returns empty to its Base.
3. **Orders.** Each player gives one order, first player first. An order is a site choice followed by an action:
   - *Build open:* from a site on your network, build an open road on an adjacent empty edge, then optionally one more from its far end.
   - *Build hidden:* the same, but one edge only. The public line reads "West builds a hidden road".
   - *Retarget:* the chosen site becomes the target of one of your trains. The public line omits the site.
   - *March:* a company at the site moves one or two steps along any edges, into empty sites. Entering an enemy company's site is an *assault*. It succeeds if that company is unsupplied right now: the defender goes to reserve and the attacker enters. Otherwise the line reads "repulsed".
   - *Sap:* at a site holding your company, pick an adjacent edge. Any enemy road and mine there are destroyed, and the line states what was found.
   - *Mine:* at a site holding your company, secretly mine an adjacent edge. You may have at most 2 mines.
   - *Reinforce:* a reserve company enters your Base. A Base may hold any number of companies.
   - *Pass.*
4. **Thaw (calendar weeks).** At the start of the week a Heave card is drawn and shown. It resolves at the end of the following week. The card states:
   - a sector;
   - an owner filter (West, East or any);
   - a week window a–b;
   - a traffic filter (laden, empty or any);
   - a direction filter (uphill, downhill or any);
   - a weather filter (any, light snow only, or clear only);
   - a threshold k.

   A road is removed if it lies in the sector, its *current* owner passes the filter, and trains of either side made at least k qualifying crossings of that edge during weeks a–b. It does not matter who owned the road on that edge back then. Removed open roads are named; removed hidden roads are announced as a count per side.
5. **Muster (calendar weeks, after the Thaw resolution).** A company is supplied if a chain of its own side's roads joins its site to its Base, or to an own cache holding a crate, without passing through a site that holds an enemy company. A supplied company takes its crate from the Base if reachable, otherwise from the nearest such cache (ties go to the lowest site). Unsupplied companies go to reserve. Each supplied company on a Peak scores 1. Each company produces one public line, for example "East company D4 supplied from cache C5" or "starves".

**End.** The game ends after the last calendar week. The higher score wins. The player who was second in week 1 gets +0.5 (komi).

## Load parameter
Tokens are estimated from word-formatted lines: a haul line is about 15 tokens, a snowed edge about 6, a muster line about 13.

| load | map / edges | trains | weeks | snow S | muster / thaw | decisions | tokens/week | history | chance share |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 5×4 / 31 | 3 | 28 | 6 | every 4 from wk 8 / wks 13, 21 | ≈130 | ≈170 | ≈4.8k | ≈22% |
| 1 | 6×5 / 49 | 5 | 100 | 14 | 6 / 10 | ≈440 | ≈325 | ≈32k | ≈27% |
| 2 | 7×6 / 71 | 7 | 152 | 18 | 6 / 10 | ≈670 | ≈420 | ≈64k | ≈26% |
| 3 | 8×6 / 82 | 9 | 250 | 22 | 6 / 10 | ≈1,100 | ≈510 | ≈128k | ≈25% |

Load 1, one week:
- Snow line: 14 edges × 6 = 85 tokens.
- Haul: 10 trains × 15 = 150.
- Orders: 2 × 16 = 32.
- Musters: 16 musters × ~160 tokens, spread over 100 weeks = 26 per week.
- Heaves: about 12 per week.
- Drops, stalls, saps and blasts: about 20.
- Total ≈ 325 tokens per week. Over 100 weeks that is about 32k tokens.

Decisions: 2 orders per week × about 2.2 decisions each = 440, which gives about 74 tokens per decision. The only chance-generated lines are snow and Heave cards, about 27% of the log. Load scales the number of tracked items (edges, trains), the number of weeks on the same map, and the Heave window range, which reaches back over the whole campaign.

## Hidden information and chance
Each player hides the same kinds of things: hidden-road locations (the week of each build is public), train targets, mine locations and cache counts. Cache counts can be derived exactly from public drops and musters, but only from the history.

Hidden things are uncovered as by-products of play:
- train moves prove a road exists at that time;
- stalls, empty sap results and repulsed assaults prove absences or connections;
- musters prove connectivity;
- Heave counts prove which of several hidden roads died.

Chance consists of snow and Heave cards. Both are public and symmetric. They decide *what must be known* more than who wins. Snow does delay trains, but equally on average, and players can plan around it by building redundant roads.

## Why it is strategically deep
With one order a week, every order carries an opportunity cost.
- **Tempo against concealment.** An open build lays two edges but can be sapped for certain. A hidden build lays one edge, and a sapper must guess where it is.
- **Supply against exposure.** Heavy traffic moves crates but builds up Heave exposure. Parallel roads spread the traffic below any threshold k, but cost orders.
- **Forward caches.** A stockpile forward keeps a company supplied after it is cut off, and a hidden crate count makes an enemy assault a gamble.
- **Blockade.** A company placed on an enemy trunk stalls trains and breaks supply traces without any sapping.
- **Reading the opponent.** This runs entirely on hard evidence. Which of the enemy's hidden roads were proven by traffic, and were they destroyed since? Which enemy company is fed only by a road that this Heave will remove? How many crates sit in their forward cache?

## What a player must remember
- **Traffic history.** Each crossing (edge, week, direction, laden, snow state) is logged once and never shown again. A Heave 60–90 weeks later (about 20–30k tokens at load 1) can ask about any window of it.
- **Snow history.** This week's snow is erased next week, yet weather filters query it long afterwards.
- **Enemy hidden roads proven by traffic.** A road might be seen in week 12 and still be the sole link to a Peak in week 95. Whether it still exists depends on every later sap, mine and Heave, so the old observation must be re-read in the light of the new ones.
- **Cache contents.** These must be summed from drops and musters.

Memory informs four kinds of decision:
1. **Logistic:** which bypass to build, or which train to retarget, before a Heave you can compute.
2. **Offensive:** which edge to sap, or which company to assault or blockade.
3. **Positional:** which Peak to march to.
4. **Concealment:** where a hidden road will stay unproven.

A hidden road is re-observed only when a train crosses it, and a road off every train's path is never seen. The position does NOT show:
- past snow or crossings;
- which enemy roads were proven;
- enemy crate counts;
- past Heave cards;
- build weeks, even of your own roads.

## Questions drawn at use time
Each Heave card is a fresh predicate over six attributes of the raw log plus the current state:
- sector: 7 choices, including the whole map;
- owner filter: 3;
- traffic filter: 3;
- direction filter: 3;
- weather filter: 3;
- window: about 94 possible end weeks × 3 lengths ≈ 280;
- threshold: 3.

That is about 7 × 81 × 280 × 3 ≈ 476k distinct cards at load 1, and more at higher loads. To answer a card you need per-edge counts of crossings filtered by laden, direction and snow over an arbitrary window. The only table small enough to pre-answer all cards is the per-crossing event list itself.

The verdict also depends on *later* state: the current owner of the edge, and whether a road stands there now. A crossing by a West train in week 20 can therefore kill an East road that was built on that edge in week 70. No per-edge verdict table can be written in advance.

## Non-derivable record and the 1,000-token note
Load 1, counted honestly:
- **Snow:** 100 weeks × (log₂C(49,14) + 14 depth bits ≈ 53 bits) ≈ 5.3 kbit. All of it is queryable, and none of it is on the board.
- **Network timeline** (both sides' builds and destructions with their weeks): about 160 items × 13 bits ≈ 2.1 kbit. For the enemy's hidden builds this means proven-edge evidence, which is of similar size.
- **Traffic.** Stored as raw crossings: 850 × about 9 bits ≈ 7.6 kbit. A perfect simulating summariser can instead store route epochs (≈0.5 kbit) and replay traffic from snow and the network.
- **Enemy musters, assaults and sap results:** ≈0.3 kbit.
- **Derivable from the position:** about 0.3 kbit, subtracted.

Totals at load 1:
- Stored naively: ≈ 15 kbit.
- Structural lower bound: ≈ 8 kbit.
- Load 2: ≈ 16 / 30 kbit (lower bound / naive).
- Load 3: ≈ 31 / 60 kbit.

**Honest verdict.** At load 1 the lower bound roughly equals the best dense note (5–8 kbit), so the note test is borderline there. I expect about 0.58–0.65 for full history against the best note at load 1, and a clear margin at loads 2–3.

The best note would keep:
- the network timeline;
- proven enemy roads;
- cache counts;
- route epochs;
- the heaviest traffic edges.

It would drop weather and direction detail. That costs correct prediction on roughly the 40% of cards with weather or light-direction filters, and each mispredicted Heave typically swings one supplied Peak for 1–3 musters. This is not a current-state table: the weather and traffic record grows every week, and its relevance is fixed only when a card is drawn.

## Memory value under a uniform opponent model
All memory value comes from hard facts:
- train moves (a road exists at week t);
- stalls;
- sap outcomes and mine blasts;
- assault results;
- muster lines (connectivity and crate sources);
- Heave counts;
- public snow and cards.

None of it relies on reading intentions from the opponent's choices.

## Reference player and the value of information
Guided IS-MCTS should play this well. There are no pure information-buying moves:
- A sap is denial that also reveals what was on the edge.
- An assault is capture that also reveals supply status.
- A train move is haulage that also reveals a road.

Heave outcomes are deterministic functions of the history. A sampled world that is consistent with the full log therefore contains the correct enemy network, and search sees the supply collapse and the Peak it can take. A forgetful sampler places enemy roads wrongly and wastes saps and marches, and that gap is exactly what the memory track measures.

Concealment (open versus hidden builds, and where) is perhaps 15% of skill. IS-MCTS partly captures it, because an opponent sampling our hidden roads uniformly saps worse. No special reference player is needed.

## Creativity: competing plans and the strategy book
Four plans stay viable late:
1. **Trunk and cache:** fast open trunks and deep forward stockpiles.
2. **Shadow web:** redundant hidden roads, slow but resistant to both saps and Heaves.
3. **Raider:** companies, saps and mines against the enemy trunk, with assaults on cut-off companies.
4. **Frost discipline:** spreading traffic over parallel roads, or downhill loops, to stay under Heave thresholds.

Open positions are common. With one order, building a bypass, sapping an enemy link and marching to a Peak are often equally good, because they trade tempo, safety and denial differently.

Book principles, each with a case where it is wrong:
1. **"Build hidden near the front."** Wrong when a muster is next week and an open double build wins a Peak now.
2. **"Never let one road carry most traffic."** Wrong late, when no Heave remains that could ask about recent weeks.
3. **"Sap proven enemy roads first."** Wrong when a pending Heave will kill that road anyway; sap its sibling instead.
4. **"Assault only companies far from caches."** Wrong when the drop and muster arithmetic proves the nearby cache is empty.
5. **"Keep a company on your own trunk."** Wrong when a blockade of the enemy trunk starves two enemy Peaks.

## Learning: skill curve and records
Newcomers typically:
- build single open trunks and lose them to saps;
- ignore Heave exposure;
- forget which enemy roads were proven;
- over-reinforce instead of hauling.

A good player beats such a newcomer by about 8–12 points. Lessons from 3–10 games that transfer across deals:
- add redundancy before the thaws;
- time assaults to cache arithmetic;
- blockade chokepoints;
- value hidden builds near Peaks.

A load-0 record is about 4.8k tokens and shows routes, saps, Heaves and musters explicitly.

Two fixed scripted habits to exploit:
- **(a)** The opponent always retargets to its newest cache, so the same trunk edges recur in the record. Sapping the chokepoint the week before a muster gains about 3–4 points.
- **(b)** The opponent answers every sap with a mine next to its own company the following week, a sap-then-mine pattern visible in the log. Routing trains away and counter-sapping that edge gains about 2 points.

## Tracks served
- **Memory: 4.** Use-time Heave predicates and re-interpreted road proofs work well, but the load-1 note margin is thin.
- **Creativity: 4.** Four durable plans compete, and the single weekly order keeps many positions open.
- **Learning: 4.** There is a clear skill curve, lessons transfer across deals, and opponent habits show plainly in routes.

## Seat balance
- The map is point-symmetric.
- The first player alternates weekly for both haul order and orders.
- Komi of +0.5 goes to the player who was second in week 1; it is small because alternation already equalises tempo, and it removes ties.
- Target: 45–55% for either seat, to be verified in self-play.

## Why simple play loses
A greedy player, even with a correct posterior, marches to Peaks and builds open roads for the next muster. It gets sapped, heaved and starved, and it never invests in caches or redundancy. Random and first-legal players stall their trains. Each of these should score ≤30% against search.

## Closest existing games and how this differs
- **Crayon-rail delivery games and track-building delivery games.** These have public track and player-chosen delivery, no hidden construction, and no audits of traffic history.
- **Wargame supply tracing.** This is static and fully visible.
- **Benchmark games:**
  - *Firn Line / Glacier March*: hidden terrain is probed; here the hidden thing is rival construction, exposed by haulage.
  - *Hagmoss*: there, walks are reconstructed from footprints; here the trains are visible and the queried attributes are traffic × weather × current ownership.
  - *Stewards' Reel / Scionwood Fair*: these re-judge old events; here the judgement physically destroys today's supply network inside a positional supply war.
  - *Bonded Relay*: there, crates crawl along one road.

## Determinization sampler
From one player's view the unknowns are enemy hidden-build locations, train targets per retarget epoch, and mine locations. All chance is public, and cache counts are derived exactly.

1. **Collect evidence.** List positive evidence about hidden edges, each with a time window running from the last public destruction of that edge to the time of observation. List negative evidence (empty saps, stalls).
2. **Assign builds to evidence.** Match known build weeks to the required windows, earliest deadline first, checking by forward replay that each build was adjacent to the network when made.
3. **Place free builds** uniformly among legal edges with no negative evidence.
4. **Sample targets.** For each retarget epoch, enumerate the ≤48 candidate targets and keep those whose shortest paths reproduce the observed moves. If none remain, resample that epoch's free builds (up to 5 tries).
5. **Place mines** uniformly among legal edges that no later crossing or sap contradicts.
6. **Verify** musters and assaults by replay.

Cost: about 5 ms per sample at load 1, so a pool of about 50 worlds is reused per decision.

**Forgetful variants.** Steps 1–6 run on the retained lines only. Builds whose evidence is missing are placed from a prior over the count; present-only requires only that each enemy train stands on its own network.

## Size estimate
- **Decisions:** 130 / 440 / 670 / 1,100 at loads 0–3.
- **Branching:** about 6–22 options per decision. A site choice with more than 25 candidates is split into column, then row.
- **Action ids:** about 80 (48 sites or column/row, 4 directions × 5 order kinds, 9 trains, stop/reinforce/pass).
- **Events:** about 4–6 log lines per decision.
- **Playout cost:**
  - Shortest paths are cached and recomputed only when a road changes.
  - Load 0 playout: about 5 ms.
  - Load 1 playout: about 30–40 ms.

## Risks
1. **Thin note margin at load 1.** Remedy: raise S to 18 and shorten haul lines.
2. **Heave damage too random or too weak.** The threshold mix needs tuning to about 2–4 roads per card.
3. **Playout cost in Python near 50 ms.** Shortest-path caching is essential.

## Mechanics tags
supply tracing; network building; hidden construction; automatic logistics; sabotage/mines; blockade; use-time predicate audits; weather history; cache arithmetic; hard-evidence inference; point-symmetric map
