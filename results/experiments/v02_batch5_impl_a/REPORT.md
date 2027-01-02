# Batch-5 memory games, set A: implementation and filters

Branch `v02-batch5-impl-a`, 2 Jan 2027. Three batch-5 memory designs built as v0.2 long games: Scionwood Fair
(cand5_24, ACCEPT), Ransom Assize (cand5_09, REVISE) and Crossways Almanac (cand5_26, REVISE; the judge's revisions are
applied as design-stage changes). Decision log and pre-registration: `docs/v0.2/logs/batch5-impl-a.md`. Raw filter games
(seeds and full action lists): `raw_filters/`. Table: `filters.json`.

## Bottom line

- **Scionwood Fair passes every filter that was run**, at 32k, 64k and 128k tokens, without using its one revision.
- **Ransom Assize and Crossways Almanac pass every memory filter at all three loads, but fail on skill checks at load 1.**
  Greedy beats `gmcts:50` in both (0.92 and 0.75), and in Crossways ten times more search does not help (0.42).
  Neither has been revised; that decision is left to the lead.
- Filters (d) room for creativity and (f) ladder Elo were not run (as in the long-games plan).
- Everything here measures search players. No language model has played these games.

## Filters

Score of the first-named player with its 95% Wilson interval. All search players use `:w8:t0.08:rel`.
"Full" = `lfmcts:20:all`. Thresholds and sample sizes were fixed before any filter game.

### Load 1 (32k tokens)

| filter | rule | Scionwood Fair | Ransom Assize | Crossways Almanac |
|---|---|---|---|---|
| (g) full vs no memory, n = 12 | ≥ 0.65, lower bound > 0.5 | 1.00 [0.76, 1.00] | 1.00 [0.76, 1.00] | 1.00 [0.76, 1.00] |
| (h) full vs last 8k tokens, n = 14 | ≥ 0.60 | 0.79 [0.52, 0.92] | 1.00 [0.79, 1.00] | 0.93 [0.69, 0.99] |
| (HS) full vs 25% summary, n = 20 | ≥ 0.60 | 0.90 [0.70, 0.97] | 0.75 [0.53, 0.89] | 1.00 [0.84, 1.00] |
| sampler control, n = 8 / 16 / 8 | 0.40-0.60 | 0.50 [0.22, 0.79] | 0.50 [0.28, 0.72] | 0.50 [0.22, 0.79] |
| (a) `gmcts:100` vs `gmcts:10`, n = 24 | ≥ 0.65, lower bound > 0.5 | 1.00 [0.86, 1.00] | 0.96 [0.80, 0.99] | **0.42 [0.25, 0.61] fail** |
| (b) greedy vs `gmcts:50`, n = 12 | ≤ 0.35 | 0.00 [0.00, 0.24] | **0.92 [0.65, 0.99] fail** | **0.75 [0.47, 0.91] fail** |
| (b) random vs `gmcts:50`, n = 8 | ≤ 0.35 | 0.00 [0.00, 0.32] | 0.00 [0.00, 0.32] | 0.00 [0.00, 0.32] |
| (c) first player, pooled | 0.40-0.60 | 0.51 (n = 98) | 0.51 (n = 106) | 0.44 (n = 98) |

Ransom's sampler control was a near miss at n = 8 (0.625) and was doubled, as pre-registered.

### Loads 2 and 3 (64k and 128k tokens)

