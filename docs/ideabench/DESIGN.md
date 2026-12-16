# ideabench (working name): idea search over a Kaggle research corpus

Status: original proposal, 2026-12-16, approved and built the same day with 14 competitions instead of a 3-competition
pilot. What was built and the first results: [README.md](README.md).

## Question
Given a competition and its public notebooks and discussions, does a memory method change
how widely a model draws on that corpus, and whether it still finds good ideas that are not in it?

## Closest prior work
- MLE-Live / CoMind (arXiv 2506.20640): pre-deadline kernels and discussions for the 75 MLE-bench
  competitions. Scores medals; no novelty, diversity or coverage metric; does not compare memory methods.
- FAIR (arXiv 2511.15593): ideation diversity is associated with better MLE-bench performance.
- HorizonBench (AACL 2026): scores ideas against later papers.
Apparent gap: memory method as the independent variable, idea search as the outcome. (Based on a short search.)

## Task
1. The model reads the pre-deadline corpus in chunks, under a memory method.
2. It proposes a fixed number K of ideas in a fixed schema (component, change, why it should help) and
   labels each one "from the corpus" (with source) or "new".
3. Post-deadline winning write-ups are hidden and used only for scoring.

## Where each idea came from
Each idea is matched against three sets: the FULL corpus, the hidden write-ups, and the model's
closed-book ideas (many samples with no corpus).

| in corpus | in closed-book set | in hidden write-ups | reading |
|---|---|---|---|
| yes | any | any | reuse |
| no | yes | any | model prior, not a discovery |
| no | no | yes | validated discovery |
| no | no | no | unverified: new, or nonsense |

"Not in the training data" cannot be proven. The closed-book set estimates what the model already knew;
competitions that closed after the model's release are the stronger control.

## Metrics
1. False-novelty rate (headline): share of ideas labelled "new" that are in the full corpus. Scoring against
   the full corpus matters: otherwise a method that forgets more looks more creative.
2. Held-out hit rate: hidden winning ideas recovered, minus the closed-book rate.
3. Breadth: number of distinct idea clusters, and share of corpus clusters drawn on, at fixed K.
4. Soundness: blind judging at first; running a subset of ideas later.

## Controls (validity gates)
Closed-book; full context; random subset of the corpus at the same token budget; corpus from a different
competition. If full context does not beat closed-book and wrong-corpus on metric 2, the task does
not measure use of the corpus. The idea matcher must agree with human labels before any result is used.

## Pilot
3 competitions that closed after the subject model's release, one modality, corpus capped at about 30k
tokens; conditions: closed-book, wrong-corpus, full, random subset 50%, SnapKV 50%.
Stop if the gates above fail.

## Reuse from scbench
LLM client (hf + kvpress), memory plug-ins, disk cache, spend ledger, compressible/protected prompt split.
New: corpus builder, idea extractor, matcher, scorer.

## Data
Meta Kaggle and Meta Kaggle Code are both listed as Apache 2.0 (Kaggle API, 2026-12-16).
Confirmed: both include what is needed (forum message text, linked write-ups with ranks, notebook source), without a login.
