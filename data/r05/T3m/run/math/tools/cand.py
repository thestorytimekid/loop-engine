import json,re,sys
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
S="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math"
def load_cands(N):
    c=[]
    for k in (1,2):
        for j,x in enumerate(json.load(open(f"{R}/math/rb{N}/d{k}.json"))["candidates"]):
            c.append(dict(x,cid=f"c{k}{j+1}"))
    return c
def numbered(lines,upto,N,text):
    return "\n".join(f"{i}. {(text if i==N else lines[i])}" for i in range(1,upto+1))
def chain_text(cur): return {l["i"]:l["line"] for l in cur["lines"]}
def enum_prompt(N,cur):
    L=chain_text(cur); cs=load_cands(N); blocks=[]
    for c in cs:
        blocks.append(f"### {c['cid']}: {c['opens']['question']}\nLines up to and including the line that opens it:\n{numbered(L,N,N,c['line'])}\n")
    b=open(S+"/agents/enumerator.md").read().replace("{CONTEXT_BY_QUESTION}","\n".join(blocks))
    b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/rb{N}/enum.json`, then reply only \"done\". One entry per question above ({', '.join(c['cid'] for c in cs)}); use the ids shown.\n```json\n{{\"questions\": [{{\"id\": \"c11\", \"options\": [\"…\", \"…\", \"…\", \"…\"]}}]}}\n```\n",b,flags=re.S)
    open(f"{R}/raw/prompt-math-rb{N}-enum.txt","w").write(b)
def fc_prompts(N,cur):
    L=chain_text(cur); cs=load_cands(N); en={q["id"]:q["options"] for q in json.load(open(f"{R}/math/rb{N}/enum.json"))["questions"]}
    fq=[]
    for c in cs:
        o=en[c["cid"]]+["other"]
        fq.append(f"### {c['cid']}: {c['opens']['question']}\nLines you have seen:\n{numbered(L,N,N,c['line'])}\nOptions:\n"+"\n".join(f"  {j}. {x}" for j,x in enumerate(o)))
    for n,m in ((1,"haiku"),(2,"sonnet"),(3,"opus")):
        b=open(S+"/agents/forecaster.md").read().replace("{QUESTIONS_WITH_CONTEXT_AND_OPTIONS}","\n".join(fq))
        b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/rb{N}/f{n}.json`, then reply only \"done\". Each points list has one number per option, in the same order, with \"other\" last, and adds up to 100. One entry for every question above ({', '.join(c['cid'] for c in cs)}).\n```json\n{{\"forecasts\": [{{\"id\": \"c11\", \"points\": [40, 30, 10, 10, 5, 5]}}]}}\n```\n",b,flags=re.S)
        open(f"{R}/raw/prompt-math-rb{N}-f{n}-{m}.txt","w").write(b)
if __name__=="__main__":
    N=int(sys.argv[2]); cur=json.load(open(sys.argv[3]))
    {"enum":enum_prompt,"fc":fc_prompts}[sys.argv[1]](N,cur)

def match_check_prompts(N,cur,par):
    L=chain_text(cur); cs=load_cands(N)
    en={q["id"]:q["options"] for q in json.load(open(R+"/math/enum.json"))["questions"]}
    qs={q:t for q,i,t in json.load(open(R+"/math/qs.json"))}
    closes=[q for l in par["lines"] if l["i"]==N for q in l["closes"]]
    out={"closes":closes}
    if closes:
        blocks=[]
        for c in cs:
            for q in closes:
                o=en[q]+["other"]
                blocks.append(f"### {c['cid']}|{q}: {qs[q]}\nOptions:\n"+"\n".join(f"  {j}. {x}" for j,x in enumerate(o))+f"\nAnswering line (line {N}): {c['line']}")
        b=open(S+"/agents/matcher.md").read().replace("{ITEMS: question, options (numbered from 0, with \"other\" last), answering line}","\n\n".join(blocks))
        b=re.sub(r"## Output.*",f"## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/rb{N}/matches.json`, then reply only \"done\". One entry per item above, id exactly as shown (candidate|question). `match` is the option's index.\n```json\n{{\"matches\": [{{\"id\": \"c11|Q3\", \"match\": 5, \"why\": \"one short clause\"}}]}}\n```\n",b,flags=re.S)
        open(f"{R}/raw/prompt-math-rb{N}-matcher.txt","w").write(b)
        sp=json.load(open(R+"/spines/planner-C.json"))["ledger"]; beat={e["i"]:e["beat"] for e in sp}[N]
        # one checker call per model; every candidate in one brief is not possible (one piece per brief), so list per-candidate pieces
        for n,m in ((1,"sonnet"),(2,"opus")):
            parts=[]
            for c in cs:
                parts.append(f"## Candidate {c['cid']}\nThe piece:\n```\n{numbered(L,10,N,c['line'])}\n```\nLine to check: line {N}: \"{c['line']}\"\n  Intended meaning: {beat}")
            tpl=open(S+"/agents/checker.md").read()
            head=tpl.split("## The piece")[0]
            b=head+"Several candidate versions of the same piece follow, each differing only in line %d. Check line %d of each candidate separately, using only the lines of that candidate.\n\n"%(N,N)+"\n\n".join(parts)+f"\n\n## Output\nWrite exactly one JSON object with the Write tool to `{R}/math/rb{N}/c{n}.json`, then reply only \"done\". One entry per candidate; `i` is the candidate id.\n```json\n{{\"checks\": [{{\"i\": \"c11\", \"planted\": 2, \"restated\": \"…\", \"understood\": true}}]}}\n```\n"
            open(f"{R}/raw/prompt-math-rb{N}-c{n}-{m}.txt","w").write(b)
    return out
