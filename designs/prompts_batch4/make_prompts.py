"""Build the batch-4 designer prompts from the templates and assignments.json."""
import json, pathlib
here = pathlib.Path(__file__).parent
existing = (here / "existing.txt").read_text(encoding="utf-8").strip()
mem = (here / "template_memory.md").read_text(encoding="utf-8")
cl = (here / "template_creativity_learning.md").read_text(encoding="utf-8")
FOCUS = {
    "creativity": "THIS DESIGN IS FOR THE CREATIVITY TRACK: room for creativity and a beatable strategy book come first.",
    "learning": "THIS DESIGN IS FOR THE LEARNING TRACK: an opponent's habits must be findable in its game records and exploitable for a clear gain, while balanced play stays strong.",
}
EXTRA = {
    "creativity": "",
    "learning": ("## Exploitable opponent styles\n(At least four plausible fixed habits a simple scripted opponent could have; for each: how it "
                 "shows in game records, how a player who has noticed it exploits it, and roughly how much that gains. Also say why a "
                 "balanced style is not itself exploitable by a fixed counter-strategy.)"),
}
for a in json.loads((here / "assignments.json").read_text(encoding="utf-8")):
    if a["track"] == "memory":
        t = mem
    else:
        t = (cl.replace("{TRACK}", a["track"].upper()).replace("{TRACK_FOCUS}", FOCUS[a["track"]])
               .replace("{EXTRA_SECTION}", EXTRA[a["track"]]))
    t = (t.replace("{SEED}", a["seed"]).replace("{FAMILY}", a["family"]).replace("{FAMILY_DESC}", a["desc"])
          .replace("{EXISTING}", existing))
    t = t.replace("\n\n\n", "\n\n")
    assert "{" not in t.replace("{0, 1, 2, 3}", ""), (a["id"], [l for l in t.splitlines() if "{" in l])
    (here / f"designer_{a['id'][3:]}.md").write_text(t, encoding="utf-8")
print("ok")
