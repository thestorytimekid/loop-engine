import sys, subprocess
S, R, name, chain, out = sys.argv[1:]
lines = subprocess.run(["python3", f"{S}/scripts/engine.py", "lines", chain], capture_output=True, text=True).stdout.rstrip("\n")
t = open(f"{S}/agents/parser.md").read().replace("{SKILL_DIR}", S).replace("{NUMBERED_LINES}", lines)
old = "Return exactly one fenced JSON block using the parser schema from"
assert old in t
t = t.replace(old, f"Write exactly one JSON object with the Write tool to `{out}` (an absolute path), using the parser schema from").replace("No other text.", 'Then reply only "done".')
open(f"{R}/raw/prompt-{name}.txt", "w").write(t); print("ok", name)
