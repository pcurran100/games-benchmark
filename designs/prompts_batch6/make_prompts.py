"""Build the batch-6 designer prompts from the templates and assignments.json."""
import json, pathlib
here = pathlib.Path(__file__).parent
existing = (here / "existing.txt").read_text(encoding="utf-8").strip()
multi = (here / "template_multi.md").read_text(encoding="utf-8")
cl = (here / "template_creativity_learning.md").read_text(encoding="utf-8")

MARKET_INTRO = """
THIS DESIGN MUST HAVE MARKET DYNAMICS AT ITS HEART: prices moved by both players' actions, auctions or bidding
against hidden valuations, speculation on future prices, pricing of information, inventories and settlement
(use those that fit). Be honest about the structural limits of a two-player zero-sum market: there are no gains
from trade between the two players, so every trade between them is a transfer that one side expects to win
(it needs private information or different positions); a third side can only be simulated non-player supply or
demand driven by PUBLIC rules (allowed, but it must create decisions and memory, not filler log lines); prices
must not collapse into one obvious equilibrium. IMPORTANT for our reference players: they treat the opponent's
past choices (including its bids) as uninformative about its hidden items, so memory value must come from HARD
constraints a market produces mechanically (fills against hidden orders, prices set by public rules from hidden
states, settlements, drop-out points that the rules make binding), not from reading the opponent's bids. A
market history (prices, fills, positions, settlements) can be a rich, hard-to-summarise log if many facts in it
stay relevant and are re-interpreted later.
"""
MARKET_SECTION = """## Market dynamics
(What sets and moves prices (both players' actions, any public demand or supply rule); hidden valuations;
auctions / speculation / pricing of information / inventories and settlement as used; why the market is not
filler; the structural limits of a two-player zero-sum market and how the design handles them; which market facts
are hard constraints a search sampler sees.)
"""
FOCUS = {
    "creativity": "THIS DESIGN IS FOR THE CREATIVITY TRACK: room for creativity and a meaningful strategy book that a strong player can beat come first.",
    "learning": "THIS DESIGN IS FOR THE LEARNING TRACK: a player must measurably improve over repeated games, and records of its earlier games must help it improve faster, while balanced play stays strong.",
}
LEARN = ("## Learnable structure and skill curve\n(What a first-time player typically gets wrong and what it costs; the lessons 3-10 games teach; "
         "why they transfer from one deal to the next; what one record of a past game shows that teaches them, and the record's "
         "size in tokens (aim for at most ~4,000 tokens per game so several fit in a prompt); why the rules alone do not give "
         "the lessons away; how improvement would be measured (score per game against a fixed opponent, games to reach a level).)")
LEARN_SHORT = ("## Learnable structure\n(Brief: what a first-time player gets wrong, what 3-10 games teach, why it transfers across deals, "
               "and what a game record (size in tokens) shows.)")
HABITS = ("## Exploitable opponent styles\n(At least four plausible fixed habits a simple scripted opponent could have; for each: how it "
          "shows in game records, how a player who has noticed it exploits it, and roughly how much that gains. Also say why a "
          "balanced style is not itself exploitable by a fixed counter-strategy.)")
HABITS_SHORT = ("## Exploitable opponent styles\n(Brief: one or two fixed habits a scripted opponent could have, how they show "
                "in records and what exploiting them gains.)")
for a in json.loads((here / "assignments.json").read_text(encoding="utf-8")):
    tr = a["track"]
    mk = a["market"]
    if tr == "multi":
        t = multi
    else:
        if tr == "learning":
            extra = LEARN + "\n" + (HABITS if a.get("habits") else HABITS_SHORT)
        else:
            extra = LEARN_SHORT
        t = cl.replace("{TRACK}", tr.upper()).replace("{TRACK_FOCUS}", FOCUS[tr]).replace("{EXTRA_SECTION}", extra)
    t = (t.replace("{MARKET_INTRO}", MARKET_INTRO if mk else "").replace("{MARKET_SECTION}", MARKET_SECTION if mk else "")
          .replace("{SEED}", a["seed"]).replace("{FAMILY}", a["family"]).replace("{FAMILY_DESC}", a["desc"])
          .replace("{EXISTING}", existing))
    t = t.replace("\n\n\n", "\n\n")
    assert "{" not in t.replace("{0, 1, 2, 3}", ""), (a["id"], [l for l in t.splitlines() if "{" in l])
    (here / f"designer_{a['id'][3:]}.md").write_text(t, encoding="utf-8")
print("ok")
