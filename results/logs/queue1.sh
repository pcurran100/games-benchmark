#!/usr/bin/env bash
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
while pgrep -f "scbench filters --games all" >/dev/null; do sleep 20; done
./run.sh python -m scbench filters --games cinder_stacks --processes 11 > results/logs/filters_v3_cinder_v1.1.log 2>&1
./run.sh python -m scbench ladder --games lamplight_ledger --processes 11 > results/logs/ladder_lamplight.log 2>&1
./run.sh python -m scbench annotate --games lamplight_ledger --processes 11 > results/logs/annotate_lamplight.log 2>&1
echo queue1 done
