#!/usr/bin/env bash
# 14 Dec 2026: full filters (a-c), then (d,e) + near-miss confirmations, for revised games and Notch & Foil.
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
for g in index_fossil fogbound_peal notch_foil; do
  ./run.sh python -m scbench filters --games "$g" --processes 4 > "results/logs/filters_v3_$g.log" 2>&1
  if ./run.sh python -c "import json,sys; sys.exit(0 if json.load(open('results/filters/$g.json'))['pass'] else 1)"; then
    ./run.sh python -m scbench relevance --games "$g" --processes 4 > "results/logs/relevance_$g.log" 2>&1
    ./run.sh python -m scbench relevance-confirm --games "$g" --processes 4 >> "results/logs/relevance_$g.log" 2>&1
  fi
done
echo queue9 done
