#!/usr/bin/env bash
# 15 Dec 2026: Homing Season v2 (seat-balance revision) full evaluation, two passes.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
for pass in 1 2; do
  ./run.sh python -m scbench pipeline --processes 2 --games homing_season >> results/logs/pipeline_gmcts.log 2>&1
done
echo queue21 done
