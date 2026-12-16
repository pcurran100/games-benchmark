#!/usr/bin/env bash
# Phase A, part C: Turning Point full-vs-forgetful re-run with the fixed status text (scbench fix
# 15 Dec 05:43). The pre-fix run is kept in membench/results/memdep_prefix_turning_point/.
cd "$(dirname "$0")/.."
until grep -q DONE membench/results/validation_b.log; do sleep 30; done
./run.sh python -m membench.memdep --processes 2 --games turning_point --pairs fmcts:100:kall,fmcts:100:k0 --n 30
echo DONE_C
