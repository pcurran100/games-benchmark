#!/usr/bin/env bash
# 15 Dec 2026: baseline novelty run (random / greedy / gmcts:200 subjects) on the 6 confirmed v0.1 games.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench experiment --config configs/exp0_baselines.yaml --processes 2 > results/logs/exp0_baselines_v3.log 2>&1
./run.sh python -m scbench novelty --config configs/exp0_baselines.yaml --exp results/experiments/exp0_baselines_v3 --processes 2 >> results/logs/exp0_baselines_v3.log 2>&1
./run.sh python -m scbench report --exp results/experiments/exp0_baselines_v3 >> results/logs/exp0_baselines_v3.log 2>&1
echo queue19 done
