import sys, json, re
# usage: fill.py template out key=value ... ; value starting with @ is read from file
tpl, out = sys.argv[1], sys.argv[2]
t = open(tpl).read()
for kv in sys.argv[3:]:
    k, v = kv.split("=", 1)
    if v.startswith("@"): v = open(v[1:]).read().rstrip("\n")
    t = t.replace("{" + k + "}", v)
left = re.findall(r"\{[A-Z_0-9]+\}", t)
if left: print("UNFILLED:", sorted(set(left)), file=sys.stderr)
open(out, "w").write(t)
print("ok", out)
