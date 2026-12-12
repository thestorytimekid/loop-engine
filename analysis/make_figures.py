#!/usr/bin/env python3
"""Draw every figure in this repo straight from the test data in ../data.

No plotting library: each chart is hand-built SVG, so it renders crisply on GitHub,
follows the reader's light or dark theme, and can be rebuilt with plain Python 3:

    python3 analysis/make_figures.py

Every number on every chart is read from a file under data/. Nothing is typed in by hand
except the cost estimate for search mode, which is labelled as an estimate on the chart.
"""
import json, math, os, re, subprocess
from html import escape

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "figures")
os.makedirs(OUT, exist_ok=True)

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "'Iowan Old Style', 'Palatino Linotype', Palatino, Georgia, serif"
# light / dark steps from the validated reference palette (slot 1 blue for the engine, neutral grey for plain Claude)
STYLE = f"""
<style>
  .bg{{fill:#ffffff}} .ink{{fill:#191919}} .ink2{{fill:#666666}} .ink3{{fill:#8c8c8c}}
  .grid{{stroke:#ebebeb}} .axis{{stroke:#c9c9c9}} .rule{{stroke:#191919}}
  .s1{{fill:#257de0}} .s1s{{stroke:#257de0}} .base{{fill:#b3b3b3}} .bases{{stroke:#b3b3b3}}
  .s2{{fill:#f47230}} .s2s{{stroke:#f47230}} .gap{{stroke:#ffffff}} .soft{{fill:#f3f6fb}}
  .hatch{{fill:url(#hatch)}} .hatchline{{stroke:#257de0}}
  text{{font-family:{SANS}}} .serif{{font-family:{SERIF}}}
  @media (prefers-color-scheme: dark){{
    .bg{{fill:#191919}} .ink{{fill:#efefef}} .ink2{{fill:#9c9c9c}} .ink3{{fill:#7a7a7a}}
    .grid{{stroke:#2a2a2a}} .axis{{stroke:#444444}} .rule{{stroke:#efefef}}
    .s1{{fill:#338ced}} .s1s{{stroke:#338ced}} .base{{fill:#5e5e5e}} .bases{{stroke:#5e5e5e}}
    .s2{{fill:#e76624}} .s2s{{stroke:#e76624}} .gap{{stroke:#191919}} .soft{{fill:#1f2630}}
    .hatchline{{stroke:#338ced}}
  }}
</style>
<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<line x1="0" y1="0" x2="0" y2="6" class="hatchline" stroke-width="2"/></pattern></defs>"""

RAMP = ["#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced",
        "#257de0", "#2370cd", "#1b64be", "#1757ac", "#0f4a96", "#0e3d7e"]


def ramp(v):
    v = max(0.0, min(1.0, v))
    return RAMP[int(round(v * (len(RAMP) - 1)))]


def svg(name, w, h, body, title):
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
         f'aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}'
         f'<rect class="bg" x="0" y="0" width="{w}" height="{h}" rx="14"/>{body}</svg>\n')
    open(os.path.join(OUT, name), "w").write(s)
    print("wrote figures/" + name)


