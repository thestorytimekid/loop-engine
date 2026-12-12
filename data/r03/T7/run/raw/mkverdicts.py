#!/usr/bin/env python3
"""mkverdicts.py <out.json> <judge.json>:<pairs.json> ... -> tally format"""
import sys, json
out = []
for spec in sys.argv[2:]:
    j, p = spec.split(":")
    vs = json.load(open(j)); ps = json.load(open(p))
    for v, pr in zip(sorted(vs, key=lambda x: x["pair"]), ps):
        out.append({"a": pr["a"], "b": pr["b"], "order": pr["order"], "winner": v["winner"], "margin": v["margin"], "judge": j.split("/")[-1]})
json.dump(out, open(sys.argv[1], "w"), indent=1)
for o in out: print(o)
