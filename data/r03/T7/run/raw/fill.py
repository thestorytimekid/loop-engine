#!/usr/bin/env python3
"""Fill an agent brief: fill.py <brief.md> <out_prompt.txt> <output_json_abs_path> KEY=VALUE|KEY=@file ..."""
import sys, re
src, out, target = sys.argv[1], sys.argv[2], sys.argv[3]
SKILL_DIR = "/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine"
t = open(src).read()
vals = {"SKILL_DIR": SKILL_DIR}
for kv in sys.argv[4:]:
    k, v = kv.split("=", 1)
    if v.startswith("@"):
        v = open(v[1:]).read().strip()
    vals[k] = v
for k, v in vals.items():
    t = t.replace("{" + k + "}", v)
left = re.findall(r"\{[A-Z_]+\}", t)
if left:
    sys.exit(f"unfilled placeholders: {left}")
# replace the output section
head, sep, tail = t.partition("## Output")
assert sep, "no output section"
rest = tail.strip()
# keep any schema code block from the original output section
blocks = re.findall(r"```json\n.*?```", rest, re.S)
inline = re.findall(r"`(\{\"lines\".*?)`", rest)
blocks += ["Shape: " + x for x in inline]
schema_note = ""
m = re.search(r"using the (\w+) schema from `([^`]+)`", rest)
if m:
    schema_note = f" Use the {m.group(1)} schema from `{m.group(2)}`."
new = ("## Output\nWrite exactly one JSON object (valid JSON, no code fences, no comments) with the Write tool to this absolute path:\n"
       f"`{target}`\n{schema_note}\n" + ("\n".join(blocks) + "\n" if blocks else "") +
       "Then reply with only the word \"done\". Do not put the JSON in your reply.\n")
open(out, "w").write(head + new)
print("ok", out)
