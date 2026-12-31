#!/usr/bin/env bash
# Usage: OUT=... CAND=... run_all.sh NN NN ...  -> runs the given designers, at most 6 at once, each id once.
here=$(cd "$(dirname "$0")" && pwd)
printf '%s\n' "$@" | xargs -P 6 -I{} bash "$here/run_designer.sh" {}
