import json,sys,os
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
S="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math"
N=int(sys.argv[1]); cur=sys.argv[2]  # current chain path
weak=sys.argv[3]
ch=json.load(open(cur)); par=json.load(open(R+"/checks/parser-final.json"))
os.makedirs(f"{R}/math/rb{N}",exist_ok=True)
lines=ch["lines"]
numbered="\n".join(f"{l['i']}. {l['line']}" for l in lines)
cur_line=[l for l in lines if l["i"]==N][0]
words=sum(len(l["line"].split()) for l in lines)
base=open(S+"/agents/drafter.md").read()
rules=base.split("## Hard limits")[1].split("## Output")[0]
turns={1:"reframe, hidden cause, zoom",2:"cost, reverse, who-not-what"}
for k in (1,2):
    b=f"""You rewrite ONE line of a finished reel script. You are a scriptwriter, not an assistant: no preamble, no sign-off.

First, read these three files in full: `{S}/method.md`, `{S}/examples.md` and `{S}/formats.md`. Never reuse a phrase from the examples.

## The piece as it stands (all other lines are fixed; do not change them)
```
{numbered}
```
The piece is {words} words now; the whole reel must stay at or under 140 words, so your line may be at most {len(cur_line['line'].split())+10} words, and never more than 14.

## The line to rebuild: line {N}
Current text: "{cur_line['line']}"
What it must do (from the ledger, keep this job):
- It closes: {json.dumps(cur_line.get('closes'))}
- It opens: {json.dumps(cur_line.get('opens'))}
- Why it was flagged: {weak}
The line before it ({N-1 if N>1 else 'none'}) and the line after it ({N+1 if N<10 else 'none'}) stay exactly as written, so your line must still pay off the line before and set up the line after.

**Your lead turn types:** {turns[k]}. Lean on these where they fit.

## Hard limits (a script checks these){rules.replace("{WORD_BUDGET}","140").replace(" (a script checks these, and a draft that breaks them is thrown out)","")}

## What to write
Write **2 candidate versions** of line {N}. They must differ from each other and from the current text. Every candidate keeps the same true facts (no new facts that you cannot stand behind; this is a true story).

## Output
Write exactly one JSON object with the Write tool to `{R}/math/rb{N}/d{k}.json`, then reply only "done":
```json
{{"candidates": [{{"line": "…", "closes": [], "opens": {{"id": "Qx", "question": "…?"}}, "turn": "…", "obvious": ["…", "…", "…"]}}, {{…}}]}}
```
"""
    open(f"{R}/raw/prompt-math-rb{N}-d{k}.txt","w").write(b)
print(words)
