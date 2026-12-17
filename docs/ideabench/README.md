# ideabench: idea search over Kaggle research corpora

A model reads the public notebooks and discussions of a Kaggle competition under a memory method. It then (1) names
the most valuable ideas in them and (2) proposes ideas that are not in them. Answers are scored against a catalogue
built from the public material and from winning write-ups the model never sees.

**Status, 2026-12-16: built, only partly validated.** The recall task responds to memory methods. The new-idea task does
not yet pass most of its validity gates. See "First results" before drawing conclusions from it.

> **Being redesigned (2026-12-17).** The runs below read condensed documents, about 29k tokens per competition. That is too small and
> too clean to test memory methods. Uncut corpora (0.34-5.3M tokens each) are now in `corpus.jsonl.gz`; the runner and the marking key
> do not use them yet.

## Use

```bash
pip install -e .                                                           # Linux/macOS; ideabench itself only needs PyYAML
python -m ideabench packs                                                  # the 14 competitions
python -m ideabench eval --config configs/ideabench/claude_validation.yaml        # dry run with call counts
python -m ideabench eval --config configs/ideabench/claude_validation.yaml --yes  # run, judge, report
```

- **Open models and KV eviction:** `configs/ideabench/open_models.yaml`, or `notebooks/kaggle_ideabench.ipynb` on free Kaggle
  GPUs. **Not yet run on a GPU.**
- **Your own memory method:** subclass `MemoryMethod` in `scbench/harness/memory.py`, `@register("name")` it, and use
  `memory: {name: ...}` in a condition. The context part is called `corpus`. Built in: `doc_sample`, `doc_retrieve`, `doc_notes`,
  `truncate`, `budget`.
- **Your own KV press or model:** the same `kv_press` and `provider: python` options as scbench.
- **Output:** `results/ideabench/<name>/REPORT.md`; every idea with its labels is in `labels.jsonl`.

## Data

14 competitions (`ideabench/packs.yaml`), one per area, all closed after September 2024; six closed after June 2026. Per pack:
`docs.jsonl` (public, dated before the deadline), `hidden.jsonl` (write-ups by top-30 teams), `catalogue.json` (ideas and the documents
they come from). Totals: 1,108 public documents, 199 write-ups, 3,383 ideas, 583 of them only in write-ups. Source: Meta Kaggle and
Meta Kaggle Code (Apache 2.0). Rebuild with `ideabench/build.py`, then `python -m ideabench catalogue`.

## First results (Claude Haiku 5.5, low effort, 14 competitions, 3,558 ideas)

Full report: `results/ideabench/claude_validation/REPORT.md`.

| | no corpus | wrong corpus | full (29k tokens) | random 25% | retrieval 25% | notes 10% |
|---|---|---|---|---|---|---|
| false novelty, round 1 | 0.45 | 0.34 | 0.18 | 0.24 | 0.28 | 0.21 |
| false novelty, all rounds | 0.28 | 0.23 | 0.16 | 0.17 | 0.23 | 0.18 |
| recalled ideas that winners used (chance 0.29) | – | – | 0.40 | 0.29 | 0.31 | 0.29 |
| discoveries (winners' ideas in no public document) | 0.02 | 0.03 | 0.02 | 0.02 | 0.06 | 0.05 |

- **Works:** recalled ideas are real (96%) and correctly cited (87%). With the full material the model picks ideas that winners
  used more often than chance; with each reduced memory it falls to about chance (all three 95% CIs exclude zero).
- **Works in part:** reading the material lowers false novelty against no corpus, but not clearly against the wrong corpus.
- **Does not work yet:** reading the material does not raise discoveries. Rates are 2-6%, too low to separate methods.
- The report makes about 30 comparisons without correction for multiple testing. Treat single differences as leads.

## Limits

- The judge is an LLM. It scored 62/64 on reworded ideas and 63/64 on foreign ideas, which are easy cases. `label_sheet.csv` in the run
  folder is a blind sheet of 100 harder pairs for human labels. "Sound" is an LLM opinion and is the weakest column.
- "Not public" means not in the pack's documents (60-100 per competition), not everything on Kaggle.
- The catalogues were built by Claude models (four packs extracted with Sonnet 5.5, ten with Haiku 5.5), so wording may favour Claude.
- Claude models may have seen the eight competitions that closed before July 2026.
- The packs contain text written by Kaggle users. Ids and @mentions are removed, but names in running text can remain.

## Changes made after seeing results (disclosed)

1. After a two-competition trial: recall answers are also checked against the cited document; "winning, not read" was added.
2. After the full run: every condition is scored on the same number of rounds. The no-corpus condition had six rounds against three,
   which hid the false-novelty difference. This turned one gate from fail to pass.
