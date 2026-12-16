"""Text helpers: cleaning, scrubbing, token estimates, BM25."""
from __future__ import annotations

import html
import json
import math
import re
from collections import Counter


def tokens(text: str) -> int:
    """Rough token count (4 characters per token), the same rule scbench uses."""
    return max(1, len(text) // 4)


def scrub(text: str) -> str:
    """Remove e-mail addresses, @mentions, profile links and secret-looking strings."""
    text = re.sub(r"https?://(www\.)?kaggle\.com/[A-Za-z0-9_-]+(?=[\s)\]\"'<]|$)", "[profile]", text)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email]", text)
    text = re.sub(r"(?<![\w/`.])@[A-Za-z][\w-]{2,}", "@user", text)
    return re.sub(r"\b(hf_|sk-|ghp_|AIza|AKIA)[A-Za-z0-9_-]{12,}", "[secret]", text)


def clean_markup(text: str) -> str:
    """HTML or markdown from a forum post -> readable plain text. Code blocks are kept."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)                       # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)                   # links -> anchor text
    text = re.sub(r"data:image/[^\s\"')]+", "", text)
    text = re.sub(r"(?i)<br\s*/?>|</(p|li|h\d|tr|div|pre)>", "\n", text)
    text = re.sub(r"<(?:/?[a-zA-Z][^<>]{0,400})>", "", text)
    text = html.unescape(text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    return scrub(re.sub(r"\n{3,}", "\n\n", text)).strip()


_SKIP_CODE = re.compile(r"^\s*(import |from \S+ import|print\(|plt\.|sns\.|!|%|#\s*$|display\(|warnings\.|os\.environ)")


def notebook_text(raw: str, is_ipynb: bool = True) -> str:
    """Markdown in full and code with imports, prints and plotting removed."""
    if not is_ipynb:
        return scrub("\n".join(l for l in raw.splitlines() if not _SKIP_CODE.match(l)))
    out = []
    for c in json.loads(raw).get("cells", []):
        src = c.get("source", "")
        src = "".join(src) if isinstance(src, list) else src
        if c.get("cell_type") == "markdown":
            s = clean_markup(src)
        elif c.get("cell_type") == "code":
            s = scrub("\n".join(l.rstrip() for l in src.splitlines()
                                if l.strip() and len(l) < 400 and not _SKIP_CODE.match(l)))
            s = f"```\n{s}\n```" if s else ""
        else:
            s = ""
        if s:
            out.append(s)
    return "\n\n".join(out)


def clip(text: str, max_tokens: int) -> str:
    """Keep the start (70%) and the end (30%) when a document is too long."""
    if tokens(text) <= max_tokens:
        return text
    n = max_tokens * 4
    return text[: int(n * 0.7)].rstrip() + "\n[... cut ...]\n" + text[-int(n * 0.3):].lstrip()


_WORD = re.compile(r"[a-z0-9][a-z0-9_+.-]*[a-z0-9]|[a-z0-9]")
_STOP = set("the a an of to in and or for on with is are was be by as at it this that from we i you use using used "
            "can will not but have has our my if so more than which model models".split())


def words(text: str):
    return [w for w in _WORD.findall(text.lower()) if w not in _STOP]


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.tf = [Counter(words(d)) for d in docs]
        self.len = [sum(t.values()) for t in self.tf]
        self.avg = (sum(self.len) / len(docs)) if docs else 1
        df = Counter(w for t in self.tf for w in t)
        self.idf = {w: math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) for w, n in df.items()}
        self.k1, self.b = k1, b

    def top(self, query: str, k: int):
        q = set(words(query))
        s = []
        for i, t in enumerate(self.tf):
            norm = self.k1 * (1 - self.b + self.b * self.len[i] / (self.avg or 1))
            s.append((sum(self.idf[w] * t[w] * (self.k1 + 1) / (t[w] + norm) for w in q if w in t), i))
        return [i for v, i in sorted(s, key=lambda x: (-x[0], x[1]))[:k] if v > 0]


def passages(docs, size=250):
    """Split documents into ~size-token passages on line boundaries: [(doc_id, text)]."""
    out = []
    for d in docs:
        cur, n = [], 0
        for line in d["text"].splitlines():
            for piece in [line[i:i + size * 4] for i in range(0, max(1, len(line)), size * 4)]:
                if n + tokens(piece) > size and cur:
                    out.append((d["id"], "\n".join(cur)))
                    cur, n = [], 0
                cur.append(piece)
                n += tokens(piece)
        if cur:
            out.append((d["id"], "\n".join(cur)))
    return out
