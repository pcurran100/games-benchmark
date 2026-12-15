#!/usr/bin/env bash
# 14 Dec 2026: second pipeline pass after queue13 (applies the (a)/(c) near-miss rule added mid-run;
# finished steps are skipped).
cd /mnt/c/Users/Patrick/Documents/Patrick/gresearch
while pgrep -f "queue13.sh" >/dev/null; do sleep 60; done
./results/logs/queue13.sh
echo queue14 done
