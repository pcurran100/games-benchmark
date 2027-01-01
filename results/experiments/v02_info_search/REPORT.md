# Filter (b) in three memory games: load-1 re-check and an information-aware search

Branch `v02-info-search`, 31 Dec 2026 – 1 Jan 2027. Decision log: `docs/v0.2/logs/info-search.md`.
Raw games: `raw/*.jsonl` (full action lists and seeds). Summary: `summary.json`, rebuilt by
`./run.sh python -m membench.info_search`. Plans: `plan_load1.json`, `plan_stage2.json`.

Filter (b) asks whether simple play loses. It passes if greedy scores ≤ 0.35 against the reference search. Greedy
looks one move ahead over 4 worlds drawn from its own exact posterior. Scores below are greedy's, with 95% Wilson
CIs. Games are mirrored (the same deal is played twice with seats swapped). No game rules or thresholds were changed.

## Bottom line

| game | (b) at load 1, current search | with belief leaves (`:b`) | verdict |
|---|---|---|---|
| Turncoat Annals | **0.25** [0.13, 0.42] (n = 32, after the near-miss rule) | not needed | **passes** |
| Spurious Hands | 1.00 [0.81, 1.00] (n = 16) | 1.00 [0.81, 1.00] | fails |
| Weighbridge Night | 0.44 [0.23, 0.67] (n = 16) | 0.50 [0.28, 0.72] | fails |

- **Turncoat passes.** Moving to load 1 was enough: 0.31 at n = 16 was a near miss, and the pooled score at n = 32
  is 0.25.
- **The search change did not fix the other two.** I built a principled, general change: belief leaves, which stop
  the search's rollouts and priors from seeing hidden facts. Greedy still wins every Spurious game, and Weighbridge
  stays at about 0.5.
- **It is not adopted.** On four v0.1 games it scored 0.48 pooled against the current search, below the
  pre-registered 0.50. It also costs 1.3–4.3× per move. It stays in the code as an opt-in `:b` option; the default
  search is unchanged.
- **The causes are different in each game, and neither is one a general search fix can reach cheaply.**
  - **Spurious Hands:** the game's heuristic values coins at almost nothing. The search therefore spends its purse on
    enquiries and strikes, buys about half as many lots as greedy and never audits.
  - **Weighbridge Night:** no search variant tried is clearly better than greedy, including a search with no rollouts
    at all. Every sign so far says one-ply sorting is close to optimal play in this game.

  Details and what a better reference would need are below.

## 1. Pre-registered load-1 re-check

Plan (fixed before results):
- greedy vs `gmcts:50:w8:t0.08:rel`, n = 16 per game, seed 100;
- pass if greedy ≤ 0.35;
- near-miss rule: 0.30–0.40 → double n and pool.

**Why 50 simulations, not 20:** filter (b) is defined against the default opponent `gmcts:50:w8:t0.08` in both
long-games plans. The 20-simulation re-plan moved only the memory conditions. The load-0 failure was also measured
against this opponent, so the re-check isolates the effect of game length.

| game | n | greedy score | 95% CI | first-player score | search s/move |
|---|---|---|---|---|---|
| Spurious Hands | 16 | 1.00 | [0.81, 1.00] | 0.50 | 0.51 |
| Turncoat Annals | 16 → 32 | 0.31 → **0.25** | [0.14, 0.56] → [0.13, 0.42] | 0.62 | 1.02 |
| Weighbridge Night | 16 | 0.44 | [0.23, 0.67] | 0.56 | 0.33 |

Load-0 screen for comparison (n = 8): 0.75 / 0.62 / 0.50. Spurious got *worse* with length.

## 2. Diagnosis

### The determinization blind spot is real, but it works the opposite way to the original guess

The search builds its tree over information states, and that part is sound. The blind spot is elsewhere: the
expansion prior and the rollout policy both pick moves by a one-ply look **inside the sampled world W**, where every
hidden fact is fixed. That has two effects:
1. **Information looks free, or better than free.** A decision deferred past an enquiry is taken in the rollout as if
   the answer to everything were known. This over-values paying for information rather than under-valuing it. It fits
   the 43 enquiries per Spurious game.
