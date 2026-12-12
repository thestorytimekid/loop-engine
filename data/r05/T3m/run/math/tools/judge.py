# build one multi-pair judge brief from agents/judge.md
# usage: judge.py <kind spine|chain> <folder> <criterion|-> <order ab|ba> <model> <out_prompt> <out_json> <codenames json: [[name_for_a, name_for_b], ...]> id1 id2 ...
import sys, json, itertools
S = "/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math"
kind, folder, crit, order, model, outp, outj, names = sys.argv[1:9]
ids = sys.argv[9:]
names = json.loads(names)
tpl = open(f"{S}/agents/judge.md").read()
default = None
if crit == "-":
    import re
    crit = re.search(r'The default criterion, used when none is given: "(.*?)"\n', tpl).group(1)
def render(pid):
    d = json.load(open(f"{folder}/{pid}.json"))
    if kind == "spine":
        ll = d["long_loop"]
        out = [f"Long loop question: {ll['question']}", f"Long loop payoff: {ll['payoff']}", "", "Ledger (beats, not finished lines):"]
        for b in d["ledger"]:
            op = b.get("opens") or {}
            q = f"opens {op.get('id')}: {op.get('question')} (stakes w={op.get('w')})" if op.get("question") else "opens nothing"
            out.append(f"{b['i']}. {b['beat']}\n   closes: {', '.join(b.get('closes') or []) or '-'} | {q} | held back: {'; '.join(b.get('held_back') or []) or '-'}")
        return "\n".join(out)
    return "\n".join(f"{l['i']}. {l['line']}" for l in d["lines"])
head, rest = tpl.split("## Piece \"{NAME_1}\"", 1)
pairsec, outsec = rest.split("## Output", 1)
pairsec = "## Piece \"{NAME_1}\"" + pairsec
pairs = list(itertools.combinations(ids, 2))
assert len(pairs) == len(names)
head = head.replace("{CRITERION}", crit).replace("{CONTEXT}", "You are judging %d pairs in this call. Judge each pair on its own; codenames are different in every pair." % len(pairs) + (" The pieces are plans (question ledgers) for a 10-line storytelling reel, not finished scripts. Quote from the beats or questions." if kind == "spine" else " Each piece is a 10-line storytelling reel script, heard once at speaking pace."))
body = [head]
objs = []
for k, ((a, b), (na, nb)) in enumerate(zip(pairs, names), 1):
    first, second = ((na, a), (nb, b)) if order == "ab" else ((nb, b), (na, a))
    sec = pairsec.replace("{NAME_1}", first[0]).replace("{NAME_2}", second[0]).replace("{PIECE_1}", render(first[1])).replace("{PIECE_2}", render(second[1]))
    body.append(f"# Pair {k} of {len(pairs)}\n\n" + sec)
    nm = json.dumps({na: a, nb: b})
    objs.append(f'{{"names": {nm}, "first": "{first[0]}", "a": "{a}", "b": "{b}", "order": "{order}", "judge": "{model}", "evidence": {{"{first[0]}": [{{"quote": "...", "note": "..."}}, {{"quote": "...", "note": "..."}}], "{second[0]}": [{{"quote": "...", "note": "..."}}, {{"quote": "...", "note": "..."}}]}}, "winner": "{first[0]}|{second[0]}|tie", "margin": "slight|clear|decisive"}}')
body.append("## Output\nWrite one JSON list, one object per pair in the order above, with the Write tool to `%s` (absolute path), then reply only \"done\". Fill in every field; keep `names`, `first`, `a`, `b`, `order` and `judge` exactly as given:\n```json\n[\n%s\n]\n```\n" % (outj, ",\n".join(objs)))
open(outp, "w").write("\n".join(body))
print("ok", outp, pairs)
