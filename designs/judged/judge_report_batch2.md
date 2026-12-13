# Judge report: batch 2 (cand_11 to cand_20)

Role: a strict board-game historian and game theorist reviewing for a benchmark of original games (JUDGE_SYSTEM). Task: JUDGE_USER with k_min=4, k_max=6.

Two extra criteria apply to this batch:
- **Diversity against the 7 implemented batch-1 games:**
  - Lamplight Ledger: shared rotating ring pointer, peek-and-swap, secret double-scoring colour.
  - Calving Season: take-it-or-leave-it pricing.
  - Turning Point: pendulum, simultaneous gusts, face-down area majorities.
  - Cinder Stacks: spreading fire on a 5x5 grid.
  - Index Fossil: column stacking toward a secret sequence.
  - Mirror Locks: coupled water levels, secret charters.
  - Rumour Rose: tug-of-war needle on a ring.
- **The automatic filters from BATCH2_LESSONS:**
  - skill gradient: the strong agent must win at least 65% against the weak one;
  - seat balance: the first player wins 40-60%;
  - greedy one-ply play must be clearly beatable;
  - no degenerate loops.

## Per-candidate assessment

### cand_11 Notch & Foil
- **Closest known:** Modern Art / Hab & Gut (market manipulation), plus the simultaneous commitment of Hol's der Geier-style games. Scarcity pricing combined with a public magnitude and a delayed hidden identity is fresh. Originality 4.
- **Depth (3):**
  - The tension between crashing a good and scoring in it is real.
  - Every round is a simultaneous move, though. Simultaneous guessing pushes play toward mixed strategies, where determinized MCTS is weak and the gap between a strong and a weak agent shrinks. This is a serious skill-gradient risk.
  - INFORM (discard a card to learn a count) looks like a weak option.
- **Chance:** the deal of goods and quantities matters, but chance is acceptable. chance_ok yes, borderline.
- **Implementable (4):** clear and finite, with an easy rejection sampler.
- **Verdict:** ACCEPT, not selected. The simultaneous core is the main risk for the skill-gradient filter, and simultaneous hidden commitment partly overlaps Turning Point.

### cand_12 Silt & Stargazers
- **Closest known:** Minesweeper-style deduction crossed with worker placement. The flood order is a hidden permutation that is revealed on a fixed clock (Forbidden Island also sinks tiles, but publicly and at random). Originality 4.
- **Depth (3):** plausible.
  - Sow and harvest timing.
  - Survey for information.
  - Denial by occupying fields (one farm per field).
  - Feints, such as sowing a low field and harvesting it just before it floods.
  - The risk is that a fairly mechanical policy is near-optimal: "sow on known-high fields, harvest one round before the flood".
- **Chance:** which elevations you are dealt is a moderate edge. Surveys and inference can offset it. chance_ok yes.
- **Implementable (5):**
  - exactly 28 decisions and 25 action ids;
  - trivial rejection-free sampler;
  - monotone clock, so no loops;
  - snake order plus alternating start plus komi gives a lever for seat balance.
- **Verdict:** ACCEPT, selected (rank 5). The "timed hazard clock" mechanic is absent from batch 1.

### cand_13 Rungs & Wires
- **Closest known:** Thebes (time spent for knowledge) and Patchwork/Tokaido (the player furthest behind moves next). Hidden values that are revealed by a first pick, raced on shared trees, add something, but the skeleton is known. Originality 3.
- **Depth (4):** good. Climbing order trades points for concealment, and the time track creates tempo races.
- **Chance:** lopsided survey deals are a concern. Ripeness x height makes the 4-tree worth about 40 of roughly 150 available points, and the 2-point komi is tiny on that scale. Even so, play reveals values gradually. chance_ok yes, with risk.
- **Implementable (4):** clear, finite (at most 48 decisions), 18 action ids.
- **Verdict:** ACCEPT, not selected. Its core loop overlaps cand_12: a row of locations with partly known hidden values, paid surveys, and values revealed through play. cand_12 is cleaner and less luck-exposed. cand_13 is the first alternate.

