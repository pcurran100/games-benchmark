#!/usr/bin/env bash
# Phase A validation of the memory-dependence test (15 Dec 2026). 2 processes, small samples.
# Results: membench/results/memdep/*.jsonl and summary.jsonl (resumable: finished games are kept).
cd "$(dirname "$0")/.."
M="./run.sh python -m membench.memdep --processes 2"
ALL="monsoon_ropewalk homing_season saros_seals lamplight_ledger turning_point mirror_locks"
# 1. main contrast: full memory (MCMC control) vs remembers nothing but the present
$M --games $ALL --pairs fmcts:100:kall,fmcts:100:k0 --n 30
# 2. sampler control: the game's own full-memory sampler vs the MCMC full-memory sampler
$M --games $ALL --pairs gmcts:100,fmcts:100:kall --n 20
# 3. memory curve on the two longest games
$M --games monsoon_ropewalk homing_season --pairs fmcts:100:kall,fmcts:100:k16 fmcts:100:kall,fmcts:100:k64 --n 20
# 4. memory-aids control (status lists remembered facts) on games that implement aids
$M --aids --games monsoon_ropewalk lamplight_ledger --pairs fmcts:100:kall,fmcts:100:k0 --n 20
echo DONE
