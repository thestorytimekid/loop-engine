import json, sys, shutil, os
for f in sys.argv[1:]:
    d = json.load(open(f))
    if "lines" in d: continue
    shutil.copy(f, os.path.join(os.path.dirname(os.path.dirname(f)), "raw", "orig-" + os.path.basename(f)))
    json.dump({"lines": [{"i": e.get("i", e.get("line")), **{k: v for k, v in e.items() if k not in ("line", "i")}} for e in d["entries"]]}, open(f, "w"), indent=1)
    print("normalised", f)