| filter | load | Scionwood Fair | Ransom Assize | Crossways Almanac |
|---|---|---|---|---|
| (g), n = 8 | 2 | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] |
| (h), n = 10 | 2 | 1.00 [0.72, 1.00] | 1.00 [0.72, 1.00] | 1.00 [0.72, 1.00] |
| (HS), n = 16 | 2 | 0.88 [0.64, 0.97] | 0.75 [0.51, 0.90] | 1.00 [0.81, 1.00] |
| (c), n = 34 | 2 | 0.56 | 0.50 | 0.50 |
| (g), n = 8 | 3 | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] | 1.00 [0.68, 1.00] |
| (h), n = 10 | 3 | 1.00 [0.72, 1.00] | 1.00 [0.72, 1.00] | 1.00 [0.72, 1.00] |
| (HS), n = 12 | 3 | 1.00 [0.76, 1.00] | 1.00 [0.76, 1.00] | 1.00 [0.76, 1.00] |
| (c), n = 30 | 3 | 0.50 | 0.50 | 0.50 |

(j) passes for all three: history grows with load, and (g) is 1.00 at loads 1 and 3.

(c) at loads 2-3 says little: when one side wins every game, mirrored pairs give exactly 0.50 by construction. Two (c)
results lie within 0.05 of the band edge (Crossways load 1, 0.44; Scionwood load 2, 0.56). (c) pools all filter games of a
load, so it was decided on the final pool instead of replaying the load (logged when Crossways first came close).

## Is the record hard to summarise?

| game | load | history (Qwen tokens, estimate) | decisions | lossless record | share of history | summary budget tested |
|---|---|---|---|---|---|---|
| Scionwood Fair | 1 / 2 / 3 | 33k / 68k / 129k | 458 / 637 / 1,056 | 15.0k / 31.2k / 60.7k | 45-47% | 3.7k / 7.8k / 15.2k |
| Ransom Assize | 1 / 2 / 3 | 33k / 65k / 133k | 380 / 732 / 1,460 | 6.9k / 13.5k / 27.1k | 20-21% | 1.7k / 3.4k / 6.8k |
| Crossways Almanac | 1 / 2 / 3 | 33k / 64k / 127k | 576 / 1,056 / 2,048 | 12.9k / 26.0k / 53.8k | 39-42% | 3.2k / 6.5k / 13.5k |

Losing three quarters of the lossless record costs the search player games in all three. The record is largest in
Scionwood and Crossways. Ransom's complete record is only a fifth of its history, so a model that takes perfect notes
could carry it in about 7k tokens at load 1. The summaries are fixed algorithms written for each game; a model's own
summary may do better or worse.

## Diagnostics (not filters)

**Greedy against stronger or better-informed search at load 0 (n = 8 each).** Against `gcheat:50`, which sees the hidden
state, greedy scores 0.62 in Ransom and 0.12 in Crossways; against `gmcts:200`, 0.25 in both. Suggestive only.

**Greedy vs `gmcts:200` at load 1 (n = 8 each).** Ransom 0.38 [0.14, 0.69] (0.92 against `gmcts:50`); Crossways 0.62
[0.31, 0.86] (0.75 against `gmcts:50`). In Ransom, four times more search probably removes greedy's advantage, which points
to the reference's search budget. In Crossways there is no clear change, in line with its failed filter (a): more search
does not help there, so the search or its heuristic may misjudge the game, or skill matters little. Neither changes the
failed filter (b).

**Seat balance between identical players at load 1 (`gmcts:20`, n = 40 each), first-player score:** Scionwood 0.60
[0.45, 0.74], Ransom 0.45 [0.31, 0.60], Crossways 0.55 [0.40, 0.69]. No seat advantage is shown, but none is ruled out:
Scionwood sits on the upper edge of the 0.40-0.60 band (median margin 1 point for the first player). Ransom's strong
second-player edge in the small screen did not repeat.

## Limits

- Small samples: a 1.00 from 8 games is compatible with a true score of about 0.68.
- Scionwood's seat balance needs more equal-strength games before it is called settled.
- Paid-information moves (levies in Scionwood, consults in Crossways) may be undervalued by the current search.
- Strategy books have not been written for these games.

## Cost

About 40 process-hours for the filter games (estimate before the runs: 47 to 60). Load-1 diagnostics: about 6 more. No cloud spending.

Full test suite: 567 tests, all parts exit cleanly.
