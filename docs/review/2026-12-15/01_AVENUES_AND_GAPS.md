# Avenues, gaps and new ideas (15 Dec 2026)

## 1. The three goals, and how far we cover each

| goal | what we are exploring | what we could explore but aren't | what our games miss as a result |
|---|---|---|---|
| **Creativity** | scbench: new games, strategy books, novelty v2 (sound + unconventional vs chance level), filter (d) "room for creativity" | **Weak or misleading books** (does the model break from bad advice?); books in different styles; human judging of creative moves | We can measure "different from the book" but not "different *because the book is wrong*", the most telling kind of creativity. |
| **Learning rate** | **Nothing yet** | Within a game (do later moves improve as the game reveals itself?); across a match (improvement game after game against the same or stronger opponents); from feedback (noticing that a book is wrong); games that get harder over time; mid-game rule twists | Every game is a single, fixed-difficulty episode with no feedback loop, so we cannot say whether a memory method slows learning. |
| **Memory management** | scbench with memory budgets (proposed); membench (phase A): long games, forgetful-player test | **Real memory methods:** only truncation and section-dropping exist. Prompt compression (LLMLingua-style) and **KV-cache eviction** (H2O, SnapKV, StreamingLLM, …) are not built. KV eviction needs an **open-weights model running locally**. | Until these exist, neither benchmark can test the methods the project is about. **Biggest practical gap.** |
| **Interactions** (the core question) | Designed in: books + memory budgets in scbench | Compression × creativity; eviction × learning rate (does dropping old context slow in-game learning?) | Needs all three pieces in one harness. |

## 2. New ideas (15 Dec), with recommended placement

| idea | what it tests | recommended home |
|---|---|---|
| **(a) Games that get harder over time:** rising stakes, more to track, tighter constraints, stronger opponents in later games, new rules introduced mid-game | How fast the model **adapts and improves** (learning rate) | The core of a new **learning-rate track** (see `05_LEARNING_RATE.md`) |
| **(b) Progressive revelation:** players must reveal information over time, so less stays hidden | How creativity and decisions change as uncertainty shrinks; whether the model **updates beliefs** correctly as facts come out | Not a separate benchmark: a **design axis** to tag and balance in both benchmarks. Several scbench games already do this partly (Tidepress, Turning Point, Silt & Stargazers, Lamplight Ledger). In membench it is a natural control, since memory demand drops once information becomes public. |

## 3. Other avenues not explored (lower priority)

| not explored | effect |
|---|---|
| Opponents with a style, or that adapt | Opponent modelling and across-game learning have little to work with; our search opponents are stationary. |
| More than 2 players, cooperation, negotiation | No social or communication skills tested. |
| Free-text actions | Moves are always chosen from a menu. |
| Perfect-information games | Excluded by design (hidden information was a requirement). |
| Human playtesting | No check that the rules are clear and the games fun. |
| Any real LLM runs | No API key yet; all results so far come from search players. |

## 4. Recommendations

1. Record (b) as a design axis now; tag every scbench game by "information trajectory" (how hidden information
   changes over the game).
2. Make **learning rate a third track** (own agent, specification and decision log, like membench), built
   around idea (a) and match play against escalating opponents.
3. **Start the memory-methods work soon**, especially the local open-weights model needed for KV eviction:
   every benchmark depends on it and it is the slowest piece.
