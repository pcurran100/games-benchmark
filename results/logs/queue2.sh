#!/usr/bin/env bash
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
while pgrep -f "queue1.sh" >/dev/null; do sleep 20; done
./run.sh python -m scbench confirm --games mirror_locks index_fossil --processes 11 > results/logs/confirm_v3.log 2>&1
./run.sh python -m scbench ladder --games turning_point --processes 11 > results/logs/ladder_turning.log 2>&1
./run.sh python -m scbench annotate --games turning_point --processes 11 > results/logs/annotate_turning.log 2>&1
echo queue2 done
