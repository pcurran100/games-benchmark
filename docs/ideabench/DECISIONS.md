# ideabench decision log

Newest first. Main log: [../DECISIONS.md](../DECISIONS.md). Design: [DESIGN.md](DESIGN.md).

| date | decision / idea | why | status |
|---|---|---|---|
| 2026-12-16 | **Proposed design**: use competitions that closed after the subject model's release; score novelty against the full corpus; headline metric = false-novelty rate; 3-competition pilot with stop rules. | Old competitions are likely in training data; scoring against retained context would reward forgetting. | Proposed by Claude; **awaiting user decision** |
| 2026-12-16 | **Idea: third benchmark over a Kaggle research corpus.** Test how well an LLM navigates a competition's public entries to find interesting or new ideas, whether ideas are outside training data/context, how widely it samples, and how memory methods change this. | Tests creativity and memory on real research material. | User idea |
