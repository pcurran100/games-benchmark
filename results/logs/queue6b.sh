#!/usr/bin/env bash
# 13 Dec 2026 (restart): Switchyard Harvest filters (a-c), then the missing ladders.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench filters --games switchyard_harvest --processes 6 > results/logs/filters_v3_switchyard.log 2>&1
for g in index_fossil fogbound_peal gaffers_frontier; do
  ./run.sh python -m scbench ladder --games "$g" --processes 6 > "results/logs/ladder_$g.log" 2>&1
done
echo queue6b done
