#!/usr/bin/env bash
# 14 Dec 2026: annotated self-play for Gaffer's Frontier (raw material for its strategy book).
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
./run.sh python -m scbench annotate --games gaffers_frontier --processes 3 > results/logs/annotate_gaffers_frontier.log 2>&1
echo queue11 done
