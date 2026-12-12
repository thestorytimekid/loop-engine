import json,sys,subprocess,os
R="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r05/T3m/run"
M="/Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine-math/scripts/measure.py"
N=int(sys.argv[1]); parser=sys.argv[2]; opens=sys.argv[3] if sys.argv[3]!="-" else None
base=f"{R}/math"; d=f"{base}/rb{N}"
par=json.load(open(parser)); closes=[q for l in par["lines"] if l["i"]==N for q in l["closes"]]
cids=sorted({k.split("|")[0] for k in []} )
cs=[]
for k in (1,2):
    for j in range(2): cs.append(f"c{k}{j+1}")
enum=json.load(open(f"{base}/enum.json"))
try: cen={q["id"]:q["options"] for q in json.load(open(d+"/enum.json"))["questions"]}
except Exception: cen={}
res={}
for c in cs+["inc"]:
    os.makedirs(d+"/v",exist_ok=True)
    fs=[]
    for n in (1,2,3):
        fc=json.load(open(f"{base}/f{n}.json"))["forecasts"]
        if c!="inc" and opens:
            new=[x for x in json.load(open(f"{d}/f{n}.json"))["forecasts"] if x["id"]==c][0]
            fc=[x for x in fc if x["id"]!=opens]+[{"id":opens,"points":new["points"]}]
        p=f"{d}/v/f{n}-{c}.json"; json.dump({"forecasts":fc},open(p,"w")); fs.append(p)
    ms=json.load(open(f"{base}/matches.json"))["matches"]
    if c!="inc" and closes:
        nm={x["id"]:x for x in json.load(open(d+"/matches.json"))["matches"]}
        ms=[x for x in ms if x["id"] not in closes]+[{"id":q,"match":nm[f"{c}|{q}"]["match"]} for q in closes]
    mp=f"{d}/v/m-{c}.json"; json.dump({"matches":ms},open(mp,"w"))
    cks=[]
    for n in (1,2):
        ck=json.load(open(f"{base}/c{n}.json"))["checks"]
        if c!="inc" and closes:
            ck=[x for x in ck if x["i"]!=N]+[dict(x,i=N) for x in json.load(open(f"{d}/c{n}.json"))["checks"] if x["i"]==c]
        p=f"{d}/v/c{n}-{c}.json"; json.dump({"checks":ck},open(p,"w")); cks.append(p)
    en=dict(enum)
    out=f"{d}/v/rep-{c}.json"
    cmd=["python3",M,"--parser",parser,"--enum",f"{base}/enum.json","--forecasts"]+fs+["--matches",mp,"--checks"]+cks+["--stakes",f"{base}/stakes.json","--out",out]
    subprocess.run(cmd,check=True,capture_output=True)
    r=json.load(open(out)); row=[x for x in r["lines"] if x["i"]==N][0]
    res[c]=dict(row,mean=r["summary"]["mean_L"])
    print(c,{k:row[k] for k in ("S","C","P","G","T","L","gates_failed")},"mean",r["summary"]["mean_L"])
json.dump(res,open(d+"/scores.json","w"),indent=1)