2. **All future play looks perfect.** The opponent in a rollout audits exactly the forged lots, and crates get sorted
   perfectly later. This flattens the value differences between current moves.

### Spurious Hands: the main cause is coins, not information

Average action counts per game in the load-1 games (replays):

| | enquiries | strikes | buys | audits |
|---|---|---|---|---|
| greedy | 7 | 1 | 43 | 2–3 |
| old search | 43 | 11 | 24 | **0** |
| belief search | 48 | 9 | 26 | **0** |

The game heuristic values a usable coin at `COINV = 0.25` points, against a margin scale of 25 at load 1. So a coin
is worth 0.01 of the search's value range. In reality a coin buys lots worth up to era × price.

Rollouts stop after 20 decisions (about 7 lots), so they rarely reach the end of an era, where a coin shortage would
show. The search therefore spends coins on anything with any positive value, and information has positive value.
Greedy never pays for information, because a one-ply look sees only the cost. It keeps its coins, buys more lots, and
audits the search's forged lots at the end of the era.

Belief leaves price information correctly, but they do not price coins, so nothing changed.

**Search without rollouts loses just as badly:** `gmcts:50:…:d0` (heuristic leaf values only) scored 0 of 8 against
greedy.

### Weighbridge Night: greedy appears to be close to best play

- The search's root prior over 8 worlds is already greedy's rule.
- A rollout of 20 decisions works about 20 *other* rows, so it adds mostly noise about the current row.
- Removing rollouts (`d0`) did not help: greedy scored 0.625 [0.31, 0.86] (n = 8).
- The load-0 screen already showed no skill gradient: `gmcts:100` vs `gmcts:10` was 0.50.
- The belief search lost to the old search, 0.375 (n = 8), at 4.3× the cost.

## 3. The search change that was tried: belief leaves (`gmcts:…:b`, `lfmcts:…:b`)

What changed (in `scbench/agents.py`, `GuidedEvaluator`):
- **Belief worlds.** At each leaf, every player q gets a world B_q, drawn by the game's own sampler from q's
  information *at that leaf*. That information includes answers obtained inside the tree.
- **Moves are chosen in the belief world.** The prior of a node where q moves is computed in B_q, and so are q's
  rollout moves, using the same one-ply rule as before.
- **Outcomes still come from W.** Moves and chance outcomes are taken from W and replayed in each B_q.
  - A chance outcome that is impossible in B_q is redrawn from B_q's own distribution.
  - If B_q cannot follow W at all, q falls back to choosing in W for the rest of that rollout.
  - All of these events are counted.
- **Unchanged:** root priors (8 worlds), leaf values and the tree.
- **Memory conditions.** Forgetful players draw their own B under their memory condition. The opponent's B uses the
  opponent's full log, falling back to the same memory condition when a forgetful world cannot support a full-memory
  draw.
- **Known residual.** A hidden chance outcome drawn *during* a rollout that is also possible in B_q is copied into
  B_q, because the evaluator cannot tell hidden outcomes from public ones.

Supporting fix in `membench/games/weighbridge_night.py`:
- Worlds now also rewrite the opponent's stored lantern records, not just its lantern text lines. Before this,
  drawing the opponent's beliefs inside a world failed with an empty sampler pool.
- Nothing read those records inside a world before, so no earlier result changes.

Other code changes:
- `membench/longrun.py` records belief statistics and can also play short scbench games.
- New: `membench/info_search.py` (summary script) and `membench/tests/test_belief_search.py`.

Sync: 0 failed draws and 0 fallbacks in the three memory games. In Ferryman's Assay and Meridian Ledger, about 45% of
rollout moves fall back to W, because the opponent plays a hidden card that the belief world does not give it.

**Pre-registered results** (rules fixed before any result with the change):

