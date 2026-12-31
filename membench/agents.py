"""Agent factory: membench specs on top of scbench.agents.make_agent.

    fmcts:<sims>:k<K>    gmcts:<sims> with forgetful determinization (membench/forgetful.py);
                         K = number of remembered log entries (0 = only the present), 'all' = control
    xfmcts:<sims>:k<K>   same, for games with an exact forgetful sampler (resample_forgetful)
    lfmcts:<sims>:<mode> v0.2 long games: memory condition all / kK / rT / sB (membench/longmem.py)
    (anything else)      delegated to scbench.agents.make_agent (random, greedy, gmcts:N, ...)
"""

from __future__ import annotations

import membench.games  # noqa: F401  (registers the membench games)
from scbench.agents import make_agent as sc_make_agent


def make_agent(spec: str, game, seed: int = 0, **kw):
    if spec.startswith("fmcts:"):
        from membench.forgetful import FMCTSAgent, parse_fmcts
        sims, k, skw, opts = parse_fmcts(spec)
        return FMCTSAgent(game, sims, k, seed=seed, name=spec, sampler_kw=skw, **opts)
    if spec.startswith("lfmcts:"):
        from membench.longmem import make_lfmcts
        return make_lfmcts(spec, game, seed=seed)
    if spec.startswith("xfmcts:"):
        from membench.forgetful import ExactFMCTSAgent, parse_fmcts
        sims, k, _, opts = parse_fmcts(spec)
        return ExactFMCTSAgent(game, sims, k, seed=seed, name=spec, **opts)
    return sc_make_agent(spec, game, seed=seed, **kw)
