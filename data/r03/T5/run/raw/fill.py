import sys, json
# usage: fill.py <brief.md> <out.txt> KEY=@file | KEY=value ...
src, out = sys.argv[1], sys.argv[2]
t = open(src).read()
for kv in sys.argv[3:]:
    k, v = kv.split("=", 1)
    if v.startswith("@"):
        v = open(v[1:]).read().rstrip("\n")
    t = t.replace("{" + k + "}", v)
open(out, "w").write(t)
import re
left = re.findall(r"\{[A-Z_]+\}", t)
print(out, "unfilled:", left)