### cand_14 Vane & Vein
- **Closest known:** rondel games (Imperial, Antike), plus shared-cursor picking. Taken alone, originality is 3.
- **Depth (4):** the free option left by the vane position is a nice tempo and denial engine.
- **chance_ok:** yes.
- **Implementable (5):** small and rejection-free.
- **Verdict:** ACCEPT, not selected. Its core loop nearly duplicates the implemented **Lamplight Ledger**: a shared pointer rotating over a ring, peeking hidden tiles, colour majorities and a secret double-scoring colour. It adds no mechanical diversity.

### cand_15 Tidepress
- **Closest known:** The Game (Benndorf) and Hi-Lo chains, which are cooperative or guessing games. Adversarial face-down placement into a sliding window ahead of a reveal point, with crest capture and tide reversal, is structurally new. Originality 4.
- **Depth (4):** good.
  - Undercutting by filling the slots in between.
  - Steering the tide.
  - Crest timing beats greedy breaking.
- **Short game:** only 10 decisions per player. Skill has less room to compound than one would like.
- **Chance:** the deal and the 4 set-aside tiles. At most 3 tiles are hidden on the board, and they reveal within 3 turns. chance_ok yes.
- **Implementable (5):** exactly 20 decisions, 48 ids, rejection-free.
- **Seat balance:** watch it, because A takes both the first and the last turn.
- **Verdict:** ACCEPT, selected (rank 4).

### cand_16 Gaffer's Frontier
- **Closest known:** Samurai / Tigris & Euphrates (tile-laying majorities), plus Through the Desert-style emergent groups. The hot/cast choice (secrecy against reach) and mixed-ownership vessels formed by colour adjacency are novel. Originality 4.
- **Depth (4):**
  - spatial tactics such as sealing, merging and late stealing;
  - fixed colour budgets;
  - inference from a shrinking, known multiset.
- **Chance:** very low. Both players have identical bags and only the draw order is random. This makes it the strongest candidate for the skill-gradient filter. chance_ok yes.
- **End-of-game reveal:** only the last 2-3 hot tiles are still hidden.
- **Seat order:** a Thue-Morse sequence.
- **Implementable (4):**
  - each placement is two decisions, so the game is 40 decisions with 62 ids;
  - branching per placement is about 40-100, which is fine for MCTS;
  - the legality fallback is specified.
- **Diversity:** it is a 5x5 grid like Cinder Stacks, but the mechanic (constructive placement and emergent majorities) is unrelated.
- **Verdict:** ACCEPT, selected (rank 2).

### cand_17 Fogbound Peal
- **Closest known:** change ringing (a solo art form), Ticket to Ride (secret objectives) and Ricochet Robots-style shared-state goals. An adversarial shared permutation with a no-repeat history and hidden target chords has no clear precedent. Originality 5.
- **Depth (4):**
  - building chords against tolling singles (greedy loses);
  - setups that must survive one opponent change;
  - changes that leak intent;
  - disruption by double swaps.
- **Chance:** the card draws and refills, and the shared row sometimes satisfies the opponent's cards by accident. Moderate. Points accrue steadily, with no final reveal. chance_ok yes.
- **Loops:** the no-repeat rule kills ping-pong by construction.
- **Implementable (5):** 49 ids, 35-50 decisions, rejection-free sampler. The double-skip termination is specified.
- **Diversity:** shared state plus secret objectives echoes Mirror Locks and Rumour Rose at a high level, but the permutation and adjacent-swap loop is distinct.
- **Verdict:** ACCEPT, selected (rank 3).

### cand_18 Switchyard Harvest
- **Closest known:** Digi-Comp II / Turing Tumble (switch routing) combined with El Grande majorities. Hidden payloads routed alternately by owner and opponent through persistent switches have no precedent I know of. Originality 5.
- **Depth (4):**
  - each turn has three competing uses for one throw;
  - throws persist, so they set up routes for later wagons and can backfire;
  - lever tokens are scarce (6 over 22 turns);
  - spoilage and ties let players deny silos;
  - cargo choice works as a bluff.
