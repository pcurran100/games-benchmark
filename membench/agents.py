"""Agent factory: membench specs on top of scbench.agents.make_agent.

    fmcts:<sims>:k<K>    gmcts:<sims> with forgetful determinization (membench/forgetful.py);
                         K = number of remembered log entries (0 = only the present), 'all' = control
    (anything else)      delegated to scbench.agents.make_agent (random, greedy, gmcts:N, ...)
"""

from __future__ import annotations

from scbench.agents import make_agent as sc_make_agent


def make_agent(spec: str, game, seed: int = 0, **kw):
    if spec.startswith("fmcts:"):
        from membench.forgetful import FMCTSAgent, parse_fmcts
        sims, k, skw, opts = parse_fmcts(spec)
        return FMCTSAgent(game, sims, k, seed=seed, name=spec, sampler_kw=skw, **opts)
    return sc_make_agent(spec, game, seed=seed, **kw)
