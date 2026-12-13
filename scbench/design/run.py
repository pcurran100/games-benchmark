"""Stage 1 via an API provider: designers (one independent call per seed) and judge.

The first batch in designs/ was produced by independent Claude Code sessions
using these exact prompts (no API key was available); this module reproduces
the stage with any provider configured in the YAML.
"""

from __future__ import annotations

import json
from pathlib import Path

from scbench.design.prompts import (BATCH2_LESSONS, DESIGNER_SYSTEM, DESIGNER_USER, INSPIRATION_SEEDS,
                                    JUDGE_SYSTEM, JUDGE_USER)
from scbench.llm.client import client_from_dict, extract_json


def run_designers(llm_cfg: dict, n: int = 10, out_dir: str = "designs/candidates", prefix: str = "api",
                  start: int = 0, lessons: bool = False):
    """start: index into INSPIRATION_SEEDS (batch 1 = 0, batch 2 = 12); lessons: append BATCH2_LESSONS."""
    client = client_from_dict(llm_cfg)
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    for i in range(n):
        a, b = INSPIRATION_SEEDS[(start + i) % len(INSPIRATION_SEEDS)]
        prompt = DESIGNER_USER.format(seed_a=a, seed_b=b) + (BATCH2_LESSONS if lessons else "")
        # separate call, no shared context => independent sessions
        r = client.complete([{"role": "user", "content": prompt}], system=DESIGNER_SYSTEM,
                            tag="design", max_tokens=6000, seed=i)
        p = Path(out_dir) / f"{prefix}_{start + i + 1:02d}.md"
        p.write_text(r.text, encoding="utf-8")
        print(f"  wrote {p} (${r.cost_usd:.3f})")


def run_judge(llm_cfg: dict, cand_dir: str = "designs/candidates", out: str = "designs/judged/judge_report.md",
              k_min: int = 5, k_max: int = 8):
    files = sorted(Path(cand_dir).glob("*.md"))
    cands = "\n\n".join(f"=== id: {f.stem} ===\n{f.read_text(encoding='utf-8')}" for f in files)
    client = client_from_dict(llm_cfg)
    r = client.complete([{"role": "user", "content": JUDGE_USER.format(
        n=len(files), k_min=k_min, k_max=k_max, candidates=cands)}], system=JUDGE_SYSTEM,
        tag="judge-designs", max_tokens=8000)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(r.text, encoding="utf-8")
    js = extract_json(r.text)
    if js:
        Path(out).with_suffix(".json").write_text(json.dumps(js, indent=2))
    print(f"  judge report -> {out}")
