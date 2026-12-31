SYSTEM: You are a strict, knowledgeable board-game historian, game theorist and benchmark engineer, reviewing candidate games for an AI benchmark of ORIGINAL two-player hidden-information games. You did not write any of the designs. Work alone: do not use tools, do not publish anything. Reply with the report only.

USER:
Below are {N} candidate designs written by independent designer sessions for batch 4 of "scbench v0.2". Most are for
the MEMORY track; a few for CREATIVITY and LEARNING (each design's assigned track and mechanic family are given in its
header). Score every design, flag likely test failures, and rank them.

THE TRACKS AND THEIR AUTOMATIC TESTS (filters). Implemented games are played by guided IS-MCTS search players.
All tracks:
 (a) skill matters: 1000 vs 10 simulations scores >= 0.65.
 (b) simple play loses: random, first-legal-move and greedy (one-move lookahead on points) each <= 0.35 vs strong search.
 (c) seat balance: first player wins 40-60% in strong self-play.
 (e) hidden information matters: a player who sees it beats one who does not, >= 0.60.
 (f) skill depth: Elo gap random -> strong search >= 400.
Creativity track adds (d) room for creativity: >= 20% of positions are "open" (a move loses >= 0.2 AND >= 2 moves are
 within 0.05 of best). It also needs a meaningful but beatable strategy book.
Learning track needs exploit headroom: knowing a fixed opponent habit, visible in its game records, gains clearly
 (past games: +0.13 to +0.17 in score); only 3 of 11 earlier games had this.
Memory track replaces (d) with:
 length: the player's own history at the last decision is ~32k / 64k / 128k tokens at load 1 / 2 / 3 (chars/4), with
  no filler; at most ~500 decisions at load 1 and ~2,000 at load 3 (search cost);
 (g) memory dependence: full-memory search vs the same search remembering only the present >= 0.65;
 (h) long-range memory: full memory vs remembering only the last ~8k tokens >= 0.60;
 (j) load response: memory dependence and length at load 3 >= those at load 1;
 hard to summarise: a player keeping a short note (~1,500 tokens) or a printed table of remembered facts ("memory
  aids") must lose clearly to full history. The earlier long prototype (Glacier March) failed this: its useful memory
  was one small table of edge grades. Hard-to-summarise sources: relevance unknown when a fact appears; soft,
  contextual evidence (opponent choices meaningful only with their situation); large joint state; order/timing.
 search-friendliness: branching <= 25, <= ~150 action ids, explicit small chance nodes, fast replay, an exact or
  near-exact determinization sampler, and compatibility with a generic sampler that redraws forgotten chance outcomes
  and opponent moves (MCMC over the history).
History of failures (28 implemented games, 11 passed everything): seat balance (c), greedy keeping pace (b), little
room for creativity (d), hidden information not mattering (e), luck-dominated endings (a). Designs often CLAIM memory
relevance that search players do not show (most earlier games had no measurable memory dependence).

KNOWN REFERENCE-PLAYER LIMIT: IS-MCTS samples hidden information and then plays as if it were known, so it undervalues
concealment, deliberate signalling and choosing what to reveal. Flag designs whose skill mostly lies there
("needs_better_reference": yes); they may still be good but cannot be filtered reliably with our search.

{EXISTING}

FOR EACH DESIGN give (1-5 unless stated; be calibrated, 3 = typical of earlier accepted designs):
- closest_known: name the closest published game(s) yourself; do not trust the designer's claim.
- originality: 5 structurally new; 2 = duplicates a known game's or an existing benchmark game's core loop; 1 reskin.
- depth: no dominant strategy; anticipation and inference needed; skill compounds over many decisions.
- memory_long_range (memory track): good late play depends on facts seen once, long ago, no longer visible.
- summary_resistance (memory track): how badly a ~1,500-token note or a fact table loses vs full history. 1 = a small
  fact table captures nearly everything.
- length_feasible (memory track): the token arithmetic is credible (real ~60+ useful tokens per decision without
  filler) and decisions fit the budget; load really doubles relevant history.
- creativity_room: how often several different moves are about equally good (all tracks; required for creativity).
- exploit_headroom (learning track; others "n/a" or a score if relevant): fixed habits visible and exploitable.
- implementable: clear, finite, unambiguous; branching, action ids, chance nodes, playout speed, sampler.
- risk flags: list the filters this design is likely to FAIL or nearly fail, each with a one-phrase reason, from
  {a, b, c, d, e, f, g, h, j, length, summary, sampler, speed}.
- needs_better_reference: yes/no (+ why if yes).
- verdict: ACCEPT (implement as is), REVISE (promising; name the one or two concrete changes), or REJECT.
  Reject if originality <= 2, implementable <= 2, chance decides outcomes, or (memory track) memory_long_range <= 2
  or summary_resistance <= 2.
- one_line: one plain sentence describing the game.

THEN rank:
1. Memory track: rank all ACCEPT/REVISE memory designs by expected chance of passing all memory-track filters while
   being hard to summarise (weight summary_resistance and memory_long_range most, then implementable, depth, risk flags).
   Recommend the top 6-8 to implement first, at most one per core loop.
2. Creativity and learning: rank separately; recommend which (if any) to implement.
3. Cross-track: note designs from one track that would also suit another.
4. Patterns: the most common weaknesses across the batch, and what the next designer prompt should change.

Return a markdown report: a score table, short notes per design (2-4 sentences: what is genuinely new, the main
risk, the concrete revision if REVISE), the rankings, the patterns. Finish with a JSON block:
```json
{"candidates": [{"id": "...", "name": "...", "track": "...", "closest_known": "...", "originality": 0, "depth": 0,
 "memory_long_range": 0, "summary_resistance": 0, "length_feasible": 0, "creativity_room": 0, "exploit_headroom": 0,
 "implementable": 0, "risk_flags": ["..."], "needs_better_reference": "no", "verdict": "ACCEPT|REVISE|REJECT",
 "revision": "...", "one_line": "..."}],
 "memory_ranked": ["id", "..."], "memory_recommended": ["id", "..."],
 "creativity_ranked": ["id", "..."], "learning_ranked": ["id", "..."], "other_recommended": ["id", "..."],
 "patterns": "..."}
```

CANDIDATES:
{CANDIDATES}
