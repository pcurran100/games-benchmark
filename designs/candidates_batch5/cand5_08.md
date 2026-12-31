# Waystone Vigil

## Pitch (2 sentences)
Two bands of pilgrims walk dealt itineraries around a ring of shrines. Every turn each player must reveal one step of one pilgrim's itinerary: a future step, which becomes a scoring vow that the rival can waylay, or a past step, which is testimony at a surprise Assize about who kept vigil at a random shrine on a random old round.

## Components
- A ring of 8 shrines A–H. A is next to B and H. Each shrine has a waystone whose top carving is Red, Blue or bare. Only the top carving is visible.
- Two bands, Red and Blue, each with 8 pilgrims (R1–R8, B1–B8).
- Itinerary cards for every pilgrim, one per step. A pilgrim's sealed trail holds its executed cards face down.
- Score track.

## Rules
**Itineraries.** Each pilgrim's itinerary names one shrine per step: step 0, 1, 2, and so on. Two consecutive steps name either the same shrine (the pilgrim rests) or adjacent shrines (it walks).
- Setup: chance deals step 0 uniformly over the 8 shrines. It then deals steps 1–5 as rest, clockwise or anticlockwise, with probability 1/3 each.
- At the end of round t, chance deals step t+5 of every pilgrim the same way.
- Owners see their own cards for steps ≥ t and see where their pilgrims stand.
- Once a step is executed, its card goes face down into the sealed trail. Nobody may look at a sealed trail, the owner included.

**Round t (t = 1…R).** Red leads odd rounds and Blue leads even rounds.

1. **Assize.** In rounds where t ≥ 8 and t is divisible by 3, chance draws a past round r (uniform over 1…t−4) and a shrine s. Both are announced.
2. **Turns.** The lead player takes a turn, then the other player. A turn has two parts.
   - a. **Reveal (mandatory).** Choose exactly one:
     - **Proclaim.** Turn face up one unrevealed step k of one of your pilgrims, with t ≤ k ≤ t+2 (in Assize rounds, k ≤ t+1). This creates a vow at that step's shrine, worth 1 + (k − t).
     - **Testify** (Assize rounds only). Name any one of your pilgrims. Its step-r shrine is announced. If that shrine is not s, it is a false witness and you lose 3 points.
   - b. **Swap (optional).** Exchange the unrevealed steps t+1 and t+2 of one of your pilgrims. This is allowed only if the two steps differ and the itinerary stays legal. The pilgrim and the step numbers are announced; the shrines are not.
3. **Walk.** Every pilgrim moves to its step t. Each pilgrim is announced as "walks" or "rests". Owners privately see where their own pilgrims arrive.
4. **Vows.** Resolve every vow due at step t, at its shrine s:
   - If both bands have a vow at s, both vows are void.
   - Otherwise, if an opposing pilgrim stands at s, the vow is **waylaid**. The opponent scores the vow's value and carves their colour on s. The lowest-numbered opposing pilgrim at s is named.
   - Otherwise the vow is **kept**. The owner scores its value and carves their colour on s.
5. **Ruling.** This happens in an Assize round only if at least one testimony that round was true. The ruling names every pilgrim, of either band, that stood at s on step r.
   - If only one band had pilgrims there, that band scores 5.
   - If both bands had pilgrims there, the band with more pilgrims there scores 5.
   - If the counts are tied, the band whose colour topped s at the start of round r scores 5. If s was bare at that moment, nobody scores.

**End.** The game ends after round R, where R = 32 / 128 / 256 / 512 for load 0 / 1 / 2 / 3. The higher score wins. If scores tie, the band holding more waystone tops wins; if that also ties, the game is a draw.

**Visible position.** Each player sees:
- the round number, the lead player and the scores;
- the 8 waystone tops;
- the current Assize (r, s), if any;
- all face-up proclaimed steps that have not yet executed, of both bands;
- their own unrevealed steps t…t+5 and their own pilgrims' current shrines.

Everything else exists only in the log.

## Load parameter

