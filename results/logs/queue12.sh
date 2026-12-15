#!/usr/bin/env bash
# 14 Dec 2026: Fogbound Peal v2 near miss on (b) (0.37): pooled confirmation, then (d,e) if it passes.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
g=fogbound_peal
./run.sh python -m scbench confirm --games "$g" --processes 8 > "results/logs/confirm_$g.log" 2>&1
if ./run.sh python -c "import json,sys; sys.exit(0 if json.load(open('results/filters/$g.json'))['pass'] else 1)"; then
  ./run.sh python -m scbench relevance --games "$g" --processes 8 > "results/logs/relevance_$g.log" 2>&1
  ./run.sh python -m scbench relevance-confirm --games "$g" --processes 8 >> "results/logs/relevance_$g.log" 2>&1
fi
echo queue12 done
