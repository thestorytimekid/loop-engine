import json,re
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
S="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math"
fin=json.load(open(R+"/final.json")); L={l["i"]:l["line"] for l in fin["lines"]}
par=json.load(open(R+"/checks/parser-final.json"))
qs=[]
for l in par["lines"]:
    o=l.get("opens")
    if o and o.get("question"): qs.append((o["id"],l["i"],o["question"]))
json.dump(qs,open(R+"/math/qs.json","w"))
def ctx(upto):
    return "\n".join(f"{i}. {L[i]}" for i in range(1,upto+1))
blocks=[]
for qid,i,q in qs:
    blocks.append(f"### {qid}: {q}\nLines up to and including the line that opens it:\n{ctx(i)}\n")
brief=open(S+"/agents/enumerator.md").read()
brief=brief.replace("{CONTEXT_BY_QUESTION}","\n".join(blocks))
brief=re.sub(r"## Output.*", f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/enum.json`, then reply only \"done\". The JSON must look like this and contain one entry per question above ({', '.join(q[0] for q in qs)}):\n```json\n{{\"questions\": [{{\"id\": \"Q2\", \"options\": [\"…\", \"…\", \"…\", \"…\"]}}]}}\n```\n", brief, flags=re.S)
open(R+"/raw/prompt-math-enumerator.txt","w").write(brief)
print(brief[-900:]); print(qs)