| check | result | rule | outcome |
|---|---|---|---|
| (b2) Spurious, greedy vs `:b`, n = 16, same deals | 1.00 [0.81, 1.00] | ≤ 0.35 | fail |
| (b2) Weighbridge, greedy vs `:b`, n = 16, same deals | 0.50 [0.28, 0.72] | ≤ 0.35 | fail |
| No weakening: `gmcts:50:w8:t0.08:b` vs `gmcts:50:w8:t0.08`, v0.1 games, n = 24 each | Ferryman's 0.54 [0.35, 0.72], Lamplight 0.50 [0.31, 0.69], Meridian 0.50 [0.31, 0.69], Saros 0.375 [0.21, 0.57]; pooled **0.48** | pooled ≥ 0.50 | fail (no single game ≤ 0.35) |
| Report only: `:b` vs old search, load 1, n = 8 | Spurious 0.50 [0.21, 0.79]; Weighbridge 0.375 [0.14, 0.69] | – | no gain |

**Cost per move** (seconds; `gmcts:50` at load 1, or v0.1 games):

| game | old search | `:b` | ratio |
|---|---|---|---|
| Spurious | 0.51–0.55 | 0.84–0.95 | 1.6–1.7× |
| Turncoat (probe) | 1.06 | 2.33 | 2.2× |
| Weighbridge | 0.33–0.35 | 1.41–1.51 | 4.3× |
| v0.1 games | | | 1.3–1.6× |

At load 3, Weighbridge (3,016 decisions) with two `lfmcts:20:…:b` players would take roughly 40 min per game
instead of about 10. Affordable, but not for no gain.

## 4. Report-only diagnostics (decide nothing)

| diagnostic | result |
|---|---|
| Weighbridge, greedy vs `gmcts:50:…:rel:d0` (no rollouts), n = 8 | 0.625 [0.31, 0.86] |
| Spurious, greedy vs `gmcts:50:…:rel:d0`, n = 8 | 1.00 [0.68, 1.00] |
| Spurious, heuristic coin value 0.25 → 1.0 (both players, old search), n = 4 | 1.00 (search still made 35 enquiries and 0 audits per game) |
| Spurious, coin value 0.25 → 3.0, n = 4 | **0.50** [0.15, 0.85]. Search enquiries fell from 43 to 22 per game and it now audits (about 2 per game); greedy's buys fell from 43 to 28. The seat-1 player won all 4 games, so this small sample also hints at a seat effect under that heuristic. |

The coin-value runs patch a constant in a scratch script (`diag/diag_coin.py`, raw games in `diag/`). They test an
explanation. They are not a proposed change.

## 5. What a better reference player would need (open for the lead)

1. **Spurious Hands: a heuristic that values coins by what they buy.** For example, a coin's expected lot value this
   era, so that a coin kept for buying or auditing is worth points. This is a change to game code (the heuristic),
   not the rules. It would also change greedy. It needs the lead's approval because each game has used its one
   documented revision; strictly, the heuristic is not a rule. The n = 4 diagnostic with coin value 3.0 took greedy from 1.00 to 0.50, which supports this explanation. A real fix would need its own pre-registered test, including seat balance.
   - The general search-side alternatives are both too expensive:
     - rollouts to the end of each era (about 150 decisions at load 1), which would be ~5–10× the cost;
     - a learned value function.
2. **Weighbridge Night: probably a game problem, not a search problem.** No search variant separates from greedy:
   more simulations, no rollouts, belief leaves. Options:
   - accept that (b) fails and drop the game;
   - ask for a design revision that rewards planning across nights (the design's one revision is already used);
   - test a small solved version to see whether greedy really is near-optimal.
3. **Belief leaves** are the principled fix for the clairvoyance blind spot, and they are kept as an option. They are
   not in the ladder, because they showed no gain on v0.1 games or in these games. They may matter for future designs
   whose value really comes from deferring decisions until information arrives.

## Tests

`./run.sh pytest -q`: 474 passed, 2 skipped. New tests (`membench/tests/test_belief_search.py`, 11) cover:
- spec parsing;
- no belief work happens without `:b`;
- belief worlds match the mover's status and legal moves while hidden facts are redrawn;
- the search stays in sync on the memory games;
- the forgetful belief search runs;
- Weighbridge worlds keep the opponent's lantern records consistent.
