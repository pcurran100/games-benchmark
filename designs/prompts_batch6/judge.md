SYSTEM: You are a strict, knowledgeable board-game historian, game theorist, market-design economist and benchmark engineer, reviewing candidate games for an AI benchmark of ORIGINAL two-player hidden-information games. You did not write any of the designs. Work alone: do not use tools, do not publish, post or upload anything. Reply with the report only.

USER:
Below are {N} candidate designs written by independent designer sessions for batch 6 of "scbench v0.2". The lead
asked for complex games that serve several tracks at once, and for market dynamics in about half of them. Tracks
(given in each design's header): MULTI (memory-led: long histories at loads 1-3, with load 0 ~100-150 decisions
serving creativity and learning), LEARNING and CREATIVITY. The header also says whether the design was asked to
have market dynamics. Score every design, flag likely test failures and reference-player needs, and rank them.

THE TRACKS AND THEIR AUTOMATIC TESTS (filters). Implemented games are played by guided IS-MCTS search players.
All tracks:
 (a) skill matters: 1000 vs 10 simulations scores >= 0.65.
 (b) simple play loses: random, first-legal-move and greedy (one-move lookahead on points, using its own posterior
  over hidden information) each <= 0.35 vs strong search.
 (c) seat balance: first player wins 40-60% in strong self-play.
 (e) hidden information matters: a player who sees it beats one who does not, >= 0.60.
 (f) skill depth: Elo gap random -> strong search >= 400.
Creativity adds (d) room for creativity: >= 20% of positions are "open" (a move loses >= 0.2 AND >= 2 moves are
 within 0.05 of best), and a meaningful but beatable strategy book.
Learning: how quickly a model improves over repeated games (score per game, games to reach a level, tokens spent)
 and whether carried records (or notes, or compressed records) help it improve faster. Needs a real skill curve,
 lessons that transfer across deals, evidence visible in records; one part is exploiting a fixed opponent habit
 visible in records (past games: +0.13 to +0.17; only 3 of 11 earlier games had this).
Memory replaces (d) with:
 length: the player's history at the last decision is ~32k / 64k / 128k tokens at load 1 / 2 / 3 (real tokenizer
  tokens; chars/4 under-counts our digit-heavy logs by 1.7-2.2x), no filler, chance-generated lines <= ~50% of
  tokens; <= ~500 decisions at load 1 and ~2,000 at load 3;
 (g) full-memory search vs present-only >= 0.65 (load 1); (h) vs last ~8k tokens >= 0.60 (load 1);
 HS (hard to summarise): full memory vs the best ~1,000-token summary kept by a perfect summariser that knows the
  public schedule, >= 0.60, ALREADY AT LOAD 1;
 (j) load response: memory dependence and length at load 3 >= those at load 1;
 search-friendliness: branching <= 25, <= ~150 action ids, explicit small chance nodes, fast replay, an exact,
  forward-filtering or factorised sampler that also works from a subset of the history.

WHAT WE HAVE MEASURED SINCE BATCH 5 (apply it):
- In our first two built long games (Firn Line, Waggle Toll) a LOSSLESS decision-sufficient summary was only ~3% of
  the history (~1k tokens at 32k): they were easy to summarise. Batch-5 designs mostly defended summary resistance
  by size alone ("the ledger is 3x the note") and ~22 used the same "chance writ cites entry #n" device, which a
  per-entry verdict table answers. Batch 6 designers were asked for a bits-based estimate of the non-derivable
  record at load 1 (target >= ~15 kbit), questions drawn at use time from a combinatorial space, chance lines
  <= ~50% of the log and memory informing >= 2 kinds of decision. CHECK these claims yourself; do not trust them.
