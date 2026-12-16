"""No hidden information in the current-situation text (added 15 Dec 2026 after a Turning Point leak).

Worlds resampled from a player's information state must give that player exactly the same status_text:
otherwise the status reveals something the player cannot know (LLM players read the status).
"""
import random

import pytest

import scbench.games as G
from scbench.play import load_game


@pytest.mark.parametrize("name", G.available_games())
def test_status_text_reveals_no_hidden_information(name):
    game = load_game(name)
    bad = []
    for seed in range(3):
        rng = random.Random(seed)
        s = game.new_initial_state()
        steps = 0
        while not s.is_terminal() and steps < 400:
            steps += 1
            if s.is_chance_node():
                o, p = zip(*s.chance_outcomes())
                s.apply_action(rng.choices(o, p)[0])
                continue
            pl = s.current_player()
            if steps % 3 == 0:
                w = s.resample(pl, random.Random(seed * 1000 + steps))
                if w.status_text(pl) != s.status_text(pl):
                    bad.append(steps)
            s.apply_action(rng.choice(s.legal_actions()))
    assert not bad, f"{name}: status differs across resampled worlds at steps {bad[:5]}"