- **Greedy play:** clearly exploitable.
- **Chance:** silo layout and switches are public, each crop's two silos total 7, and the hand is 9 cards of which 8 are played. Low. chance_ok yes.
- **Seat balance:** the start player alternates between the two Harvests.
- **Implementable (4):**
  - exactly 22 turns, 12 ids, tiny state;
  - the timing chain (throw, advance, dispatch) is unambiguous on careful reading;
  - rejection-free sampler.
- **Diversity:** maximal. No batch-1 game routes anything.
- **Verdict:** ACCEPT, selected (rank 1).

### cand_19 Heirloom Strings
- **Closest known:** Battle Line / Schotten Totten (lanes), plus Stratego-like reveal-on-attack. Originality 3.
- **Depth (3-4):** height against exposure and the inheritance across rounds are interesting.
- **Chance:** card values convert directly into trophy points, and the deal and attic draws (several 6s) matter a lot. A pass-ended round can also drag out (the bound is under 200 turns), and the defender wins ties. chance_ok yes, but this is the highest luck risk among the accepted designs.
- **Implementable (4).**
- **Verdict:** ACCEPT, not selected, because of the luck and length risk under the automatic filters.

### cand_20 Caldera Census
- **Closest known:** El Grande (scheduled area-majority scoring), with a little Ra. Hidden schedules split between the players, plus top-terrace burial, are a real twist. Originality 3.
- **Depth (4):** good.
  - the herald dilemma (acting on private knowledge reveals it);
  - richness against survival on high terraces;
  - surveys as signals.
- **Chance:** the order of the eruption deck. chance_ok yes.
- **Implementable (5):** exactly 32 actions, 77 ids, rejection-free sampler.
- **Verdict:** ACCEPT, not selected. Its core (face-down valued tokens allocated to areas and resolved as majorities) overlaps Turning Point's face-down area majorities. That makes it a weaker diversity pick than the five chosen. It is the second alternate.

## Selection

Ranked: **cand_18, cand_16, cand_17, cand_15, cand_12** (5 games).

1. **cand_18 Switchyard Harvest:** network routing of hidden payloads, very low chance, strong greedy-exploit structure.
2. **cand_16 Gaffer's Frontier:** spatial tile-laying with emergent mixed majorities and a secrecy-against-reach choice. Lowest chance, so the best expected skill gradient.
3. **cand_17 Fogbound Peal:** a shared permutation with a no-repeat history and hidden target chords. Loop-proof by construction.
4. **cand_15 Tidepress:** a sliding-window delayed reveal with run and crest capture. Tiny and fast.
5. **cand_12 Silt & Stargazers:** timing against a monotone hazard clock whose order is a hidden permutation.

Alternates: cand_13 (if cand_12 fails the greedy or skill filter), then cand_20.

Watch-points for the automatic tests:
- **cand_12:** tune the komi, and check that greedy "harvest before flood" play is beatable.
- **cand_15:** A takes both the first and last turn, so check seat balance. Also check the skill gradient, since the game is only 20 decisions.
- **cand_16:** check that the final hot-tile reveal does not swing too many vessels.
- **cand_17:** check how often refill luck and accidental satisfaction of the opponent's cards decide games.
- **cand_18:** check the lever-token economy, so that hoarding is not dominant.

