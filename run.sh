#!/usr/bin/env bash
# Run a command inside the project's Python environment.
# On this machine OpenSpiel runs in WSL (Windows ARM64 has no wheels):
#   wsl -d Ubuntu -- bash -lc "cd /mnt/c/.../gresearch && ./run.sh python -m scbench --help"
# Override the interpreter with SCBENCH_PY=/path/to/python.
PY="${SCBENCH_PY:-$HOME/gr-venv/bin/python}"
cd "$(dirname "$0")"
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
if [ "$1" = "python" ]; then shift; exec "$PY" "$@"; fi
if [ "$1" = "pytest" ]; then shift; exec "$PY" -m pytest "$@"; fi
exec "$@"
