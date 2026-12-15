#!/usr/bin/env bash
# 13 Dec 2026 (restart): remaining relevance filters (d,e), then near-miss confirmation of (d) for all 8.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench relevance --games silt_stargazers mirror_locks index_fossil fogbound_peal gaffers_frontier --processes 6 >> results/logs/relevance.log 2>&1
./run.sh python -m scbench relevance-confirm --games lamplight_ledger turning_point tidepress silt_stargazers mirror_locks index_fossil fogbound_peal gaffers_frontier --processes 6 > results/logs/relevance_confirm.log 2>&1
echo queue6a done
