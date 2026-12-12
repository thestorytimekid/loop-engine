"""Head to head: skill final vs plain-Claude baseline, 4 judges (sonnet/opus x both orders).

  python3 evals/h2h.py write  Tn   -> writes 4 judge briefs to evals/r03/Tn/h2h/
  python3 evals/h2h.py tally  Tn   -> checks every verdict and prints the result

Round 3 fix: judges picked "whichever came first" and mislabelled their evidence when pieces were called
A and B. Now each piece gets a neutral codename, the verdict must name the codename, and every piece of
evidence must quote the piece it is about. A verdict whose quotes don't match its own piece is thrown out.
"""
import json, os, sys, subprocess, re
mode, T = sys.argv[1], sys.argv[2]
RND = sys.argv[3] if len(sys.argv) > 3 else "r03"
B = os.path.abspath(os.path.join(os.path.dirname(__file__), RND, T))
E = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "core", "scripts", "engine.py"))
lines = lambda f: subprocess.run(["python3", E, "lines", f], capture_output=True, text=True).stdout
PIECES = {"SKILL": lines(f"{B}/run/final.json"), "BASE": lines(f"{B}/baseline.json")}
# r03 used Heron = SKILL for every judge. From r04 the name swaps by model, so no name always means the skill.
def plan(order, model="sonnet"):
    first, second = ("SKILL", "BASE") if order == "ab" else ("BASE", "SKILL")
    skill_name = "Heron" if (model == "sonnet" or RND == "r03") else "Kestrel"
    other = "Kestrel" if skill_name == "Heron" else "Heron"
    nm = {"SKILL": skill_name, "BASE": other}
    return [(nm[first], first), (nm[second], second)]


if mode == "write":
    fmt = json.load(open(f"{B}/brief.json"))["format"]
    what = "reel scripts (spoken to camera)" if fmt == "reel" else "written social posts"
    crit = ("Which piece keeps a viewer or reader moving to the end? At every line, does it pay off what they were "
            "holding with an answer they didn't see coming, and leave them with a sharper, higher-stakes question? "
            "Does each answer make sense the moment it lands? Does the ending land?"
            + (" Would it work spoken aloud in under a minute?" if fmt == "reel" else ""))
    os.makedirs(f"{B}/h2h", exist_ok=True)
    for m in ["sonnet", "opus"]:
        for order in ["ab", "ba"]:
            (n1, p1), (n2, p2) = plan(order, m)
            p = f"""You are a judge. Compare two {what} on one criterion. Who wrote them doesn't matter. Being shown first or second means nothing.

Criterion: {crit}

## Piece "{n1}"
```
{PIECES[p1]}```

## Piece "{n2}"
```
{PIECES[p2]}```

Steps:
1. Two pieces of evidence about {n1}. Each starts with an exact quote of at least 4 words copied from {n1}, then says what it does or fails to do.
2. The same for {n2}, quoting {n2}.
3. Only then the verdict: "{n1}", "{n2}" or "tie".

Write exactly one JSON object with the Write tool to `{B}/h2h/v-{m}-{order}.json`:
{{"judge":"{m}","order":"{order}","evidence":{{"{n1}":[{{"quote":"...","note":"..."}},{{"quote":"...","note":"..."}}],"{n2}":[{{"quote":"...","note":"..."}},{{"quote":"...","note":"..."}}]}},"winner":"{n1}|{n2}|tie","margin":"slight|clear|decisive"}}
Then reply with your verdict in one line."""
            open(f"{B}/h2h/prompt-{m}-{order}.txt", "w").write(p)
    print("ok", T, "skill words:", len(PIECES["SKILL"].split()), "baseline words:", len(PIECES["BASE"].split()))

elif mode == "tally":
    norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'")).split()
    score, rows = {"SKILL": 0.0, "BASE": 0.0}, []
    for m in ["sonnet", "opus"]:
        for order in ["ab", "ba"]:
            f = f"{B}/h2h/v-{m}-{order}.json"
            if not os.path.exists(f):
                rows.append(f"{m}-{order}: missing"); continue
            v = json.load(open(f)); names = dict(plan(order, m))
            bad = []
            for n, piece in names.items():
                body = " ".join(norm(PIECES[piece]))
                for ev in v.get("evidence", {}).get(n, []):
                    q = " ".join(norm(ev.get("quote", "")))
                    if len(q.split()) < 4 or q not in body:
                        bad.append(f"{n}: '{ev.get('quote','')[:40]}'")
            w = v.get("winner")
            if bad:
                rows.append(f"{m}-{order}: THROWN OUT (quotes don't match their piece: {'; '.join(bad)})"); continue
            if w == "tie":
                score["SKILL"] += .5; score["BASE"] += .5; rows.append(f"{m}-{order}: tie")
            elif w in names:
                score[names[w]] += 1; rows.append(f"{m}-{order}: {names[w]} ({v.get('margin')})")
            else:
                rows.append(f"{m}-{order}: bad winner field {w!r}")
    print("\n".join(rows))
    valid = sum(1 for r in rows if "THROWN" not in r and "missing" not in r and "bad" not in r)
    res = "SKILL wins" if score["SKILL"] >= 3 else ("BASE wins" if score["BASE"] >= 3 else "tie / not enough valid verdicts")
    print(f"{T}: skill {score['SKILL']} vs base {score['BASE']} from {valid} valid verdicts -> {res}")
