import sys
# usage: setout.py <file> <new output section text>
p, new = sys.argv[1], sys.argv[2]
t = open(p).read()
i = t.index("## Output")
open(p, "w").write(t[:i] + "## Output\n" + new + "\n")
