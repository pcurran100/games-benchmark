# Batch-4 memory games, set A: implementation and cheap screen

Branch `v02-memgames-a`, 31 Dec 2026. The four batch-4 memory designs judged REVISE are built as v0.2 long games:
Spurious Hands (cand4_24), Seedline (cand4_01), Turncoat Annals (cand4_14) and Weighbridge Night (cand4_05).
Each uses `membench/games/longbase.py`, the same memory conditions (`all`, `kK`, `rT`, `sB`), the same search players
(`lfmcts`) and the same match driver (`membench.longrun`). So the long-games filter plan (g, h, HS, j, sampler
control, a, b, c, f) runs on them unchanged.

Decision log: `docs/v0.2/logs/memgames-a.md`. Raw games (with full action lists and seeds for replay):
`raw/*.jsonl`. Screen summary: `screen_summary.json`.

**Bottom line**
- All four build, all their tests pass, and all four hit the token targets.
- **Memory:** at load 1, full memory beat present-only memory in every game played (4 of 4 per game).
- **Skill:** random always loses to search, but the "greedy" player is not beaten clearly by `gmcts:50` in three of the
  four games (filter (b) would fail as things stand); see "Greedy vs search" below.
- **Cost:** a full filter battery is about 70 CPU-hours at the costs measured on this loaded machine, or about 90 with a
  near-miss reserve.

## What was built

