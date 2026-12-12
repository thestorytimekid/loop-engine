#!/usr/bin/env python3
"""judgefill.py <criterion|DEFAULT> <order ab|ba> <out_prompt> <out_json> <id>=<textfile> ...
Builds a multi-pair judge brief from agents/judge.md: every pair of the given ids, shown in the given order."""
import sys, re, json
from itertools import combinations
S = "/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine"
crit, order, outp, outj = sys.argv[1:5]
cands = {}
for kv in sys.argv[5:]:
    k, v = kv.split("=", 1); cands[k] = open(v).read().strip()
t = open(S + "/agents/judge.md").read()
default = re.search(r'The default criterion, used when none is given: "(.*?)"\n', t).group(1)
if crit == "DEFAULT": crit = default
t = t.replace("{CRITERION}", crit).replace("{CONTEXT}", "(empty)")
head, _, rest = t.partition("## Candidate A")
steps = rest[rest.index("## Steps"):rest.index("## Output")]
ids = sorted(cands)
import os
pairs = [tuple(x.split('-')) for x in os.environ['PAIRS'].split(',')] if os.environ.get('PAIRS') else list(combinations(ids, 2))
body = ("## The pairs\nYou judge %d separate pairs. Treat each pair on its own: compare only the two candidates in that pair. "
        "\"A\" always means the candidate shown first in that pair.\n\n" % len(pairs))
plist = []
for n, (x, y) in enumerate(pairs, 1):
    a, b = (x, y) if order == "ab" else (y, x)
    plist.append({"pair": n, "a": x, "b": y, "order": order})
    body += f"### Pair {n}\n\n#### Candidate A\n```\n{cands[a]}\n```\n\n#### Candidate B\n```\n{cands[b]}\n```\n\n"
out = head + body + steps.replace("## Steps", "## Steps (for each pair)") + (
    "## Output\nWrite exactly one JSON array (valid JSON, no code fences) with the Write tool to this absolute path:\n"
    f"`{outj}`\nOne object per pair, in pair order:\n"
    '[{"pair": 1, "evidence_A": ["…", "…"], "evidence_B": ["…", "…"], "winner": "A|B|tie", "margin": "slight|clear|decisive"}, …]\n'
    'Then reply with only the word "done". Do not put the JSON in your reply.\n')
open(outp, "w").write(out)
json.dump(plist, open(outp + ".pairs.json", "w"), indent=1)
print("ok", outp, plist)
