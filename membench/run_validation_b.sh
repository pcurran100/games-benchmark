#!/usr/bin/env bash
# Phase A validation, part B (replaces phases 2-4 of run_validation.sh after phase 1 results:
# K-curve moved from Homing Season (MD(0) = 0.40) to Saros Seals (0.90); Monsoon extended to n = 60).
cd "$(dirname "$0")/.."
while pgrep -f "python -m membench.memdep" > /dev/null; do sleep 20; done
M="./run.sh python -m membench.memdep --processes 2"
ALL="monsoon_ropewalk homing_season saros_seals lamplight_ledger turning_point mirror_locks"
# 2. sampler control
$M --games $ALL --pairs gmcts:100,fmcts:100:kall --n 20
# 3. memory curve
$M --games saros_seals monsoon_ropewalk --pairs fmcts:100:kall,fmcts:100:k16 fmcts:100:kall,fmcts:100:k64 --n 20
# 1b. Monsoon main contrast extended to 60 games (resumes the 30 already played)
$M --games monsoon_ropewalk --pairs fmcts:100:kall,fmcts:100:k0 --n 60
# 4. memory-aids control
$M --aids --games monsoon_ropewalk lamplight_ledger --pairs fmcts:100:kall,fmcts:100:k0 --n 20
echo DONE