| game | module | revision applied (the design's one documented revision) | other interpretation choices |
|---|---|---|---|
| Spurious Hands | `membench/games/spurious_hands.py` | purse 18 per era (carry-over ≤ 3 kept); lots per era cut 20% (40/48/56/64); registry names a past lot with probability 0.8 | registry names only archived lots ≥ 10 lots old whose verdict is not yet public; hidden years drawn as band + offset; dossier cards are kept holdings (shown in status); audit target factored as group, then lot |
| Seedline | `membench/games/seedline.py` | per-season trials removed (latent loci only at debut and through deliveries and tests); parent × offspring crosses forbidden | the forbidden cross may be declared but sets no seed, because an illegal-move list would reveal the pedigree; **extinction guard (new rule, needs the lead's OK)**: the Exchange is topped up to 2 founders at each season start, since otherwise games with few crosses run out of plants and every decision becomes forced |
| Turncoat Annals | `membench/games/turncoat_annals.py` | independent event years; each event forged with probability 1/4 with one forged year; turning point on a coarse grid (one per edition, or never); worlds by turning-point enumeration plus per-event conditionals | deeds are holdings shown in status; forced entries applied automatically; ABBA start order |
| Weighbridge Night | `membench/games/weighbridge_night.py` | one crier statement per action (seal or weight comparison, 50/50); load-1 street D = 24 (the judge said ~20, but D = 20 measured only ~17.6k tokens from slip to exit; D = 24 gives a median of 20.9k for rows crossing the whole street, and 38% of all rows reach ≥ 20k) | one porter per night works every row (Player 0 on odd nights): read literally, the design's per-position alternation gives each row the same worker for its whole journey |

Rules: `membench/games/rules/<module>.md`. Tests: `membench/tests/test_<module>.py`. These check:
- the text log, parsed, holds exactly what the player knows (also the opponent's rewritten lines in a world);
- the sampler against exact enumeration on small instances;
- for the Gibbs samplers, that worlds are not biased towards the truth;
- status and legal moves are unchanged across worlds under all, k0, r and s modes;
- fast rollouts change no decision.

The generic long-game tests (`membench/tests/test_long_games.py`) also cover all loads.

Full suite: **427 passed, 1 skipped**.

### Samplers

| game | full-memory sampler | check |
|---|---|---|
| Spurious Hands | near-exact: per-variable domains + clause propagation; exact draws for unclaused variables; Gibbs with exact conditionals (prior draw + repair, 8 burn-in sweeps, 1 sweep per world) | total-variation distance < 0.03 vs enumeration; truth-start agreement 0.462 vs 0.459; ≤ 1.5 ms per world |
| Seedline | near-exact: persistent Gibbs chain per (player, mode), exact conditionals, cold start from an arc-consistent forward fill, never from the truth | marginals within 0.02 of enumeration on a loopy pedigree; starting from the truth would bias worlds (0.89 vs 0.81 agreement), so it is not used; 0 fallbacks in a load-1 game |
| Turncoat Annals | near-exact: Gibbs with exact block conditionals plus cluster-shift, forgery-moving and role-swap moves (starts at the truth, 6 burn-in sweeps) | matches enumeration on 6 small instances; truth-start bias ≤ 2 points |
| Weighbridge Night | **exact** for full memory (the 5,760 deals per row consistent with the player's slips, numpy); window modes start a forgotten row from a uniform prior plus vectorised rejection | brute-force test |

Summary (`sB`) models: all are generous "perfect notes", documented in each module.
- **Spurious Hands:** per-variable year ranges, clauses and chains at compact cost.
- **Seedline:** per-plant records, plants nearest to the living ones first.
- **Turncoat Annals:** verdicts first, then the earliest letters.
- **Weighbridge Night:** rows all-or-nothing at 57 tokens per row, Belady by exit night.

## Lengths per load (each player's own log at the last decision, exact Qwen2.5 tokens)

| game | load 0 | load 1 | load 2 | load 3 | decisions (loads 0 / 1 / 2 / 3) | complete fact table (aids) |
|---|---|---|---|---|---|---|
| Spurious Hands (2/6/11/19 eras) | 6.4k | 33.5k (search: 34.0k) | 68k | 127k | ~120 / 440 / 830 / 1,380 | ~15k / 33k / 60k at loads 1–3 |
| Seedline (8/62/150/330 seasons) | ~5k | 32.9k (search) | ~64k (extrapolated) | ~128k (extrapolated) | ~105 / 800–840 / ~2,000 / ~4,000 | ~11k at load 1 |
| Turncoat Annals | 12.8k | 36.1k (search: 36.0k) | 63.2k | 128.3k | 136 / 400–420 / 640 / 1,290 | 4.7k / 13.3k / 23.2k / 46.8k |
| Weighbridge Night (D/E 7/18, 24/40, 30/63, 40/94) | 6.2k | 31.2k | 63.9k | 127.1k | 106 / 695 / 1,482 / 3,016 | rows × 57 |

Measured with greedy self-play unless marked "search".
- Loads 2–3 of Seedline are extrapolated from 300-decision runs; they still need a full game to confirm.
- Turncoat load 1 is 12% over target, because it was lengthened so the generic test finds enough positions.
- Everything else is within 6%.
- All designs needed more eras, seasons or rows than their tables, because Qwen counts these logs at 1.7–2.2 × chars/4.

## Cost per move (`lfmcts:20:<mode>:w8:t0.08:rel`, seconds)

| game | load 1 (implementation runs; machine load 10–15) | load 1 (screen, lighter load) | load 3, late (implementation runs) |
|---|---|---|---|
| Spurious Hands | 0.27 | 0.20 | 0.47 (r8000 0.57) |
| Seedline | 0.32 | 0.17 | not measured (estimated 0.35–0.45) |
| Turncoat Annals | 0.60 | 0.30 | 1.0–1.2 |
| Weighbridge Night | 0.16–0.19 (r8000 0.26) | 0.13 | 0.20 (r8000 0.41) |

- Cost does not grow much with history: the sampler is a small part. Most of the time goes into rollouts through the
  many chance nodes per turn (Turncoat: 21 letter draws per turn; Spurious: ~23 per lot).
- Turncoat is above the ≲ 0.3 s target on a loaded machine.
- Branching is ≤ 25 in all four.

## Cheap screen (one process, mirrored pairs)

Score is for the first-named player, with a 95% Wilson CI. Specs: `gmcts:N` and `lfmcts:20:<mode>`, all with `:w8:t0.08:rel`.

| game | random vs gmcts:50 | greedy vs gmcts:50 | gmcts:100 vs gmcts:10 | all vs k0, load 0 | all vs k0, load 1 | first player, load 0 |
|---|---|---|---|---|---|---|
| Spurious Hands | 0.00 (n = 4) | **0.75** [0.41, 0.93] (8) | 0.38 [0.14, 0.69] (8) | 0.83 [0.55, 0.95] (12) | 1.00 [0.51, 1.00] (4) | 0.60 [0.45, 0.74] (40) |
| Seedline | 0.00 (4) | 0.12 [0.02, 0.47] (8) | 1.00 [0.68, 1.00] (8) | 0.83 [0.55, 0.95] (12) | 1.00 [0.51, 1.00] (4) | 0.53 [0.36, 0.69] (32) |
| Turncoat Annals | 0.00 (4) | **0.62** [0.31, 0.86] (8) | 0.75 [0.41, 0.93] (8) | 1.00 [0.76, 1.00] (12) | 1.00 [0.51, 1.00] (4) | 0.53 [0.36, 0.69] (32) |
| Weighbridge Night | 0.00 (4) | **0.50** [0.21, 0.79] (8) | 0.50 [0.21, 0.79] (8) | 0.67 [0.39, 0.86] (12) | 1.00 [0.51, 1.00] (4) | 0.56 [0.39, 0.72] (32) |

Extra diagnostic: Spurious Hands greedy vs `gmcts:200` = 0.62 [0.31, 0.86] (n = 8).

Mean load-1 game time in the screen: 1.5 / 2.4 / 2.1 / 1.5 minutes (Spurious / Seedline / Turncoat / Weighbridge).

**Reading**
- **Memory dependence is large:** all vs k0 is 16 of 16 at load 1 across the four games, and 0.67–1.00 at load 0.
- **Seat balance** looks acceptable at load 0 at this n. Spurious Hands leans to the first player (0.60).
- **Seedline** is the only game where search clearly beats greedy and more search clearly beats less.
- **The other three** do not pass a (b)-style check at load 0. Weighbridge also shows no (a)-style gain from 100 vs 10
  simulations at this n.

### Greedy vs search (Spurious Hands), brief investigation

Replaying the 8 greedy vs `gmcts:50` games shows the two play differently:
- **Search spends on information:** about 11–23 enquiries and 2–6 strikes per game, and buys 4–11 lots.
- **Greedy hardly enquires:** it buys 5–15 lots and audits more (1–4 audits against 0–2).

The scbench "greedy" player is not the design's naive buyer:
- It does a one-ply lookahead on the game heuristic in 4 worlds drawn from **its own exact posterior**.
- Its heuristic values a vault lot by its genuineness *in the world*.
- So greedy is a posterior-sampling Bayesian buyer: a sound policy in a game whose value is mostly "buy what is
  probably genuine".

In a determinized search, by contrast, an enquiry has no value inside a world (the world already fixes the answer). It
costs a coin, so the search spends coins on information that its own evaluation cannot credit. This is strategy fusion,
the standard IS-MCTS weakness, and it hits games built on paid information.

| explanation | evidence |
|---|---|
| game | Load 0 has only 2 eras, so information has little time to pay off. |
| margin scale | Margins of 4–25 points against a scale of 6 look reasonable. A run with the scale set to 2 and 15 is reported below. |
| heuristic | Fine for greedy; the weak point is the search's evaluation of information actions (see above). |

Thresholds were not tuned. The same mechanism plausibly explains Turncoat (Take vs Enter) and Weighbridge (Lantern).

**Margin scale is not the cause.** With the scale overridden to 2 and to 15 (configured value 6), greedy scored 0.62 against `gmcts:50` both times (n = 8 each, new deals). Together with the 0.62 against `gmcts:200`, this points to the search's handling of paid information (strategy fusion) plus a short load-0 game, not to the scale. Load 1 has 6 eras, where information has time to pay off; there (b) is untested.

## Filter plan and estimated CPU-hours

The plan is the long-games one (pre-registered in `docs/v0.2/logs/long-games.md`, re-planned to 20 simulations):
- **Load 1:** (g) MD(0) all vs k0, n = 12; (h) all vs r8000, 14; HS all vs s1000, 14; sampler control gmcts:20 vs
  lfmcts:20:all, 8; (a) gmcts:100 vs gmcts:10, 8; (b) greedy vs gmcts:50, 12, and random vs gmcts:50, 8.
- **Loads 2 and 3:** MD(0) 8, (h) 10, HS 10.
- **(c):** pooled first-player score.
- **(j):** from the MD and length numbers.
- **(f):** not run.

Game time = decisions / 2 × (cost per move of seat A + seat B). Costs used:
- the conservative costs measured on the loaded machine (implementation runs above);
- gmcts:100 ≈ 5×, gmcts:50 ≈ 2.5×, gmcts:10 ≈ 0.5× the lfmcts:20 cost;
- r8000 at 1.1× (Spurious, Seedline), 1.0× (Turncoat) and 1.8× (Weighbridge).

Script: `C:\Users\Patrick\.claude\jobs\bfccce2c\tmp\memgames-a\cpuhours.py`.

| game | load 1 | load 2 | load 3 | total | with 30% near-miss reserve | longest single game (load 3, 2 × lfmcts:20) |
|---|---|---|---|---|---|---|
| Spurious Hands | 3.2 h | 2.4 h | 5.1 h | 10.7 h | 14.0 h | ~11 min |
| Seedline | 6.8 h | 5.2 h | 14.2 h | 26.3 h | 34.2 h | ~30 min |
| Turncoat Annals | 6.4 h | 4.0 h | 10.5 h | 20.9 h | 27.2 h | ~23 min |
| Weighbridge Night | 3.5 h | 2.5 h | 5.4 h | 11.4 h | 14.8 h | ~10 min |
| **all four** | | | | **69 CPU-h** | **90 CPU-h** | |

- On dedicated cloud cores the screen suggests about half these per-move costs (the load-1 screen ran at 0.13–0.30 s per move).
- Seedline loads 2–3 rest on extrapolated decisions and cost; confirm with one full load-3 game first.
- Games are independent, one process each, so the work spreads over any number of cores. Memory per process is small.
- Run (b) and (a) first: they are the likely failures.

## Open questions for the lead
1. **Filter (b) fails at load 0 for Spurious, Turncoat and Weighbridge.** It looks like a property of determinized
   search in paid-information games rather than a bug. Options:
   - accept and re-check at load 1;
   - use a stronger reference search (more simulations or worlds);
   - redefine the simple player as the design's naive policy.

   I did not change thresholds or rules.
2. **Seedline's extinction guard** is a new rule. Keep it?
3. **Turncoat cost** (0.6–1.0 s/move on a loaded machine) is driven by chance nodes in rollouts. Accept it, or change
   the shared evaluator?
4. **The 1k-summary (HS) test may fail at load 1** for Spurious Hands (the note holds nearly all per-variable
   information) and Weighbridge Night (17 of 24 rows fit). Both designs conceded this; loads 2–3 carry the claim.
5. **Known small approximations, all documented:**
   - Spurious forgetful worlds do not redraw archived chains.
   - Weighbridge forgotten rows are uniform at the cut.
   - Seedline's and Turncoat's samplers are MCMC, checked but not exact.
6. Forgetting errors (`forgetting_options`) are recorded for Spurious Hands, Seedline and Turncoat Annals, but not for
   Weighbridge Night.
