#!/usr/bin/env bash
# 13 Dec 2026: Switchyard Harvest (a-c) filters, then (d,e) and its ladder if it passes.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench filters --games switchyard_harvest --processes 6 > results/logs/filters_v3_switchyard.log 2>&1
J=results/filters/switchyard_harvest.json
pass() { ./run.sh python -c "import json,sys; sys.exit(0 if json.load(open('$J')).get('$1') else 1)"; }
if [ -f "$J" ] && pass pass; then
  ./run.sh python -m scbench relevance --games switchyard_harvest --processes 6 > results/logs/relevance_switchyard.log 2>&1
  ./run.sh python -m scbench relevance-confirm --games switchyard_harvest --processes 6 >> results/logs/relevance_switchyard.log 2>&1
  if pass pass_all; then
    ./run.sh python -m scbench ladder --games switchyard_harvest --processes 6 > results/logs/ladder_switchyard_harvest.log 2>&1
  fi
fi
echo queue8 done
