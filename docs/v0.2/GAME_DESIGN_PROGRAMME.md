# v0.2 game-design programme

*31 December 2026. Proposed by Claude, branch `v02-game-design`. Targets and scaling are the lead's decision; the
numbers below are proposals. Decisions and findings of this programme: [logs/game-design.md](logs/game-design.md).*

## 1. Targets

| track | games now | proposed v0.2 target | new games needed | pass rate assumed (designs → passing game) | designs needed |
|---|---|---|---|---|---|
| memory | 0 at 32k (Glacier March is a 13.8k first step); 3–4 ports planned (Firn Line, Lanternwalk, Tollwater Delta, Waggle Toll) | **8** | 4–5 beyond the ports | ~10% (see below) | **~45–50** |
| creativity | 11 (v0.1 set) | **16** | 5 | ~22% (11 of 50 earlier designs) | **~25** |
| learning | 2 (Turning Point, Slag Ledger; Tidepress also showed headroom) | **6** | 4 | ~8% if designed from scratch | ~50, **or** scripted habit opponents for existing games (cheaper, recommended first) |

**Measured pass rates.** 50 designs → 28 implemented (56%, judge-selected) → 11 passed all six filters (39% of
implemented, 22% of designs). Failures: (d) room for creativity 7, (c) seat balance 4 before revision, (b) greedy keeps
pace 3, (e) hidden information 2, (a) skill 2, others structural. Two of the four (c) failures were fixed by one
documented revision.

**Memory-track estimate.** Of the 28 implemented games, 15 passed everything except (d), which the memory track does not
require (54%). Of 17 games tested for memory dependence (g), 7 reached ≥ 0.65 (41%), though none were designed for
it. (h), (j), length and summary resistance are unmeasured. Planning value: 50% of implemented memory designs pass
(g), 50% of those pass (h)/(j)/summary → about **20% of implemented games, 10% of designs**. One revision per failed
game should raise this. The first 4–6 implemented batch-4 games will give a real number; re-plan then.

## 2. Requirements per track (checklist for designers, judge and implementers)

**All tracks**
- [ ] (a) 1000 vs 10 simulations ≥ 0.65; (b) random, first-move, greedy each ≤ 0.35 vs strong search;
  (c) first player 40–60%; (e) seeing hidden information ≥ 0.60; (f) Elo gap random → strong ≥ 400.
- [ ] Original (closest published game named by the judge, not the designer); no repeat of an existing core loop.
- [ ] Branching ≤ 25, ≤ ~150 action ids, chance at explicit small nodes, exact or near-exact fast sampler.
- [ ] Status shows only what is visible plus own holdings (memory aids off); every observation is an event line.

