import sys, json, itertools
# usage: mkjudge.py <judge.md> <out.txt> <order ab|ba> <criterion|-> <context> <outjson> id=path ...
src, out, order, crit, ctx, outjson = sys.argv[1:7]
cands = dict(kv.split("=",1) for kv in sys.argv[7:])
t = open(src).read()
if crit != "-":
    t = t.replace("{CRITERION}", crit)
else:
    t = t.replace("{CRITERION}", "(none given: use the default criterion below)")
t = t.replace("{CONTEXT}", ctx)
head = t[:t.index("## Candidate A")]
steps = t[t.index("## Steps"):t.index("## Output")]
body = ["## Pairs\nYou judge several pairs. Judge each pair on its own, as if it were the only one. \"A\" always means the candidate shown first in that pair.\n"]
pairs = list(itertools.combinations(sorted(cands), 2))
for n,(a,b) in enumerate(pairs,1):
    first, second = (a,b) if order=="ab" else (b,a)
    def show(i):
        p = cands[i]
        txt = open(p).read()
        return txt
    body.append(f"### Pair {n} (a=\"{a}\", b=\"{b}\", order=\"{order}\")\n\n#### Candidate A\n```\n{show(first)}\n```\n\n#### Candidate B\n```\n{show(second)}\n```\n")
outsec = ("## Output\nFor every pair, follow the steps above. Then use the Write tool to save one JSON array (plain JSON, no code fences) to `" + outjson + "`, "
 "one object per pair, in this shape:\n"
 '`{"a": "<a id from the pair heading>", "b": "<b id>", "order": "' + order + '", "evidence_A": ["…", "…"], "evidence_B": ["…", "…"], "winner": "A|B|tie", "margin": "slight|clear|decisive"}`\n'
 "\"A\" and \"B\" in `winner` refer to the candidate shown first and second in that pair. Then reply only \"done\".\n")
open(out,"w").write(head + "\n".join(body) + "\n" + steps + outsec)
print(out, len(pairs), "pairs")
