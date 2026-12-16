# ideabench decision log

Newest first. Main log: [../DECISIONS.md](../DECISIONS.md). Design: [DESIGN.md](DESIGN.md).

| date | decision / idea | why | status |
|---|---|---|---|
| 2026-12-16 | **First full validation (Haiku 5.5, 14 competitions): partly valid.** Recall task responds to memory (winning ideas 0.40 with full material, 0.29-0.31 with reduced memory, chance 0.29). New-idea task: lower false novelty than no corpus, but no gain in discoveries and no clear difference from the wrong corpus. Two of seven gates pass. | Gates decide whether memory methods can be compared. | Recorded; next step **awaiting user decision** (stronger subject model, GPU run, human labels) |
| 2026-12-16 | **Scoring fixes after seeing results (disclosed):** recall checked against the cited document; "winning, not read" added; all conditions scored on the same rounds. | The first two fix or supplement measures after a 2-competition trial; the third removes an unfair comparison. | Claude, disclosed |
| 2026-12-16 | **Competition set v0.1: 14 competitions, one per area** (`ideabench/packs.yaml`). Rule: >= 5 top-10 write-ups, >= 80 notebooks with 10+ votes, closed after Sept 2024. Mitsui chosen for finance because Hull Tactical and Jane Street have 1 and 2 top-30 write-ups. Mitsui has 10 write-ups, none from the top two. | User asked for varied areas, many entries and several different good solutions. | Claude, per user's brief |
| 2026-12-16 | **Build approved**, with varied competitions. | – | User |
| 2026-12-16 | **Proposed design**: use competitions that closed after the subject model's release; score novelty against the full corpus; headline metric = false-novelty rate; 3-competition pilot with stop rules. | Old competitions are likely in training data; scoring against retained context would reward forgetting. | Proposed by Claude; approved by the user's build request |
| 2026-12-16 | **Idea: third benchmark over a Kaggle research corpus.** Test how well an LLM navigates a competition's public entries to find interesting or new ideas, whether ideas are outside training data/context, how widely it samples, and how memory methods change this. | Tests creativity and memory on real research material. | User idea |