**Memory track** (spec: `docs/membench/SPEC.md` §3–4, lead's settings 31 Dec)
- [ ] History 32k / 64k / 128k tokens at load 1 / 2 / 3, real and relevant, no filler.
- [ ] ≤ ~500 decisions at load 1 and ≤ ~2,000 at load 3, so ≥ ~60 useful tokens per decision (search cost).
- [ ] (g) full vs present-only memory ≥ 0.65; (h) full vs last ~8k tokens ≥ 0.60; (j) load 3 ≥ load 1.
- [ ] Hard to summarise: a ~1,500-token note and the "memory aids" fact table both lose clearly to full history.
- [ ] Load parameter scales the relevant information, not only the length.
- [ ] A short screening variant (load 0, ~100–150 decisions) is welcome, so (a)–(c) can be screened cheaply.
- [ ] Forced-reveal games: second batch; flag designs that need a better reference player than IS-MCTS.

**Creativity track**
- [ ] (d) ≥ 20% open positions; ≥ 3 viable plans that stay viable late; a strategy book is meaningful and beatable
  (principles with exceptions); (f) ≥ 400 Elo.

**Learning track**
- [ ] A fixed habit of a scripted opponent is visible in its records and exploitable for ≥ +0.10 score; balanced play
  stays strong; ≥ 4 candidate habits named in the design.

## 3. Mechanic families

Existing 28 implemented games cover: area majorities (bids, colour groups, silos), secret goals over shared pieces,
shared pointer over hidden tiles, sliding-window reveals, tile laying, routing, stacking, permutation rows, spreading
hazard, simultaneous commitments, engine building (Slag Ledger), price-impact trading (Ferryman's Assay), hidden income
(Meridian Ledger), player-seeded hidden queue (Monsoon Ropewalk), prediction staking (Saros Seals), delayed return
(Homing Season), sabotage lanes, deduction race, drafting, action programming, network over hidden terrain (Firn Line,
Glacier March), race with hazards, asymmetric roles, packing, contracts.

| families | status |
|---|---|
| Batch 4, memory (24): pedigree deduction; late decoding; testimony and cross-examination; long delay lines; identity tracking through a sorting network; hidden-rule discovery by experiment; order-preserving recycling; evolving hidden ecology over seasons; time capsules; hidden logistics; commitments audited later; two-sided hidden movement; delayed settlement; chronology reconstruction; retroactive scoring; breaking a private code; rumour propagation; secret agendas from long behaviour; hidden pool contributions with noisy audits; many hidden timers; information brokerage; lexicon learning; hand reconstruction over passing cycles; escalating memory load | new in batch 4 |
| Batch 4, creativity (4): multi-path tableau; positional play with hidden reserves; interlocking timing windows; flexible set building with hidden recipes | new in batch 4 |
| Batch 4, learning (2): repeated risk/bluff confrontations with readable habits; escalating difficulty across a match | new in batch 4 |
| **Still open (batch 5+)**: forced-reveal games (lead: second batch); progressive revelation as a tagged axis; negotiation/trade with face-down settlement; asymmetric long campaigns; games where early strategy pays off much later (multi-step plans, untested); escalating opponents across a match | planned |

## 4. Pipeline

| step | who | output | gate |
|---|---|---|---|
| 1. design | ≤ 30 independent `claude -p` sessions, no tools, one family + seed each (`designs/prompts_batch4/`) | `designs/candidates_batchN/` | required sections present |
| 2. judge | one independent `claude -p` session, all designs inline, rubric `judge.md` | `designs/judged/judge_report_batchN.md` | ACCEPT/REVISE; ranked; risk flags |
| 3. pick | lead (or Claude under a standing rule: top 6–8 memory, ≤ 1 per core loop) | list | lead |
| 4. implement | one implementer session per game (`docs/IMPLEMENTER_BRIEF*.md` + a memory-track addendum: load parameter, memory-aids rendering, token count) | `membench/games/<game>.py` + rules | conformance tests |
| 5. conformance | tests: legality, termination, zero-sum, no leaks (status identical across resampled worlds), resample consistency, history length per load | – | all pass |
| 6. screen (cheap) | (c) and (b)-greedy at load 0/1 with early stopping; stop at first clear failure | – | (b), (c) |
| 7. filters | (a), (f) at load 1; (g), (h) at load 1; length and (j) at load 3; summary test (memory aids on vs full) | results | all pass |
| 8. one revision | one documented revision per failed game, aimed at the diagnosed cause; re-run from scratch | – | as 7 |
| 9. track extras | books (creativity), scripted habit opponents + exploit headroom (learning), probe positions (memory) | – | – |

## 5. Design rules from past failures

1. **Seat balance by construction**: alternate the start player per round, explicit komi, symmetric tie-breaks; no
   fixed last mover.
2. **Points now must conflict with position later** (tempo, information that only pays later, denial), or greedy keeps pace.
3. **Skill compounds**: no single final reveal, no tie-breaks deciding many games; long games spread chance out.
4. **Memory must be measured, not claimed**: forgetting must be costly against a present-only and a last-8k player;
   facts must not be cheaply re-observable or visible in the position.
5. **Summary resistance needs a mechanism**, not length: relevance unknown when a fact appears, later reveals that
   re-interpret earlier events, contextual evidence, large joint state, order and timing. A fact table is not enough
   (Glacier March's lesson).
6. **Room for creativity needs competing plans** that stay viable late (creativity track only).
7. **Search-friendly**: factor large choices, small chance nodes, fast replay, exact sampler; the memory track's
   generic MCMC sampler replays the whole history per proposal, so per-decision cost matters at 500–2,000 decisions.
8. **Name the reference-player limit**: designs whose skill is concealment or choosing what to reveal are flagged; they
   wait for a better reference player.

## 6. Cost and time per batch

| item | batch 4 (measured or estimated) |
|---|---|
| 30 designer sessions (≤ 6 at once) | measured: ~8 min and ~$0.9 (list-price equivalent, logged-in Claude Code) per session; 32 sessions incl. a pilot and one accidental duplicate = $29.7, ~50 min wall time |
| 1 judge session | measured: $2.2, ~6 min (all 30 designs inline, ~120k tokens) |
| Implementation | ~1 implementer session per game (batch 3: about 1–2 hours each, run 3–6 in parallel) |
| Filters, short games (v0.1) | ~15 games in about a day on 6–9 processes |
| Filters, memory games | **unmeasured; the main cost**. At 300–500 decisions per load-1 game, each match is roughly 5–10× a v0.1 match, and (g)/(h) use the MCMC sampler. Estimate ~1–2 CPU-days per game with early stopping; measure on the first two games before committing to more |

Designer and judge sessions run through the logged-in Claude Code (no API key, no AWS); filters run on the local CPU
(≤ 2 processes while other agents share it), so the development compute cap ($400) is untouched by design batches.

## 7. Scaling

- **Now (v0.2):** batch 4 (this one: 24 memory, 4 creativity, 2 learning), implement the judge's top 6–8 memory designs,
  measure real pass rates and filter cost on them, then batch 5 (forced-reveal and the open families, ~20–30 designs).
- **Many batches:** the design and judge steps are cheap and parallel; the bottleneck is implementation and filters.
  Run one batch, implement 6–8, measure, update the pass rates above, then decide the next batch. Keep the judge
  independent and the rubric fixed within a batch; change prompts only between batches, with the reason logged.
- **40–60 games (deferred, lead decides):** at the measured ~22% (creativity) and an assumed ~10% (memory), 40–60
  games need roughly 200–300 designs and 110–170 implementations; the filters would need server compute. This programme
  produces the numbers that decision needs (real memory-track pass rate and CPU cost per game) after the first 6–8
  batch-4 implementations.

## 8. Batch 4 result and next steps

30 designs (24 memory, 4 creativity, 2 learning); judge: `designs/judged/judge_report_batch4.md`.
- **Memory:** no design accepted as is; 14 REVISE, 10 REJECT (mostly: the useful memory is a small current-state
  table). Recommended first (one per core loop, each with the judge's named revision): Spurious Hands, Leat Assize,
  Seedline, Turncoat Annals, Hagmoss, Harbour Cant, Weighbridge Night; alternate Chartwire. Four of the seven need a
  better reference player in part.
- **Creativity:** Catchnet, Night Dial (and Heartnote) accepted. **Learning:** Fogbar Pilots accepted.
- **Next:** apply the judge's revision to each chosen memory design (one revision session each, or by the implementer),
  implement 2 first (suggested: Spurious Hands and Seedline, no reference-player flag) to measure filter cost and the
  real pass rate, then the rest; batch 5 = forced-reveal games plus the open families, with the prompt changes listed
  in the log.
