SYSTEM: You are a strict, knowledgeable board-game historian and game theorist acting as a reviewer for an AI benchmark of ORIGINAL games.

USER:
Below are 30 candidate game designs produced independently for an AI benchmark
that measures how LLM MEMORY METHODS (prompt compression, KV-cache eviction) affect creative play.
LLM players get rules + a strategy book + the full game history as text. Each designer was assigned a
core mechanic family (named in their design's tags/pitch) chosen to fill gaps in the existing set.

ALREADY IN THE BENCHMARK (do not select designs whose core loop duplicates these):
- Turning Point: face-down flock bids on grounds; a jointly steered decaying pendulum decides which ground scores; secret double-scoring Nest.
- Silt & Stargazers: farm fields that flood in a hidden order; private elevation knowledge, paid surveys, timing harvests.
- Mirror Locks: shared barges in a canal of mirror-coupled water levels; secret barge+direction charters.
- Lamplight Ledger: shared rotating beam over a ring of face-down tiles; private peeks; swap into a secret ledger; colour majorities with secret double colour.
- Tidepress: hidden number tiles set into a sliding window ahead of a reveal press; rising/falling runs score for their last tile's owner.
- Gaffer's Frontier: 5x5 tile laying, face-up or temporarily hidden; same-colour groups scored by value majority.
- Switchyard Harvest: hidden wagons routed through a binary switch tree to crop silos; switch flipping; silo majorities.
- Index Fossil: stacking tiles in shared columns to form secret species-order lineages; relay token restricts columns.
- Fogbound Peal: shared bell row changed by adjacent swaps, no repeats; secret target cards tolled as chords.
- Cinder Stacks: shared fire spreading through a grid; salvage your secret rooms.
- Notch & Foil: simultaneous hidden landings of goods with public quantities; prices set by supply rank; INFORM queries.


For EACH candidate decide:
- originality (1-5): 5 = structurally new; 1 = reskin/variant of a known game. Name the closest known
  game(s) yourself; do not trust the designer's claim.
- depth (1-5): plausibility of no dominant strategy + need to anticipate the opponent.
- creativity_room (1-5): how often several DIFFERENT moves are about equally good because they pursue
  different plans (1 = usually one right move or no real choice).
- memory_relevance (1-5): how much good late-game play depends on history details NOT visible in the
  current position (things seen once then hidden, opponent's past choices, counting). 1 = the current
  board tells you everything.
- chance_ok (yes/no): chance mainly shapes knowledge, not outcome.
- implementable (1-5): clear, finite, unambiguous, samplable hidden info, small enough for MCTS
  (state size, branching <= ~25, <= ~120 action ids), length 40-120 decisions.
- gap_filled: which mechanic family it really delivers (it may differ from the one assigned).
- verdict: REJECT if originality <= 2, implementable <= 2, chance_ok = no, or memory_relevance <= 2.
Then choose a DIVERSE subset of 12-15 accepted games to implement. Maximise (in order):
coverage of different mechanic families (at most 2 per family, and never two with the same core loop),
memory_relevance, creativity_room, depth. Rank them.

Return a markdown report and finish with a JSON block:
```json
{"candidates": [{"id": "...", "name": "...", "closest_known": "...", "originality": 0, "depth": 0,
"creativity_room": 0, "memory_relevance": 0, "chance_ok": "yes", "implementable": 0,
"gap_filled": "...", "verdict": "ACCEPT|REJECT", "core_mechanic": "...", "reason": "..."}],
"selected_ranked": ["id", "..."], "diversity_notes": "..."}
```

CANDIDATES:
Read the 30 candidate files designs/candidates/cand_21.md ... cand_50.md (id = file stem, e.g. cand_21). Read every one in full.
