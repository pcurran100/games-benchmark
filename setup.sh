#!/usr/bin/env bash
# One-time setup for scbench (Linux, macOS or WSL; OpenSpiel has no Windows build).
#   ./setup.sh            # creates ~/gr-venv, installs pinned requirements, runs the test suite
# Afterwards: ./run.sh python -m scbench eval --config configs/smoke_eval.yaml --yes   (offline check)
set -euo pipefail
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
VENV="${SCBENCH_VENV:-$HOME/gr-venv}"
if [ ! -x "$VENV/bin/python" ]; then
  "$PY" -m venv "$VENV" || { "$PY" -m venv --without-pip "$VENV" && curl -sS https://bootstrap.pypa.io/get-pip.py | "$VENV/bin/python"; }
fi
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q -r requirements.txt
echo "Running tests (about 4 minutes)..."
SCBENCH_PY="$VENV/bin/python" ./run.sh pytest -q tests/ | tail -3
echo
echo "Done. Credentials for LLM runs: ant auth login   # or: export ANTHROPIC_API_KEY=..."
echo "Next: ./run.sh python -m scbench eval --config configs/pilot_v01.yaml   (prints the cost estimate)"
