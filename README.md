<p align="center"><img src="figures/banner.svg" alt="Loop Engine: teaching AI to tell stories you can't stop reading" width="880"></p>

<p align="center">
<a href="docs/1-the-idea.md"><b>The idea</b></a> ·
<a href="docs/2-the-writers-room.md"><b>The writers' room</b></a> ·
<a href="docs/3-the-maths.md"><b>The maths</b></a> ·
<a href="docs/4-the-experiments.md"><b>The experiments</b></a> ·
<a href="docs/5-what-we-learned.md"><b>What we learned</b></a>
</p>

---

AI can write a clean paragraph about anything. What it can't do well is make you **need the next line**.

This project is an attempt to fix that. It takes one storytelling rule, the **open-and-close loop**, and builds an AI system around it: a room of AI agents that plan, draft, read blind, measure and argue before a single line reaches you. Then it tests whether any of that actually works, and publishes every number, including the ones that didn't go our way.

It ships as two working tools for Claude Code:

| | What it does | Cost per reel |
|---|---|---|
| [`writing-engine`](skills/writing-engine/SKILL.md) | Writes a reel script or post with loops, using a team of AI agents and blind judges | ~19 agent calls, 10-15 min |
| [`writing-engine-math`](skills/writing-engine-math/SKILL.md) | The same, plus a measured layer: every line gets numbers for suspense, surprise and pull, and you get a tension chart | ~26 calls, ~15 min |

## The idea in 30 seconds

Every line does two jobs. It **answers** the question the last line raised, and it **asks** a new, sharper one. So the reader never reaches a moment with nothing left to wonder about, and never has a natural place to stop.

> **2.** Four weeks before launch, her ship didn't exist. Soviet leader Khrushchev wanted one, fast.
> **3.** He wanted it up by the Revolution's fortieth anniversary. *Something had to go.*
> **4.** *The way home.* Whoever rode Sputnik 2 up was never coming down.

Line 3 asks *what had to go?* Line 4 answers it with something you didn't see coming, and the answer itself raises a worse question: *who do you put on a ship that can't come back?*

Here is a whole reel the engine wrote, drawn as a map of its questions. Each arc opens on one line and closes on a later one. The blue arc is the big question that holds the whole piece together.

<p align="center"><img src="figures/loop-map.svg" alt="The question map of the Laika reel" width="880"></p>

## Results at a glance

<p align="center"><img src="figures/scoreboard.svg" alt="Results at a glance" width="880"></p>

- Against plain Claude given the same topic and a fair brief, the engine **won 3 topics, tied 1 and lost none**.
- The biggest surprise wasn't about writing at all. The AI judges **picked whichever piece they read first 15 times out of 20**. Without correcting for that, every result in this field is partly a coin toss. ([more](docs/4-the-experiments.md#the-judges-blind-spot))
- A judge given a short file of the writer's own A/B picks agreed with the writer **7 times in 10, up from 5**.
- The maths layer is good at **finding** weak lines and bad at **fixing** them: a full rebuild cost 40 extra calls and kept the original line 3 times out of 4. So it now measures by default and rebuilds only when asked.

## How it works

Nobody in the room writes the piece in one go. Each step is a separate AI agent with a short brief, and the agents never see each other's reasoning, only files.

```mermaid
flowchart LR
    B([Brief]) --> P1[Planner<br/>person angle]
    B --> P2[Planner<br/>object angle]
    B --> P3[Planner<br/>outcome angle]
    P1 & P2 & P3 --> J1{{Judges pick<br/>2 best plans}}
    J1 --> D[4 drafters<br/>line by line]
    D --> PA[Loop parser<br/>checks structure]
    PA --> J2{{Judges rank<br/>passing drafts}}
    J2 --> R[Blind readers<br/>one line at a time]
    R --> A[Assemble<br/>best lines]
    A --> V[One revision]
    V --> F[Fact-check]
    F --> OUT([Script + question map])
    OUT -.math mode.-> M[Forecasters, matcher,<br/>checkers measure every line]
    M -.-> CH([Tension chart])
```

Why so many agents? Because a single model, left alone, fails at loops in three predictable ways, and each agent exists to block one of them. [The writers' room](docs/2-the-writers-room.md) explains every role and the research behind it.

## The maths, in one picture

The math version never asks an AI "how surprising is this line?" (AI judges are bad at that, and prefer predictable text). Instead, it **asks readers to bet**. Three AI readers see the story only up to a question, and spread 100 points across the possible answers. Their bets give us:

$$
\underbrace{S = 4p(1-p)}_{\text{suspense: peaks when readers are torn 50/50}} \qquad
\underbrace{C = 1 - q}_{\text{surprise: } q \text{ = points on the real answer}} \qquad
\underbrace{H = -\tfrac{1}{\ln K}\textstyle\sum_k p_k \ln p_k}_{\text{uncertainty, 0 to 1}}
$$

which combine into one score per line, and a tension curve for the whole piece:

$$
L = 0.35\,S + 0.30\,C + 0.20\,P + 0.15\,G \qquad\qquad T_t = \sum_{\text{open questions}} w_q \cdot H_q
$$

<p align="center"><img src="figures/tension.svg" alt="Tension curve" width="880"></p>

A good piece looks like a sawtooth: tension climbs as questions open, dips a little at each payoff, and never goes flat until the very end. [The maths](docs/3-the-maths.md) builds every formula from scratch, with no maths background assumed, and walks through one real line number by number.

## What's in this repo

```
docs/          five plain-English explainers (start here)
figures/       every chart, as SVG, drawn from the data below
analysis/      make_figures.py: rebuilds every chart from data/ with plain Python
data/          every test run: briefs, plans, drafts, parser output, reader logs, judge verdicts, forecasts
research/      four literature reviews (109 sources) and the synthesis the design came from
skills/        the two finished tools, ready to install
src/           the single source both tools are built from (core/, modules/, build.sh)
notebook/      the lab notebook: what was tried each round, what broke, what changed
```

## Try it

The tools run inside [Claude Code](https://claude.com/claude-code). Copy them into your skills folder:

```bash
cp -R skills/writing-engine skills/writing-engine-math ~/.claude/skills/
```

Then ask: `/writing-engine a reel about why aeroplane windows are round`, or `/writing-engine-math` for the measured version with a tension chart.

To rebuild every figure from the raw data:

```bash
python3 analysis/make_figures.py
```

## Honest limits

- **Small numbers.** Four topics judged head to head, each by four AI judges. That's enough to see a direction, not enough to prove one.
- **AI judging AI.** The writers, readers and judges are all Claude. "Surprising" partly means "unusual for Claude". Real audience data (reel retention) would beat all of it, and none exists here yet.
- **One tie never broke.** On the fiction topic, the judges' first-read bias was the only thing they agreed on.
- **The weights in L are starting guesses**, tuned so far against 20 A/B picks from one writer.

The full list, and what would settle each one, is in [What we learned](docs/5-what-we-learned.md).

---

<sub>Built December 2026 by @thestorytimekid with Claude. Research, code and data are all here; nothing was left out because it looked bad.</sub>
