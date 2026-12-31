# Hagmoss

## Pitch (2 sentences)
Two poaching gangs creep across a fog-bound moor. Each gang caches pelts in secret and raids the other's caches. Footprints are anonymous, stamped with the round they were made and overwritten by later walkers, and random fog lifts expose them only now and then. To find a rival's cache from six nights ago, a player must rebuild the rival's walk from scattered, ambiguous traces seen across the whole game.

## Components
- Board: a 6×5 grid of nodes N1–N30 with printed terrain.
- Each player has 2 hidden walkers, A and B, tracked on a private screen.
- Pelt markers.
- Stash tokens, each labelled with the round it was placed.
- Hidden ground marks on the 20 trackable nodes.
- Fog deck: 11 line cards (5 rows, 6 columns), drawn with replacement.
- Score track.

## Rules
**Board.** Nodes are numbered six per row, top to bottom. Adjacency is orthogonal. Terrain by row (S stone, H heather, B bog, M meadow; L is a lair, which counts as stone):
- R1 N1–N6: L1 H B S H B
- R2 N7–N12: H S M B S H
- R3 N13–N18: B M S S M B
- R4 N19–N24: H S B M S H
- R5 N25–N30: B H S B H L2

The layout is point-symmetric. P1's lair is N1 and P2's lair is N30. H, M and B nodes are *trackable*.

**Length.** The game lasts K nights of 30 rounds each, with K = 2/8/16/32 at load 0/1/2/3. P1 starts round 1 of odd nights and P2 starts round 1 of even nights. The start player then alternates every round.

**Night start.** Both walkers of each player stand in their own lair with no pelts. Ground marks persist from earlier nights. In night 1 every node is "untrodden".

**Half-round.** Each round has two half-rounds:
1. *Fog lift (chance).* One of the 11 lines is drawn uniformly. For every trackable node in that line, both players see its mark: "untrodden" or "tracks R*r*". Bog marks also add "toward N*y*". The owner of a mark is never shown.
2. *Action.* The active player takes one action with one walker.

