#!/usr/bin/env bash
# 13 Dec 2026: Gaffer's (e) near-miss confirmation -> its ladder if it passes; then baselines with novelty v2.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench relevance-confirm --games gaffers_frontier --processes 6 > results/logs/relevance_confirm_gaffers.log 2>&1
if ./run.sh python -c "import json,sys; sys.exit(0 if json.load(open('results/filters/gaffers_frontier.json'))['pass_all'] else 1)"; then
  ./run.sh python -m scbench ladder --games gaffers_frontier --processes 6 > results/logs/ladder_gaffers_frontier.log 2>&1
fi
./run.sh python -m scbench experiment --config configs/exp0_baselines.yaml --games turning_point silt_stargazers mirror_locks --processes 6 > results/logs/exp0_baselines_v2.log 2>&1
./run.sh python -m scbench novelty --config configs/exp0_baselines.yaml --exp results/experiments/exp0_baselines_v2 --processes 6 > results/logs/novelty_exp0.log 2>&1
echo queue7 done