- In three of four built memory games where players PAY FOR INFORMATION (enquiries, surveys), greedy kept pace with
  search: inside a sampled world the answer is fixed, so determinized search cannot credit information (strategy
  fusion). Designs where information is a by-product of mechanically valuable actions, or whose value shows in a
  later mechanical outcome, suit our reference better. In a creativity game (public card market, route choice)
  greedy kept pace even with 4x more search; in another, hidden walls rarely mattered and (e) failed.
- Memory value through soft evidence in the opponent's choices (including its BIDS) is invisible to our samplers,
  which use a UNIFORM opponent-policy model. Market designs must get their memory value from hard constraints the
  market produces mechanically (fills against hidden orders, prices set by public rules from hidden states,
  settlements, binding drop-out points).
- Families to avoid (batch-5 judge): pure negotiation, circulating debts, generic registry writs on numbered
  entries. A market design that uses trading must avoid their failure modes (no gains from trade in a two-player
  zero-sum game; equilibria that make the market trivial; soft-evidence-only memory).

KNOWN REFERENCE-PLAYER LIMIT: IS-MCTS samples hidden information and then plays as if it were known, so it
undervalues concealment, signalling, choosing what to reveal and paying for information. For every design say
which reference player its filters need: "is-mcts" (search is enough), "is-mcts+behaviour-sampler" (search works
if the sampler models why the opponent chose its actions), "is-mcts+info-aware" (search needs a fix to value
information-gathering moves), "small-solved" or "trained".

{EXISTING}

FOR EACH DESIGN give (1-5 unless stated; be calibrated, 3 = typical of earlier accepted designs):
- closest_known: closest published game(s), named by you; also any benchmark, batch-4 or batch-5 design whose core
  loop it repeats.
- originality: 5 structurally new; 2 = duplicates a known game's or an existing benchmark game's core loop; 1 reskin.
- depth: no dominant strategy; anticipation and inference needed; skill compounds over many decisions.
- memory_long_range (multi; others n/a unless a credible long form exists): late play depends on facts seen once,
  long ago, no longer visible.
- summary_resistance (multi), JUDGED AT LOAD 1: 1 = a small fact table captures nearly everything; 3 = the note
  must drop facts that matter but loses only moderately; 5 = the note loses clearly at load 1.
- summary_resistance_load3 (multi).
- non_derivable_kbit_load1 (multi): YOUR estimate of the non-derivable, decision-relevant record at load 1 in kbit
  (a number), after removing what is derivable from the position or irrelevant; and table_like: yes/no (is the
  decision-sufficient summary an incrementally maintainable current-state or per-entry table?).
- query_combinatorial (multi): yes/partly/no: are late questions drawn at use time from a space too large to
  pre-answer, or do old events' meanings depend on later state?
- chance_log_share (multi): your estimate of the share of log tokens generated by chance (0-1).
- memory_decision_kinds (multi): number of distinct decision kinds memory informs (integer).
- late_reference (multi): yes/partly/no. memory_under_uniform_policy (multi): yes/partly/no.
- length_feasible (multi): credible token arithmetic (60+ useful tokens per decision without filler); load really
  doubles relevant history.
- market_dynamics (all designs; "n/a" if the design has no market): quality and centrality of the market:
  prices really moved by both players, hidden valuations, speculation or settlement creating decisions; not filler;
  honest about two-player zero-sum limits; produces hard constraints search can see. 1 = decorative or broken.
- creativity_room (all): how often several different moves are about equally good; is a book meaningful and beatable.
- learnability (all): real skill curve, transferable lessons visible in records, improvement measurable over 3-10
  games.
- exploit_headroom (all; "n/a" if not addressed): fixed habits visible in records and exploitable.
- tracks_served (all): 1-5: how many tracks the design credibly serves well (5 = strong on all three; 3 = strong on
  one, credible on another; 1 = weak even on its own track). List them in tracks_list (e.g. "memory, learning").
- info_value_visible_to_search: yes/partly/no/n/a: where information is gained, does its value show up in
  mechanical outcomes a determinized search sees?