**Actions** (walker at node x; no walker may ever enter the opponent's lair):
- **Move** to a neighbour y. If an opponent walker is on y, it is a *bump*: your walker stays where it is and the public line names both nodes.
- **Pounce** on a neighbour y. Your walker moves to y. Each opponent walker on y is caught: you score +1, plus +1 more if it carried a pelt. The pelt is destroyed and the caught walker returns to its lair. The node and result are public.
- **Take** (on a meadow, carrying nothing): gain a pelt.
- **Stash** (carrying a pelt, not on a meadow or lair): place a stash labelled *r* at x.
- **Read**: privately learn the marks of x and its neighbours, including owner and walker.
- **Dig** (not in a lair): every opponent stash at x is removed and you score its value. The node, result and labels are public.

When a walker leaves a trackable node by moving or pouncing, that node's mark becomes the current round (bog marks also record the destination). This replaces the older mark.

**Public lines.** Each action is announced with the player, the walker letter and an action class.
- Move, bump, pounce and dig are announced as above.
- Take, stash and read all appear only as "works".
- Entering a bog adds "splash".

**Private lines.**
- You see your own action in full.
- You see your read results.
- "Your walker X hears a step" appears whenever an opponent walker enters a node adjacent to X.

**Dawn** (after round 30). Carried pelts are lost and walkers return to their lairs. This leaves no marks.

**End.** After night K, each player's total is their track points plus their surviving stashes. A stash labelled in nights 1..K/2 is *seasoned* and worth 3; later stashes are worth 2. P1 adds ½, because P2 makes the game's last action. Higher total wins, so draws are impossible. The game always ends after exactly 30K rounds.

**Position shown.**
- Shown: terrain, night, round, active player, score track, your walkers' nodes and pelts, and your surviving stashes (node and label).
- **Not shown:** any ground marks, past fog lifts, opponent walkers, pelts or stashes (or their count), which opponent "works" were takes, stashes or reads, your own past positions, and past hearing, bumps, pounces and digs.

## Load parameter
Only K changes. More nights add opponent stashes on the same persistent ground, more seasoned stashes (all from the first half), and longer delays between a stash and the endgame raid.

Log per round, from one player's view:

| Source | Tokens |
|---|---|
| 2 fog lines × ~35 (about 3.7 trackable nodes each, e.g. "N10 bog tracks R15 toward N11;") | 70 |
| Own action line ("Round 17: you move A from N14 to N15 (heather); your tracks remain on N14.") | ~20 |
| Opponent public line | ~12 |
| Read results (~40 tokens on ~25% of own turns) | ~10 |
| Hearing (~11 tokens, ~45% of rounds) | ~5 |
| Bumps, pounces, digs, catches | ~8 |
| **Total** | **≈128 per round** |

There are 2 decisions per round, so about 64 tokens per decision.

| Load | Nights | Rounds | Decisions | History at last decision |
|---|---|---|---|---|
| 0 | 2 | 60 | 120 | ≈7.7k |
| 1 | 8 | 240 | 480 | ≈31k |
| 2 | 16 | 480 | 960 | ≈61k |
| 3 | 32 | 960 | 1,920 | ≈123k |

## Hidden information and chance
- **Each player privately knows:** their own walker positions and pelts, their own stashes, their read results and their hearing.
- **Revealed gradually:** footprint stamps (through public fog and private reads), and opponent positions (through splashes, hearing, bumps, pounces, digs and catches).
- **Chance:** the only chance is which line the fog lifts (11 outcomes, twice per round). It decides only what is seen, never a payoff.
- **Reveals by choice:** reads and digs are optional. Neither forces a player to reveal their own items. Bumps and failed pounces leak position involuntarily.

## Why it is strategically deep
Several plans are viable:
- **Harvester:** fast pelt cycles at the two home meadows, stashing in stone pockets (N4, N8, N11, N15). Stone leaves no departure mark, but stone is where diggers look first.
- **Ambusher:** pounce on meadows after splashes or hearing. A miss publicly reveals your walker.
- **Archivist:** spend actions reading, then use the last nights digging seasoned 3-point stashes.
- **Decoy:** "work" on plausible stash nodes without stashing, or double back to overwrite your own tell-tale stamps.

Key tensions:
- Reads and digs cost tempo, and every dig announces where your walker is.
- Take, stash and read look identical publicly, so a "works" event is a stash only if the walker was carrying a pelt off-meadow. Telling which events were stashes requires reconstructing that walker's carry chain.
- Seasoned stashes are worth the most but their evidence is the oldest.

Reading the opponent:
- Their dig targets show which of your traces they have decoded.
- Their routing around fog-exposed areas shows which nodes they consider burned.
- A failed dig pins their walker, which creates a pounce window.

## What a player must remember
At load 1 a night is about 3.9k tokens, so an 8k-token window covers about the last 2 nights.

1. **Opponent "works" events (round, walker).**
   - When: appear throughout the game.
   - Used: in the final nights for digging, about 25k tokens later at load 1 and about 115k at load 3.
   - Cost of forgetting: no basis for raiding seasoned stashes, a swing of 3 per stash, typically 10+ points per game.
2. **Opponent move timeline per walker-night** (which rounds each walker moved, splashes).
   - Needed to turn any anchor into a stash candidate set, because the stash lies within k steps of an anchor.
   - Same delay as item 1.
3. **Fog and read stamps.**
   - A foreign stamp r on node x means that round r's opponent mover left x in round r. A stale stamp means no departure from x since then.
   - Used: until the end of the game.
4. **Your own past positions.**
   - Marks are anonymous, so you can only tell whether a revealed stamp is yours if you remember leaving that node in that round.
   - Rarely-trodden nodes keep old stamps that are re-shown for nights.
   - Cost of forgetting: misattributed marks and wasted digs.
5. **Hearing lines.** These are meaningful only together with where your walker stood at that round.
6. **Catches, bumps, failed pounces and opponent digs.**
   - These are exact anchors that re-interpret earlier events of the same night.
   - Example: "B caught carrying a pelt at R50" means B's works at R44 was a take, so its works at R38 was not a stash.
7. **Your failed digs.** These are exclusions, and they explain away alternatives (see the next section).
8. **What the opponent has seen of your trails, and where they dug.** This tells you which of your stashes are exposed, and so where to lurk for their diggers.

The position shows none of these.

## Why it is hard to summarise
**Best ~1,500-token note:**
- Your last departure round for each of the 20 trackable nodes (~100 tokens).
- A current-night belief for each opponent walker (~60 tokens).
- For each unresolved opponent "works" event: label, P(stash) and its top 3 nodes with weights (~20 tokens each).
- A short exposure list for your own stashes.

**How the note scales.** There are about 5 ambiguous works events per opponent night.

| Load | Open items | Note tokens | Fits? |
|---|---|---|---|
| 1 | ~40 | ~800 | Fits |
| 2 | ~80 | ~1,600 | No |
| 3 | ~160 | ~3,200 | No; must drop half, including seasoned candidates |

**What the note loses:**
- **(a) Joint structure.** Within a walker-night the pelt chain couples events: exactly one of R38/R44/R47 was a stash. A failed dig at N8 should shift weight from R38's candidates to R47's. Per-event marginals cannot do this.
- **(b) Re-interpretation.** A late anchor about an old night (a stale stamp on a remote node, an opponent dig, a catch) can only be propagated with that night's move timeline, which the note has discarded.
- **(c) Exposure judgement.** This needs your full past path joined with the full public fog history.
- **(d) Coarse weights.** Rounded probabilities compound errors.
- **(e) Unknown relevance.** When a fog line shows "N12 tracks R44", its value depends on events that have not happened yet (a later carry revelation or a dig).

**Memory-aid table** (all anchors, exclusions, works events, digs and your own path). Honestly, this would capture nearly everything. It is essentially the history with the phrasing stripped. At load 1 it is about 2.5–3k tokens, and at load 3 about 10k. So it is over the note budget at every load. The game's difficulty is the joint path inference over that table, not any single fact in it.

**Expected gaps:**
- A recency-8k player loses every seasoned stash.
- A good note recovers most of the full-history edge at load 1, but clearly less at loads 2–3.

## Seat balance
- **Starts:** starts alternate every round, and night starts alternate too. Each player starts 15 rounds per night and opens half the nights, so neither side is consistently first to the meadows.
- **Map:** the map is point-symmetric.
- **Last action:** P2 makes the game's final action, an unanswerable dig. P1 receives ½ for this.
- **Komi tuning:** ½ is the smallest integer-free tie-break. If self-play shows P2 above 55%, raise the komi to 1½ (half a stash unit). Dig luck is spread over many digs, so the komi should stay small.

## Why simple play loses
- **Greedy (maximise points now).** Stashes earn nothing immediately, so it pounces or digs at random. If stashes are counted as points, it stashes at the first legal node next to meadows, where the stashes are trivially raided. It never reads.
- **Random.** It rarely completes a take→stash cycle before dawn, and its blind pounces and digs broadcast its position.
- **First-legal.** It oscillates near the lair and scores about 0.

Deep search gains through a chain of steps, none of which pays immediately:
- route through stone;
- disguise takes as reads;
- infer carry chains;
- dig at the right time (late, at high-posterior seasoned nodes).

## Closest existing games and how this differs
- **Fury of Dracula:** a fixed-length trail of one hunted player, revealed by contact.
- **Letters from Whitechapel and Specter Ops:** one hidden mover hunted by a team.
- **Battleship:** guessing hidden placements by digging.

Hagmoss differs in four ways:
1. Both sides hide and both seek, symmetrically.
2. Traces are a shared, overwritable ground state with absolute round stamps. They are anonymous, so telling them apart requires your own remembered path, and they are exposed by random public fog lines rather than by contact.
3. The real targets are caches whose very existence is masked ("works"), and whose value depends on age.
4. Catching is secondary.

There is no betting, bluff-calling or forced reveal.

## Determinization sampler
For each opponent walker w and night n, build a chain over the rounds in which w acted. These rounds are known from the public lines; there are about 15 per night. The state is (node, pelt), giving 60 states.

**Transitions follow the public action class:**
- Move: to a neighbour, landing on bog exactly when the line says "splash", and not onto my walker's node, since that would have been a bump.
- Bump, pounce and dig: the node is given exactly.
- Works: take is 0→1 on a meadow, stash is 1→0 off a meadow/lair and records the stash location, read leaves the state unchanged.
- Caught or dawn: reset to the lair with no pelt.

**Unary evidence factors:**
- Hearing and no-hearing, given my known positions.
- My failed pounces and my unbumped moves (exclusions).
- Fog and read stamps:
  - A foreign stamp r means w was at x at round r, if w was the mover in round r. Attribution is exact: only one walker can be on a node, and my own departures are known.
  - "No departure from x during (r, T]" is applied to every chain the interval covers.
- My digs: "nothing" forbids stash transitions at x for earlier unfound stashes; found labels force a stash at x.

All constraints factorise per chain, so forward filtering followed by backward sampling gives an exact sample under a uniform (or policy-weighted) action prior. No whole-game rejection is needed.

**Cost:** about 60 states × 8 transitions × 15 steps ≈ 7k operations per chain. Load 3 has 64 chains, about 0.5M operations vectorised. Only chains with new evidence are recomputed, so a typical call takes a few milliseconds.

**Forgetful mode:**
- Forgotten fog draws are redrawn uniformly; their contents then follow the sampled paths.
- Forgotten opponent lines are resampled as a (walker, class) sequence from a prior, then passed through FFBS.
- Forgotten private lines simply drop their factors.

## Size estimate
| Load | Decisions | Chance nodes |
|---|---|---|
| 0 | 120 | 120 |
| 1 | 480 | 480 |
| 2 | 960 | 960 |
| 3 | 1,920 | 1,920 |

- **Action ids:** 2 walkers × (4 moves + 4 pounces + take + stash + read + dig) = 24 ids.
- **Legal options:** 5–22 per decision, average about 16. Chance branching is 11.
- **Events per decision:** about 3–4 lines.
- **Playout:** O(1) per action with lazy text, so a random load-1 game takes about 3–6 ms in Python.

## Risks
1. **Too transparent.** Two fog lifts per round plus splashes may localise walkers so well that stash locations resolve within the night. A fact table would then suffice and the memory gap would shrink. To fix this: lift fog once per round with richer lines, add stone, or show only "old tracks" for previous nights.
2. **Weak memory gap at load 1.** A disciplined marginal note may recover most of the value. The gap may only become clear at loads 2–3.
3. **Endgame swings.** Final-night dig frenzies and catches could add variance or a last-mover edge beyond what the ½ komi covers. This must be checked in self-play, along with whether 10-simulation play is punished enough.

## Mechanics tags
hidden movement (both sides), anonymous time-stamped overwritable trails, random public fog reveals, private scouting, masked action classes, hidden caches and raiding, ambush/pounce, carry-chain inference, persistent hidden world across nights, age-weighted scoring, exact per-walker FFBS determinization
