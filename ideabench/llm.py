"""JSON calls on top of the shared scbench client (cache, spend ledger, budget cap)."""
from __future__ import annotations

import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from scbench.llm.client import BudgetExceeded, client_from_dict


def parse_json(text: str, want=list):
    """Last well-formed JSON value of type `want` in text; for lists, salvages complete items of a cut-off list."""
    best = None
    dec = json.JSONDecoder()
    opener = "[" if want is list else "{"
    i = 0
    while (i := text.find(opener, i)) >= 0:
        try:
            v, end = dec.raw_decode(text, i)
        except json.JSONDecodeError:
            i += 1
            continue
        if isinstance(v, want) and (want is dict or not v or isinstance(v[0], dict)):
            best = v
        i = end
    if best is None and want is list:
        items = []
        for m in re.finditer(r"\{[^{}]*\}", text):
            try:
                items.append(json.loads(m.group()))
            except json.JSONDecodeError:
                pass
        best = items or None
    return best


_RATE = re.compile(r"rate.?limit|usage limit|limit reached|hit your|overloaded|429|529", re.I)


_last_note = [0.0]


def ask_json(client, prompt, want=list, system="", tag="", max_tokens=None, tries=3, wait=900, max_waits=40):
    """Returns (value or None, response). Waits out rate limits instead of failing."""
    r, waits, i = None, 0, 0
    while i < tries:
        try:
            r = client.complete([{"role": "user", "content": prompt}], system=system, tag=tag,
                                max_tokens=max_tokens, seed=i)
        except BudgetExceeded:
            raise
        except Exception as e:
            if _RATE.search(str(e)) and waits < max_waits:
                waits += 1
                if time.time() - _last_note[0] > wait / 2:
                    _last_note[0] = time.time()
                    print(f"{time.strftime('%H:%M')} rate limited, retrying every {wait}s: {str(e)[:120]}", file=sys.stderr, flush=True)
                time.sleep(wait)
                continue
            raise
        v = parse_json(r.text, want)
        if v is not None:
            return v, r
        i += 1
    return None, r


def pmap(fn, items, workers=6):
    if workers <= 1:
        return [fn(x) for x in items]
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(fn, items))


__all__ = ["ask_json", "parse_json", "pmap", "client_from_dict"]