| load | R | Assizes | decisions | history tokens at last decision |
|---|---|---|---|---|
| 0 | 32 | 8 | ≈125 | ≈7.5k |
| 1 | 128 | 40 | ≈500 | ≈31k |
| 2 | 256 | 83 | ≈1,000 | ≈62k |
| 3 | 512 | 168 | ≈1,990 | ≈124k |

**Decisions per round.** Each round has 2 reveals and about 1.9 swap decisions; a swap decision is skipped when only "pass" is legal. That gives about 3.9 decisions per round.

**Log tokens per round, from one player's view:**

| Lines | Tokens |
|---|---|
| 2 reveal lines × 17 | 34 |
| 2 swap/pass lines × 11 | 22 |
| 16 walk lines × 6 ("Round 40: B3 walks.") | 96 |
| 1 private arrival line | 36 |
| ≈2 vow results × 17 | 34 |
| Assize announcement + ruling (≈55 tokens every 3 rounds) | 19 |
| **Total** | **≈241** |

At about 3.9 decisions per round, this is ≈62 tokens per decision.

Load raises R and nothing else, so the number of old rounds that an Assize can name grows with load. At load 1, 2,048 pilgrim-steps are hidden; at load 3, 8,192.

## Hidden information and chance
- **Hidden from the opponent:**
  - every unrevealed step of your itineraries, past and future (horizon up to t+5);
  - your pilgrims' current shrines.
- **Hidden from yourself:** your own executed steps (the sealed trail). You know them only from your private arrival lines in the log.
- **Chance:**
  - itinerary deals;
  - Assize (r, s) draws: a size-weighted block of rounds, then a round within the block, then a shrine.

Chance decides what can be proven and when. It does not decide who scores: scores come from vow choices, interceptions and testimony judgement.

## Why it is strategically deep
- **Vow timing.** A vow at offset 2 is worth 3 points. But the rival can swap a nearby pilgrim into it, possibly with two swaps over two rounds, and then they score instead. A vow at offset 0 is safe from swaps but worth only 1, and it can still be waylaid by an opposing pilgrim already scheduled there.
- **Lock-in.** Proclaiming a step means you can no longer swap it.
- **Carvings as investment.** Every kept vow changes a stone top. Stone tops matter twice: for future tied Assizes that name this period, and for the final tiebreak.
- **Testimony versus vows.** Testifying gives up that round's vow, worth about 2 points. It also pins one of your pilgrims' positions, which the rival uses to smooth their estimate of its whole walk. A true testimony can still hand the rival 5 points if they had more pilgrims at s.
- **Viable plans:**
  - Hunter: keep pilgrims secret, proclaim short vows, and swap into the rival's long vows.
  - Carver: chain kept vows at shrines your pilgrims linger near.
  - Witness: proclaim little-informative steps and cash many Assizes.
- **Reading the opponent.** The rival's possible positions come from:
  - their walk/rest record;
  - their proclaimed anchors;
  - exclusions: wherever a vow of yours was kept, no opposing pilgrim stood there.

  You need this to avoid waylays now and to judge pilgrim counts at old rounds later.

## What a player must remember

1. **Own past positions** (8 pilgrims × all rounds).
   - When it appears: private arrival lines, every round.
   - When it is used: at Assizes, typically 40–120 rounds (10k–29k tokens) later.
   - Cost of forgetting: guessing a witness is correct 1/8 of the time, so testimony becomes unusable. Each Assize where you were present (66%) is worth up to 5 points.
2. **Stone-top timeline** (which colour topped each shrine, and from when).
   - When it appears: vow result lines.
   - When it is used: tied Assize contests (about 12% of Assizes) and interpreting old exclusions.
   - Cost of forgetting: a 5-point coin flip in each tied contest.
3. **Opponent evidence near every old round:** walk/rest bits, proclaimed anchors, named waylayers, kept-vow exclusions, rulings.
   - When it is used: judging whether to testify when the rival may have more pilgrims at (s, r). A wrong call swings 10 points (you lose 5 you could have taken, or you hand them 5).
4. **Recent opponent evidence.** Used for waylay risk and swap interceptions over the next few rounds.

