"""One independent judge pass over designs/candidates_batch6 (claude -p, no tools, no MCP).
Usage: python run_judge.py OUT_DIR   -> writes designs/judged/judge_report_batch6.md and .json"""
import json, pathlib, re, subprocess, sys
here = pathlib.Path(__file__).resolve().parent
root = here.parent
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
assign = {a["id"][3:]: a for a in json.loads((here / "assignments.json").read_text(encoding="utf-8"))}
parts = []
for f in sorted((root / "candidates_batch6").glob("cand6_*.md")):
    nn = f.stem.split("_")[1]
    a = assign[nn]
    parts.append(f"=== DESIGN cand6_{nn} (track: {a['track']}; market: {'yes' if a['market'] else 'no'}; assigned family: {a['family']}) ===\n"
                 + f.read_text(encoding="utf-8").strip() + f"\n=== END cand6_{nn} ===")
t = (here / "judge.md").read_text(encoding="utf-8")
t = (t.replace("{N}", str(len(parts))).replace("{EXISTING}", (here / "existing.txt").read_text(encoding="utf-8").strip())
      .replace("{CANDIDATES}", "\n\n".join(parts)))
sys_p, usr = t.split("\nUSER:\n", 1)
sys_p = sys_p.replace("SYSTEM: ", "", 1)
(out / "judge_prompt.txt").write_text(usr, encoding="utf-8")
if (out / "judge_raw.json").exists() and (out / "judge_raw.json").stat().st_size > 0:
    sys.exit("judge already ran (judge_raw.json exists); refusing to run a second pass")
r = subprocess.run(["claude", "-p", "--output-format", "json", "--tools", "", "--strict-mcp-config",
                    "--append-system-prompt", sys_p],
                   input=usr, capture_output=True, text=True, encoding="utf-8", timeout=5400, cwd=str(out))
(out / "judge_raw.json").write_text(r.stdout, encoding="utf-8")
(out / "judge_err.txt").write_text(r.stderr, encoding="utf-8")
d = json.loads(r.stdout)
text = d["result"].strip()
(root / "judged" / "judge_report_batch6.md").write_text(text + "\n", encoding="utf-8")
m = re.findall(r"```json\s*(\{.*\})\s*```", text, flags=re.S)
if m:
    js = json.loads(m[-1])
    (root / "judged" / "judge_report_batch6.json").write_text(json.dumps(js, indent=1) + "\n", encoding="utf-8")
print("judge", d.get("total_cost_usd"), d["usage"].get("output_tokens"), d.get("duration_ms"), "json" if m else "NO JSON")
