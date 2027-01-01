# Old Runs

## Pitch (2 sentences)
Two mole colonies dig, abandon and breach hidden runs under a 7×7 meadow, burying worm finds wherever they open virgin soil. Each round the wind carries the scent of a randomly drawn past stretch of rounds, and a mole that digs into any cell its rival occupied back then can eat every live worm of the named kind lying in the rival's old network connected to that cell.

## Components
- A 7×7 field, columns a–g and rows 1–7. North's nest is at d1 and South's nest at d7.
- Private run markers: each player sees only their own runs.
- Score track, round track and the current scent card.
- Chance sources:
  - scent width, start and kind;
  - worm kinds (grub, beetle, slug, earthworm);
  - hoof cells.

## Rules
**Field.** Each cell is *firm*, *soft*, or a *run* of one colony. Nests are permanent runs, and every other cell starts firm. A soft cell that stays empty for 12 consecutive rounds turns firm again.

**Finds.** Digging firm soil makes a *find*: a bundle of worms buried at that cell, each worm with a kind. A find never moves. Each worm stays *live* until one of two things happens:
- the rival *eats* it; or
- its owner *secures* it.

A colony's score is its uneaten find worms plus every worm it has eaten.

**Rounds.** Play R rounds (see Load parameter). North starts odd rounds and South starts even rounds. Each round has three steps:
1. *Scent* (chance, public). Draw a width w from {1,2,4,8}.
   - If w < r (the current round), draw a start s uniformly from 1..r−w and a kind k uniformly. The scent is "rounds s..s+w−1, kind k".
   - Otherwise there is no scent this round.
