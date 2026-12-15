#!/usr/bin/env bash
# 13 Dec 2026: relevance filters (d,e) for the games that passed (a-c), then the missing ladders.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench relevance --games lamplight_ledger turning_point tidepress silt_stargazers mirror_locks index_fossil fogbound_peal gaffers_frontier --processes 8 > results/logs/relevance.log 2>&1
for g in index_fossil fogbound_peal gaffers_frontier; do
  ./run.sh python -m scbench ladder --games "$g" --processes 8 > "results/logs/ladder_$g.log" 2>&1
done
echo queue5 done