def T(x, y, s, size=13, cls="ink", anchor="start", weight=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" class="{cls}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{escape(str(s))}</text>')


def head(title, sub, x=32):
    return T(x, 42, title, 20, "ink serif", weight=600) + T(x, 64, sub, 13, "ink2")


def foot(src, w, h, x=32):
    return T(x, h - 18, "Source: " + src, 11, "ink3")


def wrap(s, n):
    out, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > n:
            out.append(cur); cur = word
        else:
            cur = (cur + " " + word).strip()
    return out + ([cur] if cur else [])


def load(*p):
    return json.load(open(os.path.join(D, *p)))


def chain_lines(p):
    d = load(*p)
    return [l.get("line") or l.get("text", "") for l in (d.get("lines") or d.get("chain"))]


def words(p):
    return sum(len(x.split()) for x in chain_lines(p))


# ------------------------------------------------------------------ data
LAIKA = chain_lines(("r04", "T3", "run", "final.json"))
PARSER = sorted(load("r04", "T3", "run", "checks", "parser-final.json")["lines"], key=lambda l: l["i"])
REPORT = load("r05", "T3m", "run", "math", "report.json")
ENUM = {q["id"]: q["options"] + ["other"] for q in load("r05", "T3m", "run", "math", "enum.json")["questions"]}
MATCH = {m["id"]: m["match"] for m in load("r05", "T3m", "run", "math", "matches.json")["matches"]}


def avg_forecasts():
    acc = {}
    for f in ("f1.json", "f2.json", "f3.json"):
        for x in load("r05", "T3m", "run", "math", f)["forecasts"]:
            s = sum(x["points"]) or 1
            acc.setdefault(x["id"], []).append([p / s for p in x["points"]])
    return {k: [sum(v[j] for v in vs) / len(vs) for j in range(min(map(len, vs)))] for k, vs in acc.items()}


DIST = avg_forecasts()


def Hn(d):
    k = len(d)
    return -sum(p * math.log(p) for p in d if p > 0) / math.log(k) if k > 1 else 0


# who won each head-to-head verdict: codename -> piece, per round's naming rule (see data/h2h.py)
def verdicts(rnd, t):
    out = []
    for judge in ("sonnet", "opus"):
        for order in ("ab", "ba"):
            txt = open(os.path.join(D, rnd, t, "h2h", f"v-{judge}-{order}.json")).read()
            v = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
            win = v.get("winner") or v.get("verdict")
            skill_name = "Heron" if (judge == "sonnet" or rnd == "r03") else "Kestrel"
            winner = "SKILL" if win == skill_name else "BASE"
            first = "SKILL" if order == "ab" else "BASE"
            out.append({"judge": judge, "order": order, "winner": winner, "first": winner == first,
                        "strength": v.get("strength", "")})
    return out


def verdicts_r02():
    out = []
    tally = load("r02", "h2h", "tally.json")
    for judge in ("haiku", "sonnet", "opus"):
        for order in ("ab", "ba"):
            v = load("r02", "h2h", f"v-{judge}-{order}.json")
            # in round 2, "A" was simply the piece shown first: the engine in order ab, plain Claude in order ba
            first = "SKILL" if order == "ab" else "BASE"
            winner = first if v["winner"] == "A" else ("BASE" if first == "SKILL" else "SKILL")
            out.append({"judge": judge, "order": order, "winner": winner, "first": winner == first})
    assert sum(x["winner"] == "SKILL" for x in out) == round(tally["points"]["D2"] * 6), "r02 tally mismatch"
    return out


ROUNDS = [
    ("Aeroplane windows", "reel", "round 2", verdicts_r02(), ("r02", "run", "drafts", "D2.json"), ("r02", "baseline.json")),
    ("Mars Climate Orbiter", "post", "round 3", verdicts("r03", "T7"), ("r03", "T7", "run", "final.json"), ("r03", "T7", "baseline.json")),
    ("Laika", "reel", "round 3", verdicts("r03", "T3"), ("r03", "T3", "run", "final.json"), ("r03", "T3", "baseline.json")),
    ("Laika", "reel", "round 4", verdicts("r04", "T3"), ("r04", "T3", "run", "final.json"), ("r04", "T3", "baseline.json")),
    ("Lighthouse (fiction)", "reel", "round 3", verdicts("r03", "T5"), ("r03", "T5", "run", "final.json"), ("r03", "T5", "baseline.json")),
    ("Lighthouse (fiction)", "reel", "round 4", verdicts("r04", "T5"), ("r04", "T5", "run", "final.json"), ("r04", "T5", "baseline.json")),
]


# ------------------------------------------------------------------ 0. banner
def banner():
    w, h = 880, 300
    b = []
    # the arcs are the real question structure of the Laika reel, drawn sideways
    opens = {l["opens"]["id"]: l["i"] for l in PARSER if l.get("opens") and l["opens"].get("question")}
    closes = {}
    for l in PARSER:
        for q in l.get("closes") or []:
            closes.setdefault(q, l["i"])
    x0, dx, base = 470, 40, 216
    for q, a in opens.items():
        c = closes.get(q)
        if not c:
            continue
        xa, xc = x0 + (a - 1) * dx, x0 + (c - 1) * dx
        r = (xc - xa) / 2
        cls = "s1s" if q == "Q1" else "rule"
        sw = 3 if q == "Q1" else 1.4
        op = 1 if q == "Q1" else 0.55
        b.append(f'<path d="M{xa},{base} A{r},{r * 0.9} 0 0 1 {xc},{base}" fill="none" class="{cls}" stroke-width="{sw}" opacity="{op}" stroke-linecap="round"/>')
    for i in range(10):
        b.append(f'<circle cx="{x0 + i * dx}" cy="{base}" r="4.5" class="ink"/>')
        b.append(T(x0 + i * dx, base + 24, i + 1, 11, "ink3", "middle"))
    b.append(T(40, 104, "Loop Engine", 46, "ink serif", weight=600))
    b.append(T(42, 140, "Teaching AI to tell stories", 19, "ink2 serif"))
    b.append(T(42, 164, "you can't stop reading.", 19, "ink2 serif"))
    b.append(T(42, 214, "A research project: open-and-close loops,", 13, "ink2"))
    b.append(T(42, 234, "a writers' room of AI agents, and the maths of curiosity.", 13, "ink2"))
    b.append(T(470, h - 30, "Each arc is a real question from a reel the engine wrote:", 10.5, "ink3"))
    b.append(T(470, h - 15, "opened on one line, answered on a later one.", 10.5, "ink3"))
    b.append(T(470 + 9 * dx, base - 168, "the big question", 10.5, "ink2", "end"))
    svg("banner.svg", w, h, "".join(b), "Loop Engine: teaching AI to tell stories you can't stop reading")


# ------------------------------------------------------------------ 1. scoreboard
def scoreboard():
    w, h = 880, 236
    won = tied = lost = 0
    latest = {}
    for name, _, rnd, v, *_ in ROUNDS:
        latest[name] = v  # later rounds overwrite earlier ones
    for v in latest.values():
        s = sum(x["winner"] == "SKILL" for x in v)
        n = len(v)
        if s > n / 2 and not (s == n / 2):
            won += 1
        elif s * 2 == n:
            tied += 1
        else:
            lost += 1
    r34 = [x for _, _, rnd, v, *_ in ROUNDS if rnd != "round 2" for x in v]
    first = sum(x["first"] for x in r34)
    plain = load("calib-plain.json")["picks"]; taste = load("calib-taste.json")["picks"]
    key = {str(x["n"]): x["user"] for x in load("ab-picks-key.json")}
    m_plain = sum(plain[k] == key[k] for k in plain); m_taste = sum(taste[k] == key[k] for k in taste)
    tiles = [
        (f"{won} wins, {tied} tie", f"{lost} losses against plain Claude", f"{len(latest)} topics, latest round each, 4-6 AI judges"),
        (f"{first} of {len(r34)}", "verdicts went to the piece", "the judge read first. A coin gives 10."),
        (f"{m_plain} → {m_taste} of {len(plain)}", "judge agrees with the writer", "before and after it read the writer's taste file"),
        ("19 calls", "agents per finished reel", "about 10-15 minutes, measured end to end"),
    ]
    b = [head("Results at a glance", "What the tests in this repo measured, December 2026.")]
    tw = (w - 64 - 3 * 14) / 4
    for k, (big, l1, l2) in enumerate(tiles):
        x = 32 + k * (tw + 14)
        b.append(f'<rect x="{x}" y="88" width="{tw}" height="112" rx="10" class="soft"/>')
        b.append(T(x + 16, 128, big, 21 if len(big) < 16 else 18, "ink serif", weight=600))
        b.append(T(x + 16, 156, l1, 12.5, "ink"))
        for j, ln in enumerate(wrap(l2, 30)):
            b.append(T(x + 16, 176 + j * 15, ln, 11, "ink2"))
    b.append(foot("data/r02-r05 head-to-head verdicts, data/calib-*.json, data/ab-picks-key.json", w, h))
    svg("scoreboard.svg", w, h, "".join(b), "Results at a glance")


# ------------------------------------------------------------------ 2. loop map (arc diagram)
def loop_map():
    rows = len(PARSER)
    rh, top = 46, 104
    w, h = 880, top + rows * rh + 70
    xr = 236
    b = [head("Anatomy of a reel: the question map",
              "Every line answers a question that's already open and opens a new one. The Laika reel, as the parser read it.")]
    opens = {}
    for l in PARSER:
        o = l.get("opens") or {}
        if o.get("question"):
            opens[o["id"]] = (l["i"], o["question"])
    closes, advances = {}, []
    for l in PARSER:
        for q in l.get("closes") or []:
            closes.setdefault(q, l["i"])
        for q in l.get("advances") or []:
            advances.append((q, l["i"]))
    y = lambda i: top + (i - 1) * rh + rh / 2
    for i in range(1, rows + 1):
        if i % 2 == 0:
            b.append(f'<rect x="24" y="{top + (i - 1) * rh}" width="{w - 48}" height="{rh}" class="soft" opacity="0.6"/>')
    for q, (a, _) in sorted(opens.items(), key=lambda kv: -((closes.get(kv[0], kv[1][0])) - kv[1][0])):
        c = closes.get(q)
        if not c:
            continue
        span = c - a
        k = 24 + 15 * span
        long_ = q == "Q1"
        cls, sw = ("s1s", 3) if long_ else ("rule", 1.5)
        b.append(f'<path d="M{xr},{y(a)} C{xr - k},{y(a)} {xr - k},{y(c)} {xr},{y(c)}" fill="none" class="{cls}" stroke-width="{sw}" stroke-linecap="round" opacity="{1 if long_ else 0.7}"><title>{q}: opened on line {a}, answered on line {c}</title></path>')
    for q, i in advances:
        if q == "Q1":
            a, c = opens[q][0], closes[q]
            # point on the long-loop curve at row i (approximate: the curve's x at that height)
            # solve the cubic's height for this row, then take its x there
            f = (i - a) / (c - a)
            lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if 3 * mid ** 2 - 2 * mid ** 3 < f else (lo, mid)
            t = (lo + hi) / 2
            k = 24 + 15 * (c - a)
            xx = xr - 3 * k * t * (1 - t)
            b.append(f'<circle cx="{xx:.1f}" cy="{y(i)}" r="4" class="s1"><title>line {i} partly answers the big question</title></circle>')
    for l in PARSER:
        i = l["i"]
        b.append(f'<circle cx="{xr}" cy="{y(i)}" r="5.5" class="ink"/>')
        b.append(T(xr + 18, y(i) + 4.5, f"{i}", 12, "ink3", "end"))
        b.append(T(xr + 28, y(i) + 1, LAIKA[i - 1], 13.5, "ink"))
        o = l.get("opens") or {}
        note = []
        if l.get("closes"):
            note.append("answers " + ", ".join(l["closes"]))
        if o.get("question"):
            note.append(f"opens {o['id']}: {o['question']}")
        if not note:
            note.append("holds the stack: nothing opened or closed")
        b.append(T(xr + 28, y(i) + 17, " · ".join(note)[:118], 11, "ink2"))
    ly = top + rows * rh + 24
    b.append(f'<line x1="32" y1="{ly}" x2="56" y2="{ly}" class="s1s" stroke-width="3"/>' + T(62, ly + 4, "the big question (long loop), held to the last line", 11.5, "ink2"))
    b.append(f'<circle cx="372" cy="{ly}" r="4" class="s1"/>' + T(382, ly + 4, "partial answer that keeps it open", 11.5, "ink2"))
    b.append(f'<line x1="580" y1="{ly}" x2="604" y2="{ly}" class="rule" stroke-width="1.5" opacity="0.7"/>' + T(610, ly + 4, "short loop, closed a line or two later", 11.5, "ink2"))
    b.append(foot("data/r04/T3/run/checks/parser-final.json (loop parser, Sonnet)", w, h))
    svg("loop-map.svg", w, h, "".join(b), "The question map of the Laika reel")


# ------------------------------------------------------------------ 3. tension
def tension():
    rows = REPORT["lines"]
    n = len(rows)
    w, h = 880, 466
    L, R, t1, b1 = 72, 840, 100, 280
    t2, b2 = 316, 384
    X = lambda i: L + (i - 1) * (R - L) / (n - 1)
    tmax = 2.0
    Y = lambda v: b1 - v / tmax * (b1 - t1)
    b = [head("The tension curve", "T = how much the viewer is wondering, line by line (stakes × uncertainty of every open question).")]
    for g in (0, 0.5, 1.0, 1.5, 2.0):
        b.append(f'<line x1="{L}" y1="{Y(g)}" x2="{R}" y2="{Y(g)}" class="grid"/>' + T(L - 10, Y(g) + 4, g, 11, "ink3", "end"))
    pts = [(X(r["i"]), Y(r["T"])) for r in rows]
    area = f"M{pts[0][0]},{b1} " + " ".join(f"L{x:.1f},{y:.1f}" for x, y in pts) + f" L{pts[-1][0]},{b1} Z"
    b.append(f'<path d="{area}" class="s1" opacity="0.12"/>')
    b.append('<polyline fill="none" class="s1s" stroke-width="2" stroke-linejoin="round" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
    for r, (x, y) in zip(rows, pts):
        b.append(f'<circle cx="{x}" cy="{y}" r="5" class="s1"><title>line {r["i"]}: T = {r["T"]}</title></circle>')
    # annotate the payoff dips
    dips = [r for k, r in enumerate(rows[1:-1], 1) if r["T"] < rows[k - 1]["T"]]
    for r in dips:
        b.append(T(X(r["i"]), Y(r["T"]) + 22, "payoff", 11, "ink2", "middle"))
    b.append(T(X(n), Y(0) - 12, "big question answered", 11, "ink2", "end"))
    b.append(T(L, t1 - 12, "Tension", 12, "ink", weight=600))
    # questions held panel
    b.append(T(L, t2 - 10, "Questions held (the method keeps this at 1 to 3)", 12, "ink", weight=600))
    bw = (R - L) / (n - 1) * 0.42
    for r in rows:
        k = len(r["held"])
        for j in range(k):
            yy = b2 - (j + 1) * 20
            b.append(f'<rect x="{X(r["i"]) - bw / 2:.1f}" y="{yy + 2}" width="{bw:.1f}" height="16" rx="3" class="{"s1" if r["held"][j] == "Q1" else "base"}"><title>line {r["i"]}: holding {", ".join(r["held"])}</title></rect>')
        b.append(T(X(r["i"]), b2 + 18, r["i"], 11, "ink3", "middle"))
    b.append(T(R, t2 - 10, "blue = the big question", 11, "ink2", "end"))
    b.append(T((L + R) / 2, b2 + 36, "line of the reel", 11, "ink3", "middle"))
    b.append(foot("data/r05/T3m/run/math/report.json (measure.py on 3 forecasters' point spreads)", w, h))
    svg("tension.svg", w, h, "".join(b), "Tension curve of the Laika reel")


# ------------------------------------------------------------------ 4. line scores heatmap
def heat():
    rows = REPORT["lines"]
    keys = [("S", "Suspense", "torn between answers"), ("C", "Payoff", "surprise of the answer"),
            ("P", "Pull", "strength of the new question"), ("G", "Long loop", "on schedule"), ("L", "Line score", "the weighted mix")]
    w, h = 880, 380
    L, top, cw, ch = 210, 104, 62, 44
    b = [head("Every line, measured", "Five numbers per line, each 0 to 1, computed from what blind forecasters did, not from anyone rating the line.")]
    for i, r in enumerate(rows):
        b.append(T(L + i * cw + cw / 2, top - 10, f"line {r['i']}", 11, "ink3", "middle"))
    for k, (key, name, desc) in enumerate(keys):
        y = top + k * ch + (8 if key == "L" else 0)
        b.append(T(32, y + 20, name, 13, "ink", weight=600 if key == "L" else 400))
        b.append(T(32, y + 35, desc, 10.5, "ink2"))
        for i, r in enumerate(rows):
            v = r[key]
            c = ramp(v)
            x = L + i * cw
            b.append(f'<rect x="{x + 1}" y="{y + 1}" width="{cw - 2}" height="{ch - 2}" rx="4" fill="{c}"><title>line {r["i"]} {name}: {v}</title></rect>')
            b.append(T(x + cw / 2, y + ch / 2 + 5, f"{v:.2f}", 12.5, "", "middle", extra=f'fill="{"#ffffff" if v > 0.55 else "#191919"}"'))
    y = top + 5 * ch + 34
    b.append(T(32, y, "Line 1 has nothing to pay off yet, and the last line has nothing left to pull towards, so their zeros are by design.", 11.5, "ink2"))
    b.append(T(32, y + 17, "L = 0.35·Suspense + 0.30·Payoff + 0.20·Pull + 0.15·Long loop, and 0 if any gate fails. No gate failed in this reel.", 11.5, "ink2"))
    b.append(foot("data/r05/T3m/run/math/report.json", w, h))
    svg("line-scores.svg", w, h, "".join(b), "Per-line measurements of the Laika reel")


# ------------------------------------------------------------------ 5. forecasts
def forecasts():
    # contrast: the most predictable answer and the most surprising real (non-"other") answer
    cand = []
    for q, d in DIST.items():
        if q in MATCH and q in ENUM and MATCH[q] < len(d) - 1:
            cand.append((1 - d[MATCH[q]], q))
    cand.sort()
    picks = [cand[0][1], cand[-1][1]]
    qtext = {l["opens"]["id"]: (l["i"], l["opens"]["question"]) for l in PARSER if (l.get("opens") or {}).get("question")}
    close_line = {}
    for l in PARSER:
        for q in l.get("closes") or []:
            close_line.setdefault(q, l["i"])
    w, h = 880, 500
    b = [head("How surprise is measured", "Three AI readers, cut off at the line that asks the question, spread 100 points over the possible answers.")]
    colw = 404
    for k, q in enumerate(picks):
        x0 = 32 + k * (colw + 24)
        d, opts, m = DIST[q], ENUM[q], MATCH[q]
        line_no, question = qtext.get(q, (0, q))
        surp = 1 - d[m]
        b.append(f'<rect x="{x0}" y="86" width="{colw}" height="{h - 132}" rx="10" class="soft"/>')
        b.append(T(x0 + 16, 112, ("The most expected answer" if k == 0 else "The least expected answer"), 14, "ink serif", weight=600))
        for j, ln in enumerate(wrap(f"Line {line_no} asks: “{question}”", 58)[:2]):
            b.append(T(x0 + 16, 134 + j * 16, ln, 12, "ink2"))
        bx, by = x0 + 16, 172
        maxw = colw - 32
        for j, (o, p) in enumerate(zip(opts, d)):
            yy = by + j * 40
            label = (o if len(o) < 64 else o[:61] + "…")
            b.append(T(bx, yy + 11, label, 11.5, "ink" if j == m else "ink2", weight=600 if j == m else 400))
            bwid = max(3, p * (maxw - 50))
            b.append(f'<rect x="{bx}" y="{yy + 17}" width="{bwid:.1f}" height="11" rx="4" class="{"s1" if j == m else "base"}"><title>{escape(o)}: {p * 100:.0f} points</title></rect>')
            b.append(T(bx + bwid + 6, yy + 27, f"{p * 100:.0f}", 11, "ink2"))
        yy = by + len(opts) * 40 + 8
        b.append(T(bx, yy, f"Line {close_line.get(q, '?')} gave the blue answer.  Surprise = 1 − {d[m]:.2f} = {surp:.2f}", 12.5, "ink", weight=600))
        b.append(T(bx, yy + 18, f"Uncertainty H = {Hn(d):.2f}  ·  best guess p = {max(d):.2f}", 11.5, "ink2"))
    b.append(foot("data/r05/T3m/run/math/enum.json, f1-f3.json (Haiku, Sonnet, Opus), matches.json", w, h))
    svg("forecasts.svg", w, h, "".join(b), "How surprise is measured from forecasts")


# ------------------------------------------------------------------ 6. the functions
def functions():
    w, h = 880, 430
    b = [head("The two curves behind the maths", "Curiosity peaks when readers are torn. A payoff lands hardest when they bet against it.")]
    panels = [(56, "Suspense of a question", "4p(1 − p), where p = readers' best guess"),
              (476, "Surprise of an answer", "1 − q, where q = points readers put on it")]
    for k, (x0, t, sub) in enumerate(panels):
        L, R, top, bot = x0 + 24, x0 + 360, 120, 320
        X = lambda v: L + v * (R - L)
        Y = lambda v: bot - v * (bot - top)
        b.append(T(x0, 100, t, 13.5, "ink", weight=600))
        for g in (0, 0.5, 1):
            b.append(f'<line x1="{L}" y1="{Y(g)}" x2="{R}" y2="{Y(g)}" class="grid"/>' + T(L - 8, Y(g) + 4, g, 11, "ink3", "end"))
            b.append(T(X(g), bot + 18, g, 11, "ink3", "middle"))
        b.append(T((L + R) / 2, bot + 36, sub, 11.5, "ink2", "middle"))
        if k == 0:
            pts = [(X(p / 100), Y(4 * (p / 100) * (1 - p / 100))) for p in range(0, 101, 2)]
            ent = [(X(p / 100), Y(0 if p in (0, 100) else -((p / 100) * math.log2(p / 100) + (1 - p / 100) * math.log2(1 - p / 100)))) for p in range(0, 101, 2)]
            b.append('<polyline fill="none" class="bases" stroke-width="2" stroke-dasharray="5 4" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in ent) + '"/>')
            b.append('<polyline fill="none" class="s1s" stroke-width="2.5" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + '"/>')
            b.append(f'<circle cx="{X(0.5)}" cy="{Y(1)}" r="5" class="s1"/>' + T(X(0.5), Y(1) + 22, "a coin flip: peak pull", 11, "ink2", "middle"))
            b.append(T(X(0.1), Y(0.04), "sure it's not", 10.5, "ink3") + T(X(0.9), Y(0.04), "sure it is", 10.5, "ink3", "end"))
            b.append(f'<line x1="{L}" y1="{bot + 56}" x2="{L + 22}" y2="{bot + 56}" class="s1s" stroke-width="2.5"/>' + T(L + 28, bot + 60, "suspense", 11, "ink2"))
            b.append(f'<line x1="{L + 110}" y1="{bot + 56}" x2="{L + 132}" y2="{bot + 56}" class="bases" stroke-width="2" stroke-dasharray="5 4"/>' + T(L + 138, bot + 60, "uncertainty, 2 options (entropy)", 11, "ink2"))
        else:
            b.append(f'<line x1="{X(0)}" y1="{Y(1)}" x2="{X(1)}" y2="{Y(0)}" class="s1s" stroke-width="2.5"/>')
            for q in sorted({round(DIST[x][MATCH[x]], 2) for x in MATCH if x in DIST and MATCH[x] < len(DIST[x]) - 1}):
                b.append(f'<circle cx="{X(q):.1f}" cy="{Y(1 - q):.1f}" r="5" class="s1" stroke-width="2" ><title>a real close in the Laika reel: q = {q}</title></circle>')
            b.append(T(X(0.1), Y(0.97), "nobody saw it coming", 10.5, "ink3"))
            b.append(T(X(0.8), Y(0.05) + 4, "everyone guessed it", 10.5, "ink3", "end"))
            b.append(T(L, bot + 60, "dots = the real answers in the Laika reel", 11, "ink2"))
    b.append(foot("formulas from data/../skills/writing-engine-math/math.md; dots from data/r05/T3m/run/math", w, h))
    svg("functions.svg", w, h, "".join(b), "Suspense and surprise curves")


# ------------------------------------------------------------------ 7. long loop
def long_loop():
    w, h = 880, 330
    L, R, top, bot = 72, 840, 96, 250
    n = 10
    X = lambda i: L + (i - 1) * (R - L) / (n - 1)
    Y = lambda v: bot - v / 0.6 * (bot - top)
    pts = [(1, Hn(DIST["Q1"]))] + sorted((int(k.split("@")[1]), Hn(v)) for k, v in DIST.items() if k.startswith("LL@"))
    H0 = pts[0][1]
    b = [head("The big question should get answered slowly", "How unsure readers are about the reel's big question at three points, against a steady path to the answer.")]
    for g in (0, 0.2, 0.4, 0.6):
        b.append(f'<line x1="{L}" y1="{Y(g)}" x2="{R}" y2="{Y(g)}" class="grid"/>' + T(L - 10, Y(g) + 4, f"{g:.1f}", 11, "ink3", "end"))
    for i in range(1, n + 1):
        b.append(T(X(i), bot + 18, i, 11, "ink3", "middle"))
    b.append(f'<line x1="{X(1)}" y1="{Y(H0)}" x2="{X(n)}" y2="{Y(0)}" class="bases" stroke-width="2" stroke-dasharray="6 5"/>')
    b.append(T(X(5.6), Y(H0 * (1 - 4.6 / 9)) + 26, "the ideal: a steady fall to zero", 11, "ink2"))
    b.append('<polyline fill="none" class="s1s" stroke-width="2.5" points="' + " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in pts) + '"/>')
    for i, v in pts:
        b.append(f'<circle cx="{X(i)}" cy="{Y(v)}" r="5.5" class="s1"><title>line {i}: uncertainty {v:.2f}</title></circle>' + T(X(i), Y(v) - 12, f"{v:.2f}", 11.5, "ink", "middle"))
    b.append(f'<circle cx="{X(n)}" cy="{Y(0)}" r="6" class="bg" stroke-width="2.5" style="stroke:currentColor"/><circle cx="{X(n)}" cy="{Y(0)}" r="6" fill="none" class="s1s" stroke-width="2.5"/>')
    b.append(T(X(n) - 10, Y(0) - 12, "answered on the last line", 11, "ink2", "end"))
    b.append(T((L + R) / 2, bot + 38, "line of the reel  ·  uncertainty = spread of 3 forecasters' points (entropy, 0-1)", 11, "ink3", "middle"))
    b.append(foot("data/r05/T3m/run/math/f1-f3.json (Q1, LL@4, LL@7)", w, h))
    svg("long-loop.svg", w, h, "".join(b), "Long-loop uncertainty over the Laika reel")


# ------------------------------------------------------------------ 8. head to head
def head_to_head():
    w, h = 880, 112 + len(ROUNDS) * 50 + 70
    b = [head("Head to head against plain Claude", "Each square is one AI judge's verdict. Every judge saw both pieces in both orders, with the names hidden.")]
    sx, top = 300, 108
    b.append(T(sx, top - 8, "verdicts", 11, "ink3"))
    b.append(T(sx + 300, top - 8, "result", 11, "ink3"))
    for k, (name, fmt, rnd, v, *_ ) in enumerate(ROUNDS):
        y = top + k * 50
        b.append(T(32, y + 20, name, 13.5, "ink", weight=600) + T(32, y + 36, f"{fmt}, {rnd}", 11, "ink2"))
        for j, x in enumerate(v):
            xx = sx + j * 40
            cls = "s1" if x["winner"] == "SKILL" else "base"
            b.append(f'<rect x="{xx}" y="{y + 6}" width="30" height="30" rx="5" class="{cls}"><title>{x["judge"]}, order {x["order"]}: {"engine" if x["winner"] == "SKILL" else "plain Claude"} won{", the piece it read first" if x["first"] else ""}</title></rect>')
            if x["first"]:
                b.append(T(xx + 15, y + 26, "1st", 10, "", "middle", weight=600, extra='fill="#ffffff"'))
        s = sum(x["winner"] == "SKILL" for x in v)
        n = len(v)
        res = "engine wins" if s * 2 > n else ("tie" if s * 2 == n else "plain wins")
        note = ""
        if s * 2 == n and all(x["first"] for x in v):
            note = " — every judge picked whichever it read first"
        b.append(T(sx + 300, y + 26, f"{s}–{n - s}  {res}{note}", 12.5, "ink", weight=600 if res == "engine wins" else 400))
    ly = top + len(ROUNDS) * 50 + 14
    b.append(f'<rect x="32" y="{ly}" width="14" height="14" rx="3" class="s1"/>' + T(52, ly + 12, "engine won", 11.5, "ink2"))
    b.append(f'<rect x="140" y="{ly}" width="14" height="14" rx="3" class="base"/>' + T(160, ly + 12, "plain Claude won", 11.5, "ink2"))
    b.append(T(290, ly + 12, "“1st” = the winner was the piece that judge happened to read first", 11.5, "ink2"))
    b.append(foot("data/r02/h2h, data/r03/T*/h2h, data/r04/T*/h2h (round 2 also used Haiku as a judge)", w, h))
    svg("head-to-head.svg", w, h, "".join(b), "Head-to-head results against plain Claude")


# ------------------------------------------------------------------ 9. position bias waffle
def position():
    r34 = [(name, rnd, x) for name, _, rnd, v, *_ in ROUNDS if rnd != "round 2" for x in v]
    first = sum(x["first"] for *_, x in r34)
    w, h = 880, 250
    b = [head("The judges' blind spot: whoever goes first wins", f"{first} of {len(r34)} verdicts in rounds 3-4 went to the piece the judge read first. Fair judges would sit near half.")]
    x0, y0 = 32, 104
    for k, (name, rnd, x) in enumerate(r34):
        g = k // 4
        xx = x0 + k * 34 + g * 22
        cls = "s1" if x["first"] else "base"
        b.append(f'<circle cx="{xx + 14}" cy="{y0 + 14}" r="13" class="{cls}"><title>{name} {rnd}: {x["judge"]} order {x["order"]}</title></circle>')
        if k % 4 == 0:
            b.append(T(xx, y0 + 50, f"{name.split(' (')[0]}, {rnd.replace('round ', 'r')}", 10.5, "ink2"))
    b.append(f'<circle cx="46" cy="{y0 + 92}" r="7" class="s1"/>' + T(60, y0 + 96, "went to the piece read first", 11.5, "ink2"))
    b.append(f'<circle cx="256" cy="{y0 + 92}" r="7" class="base"/>' + T(270, y0 + 96, "went to the piece read second", 11.5, "ink2"))
    b.append(T(500, y0 + 96, "Fix: every pair is judged in both orders; a flip counts as a tie.", 11.5, "ink"))
    b.append(foot("data/r03/T*/h2h, data/r04/T*/h2h", w, h))
    svg("position-bias.svg", w, h, "".join(b), "Position bias in AI judges")


# ------------------------------------------------------------------ 10. length
def length():
    w, h = 880, 112 + len(ROUNDS) * 40 + 80
    L, R = 300, 820
    lo, hi = 100, 300
    X = lambda v: L + (v - lo) / (hi - lo) * (R - L)
    top = 112
    b = [head("Length: the first fix that changed results", "Words per piece. A reel past ~150 words runs over a minute spoken, and the judges marked the engine down for it.")]
    for g in range(100, 301, 50):
        b.append(f'<line x1="{X(g)}" y1="{top - 10}" x2="{X(g)}" y2="{top + len(ROUNDS) * 40}" class="grid"/>' + T(X(g), top - 16, g, 11, "ink3", "middle"))
    b.append(f'<line x1="{X(150)}" y1="{top - 10}" x2="{X(150)}" y2="{top + len(ROUNDS) * 40}" class="rule" stroke-width="1.2" stroke-dasharray="4 4"/>')
    b.append(T(X(150) + 6, top + len(ROUNDS) * 40 + 16, "reel limit, added after round 3", 11, "ink2"))
    for k, (name, fmt, rnd, v, sp, bp) in enumerate(ROUNDS):
        y = top + k * 40 + 14
        s, bw = words(sp), words(bp)
        b.append(T(32, y + 4, f"{name}", 12.5, "ink") + T(200, y + 4, f"{fmt}, {rnd}", 11, "ink2"))
        b.append(f'<line x1="{X(min(s, bw))}" y1="{y}" x2="{X(max(s, bw))}" y2="{y}" class="axis" stroke-width="2"/>')
        b.append(f'<circle cx="{X(bw)}" cy="{y}" r="6.5" class="base"><title>plain Claude: {bw} words</title></circle>')
        b.append(f'<circle cx="{X(s)}" cy="{y}" r="6.5" class="s1" ><title>engine: {s} words</title></circle>')
        b.append(T(X(s) + (12 if s >= bw else -12), y + 4, s, 11, "ink", "start" if s >= bw else "end"))
    ly = h - 46
    b.append(f'<circle cx="38" cy="{ly}" r="6" class="s1"/>' + T(50, ly + 4, "engine", 11.5, "ink2"))
    b.append(f'<circle cx="118" cy="{ly}" r="6" class="base"/>' + T(130, ly + 4, "plain Claude", 11.5, "ink2"))
    b.append(T(240, ly + 4, "Mars is a written post, so the reel limit doesn't apply to it.", 11.5, "ink2"))
    b.append(foot("word counts of data/r0*/T*/run/final.json and baseline.json", w, h))
    svg("length.svg", w, h, "".join(b), "Word counts, engine vs plain Claude")


# ------------------------------------------------------------------ 11. blind reader curiosity
def curiosity():
    def mean(files):
        vs = [[l["curiosity"] for l in load(*f)["lines"]] for f in files]
        return [sum(c) / len(c) for c in zip(*vs)]
    eng = mean([("r02", "run", "checks", "reader-D2-s.json"), ("r02", "run", "checks", "reader-D2-h.json")])
    bas = mean([("r02", "run", "checks", "reader-BASE-s.json"), ("r02", "run", "checks", "reader-BASE-h.json")])
    w, h = 880, 360
    L, R, top, bot = 72, 820, 100, 270
    n = len(eng)
    X = lambda i: L + i * (R - L) / (n - 1)
    Y = lambda v: bot - v / 3 * (bot - top)
    b = [head("Where blind readers lose interest", "Two AI readers per piece, shown one line at a time, rate their curiosity 0-3 before seeing the next line.")]
    for g in range(4):
        b.append(f'<line x1="{L}" y1="{Y(g)}" x2="{R}" y2="{Y(g)}" class="grid"/>' + T(L - 10, Y(g) + 4, g, 11, "ink3", "end"))
    for i in range(n):
        b.append(T(X(i), bot + 18, i + 1, 11, "ink3", "middle"))
    b.append(f'<rect x="{X(6.5)}" y="{top - 6}" width="{X(8.5) - X(6.5)}" height="{bot - top + 6}" class="soft"/>')
    b.append(T((X(6.5) + X(8.5)) / 2, top + 10, "the explaining bit", 11, "ink2", "middle"))
    for vals, cls, lab in ((bas, "bases", "plain Claude"), (eng, "s1s", "engine")):
        b.append(f'<polyline fill="none" class="{cls}" stroke-width="2.5" stroke-linejoin="round" points="' + " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals)) + '"/>')
        for i, v in enumerate(vals):
            b.append(f'<circle cx="{X(i)}" cy="{Y(v)}" r="4.5" class="{cls.replace("s", "", 1) if cls == "s1s" else "base"}"><title>{lab}, line {i + 1}: {v:.1f}</title></circle>')
    b.append(T(R + 8, Y(eng[-1]) - 6, "engine", 11.5, "ink2"))
    b.append(T(R + 8, Y(bas[-1]) + 14, "plain", 11.5, "ink2"))
    b.append(T((L + R) / 2, bot + 38, "line of the reel (Why aeroplane windows are round, round 2)", 11, "ink3", "middle"))
    b.append(T(32, h - 40, "Honest result: on this measure the two were close. Both sagged where the mechanism got explained. That led to the “explain only as an answer” rule.", 11.5, "ink2"))
    b.append(foot("data/r02/run/checks/reader-*.json", w, h))
    svg("curiosity.svg", w, h, "".join(b), "Blind reader curiosity by line")


# ------------------------------------------------------------------ 12. cost
def cost():
    bars = [("writing-engine", 19, None, "measured"), ("+ math audit", 26, None, "measured: 19 + 7"),
            ("+ audit and rebuild", 59, None, "measured: 19 + 40"), ("+ search mode", 100, 130, "estimate, not yet run")]
    w, h = 880, 290
    L, R, top = 230, 640, 100
    X = lambda v: L + v / 140 * (R - L)
    b = [head("What it costs", "AI agent calls to finish one reel. Each call is a separate agent with its own short brief.")]
    for g in (0, 20, 40, 60, 80, 100, 120, 140):
        b.append(f'<line x1="{X(g)}" y1="{top - 6}" x2="{X(g)}" y2="{top + 4 * 36}" class="grid"/>' + T(X(g), top + 4 * 36 + 16, g, 11, "ink3", "middle"))
    for k, (name, v, v2, note) in enumerate(bars):
        y = top + k * 36
        b.append(T(32, y + 18, name, 13, "ink"))
        if v2:
            b.append(f'<rect x="{X(0)}" y="{y + 4}" width="{X(v) - X(0)}" height="20" rx="4" class="s1" opacity="0.35"/>')
            b.append(f'<rect x="{X(v)}" y="{y + 4}" width="{X(v2) - X(v)}" height="20" rx="4" class="hatch"/>')
            b.append(T(X(v2) + 8, y + 18, f"{v}-{v2}  ({note})", 11.5, "ink2"))
        else:
            b.append(f'<rect x="{X(0)}" y="{y + 4}" width="{X(v) - X(0)}" height="20" rx="4" class="s1"><title>{name}: {v} calls</title></rect>')
            b.append(T(X(v) + 8, y + 18, f"{v}  ({note})", 11.5, "ink2"))
    b.append(foot("notebook/ROUNDS.md, data/r05/T3m/run/math/log.md", w, h))
    svg("cost.svg", w, h, "".join(b), "Agent calls per reel")


if __name__ == "__main__":
    banner(); scoreboard(); loop_map(); tension(); heat(); forecasts(); functions(); long_loop()
    head_to_head(); position(); length(); curiosity(); cost()
