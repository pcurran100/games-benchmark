"""Stage 6: strategy books written by an LLM from the annotated games.

    python -m scbench books --games all --config configs/default.yaml

builds a prompt from the rules + annotated digest (results/annotated/
<game>_digest.md), calls the configured `book_writer` LLM, and saves
books/<game>/default.md plus books/<game>/default.meta.json (prompt hash,
model, cost). `--prompt-only` writes the prompt to books/<game>/prompt.md
instead, so the book can be produced by any external LLM session and then
dropped in place (that is how the first batch was produced; see meta.json).

Book variants (Phase 2) live next to default.md, e.g. weak.md (principles
removed), misleading.md (plausible but wrong advice).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scbench.llm.client import client_from_dict

BOOK_SYSTEM = ("You are a world-class games strategist and writer. You write concise, "
               "general strategy guides for newly invented games.")

BOOK_PROMPT = """Write a STRATEGY BOOK for the game below: the conventional wisdom a strong \
player would pass on to a capable newcomer.

Sources: the one-page rules, and a digest of self-play games by a strong search agent \
(move frequencies by phase, the largest value swings with the position from the mover's view, \
and complete example games with the agent's value estimates). Distil general lessons from them; \
do not narrate specific games.

Requirements
- Keep it GENERAL: principles that hold against any competent opponent. Do not include \
anything specific to particular opponents or to the search agent's quirks.
- Sections, in order (markdown headings exactly):
  ## Core principles        (5-8 bullet points, each with a one-line why)
  ## Openings               (typical good first moves / plans and why)
  ## Key situations         (5-8 recurring situations: how to recognise them, what to do)
  ## Reading the opponent   (what the opponent's actions reveal about their hidden info, and \
what yours reveal)
  ## Common mistakes        (5-8 mistakes and the correction)
  ## Endgame                (how play changes near the end)
- Concrete and actionable: refer to the game's own terms (moves, phases, pieces) so a player \
can tell whether a given move follows the advice.
- 600-1000 words. No preamble.

# RULES
{rules}

# SELF-PLAY DIGEST
{digest}
"""


def build_prompt(game_name: str, max_digest_chars: int = 60000) -> str:
    from scbench.play import load_game
    game = load_game(game_name)
    digest_path = Path("results/annotated") / f"{game_name}_digest.md"
    digest = digest_path.read_text(encoding="utf-8") if digest_path.exists() else "(no digest)"
    return BOOK_PROMPT.format(rules=game.RULES, digest=digest[:max_digest_chars])


def write_book(game_name: str, llm_cfg: dict, prompt_only: bool = False, variant: str = "default") -> Path:
    out = Path("books") / game_name
    out.mkdir(parents=True, exist_ok=True)
    prompt = build_prompt(game_name)
    phash = hashlib.sha256(prompt.encode()).hexdigest()[:16]
    if prompt_only:
        p = out / "prompt.md"
        p.write_text(f"<!-- system: {BOOK_SYSTEM} -->\n" + prompt, encoding="utf-8")
        return p
    client = client_from_dict(llm_cfg)
    r = client.complete([{"role": "user", "content": prompt}], system=BOOK_SYSTEM,
                        tag=f"book:{game_name}", max_tokens=4000)
    (out / f"{variant}.md").write_text(r.text, encoding="utf-8")
    (out / f"{variant}.meta.json").write_text(json.dumps({
        "prompt_sha": phash, "provider": r.provider, "model": r.model,
        "cost_usd": r.cost_usd, "cached": r.cached}, indent=2))
    return out / f"{variant}.md"
