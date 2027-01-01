#!/usr/bin/env python
"""GPU memory check for the local hf provider (scbench/gpu_check.py): peak memory per GPU at a 38k-token YaRN
prompt with and without SnapKV, no accumulation over 50 book_notes moves, equivalence of the memory fixes with
the old path, and the library32k prefix-cache check. One short Kaggle session (~25-30 min):

    !python scripts/gpu_memory_check.py --out /kaggle/working/gpu_check        # notebook: STAGE = "check"

Options: --skip a b ... (parts probe d e c a b f), --quick (3 equivalence positions), --long-tokens 38000,
--notes-moves 50, --notes-tokens 6000, --mlp-tokens 12000. Exit status 0 = every part passed.
CPU smoke with a small model:
    ./run.sh python scripts/gpu_memory_check.py --model Qwen/Qwen2.5-0.5B-Instruct --device cpu --dtype float32 \\
        --no-yarn --quick --long-tokens 1500 --mlp-tokens 1200 --notes-tokens 900 --notes-moves 3 \\
        --max-new-tokens 8 --skip f --out /tmp/gpu_check
"""
import os
import sys

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")   # before torch starts CUDA
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scbench.gpu_check import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
