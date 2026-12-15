# Memory methods — what exists and what is missing (15 Dec 2026)

## 1. Why this matters most
Both benchmarks exist to test memory methods. **Only simple ones are built.** Until the real methods exist,
neither benchmark can answer the project's question.

## 2. What exists (scbench/harness/)

| piece | what it does |
|---|---|
| Plug-in interface (`memory.py`) | A memory method receives the prompt parts (rules, book, situation, history, legal moves) and returns processed parts. Register a new one with `@register("name")`. |
| `identity` | no change (baseline) |
| `truncate` | keep a ratio of the tokens (head, tail, or "sink" = start + end) |
| `drop_sections` | remove whole parts (e.g. the history) |
| LLM player (`llm_player.py`) | builds the prompt; options: book on/off, book variant, strict book-following, step-by-step reasoning, tool lookups (book search, rules), memory method, memory aids on/off; one retry, then a logged random fallback |
| LLM client (`llm/client.py`) | providers: Anthropic, OpenAI-compatible, Claude CLI, offline mock; disk cache, spend ledger, hard budget cap |

**Not supported yet:** keeping the model's own reasoning from earlier moves in context (setup B).

## 3. What is missing

| method family | examples | what it needs | difficulty |
|---|---|---|---|
| Prompt compression | LLMLingua / LongLLMLingua, selective context, summarisation | a small local scoring model or an API summariser; fits the existing plug-in | moderate |
| KV-cache eviction | H2O, SnapKV, StreamingLLM, PyramidKV, … | **an open-weights model run locally** (e.g. via Hugging Face transformers or vLLM) with access to the attention cache; the API models cannot do this | high; needs a GPU (this laptop has none) |
| Retrieval memory | store history outside the prompt, retrieve relevant parts | embedding model; fits the plug-in | moderate |
| Own-reasoning memory | keep or summarise the model's earlier reasoning | harness change | low |

## 4. Proposed plan (awaiting your go-ahead)
1. Specification: which methods, which budgets (ratios and absolute tokens), which models (API vs local).
2. Local-model backend (needs GPU access: a server or cloud machine).
3. Prompt-compression plug-ins first (work with API models too), then KV eviction on the local backend.
4. A **report card** per method: strength, novelty vs chance level, book adherence, tokens/cost, paired against
   "no memory method".
