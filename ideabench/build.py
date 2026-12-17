"""Build competition packs from Meta Kaggle and Meta Kaggle Code (both Apache 2.0, no login needed).

  python -m ideabench.build tables  --tables DIR                 download the tables that are needed (~0.8 GB)
  python -m ideabench.build stats   --tables DIR [--slugs ...]   write-up and notebook counts, to choose competitions
  python -m ideabench.build packs   --tables DIR --spec ideabench/packs.yaml   condensed documents (marking key, small models)
  python -m ideabench.build raw     --tables DIR                                uncut research corpus, corpus.jsonl.gz

Rules: the corpus holds only posts and notebook versions made BEFORE the deadline. Hidden documents are write-ups by
highly placed teams. Author ids are never stored and @mentions are removed (names written out in running text can remain); every document
keeps its source URL.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import json
import random
import re
import shutil
import sys
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from . import PACKS_DIR
from .llm import pmap
from .text import clean_markup, clip, notebook_text, scrub, tokens

csv.field_size_limit(10 ** 9)
TABLES = ["Competitions", "ForumTopics", "Kernels", "KernelVersionCompetitionSources", "Teams", "ForumMessages"]
CODE = "https://www.kaggle.com/api/v1/datasets/download/kaggle/meta-kaggle-code/"


def when(s):
    return datetime.strptime(s[:19], "%m/%d/%Y %H:%M:%S" if len(s) > 10 else "%m/%d/%Y") if s else None


def table(d, name):
    with gzip.open(Path(d) / f"{name}.csv.gz", "rt", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)


def fetch_tables(d):
    from .remote_zip import open_zip
    Path(d).mkdir(parents=True, exist_ok=True)
    z = open_zip("kaggle/meta-kaggle", 4 << 20)
    for n in TABLES:
        p = Path(d) / f"{n}.csv.gz"
        if not p.exists():
            with z.open(n + ".csv") as a, gzip.open(str(p) + ".part", "wb", compresslevel=4) as b:
                shutil.copyfileobj(a, b, 1 << 20)
            Path(str(p) + ".part").replace(p)
            print("fetched", n, flush=True)


def load(d, slugs):
    """Everything the packs need, in one pass per table."""
    comps = {c["Id"]: c for c in table(d, "Competitions") if c["Slug"] in slugs}
    forum = {c["ForumId"]: i for i, c in comps.items()}
    teams = defaultdict(list)
    for t in table(d, "Teams"):
        if t["CompetitionId"] in comps and t["PrivateLeaderboardRank"] and t["IsBenchmark"] != "True":
            teams[t["CompetitionId"]].append(t)
    wid = {t["WriteUpForumTopicId"]: (c, int(t["PrivateLeaderboardRank"])) for c, ts in teams.items() for t in ts if t["WriteUpForumTopicId"]}
    topics = {}
    for t in table(d, "ForumTopics"):
        if t["Id"] in wid or (t["ForumId"] in forum and not t["KernelId"]):
            topics[t["Id"]] = t
    kv = defaultdict(set)
    for r in table(d, "KernelVersionCompetitionSources"):
        if r["SourceCompetitionId"] in comps:
            kv[r["KernelVersionId"]].add(r["SourceCompetitionId"])
    kernels = defaultdict(list)
    for k in table(d, "Kernels"):
        for c in kv.get(k["CurrentKernelVersionId"], ()):
            kernels[c].append(k)
    return comps, forum, teams, wid, topics, kernels


RANK_TITLE = re.compile(r"\b(\d{1,3})\s*(?:st|nd|rd|th)\b", re.I)


def title_rank(title):
    """Rank claimed in a title such as '[3rd Place] ...' (older write-ups are plain forum topics)."""
    t = title.lower()
    if not re.search(r"place|solution|rank|private|lb|write", t):
        return None
    if re.search(r"\bgold medal|top \d+%", t):
        return None
    m = RANK_TITLE.search(t)
    return int(m.group(1)) if m else None


def writeup_topics(cid, comp, forum, wid, topics, max_rank):
    """{topic id: rank}: linked write-ups, plus post-deadline forum topics whose title states a rank."""
    out = {t: r for t, (c, r) in wid.items() if c == cid and r <= max_rank and t in topics}
    end = when(comp["DeadlineDate"])
    for i, t in topics.items():
        if i not in out and i not in wid and forum.get(t["ForumId"]) == cid and when(t["CreationDate"]) > end:
            r = title_rank(t["Title"])
            if r and r <= max_rank and r not in out.values():
                out[i] = r
    return out


def stats(d, slugs):
    comps, forum, teams, wid, topics, kernels = load(d, slugs)
    print("slug | closed | teams | write-ups rank<=10 / <=30 / all | pre-deadline topics score>=5 | notebooks votes>=10 | >=30")
    for cid, c in sorted(comps.items(), key=lambda x: when(x[1]["DeadlineDate"])):
        end = when(c["DeadlineDate"])
        w = writeup_topics(cid, c, forum, wid, topics, 100000).values()
        tp = sum(1 for t in topics.values() if forum.get(t["ForumId"]) == cid and when(t["CreationDate"]) <= end and int(t["Score"] or 0) >= 5)
        ks = [int(k["TotalVotes"] or 0) for k in kernels[cid] if k["MadePublicDate"] and when(k["MadePublicDate"]) <= end]
        print(f"{c['Slug']} | {end:%Y-%m-%d} | {c['TotalTeams']} | {sum(r <= 10 for r in w)} / {sum(r <= 30 for r in w)} / {len(w)} | "
              f"{tp} | {sum(v >= 10 for v in ks)} | {sum(v >= 30 for v in ks)}", flush=True)


def kernel_source(vid, cache):
    v = int(vid)
    for p in cache.glob(f"{v}.*"):
        return p.read_text(encoding="utf-8"), p.suffix
    base = f"{v // 10 ** 6:04d}%2F{v // 1000 % 1000:03d}%2F{v}"      # the slashes must be URL-encoded
    for ext in (".ipynb", ".py", ".r", ".rmd"):
        for attempt in range(4):
            try:
                with urllib.request.urlopen(CODE + base + ext, timeout=60) as r:
                    text = r.read().decode("utf-8", "replace")
                (cache / f"{v}{ext}").write_text(text, encoding="utf-8")
                return text, ext
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    break
            except Exception:
                pass
    return None, None


def messages(d, want_topics):
    """topic id -> its messages (first post and comments)."""
    out = defaultdict(list)
    for m in table(d, "ForumMessages"):
        if m["ForumTopicId"] in want_topics:
            out[m["ForumTopicId"]].append(m)
    return out


def body(m):
    return clean_markup(m["RawMarkdown"] or m["Message"] or "")


def near_copy(text, seen, limit=0.6):
    """Public notebooks are often forks: skip one that shares most of its lines with a better-voted one."""
    lines = {l.strip() for l in text.splitlines() if len(l.strip()) > 25}
    if any(len(lines & s) > limit * max(1, min(len(lines), len(s))) for s in seen):
        return True
    seen.append(lines)
    return False


def build_packs(d, spec, out=None, log=print):
    """spec: {defaults: {...}, packs: [{slug, modality, ...overrides}]}"""
    out = Path(out or PACKS_DIR)
    todo = [{**spec.get("defaults", {}), **p} for p in spec["packs"]]
    comps, forum, teams, wid, topics, kernels = load(d, {p["slug"] for p in todo})
    by_slug = {c["Slug"]: i for i, c in comps.items()}
    plan, want = {}, set()
    for p in todo:
        cid = by_slug[p["slug"]]
        end = when(comps[cid]["DeadlineDate"])
        w = writeup_topics(cid, comps[cid], forum, wid, topics, p["max_rank"])
        pub = [t for i, t in topics.items() if forum.get(t["ForumId"]) == cid and when(t["CreationDate"]) <= end and i not in wid]
        pub.sort(key=lambda t: (-int(t["Score"] or 0), -int(t["TotalMessages"] or 0)))
        pub = pub[: p["discussions"] * 2]
        plan[p["slug"]] = (cid, end, w, pub)
        want |= set(w) | {t["Id"] for t in pub}
    msgs = messages(d, want)
    cache = Path(d) / "sources"
    cache.mkdir(exist_ok=True)
    for p in todo:
        cid, end, w, pub = plan[p["slug"]]
        c, docs, hidden = comps[cid], [], []
        for t, r in sorted(w.items(), key=lambda x: x[1]):
            first = [m for m in msgs[t] if m["Id"] == topics[t]["FirstForumMessageId"]]
            text = body(first[0]) if first else ""
            if tokens(text) >= p["min_hidden_tokens"]:           # linked write-ups may be drafted before the deadline
                hidden.append({"rank": r, "kind": "write-up", "title": clean_markup(topics[t]["Title"]), "text": clip(text, p["hidden_tokens"]),
                               "date": f"{when(first[0]['PostDate']):%Y-%m-%d}",
                               "url": f"https://www.kaggle.com/competitions/{p['slug']}/discussion/{t}"})
        hidden = hidden[: p["max_hidden"]]
        for t in pub:
            ms = [m for m in msgs[t["Id"]] if when(m["PostDate"]) <= end]
            ms.sort(key=lambda m: (m["Id"] != t["FirstForumMessageId"], when(m["PostDate"])))
            parts = [body(m) for m in ms]
            text = "\n\n".join(([parts[0]] if parts else []) + [f"Comment: {x}" for x in parts[1:] if tokens(x) >= 40])
            if tokens(text) >= p["min_doc_tokens"]:
                docs.append({"kind": "discussion", "score": int(t["Score"] or 0), "title": clean_markup(t["Title"]), "text": clip(text, p["doc_tokens"]),
                             "date": f"{when(t['CreationDate']):%Y-%m-%d}", "url": f"https://www.kaggle.com/competitions/{p['slug']}/discussion/{t['Id']}"})
        docs = docs[: p["discussions"]]
        # the CURRENT version must predate the deadline, otherwise it may contain later knowledge
        ks = [k for k in kernels[cid] if k["EvaluationDate"] and k["MadePublicDate"] and when(k["EvaluationDate"]) <= end]
        ks.sort(key=lambda k: -int(k["TotalVotes"] or 0))
        ks = ks[: p["notebooks"] * 2]
        seen, nb = [], []
        src = pmap(lambda k: kernel_source(k["CurrentKernelVersionId"], cache), ks, 16)
        missing = sum(raw is None for raw, _ in src)
        if missing > len(ks) / 2:
            raise RuntimeError(f"{p['slug']}: {missing} of {len(ks)} notebook sources could not be downloaded")
        for k, (raw, ext) in zip(ks, src):
            if len(nb) >= p["notebooks"] or raw is None:
                continue
            try:
                text = notebook_text(raw, ext == ".ipynb")
            except (ValueError, AttributeError):
                continue
            if tokens(text) < p["min_doc_tokens"] or near_copy(text, seen):
                continue
            title = k["CurrentUrlSlug"].replace("-", " ")
            nb.append({"kind": "notebook", "score": int(k["TotalVotes"] or 0), "title": title, "text": clip(text, p["doc_tokens"]),
                       "date": f"{when(k['EvaluationDate']):%Y-%m-%d}", "url": f"https://www.kaggle.com/code?scriptVersionId={k['CurrentKernelVersionId']}"})
        # reading order: best notebook, best discussion, next notebook, ... so any size cap keeps a mix
        mixed = [x for i in range(max(len(nb), len(docs))) for x in (nb[i:i + 1] + docs[i:i + 1])]
        for i, x in enumerate(mixed):
            x["id"] = f"D{i + 1:03d}"
        for i, x in enumerate(hidden):
            x["id"] = f"W{i + 1:02d}"
        pd = out / p["slug"]
        pd.mkdir(parents=True, exist_ok=True)
        task = clip(clean_markup(c["Overview"] or c["Subtitle"]), p["task_tokens"])
        data = clip(clean_markup(c["DatasetDescription"] or ""), p["task_tokens"])
        meta = {"slug": p["slug"], "title": c["Title"], "modality": p["modality"], "late": bool(p.get("late")), "deadline": f"{end:%Y-%m-%d}", "teams": int(c["TotalTeams"]),
                "metric": c["EvaluationAlgorithmName"], "url": f"https://www.kaggle.com/competitions/{p['slug']}", "task": f"{task}\n\nData:\n{data}",
                "source": "Meta Kaggle / Meta Kaggle Code (Apache 2.0)"}
        (pd / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
        for name, xs in (("docs", mixed), ("hidden", hidden)):
            with open(pd / f"{name}.jsonl", "w", encoding="utf-8") as f:
                f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in xs)
        log(f"{p['slug']}: {len(nb)} notebooks + {len(docs)} discussions = {sum(tokens(x['text']) for x in mixed):,} tokens; "
            f"{len(hidden)} write-ups, ranks {[h['rank'] for h in hidden]}; kinds {dict(Counter(x['kind'] for x in mixed[:25]))} in first 25; {missing}/{len(ks)} sources missing")


BLOB = re.compile(r"[A-Za-z0-9+/=_\\-]{400,}")


def verbatim(raw, ext):
    """Every cell of a notebook, uncut. Only embedded binary data (400+ characters without a space) is replaced."""
    if ext == ".ipynb":
        out = []
        for c in json.loads(raw).get("cells", []):
            src = c.get("source", "")
            src = "".join(src) if isinstance(src, list) else src
            if src.strip():
                out.append(f"[{c.get('cell_type', 'cell')}]\n{src}")
        raw = "\n\n".join(out)
    return scrub(BLOB.sub(lambda m: f"[embedded data, {len(m.group())} characters]", raw))


def build_raw(d, spec, out=None, log=print):
    """corpus.jsonl.gz: the uncut research corpus. No idea filter, no near-copy filter, no length limit, shuffled."""
    out = Path(out or PACKS_DIR)
    slugs = [p["slug"] for p in spec["packs"]]
    comps, forum, _, wid, topics, kernels = load(d, set(slugs))
    ends = {c: when(x["DeadlineDate"]) for c, x in comps.items()}
    pub = defaultdict(list)
    for i, t in topics.items():
        c = forum.get(t["ForumId"])
        if c and i not in wid and when(t["CreationDate"]) <= ends[c]:
            pub[c].append(t)
    msgs = messages(d, {t["Id"] for ts in pub.values() for t in ts})
    cache = Path(d) / "sources"
    cache.mkdir(exist_ok=True)
    n_nb = int(spec.get("defaults", {}).get("raw_notebooks", 80))
    for cid, c in comps.items():
        end, slug, docs = ends[cid], c["Slug"], []
        for t in pub[cid]:
            ms = sorted((m for m in msgs[t["Id"]] if when(m["PostDate"]) <= end), key=lambda m: (m["Id"] != t["FirstForumMessageId"], when(m["PostDate"])))
            text = "\n\n".join(("" if i == 0 else "[comment]\n") + body(m) for i, m in enumerate(ms) if body(m))
            if text:
                docs.append({"kind": "discussion", "score": int(t["Score"] or 0), "title": clean_markup(t["Title"]), "text": text,
                             "date": f"{when(t['CreationDate']):%Y-%m-%d}", "url": f"https://www.kaggle.com/competitions/{slug}/discussion/{t['Id']}"})
        ks = [k for k in kernels[cid] if k["EvaluationDate"] and k["MadePublicDate"] and when(k["EvaluationDate"]) <= end]
        ks = sorted(ks, key=lambda k: -int(k["TotalVotes"] or 0))[:n_nb]
        src = pmap(lambda k: kernel_source(k["CurrentKernelVersionId"], cache), ks, 16)
        bad = 0
        for k, (raw, ext) in zip(ks, src):
            try:
                text = verbatim(raw, ext) if raw else ""
            except (ValueError, AttributeError):
                text = ""
            bad += not text
            if text:
                docs.append({"kind": "notebook", "score": int(k["TotalVotes"] or 0), "title": k["CurrentUrlSlug"].replace("-", " "), "text": text,
                             "date": f"{when(k['EvaluationDate']):%Y-%m-%d}", "url": f"https://www.kaggle.com/code?scriptVersionId={k['CurrentKernelVersionId']}"})
        if bad > len(ks) / 2:
            raise RuntimeError(f"{slug}: {bad} of {len(ks)} notebooks unreadable")
        docs.sort(key=lambda x: x["url"])
        random.Random(0).shuffle(docs)                   # position must not reveal how well a document was received
        for i, x in enumerate(docs):
            x["id"] = f"R{i + 1:04d}"
        p = out / slug / "corpus.jsonl.gz"
        with gzip.open(p, "wt", encoding="utf-8") as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in docs)
        sz = sorted(tokens(x["text"]) for x in docs)
        log(f"{slug} | {sum(x['kind'] == 'notebook' for x in docs)} notebooks ({bad} unreadable) | {sum(x['kind'] == 'discussion' for x in docs)} discussions | "
            f"{sum(sz):,} tokens | longest {sz[-1]:,} | {p.stat().st_size / 1e6:.1f} MB", flush=True)


def main(argv=None):
    import yaml
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["tables", "stats", "packs", "raw"])
    ap.add_argument("--tables", required=True)
    ap.add_argument("--slugs", nargs="*")
    ap.add_argument("--spec", default=str(Path(__file__).with_name("packs.yaml")))
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if a.command == "tables":
        fetch_tables(a.tables)
    elif a.command == "stats":
        stats(a.tables, set(a.slugs))
    else:
        spec = yaml.safe_load(open(a.spec, encoding="utf-8"))
        if a.slugs:
            spec["packs"] = [p for p in spec["packs"] if p["slug"] in a.slugs]
        (build_raw if a.command == "raw" else build_packs)(a.tables, spec, a.out)


if __name__ == "__main__":
    main()
