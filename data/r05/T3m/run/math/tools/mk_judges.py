import json,sys,os,subprocess,itertools,copy
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
N=int(sys.argv[1]); cur=json.load(open(sys.argv[2])); ids=sys.argv[3:]   # ids: candidate ids, "inc" = incumbent
from cand import load_cands
os.makedirs(f"{R}/math/rb{N}/pieces",exist_ok=True)
cs={c["cid"]:c for c in load_cands(N)}
for pid in ids:
    ch=copy.deepcopy(cur)
    if pid!="inc":
        for l in ch["lines"]:
            if l["i"]==N:
                c=cs[pid]; l["line"]=c["line"]; l["closes"]=c.get("closes",[]); l["opens"]=c.get("opens",{}); l["turn"]=c.get("turn","")
    json.dump(ch,open(f"{R}/math/rb{N}/pieces/{pid}.json","w"),indent=1)
birds=["Heron","Kestrel","Wren","Plover","Swift","Lark","Finch","Rook","Teal","Egret","Osprey","Ibis"]
pairs=list(itertools.combinations(ids,2)); names=[[birds[2*k],birds[2*k+1]] for k in range(len(pairs))]
for model,order in (("sonnet","ab"),("opus","ba")):
    subprocess.run(["python3",f"{R}/math/tools/judge.py","chain",f"{R}/math/rb{N}/pieces","-",order,model,f"{R}/raw/prompt-math-rb{N}-judge-{model}.txt",f"{R}/math/rb{N}/verdicts-{model}.json",json.dumps(names)]+ids,check=True)
