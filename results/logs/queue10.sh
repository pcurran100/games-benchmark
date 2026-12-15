#!/usr/bin/env bash
# 14 Dec 2026: Cinder Stacks v2 full filters, after queue9 finishes.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
while pgrep -f "queue9.sh" >/dev/null; do sleep 60; done
g=cinder_stacks
./run.sh python -m scbench filters --games "$g" --processes 4 > "results/logs/filters_v3_$g.log" 2>&1
if ./run.sh python -c "import json,sys; sys.exit(0 if json.load(open('results/filters/$g.json'))['pass'] else 1)"; then
  ./run.sh python -m scbench relevance --games "$g" --processes 4 > "results/logs/relevance_$g.log" 2>&1
  ./run.sh python -m scbench relevance-confirm --games "$g" --processes 4 >> "results/logs/relevance_$g.log" 2>&1
fi
echo queue10 done