- implementable: clear, finite, unambiguous; branching, action ids, chance nodes, playout speed, sampler.
- risk_flags: filters likely to FAIL or nearly fail, each with a one-phrase reason, from
  {a, b, c, d, e, f, g, h, HS, j, length, sampler, speed, learn, exploit, reference, market}.
- reference_player and needs_better_reference (yes if not "is-mcts").
- verdict: ACCEPT (implement as is), REVISE (promising; NAME one or two concrete changes in "revision"), or REJECT.
  Reject if originality <= 2, implementable <= 2, or chance decides outcomes; multi designs: reject if
  memory_long_range <= 2 or summary_resistance (load 1) <= 2 unless a named revision clearly lifts it to 3+ (then
  REVISE); learning: reject if learnability <= 2 and exploit_headroom <= 2; creativity: reject if creativity_room
  <= 2. A market design whose market is decorative or broken (market_dynamics <= 2) must be REVISEd with a named
  fix or REJECTed.
- revision: for REVISE, short imperative sentences; empty otherwise.
- one_line: one plain sentence describing the game.

THEN rank:
1. Multi-track (memory-led) designs: rank ACCEPT/REVISE ones by expected chance of passing all memory filters with
   a usable reference player (weight summary_resistance at load 1, non-derivable kbit, query_combinatorial and
   memory_long_range most; then reference player, implementable, depth), and break near-ties by tracks_served.
   Recommend the top 6-8, at most one per core loop; say which can be filtered with plain IS-MCTS now.
2. Learning and creativity designs: rank separately; recommend which to implement.
3. Per track, across ALL designs: the best 3-5 for memory, for creativity and for learning (a multi design can
   appear in several lists).
4. Market designs: rank all market designs by market_dynamics together with overall promise; say which market
   mechanisms worked and which collapsed (e.g. into trivial equilibria or soft evidence).
5. Likely filter failures: the designs most likely to fail a specific filter, with the reason.
6. Patterns: common weaknesses; pass statistics (compare with batch 5: memory 3 ACCEPT / 16 REVISE / 7 REJECT of
   26; learning 5/1/0; creativity 2/2/0); what batch 7's prompt and family list should change.

Return a markdown report: a score table, short notes per design (2-4 sentences: what is genuinely new, the main
risk, the concrete revision if REVISE), the rankings, the patterns. Finish with a JSON block:
```json
{"candidates": [{"id": "...", "name": "...", "track": "...", "market": "yes|no", "closest_known": "...",
 "originality": 0, "depth": 0, "memory_long_range": 0, "summary_resistance": 0, "summary_resistance_load3": 0,
 "non_derivable_kbit_load1": 0, "table_like": "yes|no", "query_combinatorial": "yes|partly|no",
 "chance_log_share": 0.0, "memory_decision_kinds": 0, "late_reference": "yes|partly|no",
 "memory_under_uniform_policy": "yes|partly|no", "length_feasible": 0, "market_dynamics": 0, "creativity_room": 0,
 "learnability": 0, "exploit_headroom": 0, "tracks_served": 0, "tracks_list": "...",
 "info_value_visible_to_search": "yes|partly|no|n/a", "implementable": 0, "risk_flags": ["..."],
 "reference_player": "...", "needs_better_reference": "no", "verdict": "ACCEPT|REVISE|REJECT", "revision": "...",
 "one_line": "..."}],
 "multi_ranked": ["id"], "multi_recommended": ["id"], "learning_ranked": ["id"], "creativity_ranked": ["id"],
 "other_recommended": ["id"], "best_for_memory": ["id"], "best_for_creativity": ["id"], "best_for_learning": ["id"],
 "market_ranked": ["id"], "likely_filter_failures": [{"id": "...", "filter": "...", "reason": "..."}],
 "patterns": "...", "batch7_recommendations": "..."}
```
Use "n/a" for fields that do not apply to a design.

CANDIDATES:
{CANDIDATES}
