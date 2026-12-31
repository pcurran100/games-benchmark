"""All four batch-4 memory games B import and register (the registry skips broken modules)."""
import membench.games as MG


def test_batch4_games_registered():
    assert MG.BATCH4_FAILED == {}
    for m in MG.BATCH4_MODULES:
        for lv in range(4):
            assert f"{m}_{lv}" in MG.LONG_GAMES