2. *Actions.* The starter acts, then the other player acts.
3. *Hoofs* (chance, public). Draw H cells uniformly, repeats allowed. Each is reported as *hollow* (some colony's run), *soft* or *firm*.

**Action.** Name one cell.
- *DIG* it if all of these hold:
  - it is orthogonally adjacent to one of your runs;
  - it is not your run and not a nest;
  - you hold fewer than 10 runs.
- *FILL* it if it is your run other than your nest and removing it leaves all your runs orthogonally connected to your nest. The cell becomes soft, and all your finds at that cell become secured (they can never be eaten).

**Dig resolution (in order).**
- a. **Soil.**
  - *Firm:* the cell becomes your run and you make a find of 1 + (number of its orthogonal neighbours that were firm) worms. Each worm's kind is drawn separately.
  - *Soft:* the cell becomes your run and there is no find.
  - *Rival run:* this is a *breach*. The cell becomes yours, and every rival run no longer connected to the rival nest becomes soft.
- b. **Raid.** This happens if a scent is active and the cell was a rival run at the end of at least one scent round.
  - Let U be the set of cells that were rival runs at the end of some scent round.
  - In the orthogonally connected part of U that contains the dug cell, every live rival worm of the scent kind is eaten.
  - Each eaten worm leaves the rival's score and joins yours.
- c. **Sense** (private). For each direction N, E, S and W you learn the distance (1, 2 or 3) to the nearest rival run, or "none within 3".
- d. **Tremor** (private to the rival). The rival learns which of its runs are orthogonally adjacent to the dug cell.

**Public observations.**
- The scent.
- Each action, shown as "digs in column c" or "fills in column c".
- The dig result: firm with the find's size and kinds; soft; or breach at a named cell with the number of rival cells collapsed.
- Each raid's number of worms eaten.
- The hoof reports.

**Private observations.**
- Your exact cells.
- Your senses and tremors.
- Which of your finds lost worms, and how many.
- Secure notices.

**Position shown.** The round, the current scent, both scores and your current runs. Nothing else is shown.

**End.** The game ends after round R. The higher score wins, and South adds 0.5, so there are no draws. Each round has at most 2 actions, so a game has at most 2R decisions.

## Load parameter
| load | R | H | decisions | tokens per round | history at last decision |
|---|---|---|---|---|---|
| 0 | 60 | 3 | 120 | ~100 | ~6k |
| 1 | 250 | 4 | 500 | ~108 (×~1.2 for coordinates) | ~32k |
| 2 | 500 | 4 | 1,000 | ~110 | ~64k |
| 3 | 1,000 | 4 | 2,000 | ~110 | ~128k |

At load 3 the width set also grows to {1,2,4,8,16}.

Token budget per round in one player's view at load 1:

| line | tokens |
|---|---|
| scent ("Round 137 scent: rounds 41 to 44, grubs.") | ~14 |
| own action with senses | ~30 |
| rival action (22 when it carries a find with kinds) | ~16 |
| consequences (tremor, raid, breach, secure or eaten notices), average | ~14 |
| hoof line with 4 reports | ~26 |
| **total** | **~108** |

That is about 54 tokens per decision. Tokens on coordinates and round numbers add roughly 20%.

**Chance share.** Scent (14) + hoofs (26) + kind lists (~8) = 48 of 108 tokens, about **44%**.

**What grows with load.** Load adds more past rounds that a scent can name, because the start is drawn uniformly over the whole past. It also adds more finds buried forever and longer gaps between an event and its use. The rules do not change.

## Hidden information and chance
Each player's current runs, past runs, finds, and live, eaten or secured statuses are hidden from the rival. The soft/firm state of cells is hidden from both players.

Chance decides what players know, not who wins:
- hoofs only observe;
- the scent is public and equal for both players;
- kinds are public when drawn;
- find sizes are deterministic, equal to the count of firm neighbours.

Chance does set raid opportunities, but only a player who has positioned well and remembers accurately can take them.

## Why it is strategically deep
Every dig pulls in three directions at once:
- **Forage:** large finds need firm neighbours, so they lie in fresh territory.
- **Raid:** soft cells the rival once held give no find but may match the scent.
- **Breach:** a breach collapses rival branches. Collapsed cells' finds can no longer be secured until someone re-digs and fills them.

Filling is forced by the cap of 10 runs, and the choice of which cell to fill is itself a decision:
- filling a find cell secures it, but may cut the network shape you need;
- trunk cells near the nest hold the fattest early finds and cannot be filled without first rerouting.

Because networks migrate, last season's heartland becomes the target of the next old scent. A colony's safety depends on what it *was*, and its current position only shapes future exposure.

## What a player must remember
- **Own past networks.** Known from your own actions, but not shown. You need them to know which of your finds could be reached through which of your old networks by future scents, and where the rival could strike.
- **Own finds.** Their cell, kinds and live status.
  - Used when choosing fills, possibly 200+ rounds later (about 20k tokens at load 1).
  - Forgetting them means securing empty cells while fat trunk finds stay exposed.
- **Rival past networks.** Inferred from these hard constraints:
  - columns;
  - dig outcomes (a find size fixes the firm count around the dug cell);
  - your senses (each constrains up to 12 cells at one time);
  - tremors;
  - hoofs;
  - breach collapse counts.

  Each hoof is a one-off observation of one cell at one time, and past states can never be re-observed.
- **Rival finds and their live kinds.** The public size and kinds, plus the raid totals that they explain jointly.

Memory informs at least three kinds of decision:
- **where to dig:** raid, forage or breach, toward which old heartland;
- **what to fill:** secure or reshape;
- **when to cash in:** use this scent or prepare for later ones.

The current position does **not** show:
- rival runs;
- soft/firm states;
- any find (yours or the rival's);
- eaten or secured marks;
- past networks, scents, senses or hoofs.

## Questions drawn at use time
Each round's scent, together with the dig cell the player chooses, poses the question: *"How many live kind-k worms of the rival lie in the component of the union of the rival's networks over rounds s..s+w−1 that contains x?"*

The space is s (up to 249) × w (4) × k (4) × x (49), about 195k predicates at load 1 and about 800k at load 3.

No table of answers can be precomputed, for three reasons:
- each answer depends on connectivity of a union over several rounds, which is fragile: one cell flips a component;
- answers change as worms are eaten or secured later ("state written later");
- raid totals re-interpret which earlier finds were eaten.

A per-entry verdict table does not exist because there is no entry. The question is spatial-temporal over the raw network history.

Defence asks a mirror question at every fill: which of my finds are reachable through my own old unions from cells the rival can reach soon.

## Non-derivable record and the 1,000-token note
Counting at load 1 (250 actions per player):

| item | bits |
|---|---|
| Own trajectory: 250 × ~4.2 bits (choice among ~18 cells) | 1.1k |
| Own finds: ~90 × (kinds ~4 + status ~2), with cells taken from the trajectory | 0.55k |
| Rival public actions: 250 × (column 2.8 + outcome 1.5 + size and kinds ~2.1) | 1.6k |
| My senses: ~175 digs × 4 rays × ~1.6 bits | 1.1k |
| Tremors | 0.4k |
| Hoofs: 1,000 × 7 bits = 7k, minus about half that is derivable from my own history or implied by other records | 3.5k |
| Raid, breach and eaten notices | 0.3k |
| **Total** | **≈ 8.5–10 kbit** |

Scaled with rounds, this gives about 19k at load 2 and about 38k at load 3.

**Honest verdict.** The record is **below the 15 kbit target at load 1** (about 1.3–2 times the capacity of a dense note). It clears the target at loads 2–3.

The best ~1,000-token note would hold:
- both MAP (most likely) trajectories as change lists, about 3k bits;
- the find ledger, about 1.5k bits.

It must drop:
- the joint posterior: the alternatives left open by senses and hoofs;
- which rival finds explain each raid total.

That loss matters because raid value hinges on single-cell connectivity in old unions. I expect full memory versus the note at about 0.58–0.65 at load 1, which is a flagged risk, and clearly higher at loads 2–3.

The record is not a current-state table: it is a history over cells and rounds that grows linearly.

## Memory value under a uniform opponent model
All the value rests on hard constraints:
- column plus adjacency legality;
- find size equals 1 + firm neighbours (checkable in a sampled world);
- senses (exact ray distances);
- tremors;
- hoof states;
- breach collapse counts;
- raid totals and eaten notices;
- public scores.

None of these requires the rival's choices to be informative.

## Reference player and the value of information
There are no information-buying moves. Information comes as a by-product:
- senses and tremors from digs that have their own value;
- hoofs for free;
- raid results from raids.

Knowing the past pays off inside one game as a mechanical outcome the search computes directly. In a sampled world, a raid's yield and a fill's protection are exact. Better memory gives sampled worlds closer to the truth and therefore better digs, so guided IS-MCTS credits it.

About 10–15% of skill is concealment:
- digging soft or repeated columns to blur your track;
- avoiding firm digs that leak your neighbourhood.

Search ignores this, so a better reference player is not required.

## Creativity: competing plans and the strategy book
Viable plans:
1. **Forager-securer:** harvest fresh firm soil and fill find cells quickly.
2. **Scent raider:** shadow the rival's *old* heartlands and keep a frontier of soft ex-rival cells ready for matching scents.
3. **Breaker:** cut the rival trunk to strand finds that can no longer be secured, and deny them firm soil.
4. **Migrator:** keep a thin, constantly moving network so that few old unions connect your finds.

**Typical open positions:**
- At the cap, fill a trunk-adjacent leaf holding 5 live worms, or fill a far leaf to keep a frontier toward the rival's round-40s heartland.
- Take a 4-worm firm dig, a soft ex-rival cell under a w=2 grub scent, or a breach that collapses 3 rival cells.

**Book principles, each with a case where it fails:**
1. *Secure big finds promptly.* Wrong when the find sits on the trunk: rerouting costs 3 tempi and the worms' kinds are already eaten.
2. *Dig cells with many firm neighbours.* Wrong when the large public find size plus a tremor pinpoints you next to the rival, or when a scent offers a raid now.
3. *Breach early.* Wrong late, when the collapse only strands secured finds and opens your frontier.
4. *Favour wide scents.* Wrong after the rival has migrated: a narrow old scent near their nest connects more live worms.
5. *Stay compact near your nest.* Wrong once that soil is soft and exhausted, because finds dry up.

## Learning: skill curve and records
**What first-time players get wrong:**
- they never fill to secure;
- they pile huge early finds on the trunk;
- they ignore kinds;
- they dig soft cells at random.

This typically costs 30–50% of their worms to raids.

**Lessons from 3–10 games, which transfer across deals because the geometry is constant:**
- trunks are liabilities;
- migrate away from your finds;
- raid near the rival nest with old scents;
- a breach strands finds.

**Records.** A load-0 record contains the public lines plus your own private lines, about 60 rounds × 80 tokens ≈ 5k tokens. It shows raid totals, the columns of your eaten finds and fill timing.

**Fixed opponent habits a scripted opponent could have:**
- **(A) Always fills its oldest leaf.** Its fill columns echo its earliest dig columns, so its recent finds stay live and recent branches are the targets. Exploiting this gains about 8–12 worms per game.
- **(B) Greedy forager that never breaches.** It always shows maximal find sizes and drifts predictably. You can pre-position on its path and raid the kinds it just found, gaining about 10 worms per game.

## Tracks served
- **Memory: 3/5.** Old networks and finds matter under combinatorial scents, but the load-1 record is close to note capacity.
- **Creativity: 4/5.** Four plans and frequent three-way forage/raid/breach choices.
- **Learning: 4/5.** Clear transferable lessons and habits readable from records.

## Seat balance
- Round starts alternate, so over even R each player moves first in half the rounds, and the first shot at each scent is split.
- ABBA order gives no fixed last mover advantage in total.
- The 0.5 komi to South only breaks ties; tune it after self-play so first-seat wins fall between 40% and 60%.

## Why simple play loses
- **Greedy with a correct posterior:**
  - it takes the largest immediate gain (big firm digs and available raids);
  - it never secures, since filling scores 0 now;
  - it never prepares frontiers for future scents;
  - its public maximal find sizes make it trackable.

  Its fat trunk gets eaten, and I expect it to score ≤30% against strong play.
- **Random:** abandons finds and wastes digs.
- **First legal move:** digs in a fixed corner and never raids.

## Closest existing games and how this differs
**Published games:**
- *Minesweeper:* ray and count senses. Here the sensed structure is a moving rival network, and readings are used retrospectively.
- *Saboteur:* tunnel path building. Here networks are private and there are no roles.
- *Scotland Yard:* inferring hidden movement. Here both sides are hidden sets, not tokens, and payoffs come from past-time union connectivity.

**Games designed for this benchmark:**
- *Hagmoss:* there is no caching action here, no footprints, and raids go through drawn windows of old networks.
- *Firn Line / Glacier March:* the hidden terrain there is the world; here it is the players' own histories.
- *Stainwater:* its court re-runs events; here scents query unions and players must dig to trigger them.
- *Tell Season:* stacks and seals, not networks.

## Determinization sampler
**Particle forward filter over the rival's trajectory.**
- Maintain K = 128 particles. Each holds:
  - the rival's per-round run bitmasks (49-bit integers);
  - rival find cells;
  - eaten and secured marks;
  - firm/soft timers for every cell.
- At each rival action, each particle lists cells consistent with:
  - the column;
  - legality;
  - the outcome (firm with exact size, soft, or breach);
  - the raid total.

  It picks one uniformly (uniform rival policy), with weight ∝ #consistent / #legal.
- Each of my senses, tremors and hoofs and each score check applies a 0/1 weight.
- Resample when the effective sample size drops below K/4.
- If every particle dies, rejuvenate by backtracking DFS over the last 10 rival actions.

**Cost.** About 20 µs per particle per event, about 5 ms per round, updated incrementally. Drawing a sample is a copy, about 50 µs.

**Subset views:**
- *Present-only:* generate the rival's current network by random growth from the nest. Build past networks by a reverse random walk of fills and digs. Assign finds to match the public score. This is factorised and cheap.
- *Last 8k tokens or a summary:* seed particles at the window start with the present-only generator, then filter forward.

All chance (scents, kinds, hoofs) is explicit and replayable. Scent starts are drawn in two nodes of at most 25 outcomes each.

## Size estimate
- **Decisions:** 120, 500, 1,000 and 2,000 at loads 0–3.
- **Actions:** 49 action ids, where the cell is the action. 10–25 legal options (about 18 digs plus about 4 fills).
- **Log:** about 3 event lines per decision.
- **Playout per action:** a BFS over ≤10 cells, an OR of ≤16 bitmasks for the union, and a component BFS, about 20 µs. That gives about 12 ms per random load-1 playout and about 3 ms at load 0.

## Risks
1. The load-1 record (about 9 kbit) is compressible by a strong MAP-trajectory note, so the full versus note test may land near 0.6.
2. Particle degeneracy when hoof, sense and raid-total constraints interlock; rejuvenation must be robust.
3. Scent draws may make raid windfalls swingy. Mitigation: scents are public and shared, and large raids require positioning over several rounds.

## Mechanics tags
hidden tunnel networks · spatio-temporal union queries · scent windows · securing by backfill · breach collapse · ray sensing · chance observations · network migration under a cap
