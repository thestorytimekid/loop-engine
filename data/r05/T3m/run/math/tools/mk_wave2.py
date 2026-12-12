import json,re
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
S="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math"
fin=json.load(open(R+"/final.json")); L={l["i"]:l["line"] for l in fin["lines"]}
par=json.load(open(R+"/checks/parser-final.json"))
en=json.load(open(R+"/math/enum.json"))
qs={q:(i,t) for q,i,t in json.load(open(R+"/math/qs.json"))}
opts={q["id"]:q["options"] for q in en["questions"]}
ll=qs["Q1"][1]
for t in (4,7):
    opts[f"LL@{t}"]=opts["Q1"]; qs[f"LL@{t}"]=(t,ll)
en["questions"]=[{"id":k,"options":v} for k,v in opts.items()]
json.dump(en,open(R+"/math/enum.json","w"),indent=1)
def ctx(n): return "\n".join(f"{i}. {L[i]}" for i in range(1,n+1))
def fill(path,subs,out_re=None):
    b=open(S+"/agents/"+path).read()
    for k,v in subs.items(): b=b.replace(k,v)
    return b
# forecaster
fq=[]
for qid,(i,t) in qs.items():
    o=opts[qid]+["other"]
    fq.append(f"### {qid}: {t}\nLines you have seen:\n{ctx(i)}\nOptions:\n"+"\n".join(f"  {j}. {x}" for j,x in enumerate(o)))
for n,m in ((1,"haiku"),(2,"sonnet"),(3,"opus")):
    b=fill("forecaster.md",{"{QUESTIONS_WITH_CONTEXT_AND_OPTIONS}":"\n".join(fq)})
    b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/f{n}.json`, then reply only \"done\". Each points list has one number per option, in the same order, with \"other\" last, and adds up to 100. Include one entry for every question above ({', '.join(qs)}).\n```json\n{{\"forecasts\": [{{\"id\": \"Q2\", \"points\": [40, 30, 10, 10, 5, 5]}}]}}\n```\n",b,flags=re.S)
    open(f"{R}/raw/prompt-math-f{n}-{m}.txt","w").write(b)
# matcher
closers={}
for l in par["lines"]:
    for q in l["closes"]: closers[q]=l["i"]
items=[]
for q,i in closers.items():
    o=opts[q]+["other"]
    items.append(f"### {q}: {qs[q][1]}\nOptions:\n"+"\n".join(f"  {j}. {x}" for j,x in enumerate(o))+f"\nAnswering line (line {i}): {L[i]}")
b=fill("matcher.md",{"{ITEMS: question, options (numbered from 0, with \"other\" last), answering line}":"\n\n".join(items)})
b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/matches.json`, then reply only \"done\". One entry per item above ({', '.join(closers)}). `match` is the option's index.\n```json\n{{\"matches\": [{{\"id\": \"Q2\", \"match\": 5, \"why\": \"one short clause\"}}]}}\n```\n",b,flags=re.S)
open(R+"/raw/prompt-math-matcher.txt","w").write(b)
# checkers
sp=json.load(open(R+"/spines/planner-C.json"))["ledger"]
beat={e["i"]:e["beat"] for e in sp}
cl=sorted(set(closers.values()))
items="\n".join(f"- Line {i}: \"{L[i]}\"\n  Intended meaning: {beat[i]}" for i in cl)
for n,m in ((1,"sonnet"),(2,"opus")):
    b=fill("checker.md",{"{NUMBERED_LINES}":ctx(10),"{CHECK_ITEMS}":items})
    b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/c{n}.json`, then reply only \"done\". One entry for each line listed above (lines {', '.join(map(str,cl))}); `i` is the line number.\n```json\n{{\"checks\": [{{\"i\": 4, \"planted\": 2, \"restated\": \"…\", \"understood\": true}}]}}\n```\n",b,flags=re.S)
    open(f"{R}/raw/prompt-math-c{n}-{m}.txt","w").write(b)
# stakes
w={}
spw={e["i"]:e["opens"]["w"] for e in sp if e.get("opens") and e["opens"].get("question")}
for q,(i,t) in qs.items():
    if q.startswith("LL"): continue
    w[q]=spw[i]
json.dump(w,open(R+"/math/stakes.json","w"))
print(w,closers,cl)
