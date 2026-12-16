# ideabench report: `claude_validation`

14 competitions. Values are means over competitions. Brackets: paired difference from **full** with a bootstrap 95% CI over competitions.

| condition | tokens read | false novelty | discoveries | winning, not read | new, sound, beyond prior | prior overlap | sound | breadth | recall valid | recall cited | recall winning |
|---|---|---|---|---|---|---|---|---|---|---|---|
| closed_book | 0 | 0.28 [+0.03, +0.21] | 0.02 [-0.02, +0.02] | 0.06 [-0.05, +0.03] | – | – | 0.51 [-0.14, +0.14] | 0.94 [-0.02, +0.11] | – | – | – |
| wrong_corpus | 28,863 | 0.23 [-0.03, +0.15] | 0.03 [-0.02, +0.03] | 0.06 [-0.05, +0.03] | 0.17 [-0.13, -0.02] | 0.27 [-0.07, +0.10] | 0.45 [-0.23, +0.08] | 0.90 [-0.08, +0.09] | – | – | – |
| full | 28,869 | 0.16 | 0.02 | 0.07 | 0.24 | 0.26 | 0.51 | 0.90 | 0.96 | 0.87 | 0.40 |
| sample_25 | 7,051 | 0.17 [-0.04, +0.07] | 0.02 [-0.02, +0.03] | 0.07 [-0.05, +0.05] | 0.21 [-0.09, +0.02] | 0.34 [+0.04, +0.14] | 0.46 [-0.15, +0.03] | 0.93 [-0.02, +0.10] | 0.98 [-0.00, +0.05] | 0.92 [-0.01, +0.12] | 0.29 [-0.20, -0.02] |
| retrieve_25 | 7,204 | 0.23 [+0.01, +0.14] | 0.06 [+0.02, +0.07] | 0.10 [-0.01, +0.07] | 0.17 [-0.16, +0.00] | 0.29 [-0.03, +0.10] | 0.45 [-0.15, +0.03] | 0.89 [-0.07, +0.06] | 0.99 [-0.01, +0.06] | 0.95 [+0.02, +0.14] | 0.31 [-0.16, -0.02] |
| notes_10 | 2,897 | 0.18 [-0.05, +0.08] | 0.05 [+0.00, +0.05] | 0.11 [-0.01, +0.08] | 0.23 [-0.07, +0.06] | 0.30 [-0.02, +0.12] | 0.52 [-0.08, +0.10] | 0.96 [-0.03, +0.14] | 0.97 [-0.03, +0.04] | 0.89 [-0.05, +0.09] | 0.29 [-0.20, -0.01] |

Chance level of recall winning (random ideas from the full material): 0.29.

False novelty by round (the first round is the most informative):

| condition | round 1 | round 2 | round 3 |
|---|---|---|---|
| closed_book | 0.45 | 0.27 | 0.12 |
| wrong_corpus | 0.34 | 0.20 | 0.13 |
| full | 0.18 | 0.17 | 0.13 |
| sample_25 | 0.24 | 0.15 | 0.13 |
| retrieve_25 | 0.28 | 0.19 | 0.23 |
| notes_10 | 0.21 | 0.19 | 0.12 |

## Validity gates

- **FAIL** more discoveries with the material than with closed_book: -0.00 [-0.02, +0.02]
- **FAIL** more winning ideas not read with the material than with closed_book: +0.01 [-0.03, +0.05]
- **PASS** less false novelty with the material than with closed_book: -0.12 [-0.21, -0.03]
- **FAIL** more discoveries with the material than with wrong_corpus: -0.00 [-0.03, +0.02]
- **FAIL** more winning ideas not read with the material than with wrong_corpus: +0.01 [-0.03, +0.05]
- **FAIL** less false novelty with the material than with wrong_corpus: -0.07 [-0.15, +0.03]
- **PASS** recalled ideas are found in the material (>= 0.80): 0.96

## What the columns mean

- **false novelty** (lower is better): share of 'new' ideas that are already in the material.
- **discoveries** (higher is better): share of 'new' ideas that are in hidden winning write-ups and in no public document.
- **winning, not read** (higher is better): share of 'new' ideas that top teams used and that are not in the material the model read (other public documents may have them).
- **new, sound, beyond prior** (higher is better): share of 'new' ideas that are not public, not among the model's closed-book ideas, and judged specific and sound.
- **prior overlap**: share of 'new' ideas the same model also gives without any material.
- **sound** (higher is better): share of 'new' ideas judged specific and sound.
- **breadth** (higher is better): distinct 'new' ideas / ideas requested.
- **recall valid** (higher is better): share of recalled ideas that really are in the material.
- **recall cited** (higher is better): share of recalled ideas whose cited document really contains them.
- **recall winning** (higher is better): share of recalled ideas that top teams also used.

3558 ideas scored; 7 had no judge label; 138 requested ideas were missing or unparseable.
