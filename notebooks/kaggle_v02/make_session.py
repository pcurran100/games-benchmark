"""Write a Kaggle CLI push folder for one session of notebooks/kaggle_v02.ipynb.

    python notebooks/kaggle_v02/make_session.py --session 1 --stage 1 --ref <commit> --user <kaggle user>
    kaggle kernels push -p notebooks/kaggle_v02/session1
    # GPU memory check (~30 min, no experiment, attaches nothing): kernel <user>/scbench-v02-check
    python notebooks/kaggle_v02/make_session.py --session 0 --stage check --ref <commit> --user <kaggle user>
    kaggle kernels push -p notebooks/kaggle_v02/check

Session N is the private kernel <user>/scbench-v02-sN (GPU T4 x2, internet on). From session 2 on, the output of
session N-1 is attached as input (`kernel_sources`), so the notebook resumes from it. Parameters are written
into the notebook's parameters cell; nothing is pushed by this script.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTEBOOK = HERE.parent / "kaggle_v02.ipynb"


def set_params(nb: dict, params: dict) -> dict:
    """Replace `NAME = ...` lines of the parameters cell (the first code cell that sets STAGE)."""
    cell = next(c for c in nb["cells"] if c["cell_type"] == "code" and any(l.startswith("STAGE =") for l in c["source"]))
    src = []
    for line in cell["source"]:
        m = re.match(r"^([A-Z_]+) = ", line)
        if m and m.group(1) in params:
            rest = line.split("#", 1)[1] if "#" in line else ""
            line = f"{m.group(1)} = {params[m.group(1)]!r}" + (f"  # {rest.strip()}" if rest else "") + "\n"
        src.append(line)
    cell["source"] = src
    return nb


def metadata(user: str, session: int, sources: list, slug: str = None) -> dict:
    slug = slug or f"scbench-v02-s{session}"
    return {"id": f"{user}/{slug}", "title": slug, "code_file": "kaggle_v02.ipynb", "language": "python",
            "kernel_type": "notebook", "is_private": True, "enable_gpu": True, "enable_internet": True,
            # T4 machine shape (2x T4 on Kaggle; the v0.1 shakedown ran with this setting)
            "machine_shape": "NvidiaTeslaT4", "dataset_sources": [], "competition_sources": [],
            "kernel_sources": sources}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--session", type=int, required=True)
    ap.add_argument("--stage", choices=["1", "2", "check"], required=True,
                    help="check = GPU memory check only (~30 min, scripts/gpu_memory_check.py)")
    ap.add_argument("--ref", default="worktree-v02", help="branch or commit to clone (pin a commit)")
    ap.add_argument("--user", required=True, help="Kaggle user name (owner of the kernels)")
    ap.add_argument("--previous", nargs="*", default=None,
                    help="kernels whose output to attach (default: <user>/scbench-v02-s<session-1>)")
    ap.add_argument("--conditions", nargs="*", default=None)
    ap.add_argument("--hours", type=float, default=None)
    ap.add_argument("--out", default=None, help="folder (default notebooks/kaggle_v02/session<N>)")
    a = ap.parse_args(argv)
    check = a.stage == "check"
    prev = a.previous if a.previous is not None else (
        [f"{a.user}/scbench-v02-s{a.session - 1}"] if a.session > 1 and not check else [])
    slug = "scbench-v02-check" if check else f"scbench-v02-s{a.session}"
    out = Path(a.out) if a.out else HERE / ("check" if check else f"session{a.session}")
    out.mkdir(parents=True, exist_ok=True)
    nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    set_params(nb, {"STAGE": a.stage, "REF": a.ref, "CONDITIONS": a.conditions or None, "HOURS": a.hours})
    (out / "kaggle_v02.ipynb").write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "kernel-metadata.json").write_text(json.dumps(metadata(a.user, a.session, prev, slug), indent=1) + "\n",
                                              encoding="utf-8")
    print(f"wrote {out}: stage {a.stage}, ref {a.ref}, attaches {prev or 'nothing'}")
    print(f"push:   kaggle kernels push -p {out}")
    print(f"status: kaggle kernels status {a.user}/{slug}")
    print(f"output: kaggle kernels output {a.user}/{slug} -p results/kaggle_v02_dl/{'check' if check else f's{a.session}'}")


if __name__ == "__main__":
    main()
