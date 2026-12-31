SYSTEM: You are a strict, knowledgeable board-game historian, game theorist and benchmark engineer, reviewing candidate games for an AI benchmark of ORIGINAL two-player hidden-information games. You did not write any of the designs. Work alone: do not use tools, do not publish, post or upload anything. Reply with the report only.

USER:
Below are {N} candidate designs written by independent designer sessions for batch 5 of "scbench v0.2". Tracks
(given in each design's header): MEMORY (forced-reveal sub-type, "forced_reveal": every turn a player must choose
some of its own hidden information to show), MEMORY (other mechanic families), LEARNING and CREATIVITY. Score every
design, flag likely test failures and reference-player needs, and rank them.

THE TRACKS AND THEIR AUTOMATIC TESTS (filters). Implemented games are played by guided IS-MCTS search players.
All tracks:
 (a) skill matters: 1000 vs 10 simulations scores >= 0.65.
 (b) simple play loses: random, first-legal-move and greedy (one-move lookahead on points) each <= 0.35 vs strong search.
 (c) seat balance: first player wins 40-60% in strong self-play.
 (e) hidden information matters: a player who sees it beats one who does not, >= 0.60.
 (f) skill depth: Elo gap random -> strong search >= 400.
Creativity track adds (d) room for creativity: >= 20% of positions are "open" (a move loses >= 0.2 AND >= 2 moves are
 within 0.05 of best). It also needs a meaningful but beatable strategy book.
Learning track (scope since 31 Dec 2026): learning in general, not only about one opponent. Measured: how quickly a
 model improves over repeated games (score per game, games to reach a level, tokens spent) and whether carried
 records of its earlier games (or notes, or compressed records) help it improve faster. Needs learnable structure (a
 real skill curve, lessons that transfer across deals, evidence visible in records). One part is exploiting a fixed
 opponent habit visible in records (past games: +0.13 to +0.17 in score; only 3 of 11 earlier games had this).
Memory track replaces (d) with:
 length: the player's own history at the last decision is ~32k / 64k / 128k tokens at load 1 / 2 / 3 (real tokenizer
  tokens; chars/4 under-counts digit-heavy logs by up to ~1.8x), no filler; at most ~500 decisions at load 1 and
  ~2,000 at load 3 (search cost);
 (g) memory dependence: full-memory search vs the same search remembering only the present >= 0.65 (load 1);
 (h) long-range memory: full memory vs remembering only the last ~8k tokens >= 0.60 (load 1);
 HS (hard to summarise): full memory vs a player holding the best ~1,000-token summary, kept up to date by a perfect
  summariser that knows the public schedule (facts needed soonest are kept), >= 0.60, ALREADY AT LOAD 1;
 (j) load response: memory dependence and length at load 3 >= those at load 1;
 search-friendliness: branching <= 25, <= ~150 action ids, explicit small chance nodes, fast replay, an exact,
  forward-filtering or factorised determinization sampler that also works from a subset of the history.
WHAT BATCH 4 TAUGHT (apply it strictly): 9 of 10 rejected memory designs failed because their useful memory was a
 small current-state table (queue contents, recipe tables, residual sums, counts), the Glacier March failure again;
 and the batch-4 judge rated load 1 (32k) as note-compressible in almost every design. Summary-resistance claims that
 rest on "the opponent's choices in context" are invisible to our samplers, which use a UNIFORM opponent-policy
 model. Concealment-centred skill risks an honest search equilibrium that removes the evidence memory should track.
 The best designs had a LATE-REFERENCE mechanism (chance or rules later refer to an arbitrary old raw event, e.g. a
 registry ruling on a random old lot, an unsealed noise slip from a random old season) or a large joint hidden state
 where each observation constrains several items (a pedigree).
History of failures (28 implemented games, 11 passed everything): seat balance (c), greedy keeping pace (b), little
room for creativity (d), hidden information not mattering (e), luck-dominated endings (a). Designs often CLAIM memory
relevance that search players do not show.

KNOWN REFERENCE-PLAYER LIMIT: IS-MCTS samples hidden information and then plays as if it were known, so it undervalues
concealment, deliberate signalling and choosing what to reveal. For every design, and especially forced-reveal ones,
say which reference player its filters need: "is-mcts" (search is enough), "is-mcts+behaviour-sampler" (search works
if the sampler models why the opponent chose its actions/reveals), "small-solved" (a small version solved exactly,
e.g. CFR, is needed to value concealment) or "trained". Forced-reveal designs where the search reference still works
are preferred.

{EXISTING}

FOR EACH DESIGN give (1-5 unless stated; be calibrated, 3 = typical of earlier accepted designs):
- closest_known: name the closest published game(s) yourself; do not trust the designer's claim. Also name any
  benchmark or batch-4 design whose core loop it repeats.
