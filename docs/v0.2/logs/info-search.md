# v0.2 memory track: filter (b) and information-gathering moves (decision log)

Branch `v02-info-search`. Task (lead, 2026-12-31): greedy is not clearly beaten by the reference search in Spurious
Hands, Turncoat Annals and Weighbridge Night (load-0 screen). First re-check at load 1; if (b) still fails, improve
how the reference search values information-gathering moves, as one general change for all games. No game-rule or
threshold changes. "Claude" = proposed by this agent, not yet approved by the lead. Newest last.
Results: `results/experiments/v02_info_search/REPORT.md`.

| date | decision / finding | why | status |
|---|---|---|---|
| 2026-12-31 | **Pre-registered load-1 re-check (before any result):** greedy vs `gmcts:50:w8:t0.08:rel` in `spurious_hands_1`, `turncoat_annals_1`, `weighbridge_night_1`; n = 16 mirrored games per game (8 deals, seed 100, fresh deals); pass if greedy's score ≤ 0.35 (filter (b)); near-miss rule: if the score is within 0.05 of 0.35 (0.30–0.40), double to n = 32 and decide on the pooled score. 95% Wilson CIs reported. Plan file `results/experiments/v02_info_search/plan_load1.json`. | **50 simulations, not 20:** filter (b) is defined against the default opponent (`gmcts:50:w8:t0.08`, rel for long games) in both pre-registered plans (long-games plan and its 20-simulation re-plan, which moved only the memory conditions to 20); the load-0 failure was measured against the same opponent, so the re-check isolates the effect of game length. | Claude |
