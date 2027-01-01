#!/usr/bin/env python
"""Prefix-caching equivalence check (CPU or GPU). Run it on the machine and model setting of the real run,
before the run; it writes results/prefix_cache_checks/<config>__<condition>__<hash>.json, which the experiment
runner requires before it turns caching on for that condition.

Kaggle (2x T4, Qwen2.5-7B-Instruct fp16, YaRN factor 2 as in the configs), from the repository root:
    !python scripts/prefix_cache_check.py --config configs/v02_learning.yaml            # every cached condition
    !python scripts/prefix_cache_check.py --config configs/v02_creativity.yaml --condition library32k
    # exit code 0 = all passed; 1 = at least one failed (those conditions then run uncached)
Notebook cell (same thing, from Python):
    from scbench.prefix_check import main; assert main(["--config", "configs/v02_learning.yaml"]) == 0
CPU smoke with a tiny model (the record gets the tiny model's signature, so it never enables the 7B run):
    ./run.sh python scripts/prefix_cache_check.py --config configs/v02_learning.yaml --condition carry \\
        --override model=HuggingFaceTB/SmolLM2-135M-Instruct --override device=cpu --override dtype=float32 \\
        --override rope_scaling=null --moves 2 --max-new-tokens 16 --out /tmp/pc_checks
Options: --games N (games of one match; default 2 in match mode, so one carried record is in the prefix),
--moves M (compared per game), --max-new-tokens, --tolerance, --verify-reference (also run the unmodified
kvpress pipeline and require the same text).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scbench.prefix_check import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
