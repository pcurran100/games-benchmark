# membench (benchmark 2: memory of game history) — status (15 Dec 2026)

## 1. Why a second benchmark
scbench prompts are 2.5–6.6k tokens at the last move, which fits any context window. Nothing forces a memory
method to throw information away unless we impose a budget. membench uses **long games where information
appears once and is needed much later**, so a memory method that drops the wrong thing loses games.

## 2. What it will test (from the brief; the specification is being written)

| element | plan |
|---|---|
| Game length | hundreds of turns, or multi-round matches; contexts long enough that budgets bite naturally |
| Information pattern | revealed once, needed later; not shown in the current situation |
| Memory load setting | a per-game knob (number of items to track, delay before they matter) so difficulty can be swept |
| Still strategic | not a recall quiz: remembering must matter because it changes the best move |
| Key filter | **memory dependence:** a *forgetful* search player (remembers only the last K events) vs a full-memory player; the gap measures how much memory matters |
| Other filters | scbench (a)–(f) where they make sense |
| LLM setups | fixed memory budgets; the model's own reasoning trace kept across moves |
| Strategy docs | not now; maybe later |

## 3. Status

| item | status |
|---|---|
| Phase A agent (separate, started 15 Dec) | 🔄 running: specification, forgetful player + memory-dependence test, game plan, own decision log |
| Files so far | code under `membench/` (forgetful player, memory-dependence script, agents, diagnostics) is being written; docs to appear in `docs/membench/` (SPEC.md, GAMES_PLAN.md, DECISIONS.md) |
| Games ready | **0** |
| Seed candidates | scbench batch-3 games/designs with high memory relevance: Monsoon Ropewalk, Homing Season, Saros Seals (implemented, but short: < 7k tokens); Barker's Quarry, Tincture Relay, Wreck Almanac (designs only) |

## 4. Still missing
1. Review of the phase A specification and memory-dependence results (by you)
2. A dedicated design batch for long, memory-dependent games, with a memory-load setting
3. Implementation, filters (incl. memory dependence), ladders
4. Decision: do idea (b) "progressive revelation" games act as a control here?
5. The memory methods themselves (shared with scbench; see `06_MEMORY_METHODS.md`)