**Re-observation.** Each pilgrim-step is publicly pinned at most once, by a proclamation, testimony, ruling or waylay naming. About 20% are ever pinned. No pilgrim's location is ever shown on the table.

**The position does NOT show:**
- any executed step, your own included;
- past vows or their outcomes;
- past swaps;
- the walk/rest record;
- testimonies and rulings;
- the history of stone tops;
- which shrines were bare when.

## Late-reference mechanism
Each Assize names a uniformly random old round r and shrine s, drawn long after the fact. Deciding it needs four raw facts about that moment:
- where all 8 of your pilgrims stood (sealed trail);
- the rival's evidence around r, within about ±6 rounds;
- which colour topped s then;
- which pilgrims were already pinned.

When round r was logged, nothing marked it or s as special. A note writer must therefore keep every round's raw facts for all 8 shrines, or lose the matching fraction of Assizes.

Later testimonies and rulings also reinterpret earlier evidence. A pin at round r reshapes the smoothed walk on both sides of r, which changes the right decision at a later Assize on a nearby round.

## Sufficient statistic and the 1,000-token note
The minimal decision-sufficient summary is the raw evidence sequence. Exact smoothing queries at arbitrary old rounds, with future pins still to come, cannot be reduced to a filter state.

**Load-1 estimate, in a dense packed code:**

| Item | Tokens |
|---|---|
| Own positions (1,024 letters) | ≈410 |
| Opponent walk bits (1,024) | ≈340 |
| Vow records (≈256 × pilgrim/step/shrine/outcome) | ≈1,280 |
| Named waylayers and rulings | ≈320 |
| **Total** | **≈2,350** |

In any readable format the summary is ≈3,500 tokens. At load 2 it is ≈4.7k dense, and at load 3 ≈9.5k.

Honesty: in the densest code, load 1 sits under 3,000 tokens. It is still well above 1,000.

It is not a current-state table. The parts that matter most concern old rounds, and they are re-read through later pins.

**Best 1,000-token note.** It keeps own positions (410) and a stone-top timeline trimmed to about 550 tokens, and drops nearly all opponent evidence except the last few rounds. The cost:
- In contested Assizes it falls back on the prior (P(rival has at least one pilgrim at s) = 0.66; P(at least 2) = 0.26) instead of the posterior. It misjudges about 30% of contested cases, at 10 points each.
- It loses about half the tied-top cases.

Estimated loss: 12–18 points per game at load 1, from about 230 vow points plus about 150 Assize points shared between the players. Expected win rate for full memory against this note: 0.62–0.70.

**Printed memory-aids table.** It would list own positions per round and stone-top intervals: the two compact tables. It cannot hold the opponent posterior without the raw evidence.

## Memory value under a uniform opponent model
All of the memory value comes from hard constraints:
- own arrivals;
- announced walk/rest bits;
- proclaimed shrines;
- exclusions from kept vows;
- named waylayers;
- rulings;
- false-witness reveals;
- deterministic stone tops.

The rival's choices of which step to proclaim or swap are never needed as evidence.

## Forced reveal: what the choice does
- **Proclaiming:**
  - creates a vow worth 1–3 points;
  - carves a stone top that later Assize ties depend on;
  - locks the step against your own swaps;
  - pins your pilgrim, which tightens the rival's estimate of its route for several steps around it and exposes your count at future Assizes on those rounds.
- **Testifying** cashes the past and triggers a ruling that names everyone present.

**No reveal is always harmless.**
- Offset-0 steps may already be revealed.
- Steps may sit where the rival likely stands, so they would be waylaid.
- Long vows invite swaps.
- Every pin feeds future Assizes.
- In Assize rounds, the rival's earlier testimony can make your own testimony worthless.

**What a reveal tells the rival:**
- Through hard constraints: one exact position, plus the consequences of smoothing.
- Only through "why that one?": that your other near steps are risky. Search ignores this.

## Reference player
IS-MCTS samples opponent walks from the exact posterior. With those samples it sees:
- waylay risk;
- interception chances;
- Assize pilgrim counts;
- the value of carvings.

What search misses is the information value of its own pins to the rival. I estimate that pure concealment or signalling is 15–20% of reveal skill.

