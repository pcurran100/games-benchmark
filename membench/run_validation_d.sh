#!/usr/bin/env bash
# Phase A, part D: why does gmcts beat fmcts:kall (sampler control ~0.62 pooled)? Two candidate causes,
# tested on the two fast games: (1) the 1/|legal| opponent-policy term in the MCMC target (:pol0 drops it);
# (2) correlated worlds (:n8 = 8 proposals between samples instead of 2).
cd "$(dirname "$0")/.."
until grep -q DONE_C membench/results/validation_c.log; do sleep 30; done
./run.sh python -m membench.memdep --processes 2 --games mirror_locks turning_point \
  --pairs gmcts:100,fmcts:100:kall:pol0 gmcts:100,fmcts:100:kall:n8 --n 20
echo DONE_D