```json
{"candidates": [
{"id": "cand_11", "name": "Notch & Foil", "closest_known": "Modern Art / Hab & Gut; Hol's der Geier-style simultaneous commitment", "originality": 4, "depth": 3, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "simultaneous hidden-good landings with public quantity; scarcity-ranked pricing", "reason": "Fresh market idea, but fully simultaneous rounds risk a flat skill gradient for search agents; partial overlap with Turning Point's simultaneous hidden commitment. Not selected."},
{"id": "cand_12", "name": "Silt & Stargazers", "closest_known": "Minesweeper-style deduction + worker placement; Forbidden Island sinking", "originality": 4, "depth": 3, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "sow/harvest timing against a hidden-permutation flood clock; paid surveys", "reason": "Clean, monotone, 28 fixed decisions, rejection-free sampler; new hazard-clock mechanic. Risk: somewhat mechanical optimal play; tune komi."},
{"id": "cand_13", "name": "Rungs & Wires", "closest_known": "Thebes; Patchwork/Tokaido time track", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "time-track race over hidden-value trees revealed by first pick", "reason": "Good tempo and concealment tension, but survey-deal luck (4-tree worth ~25% of points) and a core loop similar to cand_12. First alternate."},
{"id": "cand_14", "name": "Vane & Vein", "closest_known": "Rondel games (Imperial/Antike); batch-1 Lamplight Ledger", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "shared clockwise rondel pointer over ring of stacks; peeks; colour majorities with secret contract", "reason": "Sound, but the core loop nearly duplicates the implemented Lamplight Ledger. Not selected, for diversity."},
{"id": "cand_15", "name": "Tidepress", "closest_known": "The Game (Benndorf) / Hi-Lo chains", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "face-down placement into sliding window ahead of reveal point; run building with crest capture and tide reversal", "reason": "Structurally new, tiny (20 decisions), gradual reveals. Watch seat balance (A takes first and last turn) and the short horizon."},
{"id": "cand_16", "name": "Gaffer's Frontier", "closest_known": "Samurai / Tigris & Euphrates; Through the Desert", "originality": 4, "depth": 4, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "grid tile-laying with hidden (hot) vs public (cast) placement trading secrecy for reach; emergent mixed-ownership colour majorities", "reason": "Lowest chance in the batch (identical bags), rich spatial tactics, Thue-Morse order; best expected skill gradient."},
{"id": "cand_17", "name": "Fogbound Peal", "closest_known": "Change ringing; Ticket to Ride secret objectives; Ricochet Robots", "originality": 5, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "shared permutation manipulated by adjacent swaps under a no-repeat rule; hidden target cards tolled as chords", "reason": "Highly original, loop-proof by construction, chord building beats greedy tolling. Watch refill luck."},
{"id": "cand_18", "name": "Switchyard Harvest", "closest_known": "Digi-Comp II / Turing Tumble + El Grande majorities", "originality": 5, "depth": 4, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "hidden-payload wagons routed through a persistent shared switch tree, switches thrown alternately by owner and opponent with scarce tokens; silo majorities with spoilage", "reason": "Most original and most diverse; low chance (public layout), exactly 22 turns, strong greedy-exploit structure."},
{"id": "cand_19", "name": "Heirloom Strings", "closest_known": "Battle Line / Schotten Totten; Stratego", "originality": 3, "depth": 3, "chance_ok": "yes", "implementable": 4, "verdict": "ACCEPT", "core_mechanic": "lane stacks with a single hidden top card; altitude-gated cuts capturing cards as points; cross-round inheritance", "reason": "Interesting, but card values convert directly into points (deal luck) and pass-ended rounds can drag on. Not selected."},
{"id": "cand_20", "name": "Caldera Census", "closest_known": "El Grande; Ra", "originality": 3, "depth": 4, "chance_ok": "yes", "implementable": 5, "verdict": "ACCEPT", "core_mechanic": "face-down valued token allocation to areas scored on a split hidden eruption schedule; scoring destroys top terrace", "reason": "Solid and implementable, but face-down area majorities overlap Turning Point. Second alternate."}
],
"selected_ranked": ["cand_18", "cand_16", "cand_17", "cand_15", "cand_12"],
"diversity_notes": "The selected five each add a core loop absent from batch 1: network routing of hidden payloads (18), spatial tile-laying with emergent mixed majorities and a secrecy-vs-reach choice (16), a shared permutation with no-repeat history and hidden goals (17), a sliding-window delayed reveal with run/crest capture (15), and timing against a hidden-order hazard clock (12). Excluded for overlap: cand_14 (duplicates Lamplight Ledger), cand_20 (face-down area majorities as in Turning Point), cand_13 (same loop as cand_12, more luck). Excluded for filter risk: cand_11 (simultaneous moves weaken the skill gradient) and cand_19 (deal luck and length). Alternates in order: cand_13, cand_20."}
```