**Small exact version.** One pilgrim per band, a ring of 4, 6 rounds, offsets 0–1, one Assize at round 5. This has roughly 3×10⁵ information sets per player and is solvable with MCCFR.

The memory filters run with search unchanged.

## Seat balance
- **Lead advantage:** the lead player testifies first.
- **Follower advantage:** the follower sees the lead's vows and testimony and can swap into them that same round, and the follower's offset-1 vows face no swap that round.

Lead alternates every round. R is even, and Assize rounds alternate between Red and Blue leading, so both effects cancel. Komi is 0, to be tuned if self-play leaves either seat outside 45–55%.

## Why simple play loses
- **Greedy:** takes 3-point vows that get swapped into, and testifies whenever present, handing contested Assizes to the rival.
- **Random:** false witness 7/8 of the time.
- **First-legal-move:** always proclaims R1 at offset 0 and never testifies.

Each concedes most Assize points and all interceptions.

## Closest existing games and how this differs
- **Scotland Yard and Letters from Whitechapel** (hidden movement with reveals). Here:
  - both sides are hidden;
  - routes are dealt programmes, not free moves;
  - the owner chooses which step to reveal, including future and past steps;
  - reveals score as vows;
  - nobody is pursued or captured.
- **Colt Express and RoboRally** (programmed moves). Their programmes are revealed in execution order, not chosen position by position.
- **Benchmark designs:**
  - Hagmoss: walks are reconstructed from anonymous footprints for cache raids. There are no caches or footprints here, and observations come from the owner's own reveals.
  - Leat Assize and Spurious Hands: they inspired the late-reference idea, but their core loops are measurement petitions and provenance.
  - Lamproom Inquest: its testimony is free and can be false; here every reveal is forced and truthful.
  - Bellpit Firing: its schedules are cyclic kiln timetables, not walking routes with vows.

## Determinization sampler
Each opponent pilgrim is a separate Markov chain over 8 shrines:
- Prior: step 0 uniform. Each transition is a move of ±1 with probability 1/2 each if the pilgrim is announced as walking, stay if announced as resting, and stay/±1 at 1/3 each if the bit is unknown (forgotten, or a future step).
- All evidence is unary per step: anchors (shrine known) and exclusions (shrine ruled out).
- Procedure: forward-filter, then sample backwards (FFBS) through step t+5, including future proclaimed anchors. Pilgrims are independent given this evidence.

**Cost:** filtering once per decision is about 25k multiply-adds (≈1 ms in numpy). Each sampled world takes about 0.4 ms.

**Forgetful variants:**
- Use only the remembered lines.
- Sample their own past positions the same way, anchored at their own current shrines.
- Forgotten stone tops are drawn from a backward Markov chain starting at the current top. This is approximate and affects only tie rulings.

## Size estimate
- Decisions per game: 125 / 500 / 1,000 / 1,990 at load 0 / 1 / 2 / 3.
- Branching: reveal 16–24 options, swap 3–9 options.
- Action ids: 24 proclaim + 8 testify + 9 swap/pass = 41 player ids. Chance outcomes are at most 27 per node.
- Events: about 4 log lines per decision.
- Playout at load 1: about 1,400 nodes in total, 768 of them deal nodes (27 outcomes, 3 pilgrims each). Estimated ≈25–35 ms in lean Python.

## Risks
1. **Compressibility.** The densest load-1 summary is about 2.3k tokens. A clever note keeping own positions plus stone tops may hold the full-memory player to about 0.60. Fix: Assizes every 2 rounds, or a ring of 10 shrines.
2. **Thin vow play.** If interceptions turn out rare, the vow game may become a mechanical choice of offset. Tune vow values or allow swaps of steps t+2 and t+3 as well.
3. **Playout time** near 50 ms because of deal nodes. Fix: deal lazily, only for steps that are actually queried.

## Mechanics tags
forced-reveal, hidden-programme, owner-chosen plan disclosure, vow scoring, interception by reorder, late-reference assize, sealed own history, HMM smoothing, majority contest, alternating lead
