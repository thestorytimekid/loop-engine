# 4 · The experiments

[← The maths](3-the-maths.md) · Next: [What we learned →](5-what-we-learned.md)

---

Five rounds over two days in December 2026. Each round: run the engine, judge it against plain Claude, find what broke, fix it, run again. Every file from every run is in [data/](../data/). The round-by-round notebook is [notebook/ROUNDS.md](../notebook/ROUNDS.md).

## The setup

**The opponent.** Plain Claude (Opus), given the same topic, format, length and material, and a fair one-line brief asking for the most gripping piece it can write: *"hold attention from the first line to the last."* It's a strong baseline, not a straw man.

**The topics.** Chosen to be as different as possible, so the engine is tested as a storyteller for *any* subject:

| | Format | Material | Topic | Why it's here |
|---|---|---|---|---|
| T1 | reel | true | Why aeroplane windows are round | A technical topic that has to become a story |
| T3 | reel | true | How a dog called Laika ended up in orbit | Heavy stakes, a sad truth to handle with care |
| T5 | reel | fiction | A lighthouse keeper gets a letter for a man dead 50 years | Fiction, where the loops can invent |
| T7 | post | true | The Mars Climate Orbiter and the units mix-up | A written post, not a reel |

Three more (T2 Post-it notes, T6 leap years, and two of the writer's own stories) were planned and not yet run. See [What we learned](5-what-we-learned.md).

**The judges.** Sonnet and Opus, each seeing both pieces in both orders: four verdicts per topic. The engine wins a topic with 3 or more of 4. A 2-2 split is a tie. From round 3, every engine run was done by a fresh agent with nothing but the finished skill folder, which tests whether the instructions stand up on their own.

## Head to head

<p align="center"><img src="../figures/head-to-head.svg" alt="Head-to-head results" width="880"></p>

Taking each topic's latest round: **3 wins, 1 tie, 0 losses.**

- **Aeroplane windows** (round 2): 5-1. The only vote against came from Haiku, which flipped with the order. That's why Haiku was dropped as a judge.
- **Mars Climate Orbiter** (round 3): 4-0, the cleanest result. Every judge, both orders.
- **Laika**: a 2-2 tie in round 3, a 3-1 win in round 4 after the length fix below.
- **Lighthouse** (fiction): tied both times. In round 4 every single judge picked whichever piece it read first. The test can't separate the two pieces, so it isn't counted as a win.

### What the judges said

Against the engine, in round 3: *too long for a reel*; lines that answer questions never asked aloud; middles that jump about in time. In its favour, every round: **endings and callbacks.** The aeroplane reel ends *"That curve in the window beside your seat? That's Elba."*, calling back to the crash in line 1 and handing it to the viewer.

## The judges' blind spot

<p align="center"><img src="../figures/position-bias.svg" alt="Position bias" width="880"></p>

The most useful finding in the project isn't about writing. In rounds 3 and 4, **15 of 20 verdicts went to whichever piece the judge happened to read first.** Fair judges would sit near 10.

This matches the research: GPT-4 kept the same verdict after the two answers swapped places only 65% of the time (Zheng et al., 2023). But it's worse than expected, it hit the strongest model too (Opus picked whichever plan came first 3 times out of 3 in one test), and it changes how every result should be read. A single-order AI comparison is partly a coin toss, whoever runs it.

The fixes, now built into the engine: both orders always, a flip counts as a tie, codenames instead of A and B, and every claim backed by a quote that a script checks.

## Length: the first fix that changed results

<p align="center"><img src="../figures/length.svg" alt="Word counts" width="880"></p>

In round 3 the engine's lighthouse reel ran to **219 words**, well past a minute spoken, against plain Claude's 125. Loops are greedy: each answer wants a little set-up, each question a little more. The judges noticed.

Round 4 added hard limits a script checks: 14 words a line (fail at 16), 150 words a reel. The Laika reel went from 165 words to 130 and turned a tie into a win. The lighthouse reel went from 219 to 140 and stayed tied, but now on equal terms.

## Where blind readers lose interest

<p align="center"><img src="../figures/curiosity.svg" alt="Blind reader curiosity" width="880"></p>

An honest result: on the blind readers' curiosity scores, the engine and plain Claude were close. Both sagged at lines 8 and 9, which is where each piece explained the mechanism (metal fatigue at a square corner). That sag became a rule in the method: *explain only as the answer to a question the reader is already holding, in one line, one image, and never after the last reveal.*

Blind-reader drop-off was always meant as a diagnostic, not a pass mark. It's useful for finding *where* a piece sags, less so for ranking two pieces.

## Calibrating to one writer's taste

The writer chose between 20 pairs of real draft lines. Ten were used to write a taste file ([taste.md](../src/core/taste.md)). The other ten were held back to test it:

| Judge | Agreed with the writer on the 10 held-back picks |
|---|---|
| Without the taste file | **5 of 10**, a coin toss |
| With the taste file | **7 of 10** |

What the writer picks, in short: stakes over specifications, the person over the date, a concrete ritual over a summary, no moral tag at the end, and a hard short last line over a metaphor. One pair, the writer's pick first:

> ✔ *"Four weeks before launch, her ship didn't exist. Soviet leader Khrushchev wanted one, fast."*<br>
> ✘ *"Food and air for a week, and wires radioing her heartbeat back to Earth."*

Ten held-back picks is a small test. It's a direction, not a proof.

## The maths on a real reel

Round 5 ran `writing-engine-math` on the round-4 Laika reel. Seven measuring agents, about 1.5 minutes.

<p align="center"><img src="../figures/line-scores.svg" alt="Per-line measurements" width="880"></p>

**What it found.** Mean L 0.48. It flagged lines 1, 4, 6 and 10 as the weakest. Two of those are right and useful: line 6 (*"took her home to his kids, to say goodbye"*) opens and closes nothing, and line 4's new question is too easy to guess (89 points on "a dog").

**What the rebuild did.** It rewrote all four, measured the candidates and let the judges pick:

| Line | Flagged because | What happened |
|---|---|---|
| 1 | Its question had weak pull (P 0.34) | **Replaced.** New line: *"In 1957, the first passenger to orbit Earth got the seat for being homeless."* Arguably less clear: it says "passenger" before you know she's a dog. |
| 4 | Low suspense and pull | Candidates scored higher on L (0.87), **but the judges preferred the original.** Kept. |
| 6 | Opens and closes nothing | Judges preferred the original. Kept. |
| 10 | Last lines always score zero on suspense and pull | Judges picked a new line, **but it broke the structure check.** Original restored. |

**The cost:** 40 extra agent calls to change one line, possibly for the worse. And it exposed two flaws in the maths: last lines were always flagged (they have nothing left to pull towards, by design), and a line that *fails* to answer a question scored as a big surprise.

**The decision:** the math mode now measures by default and rebuilds only when asked. The first and last lines are no longer flagged for the zeros they're built to have.

## The fact-check

On the round-4 Laika reel, the fact-checker (with web search) checked 16 claims and found all 16 true. In round 2 it exposed the opposite problem: a blind reader doubted *"sixteen days later"*, which is correct (Comets returned on 23 March 1954; the Naples crash was 8 April). Readers can't be the fact-checkers.

## Against the bar we set

Before building, the project set itself a pass bar ([notebook/BRIEF.md](../notebook/BRIEF.md)):

| Bar | Target | Result |
|---|---|---|
| Structure check clean | 8 of 8 topics | Clean on every final piece that got a final check (aeroplane, Laika, lighthouse). The Mars run was cut off by a usage limit before its last check. |
| Beats plain Claude | 6 of 8 topics | 3 wins, 1 tie, 0 losses on 4 topics run |
| Agrees with the writer's own picks | yes | 7 of 10 with the taste file |

**Not met yet:** four topics are still to run, two of them the writer's own stories. The engine is installed and in use; the bar is still open.

## All the pieces

The full final pieces, plans, drafts and verdicts for every round are in `data/`:

| Topic | Round | Engine | Plain Claude | Verdicts |
|---|---|---|---|---|
| Aeroplane windows | 2 | [D2.json](../data/r02/run/drafts/D2.json) | [baseline.json](../data/r02/baseline.json) | [h2h/](../data/r02/h2h/) |
| Mars Climate Orbiter | 3 | [final.json](../data/r03/T7/run/final.json) | [baseline.json](../data/r03/T7/baseline.json) | [h2h/](../data/r03/T7/h2h/) |
| Laika | 3 | [final.json](../data/r03/T3/run/final.json) | [baseline.json](../data/r03/T3/baseline.json) | [h2h/](../data/r03/T3/h2h/) |
| Laika | 4 | [final.md](../data/r04/T3/run/final.md) | [baseline.json](../data/r04/T3/baseline.json) | [h2h/](../data/r04/T3/h2h/) |
| Lighthouse | 3 | [final.json](../data/r03/T5/run/final.json) | [baseline.json](../data/r03/T5/baseline.json) | [h2h/](../data/r03/T5/h2h/) |
| Lighthouse | 4 | [final.md](../data/r04/T5/run/final.md) | [baseline.json](../data/r04/T5/baseline.json) | [h2h/](../data/r04/T5/h2h/) |
| Laika, measured | 5 | [report.md](../data/r05/T3m/run/math/report.md) | | [log.md](../data/r05/T3m/run/math/log.md) |

---

Next: [What we learned →](5-what-we-learned.md)
