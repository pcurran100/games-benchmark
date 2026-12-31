"""Build the batch-5 designer prompts from the templates and assignments.json."""
import json, pathlib
here = pathlib.Path(__file__).parent
existing = (here / "existing.txt").read_text(encoding="utf-8").strip()
mem = (here / "template_memory.md").read_text(encoding="utf-8")
cl = (here / "template_creativity_learning.md").read_text(encoding="utf-8")

FR_INTRO = """
THIS IS A FORCED-REVEAL GAME. Its heart: on (almost) every turn a player MUST choose some of their own hidden
information to show (e.g. one card from hand, one attribute of one item). The player must later remember what
the opponent showed, what it showed itself, and the situation at the time (what else was known, what was in hand
then, what the reveal enabled), which a plain list of revealed facts loses. The choice of what to reveal must be
a real strategic decision with MECHANICAL consequences (the revealed item scores, enables or blocks something,
constrains later play), not only a signal.

REFERENCE-PLAYER LIMIT (design around it). Our strong players are IS-MCTS: they sample the opponent's hidden
items consistently with hard constraints (what was shown, outcomes) and then search as if those samples were
true. They therefore under-value concealment and do not ask "why did they show THAT card?". Prefer designs
where most of the skill of choosing a reveal comes from its mechanical effects and from hard constraints that
search does see, so the search reference still works. Say honestly how much skill lies in pure concealment or
signalling; if a lot, propose a small version that could be solved exactly (e.g. by CFR) or a trained player.
"""
RULE8_MEM = ("Do NOT build a game whose main mechanism is that each player must choose, every turn, which of their own\n"
             "   hidden items to reveal (a \"forced-reveal\" game); those are designed separately in this batch. Occasional\n"
             "   reveals by choice are fine, but say so.")
RULE8_FR = ("The forced reveal must be the core loop: at least ~70% of turns include a mandatory reveal chosen by the\n"
            "   revealing player. Reveals are always truthful (no bluffing, no challenges). Show that 'reveal something\n"
            "   harmless' is not always available: what is safe to reveal must change with the situation.")
FR_SECTIONS = """## Forced reveal: what the choice does
(What each reveal does mechanically; why the safest reveal is not always available; what a reveal tells the
opponent through hard constraints, and what only through 'why that one?' inference.)
## Reference player
(Can IS-MCTS value the choice of reveal here? Which part of the skill is visible to search and which is pure
concealment or signalling (estimate a share). If search is not enough: describe a small version solvable by CFR
(state its size in information sets) or a training approach. Say whether the memory filters can still be run
with search.)
"""
FOCUS = {
    "creativity": "THIS DESIGN IS FOR THE CREATIVITY TRACK: room for creativity and a meaningful strategy book that a strong player can beat come first.",
    "learning": "THIS DESIGN IS FOR THE LEARNING TRACK: a player must measurably improve over repeated games, and records of its earlier games must help it improve faster, while balanced play stays strong.",
}
LEARN = ("## Learnable structure and skill curve\n(What a first-time player typically gets wrong and what it costs; the lessons 3-10 games teach; "
         "why they transfer from one deal to the next; what one record of a past game shows that teaches them, and the record's "
         "size in tokens (aim for at most ~4,000 tokens per game so several fit in a prompt); why the rules alone do not give "
         "the lessons away; how improvement would be measured (score per game against a fixed opponent, games to reach a level).)")
HABITS = ("## Exploitable opponent styles\n(At least four plausible fixed habits a simple scripted opponent could have; for each: how it "
          "shows in game records, how a player who has noticed it exploits it, and roughly how much that gains. Also say why a "
          "balanced style is not itself exploitable by a fixed counter-strategy.)")
HABITS_SHORT = ("## Exploitable opponent styles\n(Optional, brief: one or two fixed habits a scripted opponent could have, how they show "
                "in records and what exploiting them gains.)")
for a in json.loads((here / "assignments.json").read_text(encoding="utf-8")):
    tr = a["track"]
    if tr in ("memory", "forced_reveal"):
        fr = tr == "forced_reveal"
        t = (mem.replace("{FR_INTRO}", FR_INTRO if fr else "").replace("{RULE8}", RULE8_FR if fr else RULE8_MEM)
                .replace("{FR_SECTIONS}", FR_SECTIONS if fr else ""))
    else:
        extra = "" if tr == "creativity" else LEARN + "\n" + (HABITS if a.get("habits") else HABITS_SHORT)
        t = (cl.replace("{TRACK}", tr.upper()).replace("{TRACK_FOCUS}", FOCUS[tr]).replace("{EXTRA_SECTION}", extra))
    t = (t.replace("{SEED}", a["seed"]).replace("{FAMILY}", a["family"]).replace("{FAMILY_DESC}", a["desc"])
          .replace("{EXISTING}", existing))
    t = t.replace("\n\n\n", "\n\n")
    assert "{" not in t.replace("{0, 1, 2, 3}", ""), (a["id"], [l for l in t.splitlines() if "{" in l])
    (here / f"designer_{a['id'][3:]}.md").write_text(t, encoding="utf-8")
print("ok")
