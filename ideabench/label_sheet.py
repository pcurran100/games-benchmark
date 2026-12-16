"""Make a blind sheet for human labels:  python -m ideabench.label_sheet results/ideabench/<run> [n]

label_sheet.csv  fill in `same_idea` with y or n
label_key.csv    the judge's answers; open it only afterwards
"""
import csv
import json
import random
import sys
from pathlib import Path

from .pack import Pack
from .text import BM25


def main(run, n=100, seed=0):
    run, rng = Path(run), random.Random(seed)
    rows = [json.loads(l) for l in open(run / "labels.jsonl", encoding="utf-8")]
    rows = [r for r in rows if "idea" in r and r.get("label")]
    yes, no = [r for r in rows if r["label"]["match"]], [r for r in rows if not r["label"]["match"]]
    pick = rng.sample(yes, min(n // 2, len(yes))) + rng.sample(no, min(n - n // 2, len(no)))
    rng.shuffle(pick)
    packs = {}
    with open(run / "label_sheet.csv", "w", newline="", encoding="utf-8-sig") as a, open(run / "label_key.csv", "w", newline="", encoding="utf-8-sig") as b:
        A, B = csv.writer(a), csv.writer(b)
        A.writerow(["n", "competition", "proposed idea", "known idea", "same_idea (y/n)"])
        B.writerow(["n", "judge_says_same", "condition"])
        for i, r in enumerate(pick, 1):
            p = packs.setdefault(r["pack"], Pack(r["pack"]))
            if r["label"]["match"]:
                c = next(c for c in p.catalogue if c["id"] == r["label"]["match"])
            else:                                        # the most similar known idea, so that "no" rows are hard too
                top = BM25([c["idea"] for c in p.catalogue]).top(r["idea"], 1)
                c = p.catalogue[top[0] if top else 0]
            A.writerow([i, p.meta["title"], r["idea"], c["idea"], ""])
            B.writerow([i, "y" if r["label"]["match"] else "n", r["condition"]])


if __name__ == "__main__":
    main(sys.argv[1], *(int(x) for x in sys.argv[2:3]))