- originality: 5 structurally new; 2 = duplicates a known game's or an existing benchmark game's core loop; 1 reskin.
- depth: no dominant strategy; anticipation and inference needed; skill compounds over many decisions.
- memory_long_range (memory tracks): good late play depends on facts seen once, long ago, no longer visible.
- summary_resistance (memory tracks), JUDGED AT LOAD 1 (32k): how badly the best ~1,000-token note or a printed fact
  table loses vs full history at load 1. 1 = a small fact table captures nearly everything; 3 = the note must drop
  facts that matter but loses only moderately; 5 = the note loses clearly at load 1.
- summary_resistance_load3 (memory tracks): the same at load 3 (128k).
- sufficient_statistic_tokens_load1 (memory tracks): your own estimate (a number of tokens) of the minimal
  decision-sufficient summary at load 1; and whether it is an incrementally maintainable table (table_like: yes/no).
- late_reference (memory tracks): yes/partly/no: do chance or rules later refer to arbitrary old raw events?
- memory_under_uniform_policy (memory tracks): yes/partly/no: does memory value survive when the opponent's past
  choices are treated as uninformative (hard constraints only)?
- length_feasible (memory tracks): the token arithmetic is credible (real ~60+ useful tokens per decision without
  filler) and decisions fit the budget; load really doubles relevant history.
- creativity_room: how often several different moves are about equally good (all tracks; required for creativity).
- learnability (learning track; others "n/a" or a score if relevant): real skill curve, transferable lessons visible
  in records, improvement measurable over 3-10 games.
- exploit_headroom (learning track; others "n/a" or a score if relevant): fixed habits visible and exploitable.
- implementable: clear, finite, unambiguous; branching, action ids, chance nodes, playout speed, sampler.
- risk_flags: the filters this design is likely to FAIL or nearly fail, each with a one-phrase reason, from
  {a, b, c, d, e, f, g, h, HS, j, length, sampler, speed, learn, exploit, reference}.
- reference_player: is-mcts | is-mcts+behaviour-sampler | small-solved | trained (+ why, one phrase).
- needs_better_reference: yes/no (yes if reference_player is not "is-mcts").
- verdict: ACCEPT (implement as is), REVISE (promising; NAME the one or two concrete changes in "revision"), or
  REJECT. Reject if originality <= 2, implementable <= 2, or chance decides outcomes; memory tracks: reject if
  memory_long_range <= 2 or summary_resistance (load 1) <= 2 unless a named revision clearly lifts it to 3+ (then
  REVISE); learning track: reject if learnability <= 2 and exploit_headroom <= 2.
- revision: for REVISE, the named revision (short imperative sentences); empty otherwise.
- one_line: one plain sentence describing the game.

THEN rank:
1. Forced-reveal memory designs: rank all ACCEPT/REVISE ones by expected chance of passing all memory filters with a
   usable reference player (weight summary_resistance at load 1 and memory_long_range most, then reference player,
   implementable, depth). Recommend the top 4-6, at most one per core loop; say which can be filtered with IS-MCTS now.
2. Other memory designs: rank the same way; recommend the top 6-8, at most one per core loop.
3. Learning and creativity: rank separately; recommend which (if any) to implement.
4. Cross-track: designs from one track that would also suit another.
5. Patterns: the most common weaknesses across the batch; pass statistics; what the batch-6 designer prompt and
   family list should change.

Return a markdown report: a score table, short notes per design (2-4 sentences: what is genuinely new, the main
risk, the concrete revision if REVISE), the rankings, the patterns. Finish with a JSON block:
```json
{"candidates": [{"id": "...", "name": "...", "track": "...", "closest_known": "...", "originality": 0, "depth": 0,
 "memory_long_range": 0, "summary_resistance": 0, "summary_resistance_load3": 0, "sufficient_statistic_tokens_load1": 0,
 "table_like": "yes|no", "late_reference": "yes|partly|no", "memory_under_uniform_policy": "yes|partly|no",
 "length_feasible": 0, "creativity_room": 0, "learnability": 0, "exploit_headroom": 0, "implementable": 0,
 "risk_flags": ["..."], "reference_player": "...", "needs_better_reference": "no", "verdict": "ACCEPT|REVISE|REJECT",
 "revision": "...", "one_line": "..."}],
 "forced_reveal_ranked": ["id"], "forced_reveal_recommended": ["id"], "memory_ranked": ["id"],
 "memory_recommended": ["id"], "learning_ranked": ["id"], "creativity_ranked": ["id"], "other_recommended": ["id"],
 "patterns": "...", "batch6_recommendations": "..."}
```
Use "n/a" for fields that do not apply to a design's track.

CANDIDATES:
{CANDIDATES}
