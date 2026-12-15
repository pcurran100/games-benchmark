# Learning rate — the untested goal (15 Dec 2026)

## 1. Status
**Nothing measures learning rate yet.** Every game is a single, fixed-difficulty episode with no feedback loop.
We therefore cannot say whether a memory method slows a model's learning. Since "learning rate" is one of the
three project goals, this is a real gap.

## 2. What "learning rate" could mean here

| kind | measured as |
|---|---|
| Within a game | Do the model's moves get better (lower value lost per move) as the game reveals itself? |
| Across games (match play) | Does its score rise game after game against the same opponent or a ladder of stronger ones? |
| From a book | How much does reading the book improve play (book on vs off), and how fast does that gain appear? |
| From feedback | Does it notice a misleading book is wrong and stop following it? |
| After rule changes | How quickly does it adapt when new rules appear mid-game? |

## 3. Ideas on record
* **(a) Games that get harder over time** (your idea, 15 Dec): rising stakes, more to track, tighter
  constraints, stronger opponents in later games, new rules introduced mid-game.
* **Match play against escalating opponents:** e.g. 5–10 games, each against the next ladder level, with
  earlier games in context.
* **Misleading or weakened books:** a book with deliberate errors; learning = how fast the model stops trusting
  it (this also probes creativity).

## 4. Why it fits the memory question
Learning across moves or games needs the earlier evidence to stay in context. Compression or KV eviction that
drops it should *slow learning*. That interaction (memory method × learning rate) is not tested by scbench or
membench as currently planned.

## 5. Proposal (awaiting your decision)
Make learning rate a **third track**, built like membench (own agent, specification, decision log), starting with:
1. a specification (which of the learning-rate kinds above; metrics such as the slope of performance over moves or games);
2. reuse of the scbench games in match mode (cheap: no new games needed for a first version);
3. a design batch of games that get harder over time (idea a);
4. misleading-book variants for the scbench games.
