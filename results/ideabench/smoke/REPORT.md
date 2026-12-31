# ideabench report: `smoke`

2 competitions. Values are means over competitions. Brackets: paired difference from **full** with a bootstrap 95% CI over competitions.

| condition | tokens read | false novelty | discoveries | new, sound, beyond prior | prior overlap | sound | breadth | recall valid | recall cited | recall winning |
|---|---|---|---|---|---|---|---|---|---|---|
| closed_book | 0 | 0.28 [+0.10, +0.15] | 0.03 [-0.00, +0.02] | – | – | 0.60 [-0.12, +0.12] | 0.94 [+0.04, +0.17] | – | – | – |
| wrong_corpus | 29,172 | 0.21 [-0.17, +0.29] | 0.02 [-0.04, +0.04] | 0.23 [-0.04, -0.01] | 0.17 [-0.22, +0.08] | 0.50 [-0.36, +0.17] | 0.98 [+0.08, +0.21] | – | – | – |
| full | 29,177 | 0.15 | 0.02 | 0.26 | 0.23 | 0.60 | 0.83 | 0.70 | 0.52 | 0.28 |
| sample_25 | 6,945 | 0.21 [+0.04, +0.09] | 0.02 [+0.00, +0.00] | 0.17 [-0.17, +0.00] | 0.28 [+0.04, +0.04] | 0.39 [-0.29, -0.13] | 0.96 [+0.08, +0.17] | 0.85 [+0.06, +0.25] | 0.71 [+0.04, +0.33] | 0.31 [-0.12, +0.20] |
| retrieve_25 | 7,285 | 0.19 [+0.04, +0.04] | 0.11 [+0.00, +0.17] | 0.24 [-0.04, +0.00] | 0.30 [+0.04, +0.08] | 0.49 [-0.17, -0.04] | 0.94 [+0.08, +0.12] | 0.74 [-0.10, +0.19] | 0.59 [-0.23, +0.38] | 0.30 [-0.10, +0.16] |
| notes_10 | 2,926 | 0.23 [-0.01, +0.17] | 0.04 [+0.00, +0.04] | 0.23 [-0.08, +0.03] | 0.38 [+0.12, +0.16] | 0.54 [-0.21, +0.10] | 0.98 [+0.08, +0.21] | 0.65 [-0.10, +0.00] | 0.48 [-0.21, +0.12] | 0.27 [-0.08, +0.07] |

## Validity gates

- **FAIL** more discoveries with the material than with closed_book: -0.01 [-0.02, +0.00]
- **PASS** less false novelty with the material than with closed_book: -0.13 [-0.15, -0.10]
- **FAIL** more discoveries with the material than with wrong_corpus: +0.00 [-0.04, +0.04]
- **FAIL** less false novelty with the material than with wrong_corpus: -0.06 [-0.29, +0.17]
- **FAIL** recalled ideas are found in the material (>= 0.80): 0.70

## What the columns mean

- **false novelty** (lower is better): share of 'new' ideas that are already in the material.
- **discoveries** (higher is better): share of 'new' ideas that are in hidden winning write-ups and in no public document.
- **new, sound, beyond prior** (higher is better): share of 'new' ideas that are not public, not among the model's closed-book ideas, and judged specific and sound.
- **prior overlap**: share of 'new' ideas the same model also gives without any material.
- **sound** (higher is better): share of 'new' ideas judged specific and sound.
- **breadth** (higher is better): distinct 'new' ideas / ideas requested.
- **recall valid** (higher is better): share of recalled ideas that really are in the material.
- **recall cited** (higher is better): share of recalled ideas whose cited document really contains them.
- **recall winning** (higher is better): share of recalled ideas that top teams also used.

513 ideas scored; 0 had no judge label; 15 requested ideas were missing or unparseable.
