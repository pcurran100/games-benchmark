# Risks and limitations (15 Dec 2026)

| risk | why it matters | mitigation / status |
|---|---|---|
| **No LLM has played yet** | Every conclusion so far is about games and search players, not models | Pilot needs an API key |
| **Memory methods not built** | The benchmarks cannot yet test the project's core question | See `06_MEMORY_METHODS.md` |
| **Learning rate untested** | One of the three goals is missing | See `05_LEARNING_RATE.md` |
| **Short contexts in scbench** (2.5–6.6k tokens) | Memory methods are only stressed if budgets are imposed | Context setups A/B/D; membench for long contexts |
| **Memory dependence assumed, not measured** | Games may not need earlier moves as much as designed | Forgetful-player test (membench phase A); LLM full-history vs status-only check in the pilot |
| **Reference players depend on hand-written heuristics** | Opponent strength and novelty values partly reflect heuristic quality, which varies by game | Guided search helps; trained opponents are Phase 2 |
| **Rollout values reflect a fixed playout policy** | Creative moves whose payoff needs a subtle plan may be undervalued | Deeper counterfactual check (Phase 2) |
| **Thresholds adjusted after seeing data** | Garden-of-forking-paths risk | Every change logged and disclosed; near-miss rules applied symmetrically to all games |
| **Small samples** (40–80 games per test) | Several verdicts near thresholds | Near-miss confirmations; more games for v1 |
| **Moderate originality** | Judges rated designs "new structures from familiar parts" | Accepted; closest known game is recorded for each |
| **Books from one agent's self-play** | Books may encode that agent's quirks | Same process for every game; misleading/weak variants planned |
| **10–15 games** | Generality claims across game types are limited (gg-bench has 126) | v0.1 as a core set; a scale-up path to 40–60 is designed but deferred |
| **Laptop compute** | Slow; runs interrupted by sleep, memory pressure and session ends | Resumable pipeline; server recommended |
| **Uncommitted work** | Everything since 10 Dec is not in git | Commit after review |
