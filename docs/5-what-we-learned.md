# 5 · What we learned

[← The experiments](4-the-experiments.md) · [Back to the README](../README.md)

---

## Seven findings

**1. Structure beats instructions.** Telling a model "be surprising" or "hold the question open" does almost nothing. What works is making the structure explicit and checkable: plan the questions before the prose, count the open questions before every line, and let a script fail any draft that breaks the rules.

**2. AI judges are badly biased towards whatever they read first.** 15 of 20 verdicts went to the first-read piece. This was true of the strongest models, not just the smallest. Any AI comparison run in one order is partly a coin toss. Judge both ways, every time, and count a flip as a tie.

**3. Judges need to show their working, in quotes.** Asked to compare "A" and "B", judges filed their evidence under the wrong piece. Codenames and checkable quotes fixed it.

**4. Loops make writing longer, and length kills reels.** Every answer wants set-up and every question wants a little more. Without a hard word limit the engine wrote 219-word reels. With one, it wins.

**5. Asking readers to bet works better than asking them to rate.** Spreading 100 points over possible answers gives smooth, comparable numbers, and it measures surprise the right way round: by whether readers saw it coming, not by whether the line *feels* surprising to a judge who prefers familiar text.

**6. The maths is good at finding weak lines and bad at fixing them.** It correctly spotted a line that did nothing and a question that was too easy. But a full rebuild cost 40 calls and kept the original 3 times out of 4. Measurement narrows; human-style comparison decides; and a writer can usually fix a named weak line faster than a search can.

**7. A little taste goes a long way.** Ten A/B picks from one writer, written up as a one-page file, moved a judge from coin-toss agreement (5 of 10) to 7 of 10.

## Open problems

These are known flaws, logged honestly. Each one has a test that would settle it.

| Problem | What goes wrong | What would settle it |
|---|---|---|
| **"Other" counts as surprise** | When a line doesn't actually answer a question, the matcher picks "other", which scores as a big surprise. The maths rewards not answering. | Score an "other" match as zero unless a checker confirms the line really answers the question. |
| **Yes/no questions measure badly** | *"Was that account true?"* gives forecasters two real options, so the 4-6 option design breaks down. | A separate formula for binary questions, using $4p(1-p)$ directly. |
| **The parser is noisy** | The same text, with one line changed, moved the big question from Q1 to Q5 on re-reading. | Run two parsers and keep only the labels they agree on. |
| **Question IDs drift** | The plan's questions and the parser's questions are phrased differently, so stakes from the plan can land on the wrong question. | Match questions by meaning, or have the parser read the plan. |
| **Only 4 topics** | Too few to prove anything. | Run T2 (Post-it notes) and T6 (leap years), and the writer's own two stories. |
| **AI judging AI** | Writers, readers and judges are all Claude. "Surprising" partly means "unusual for Claude". | Real audience data. See below. |
| **The weights are guesses** | 0.35 / 0.30 / 0.20 / 0.15 came from reasoning, not data. | Fit them to the writer's A/B picks once there are 50 or more. |

## The test that would matter most

Everything here is a proxy. The real question is simple: **do people watch the engine's reels for longer?**

Reels have retention graphs: the share of viewers still watching at each second. If the engine's tension curve predicts *where* real viewers drop, the maths is measuring something real. If it doesn't, it isn't, however tidy the numbers look.

The experiment:
1. Write ten reels with the engine and ten without, on matched topics.
2. Film and post them under the same conditions.
3. Line up each reel's measured tension curve against its retention graph, second by second.

No short-form retention data exists in the research behind this project. This would be new.

## Next steps

- [ ] Run the remaining four topics, including the writer's own two stories
- [ ] Fix the "other" and yes/no problems in `measure.py`
- [ ] Double-parse and keep agreed labels
- [ ] Collect 50+ A/B picks and fit the weights in L
- [ ] The retention experiment above

## Where the ideas came from

The four literature reviews in [research/](../research/) cover 109 sources. The ones that shaped the design most:

| Source | What it gave this project |
|---|---|
| Loewenstein (1994); Golman & Loewenstein (2014) | Curiosity as a gap in knowledge; the tension formula (attention × uncertainty) |
| Kang et al. (2009) | Curiosity peaks at medium confidence: the 50/50 rule and the $4p(1-p)$ curve |
| Ely, Frankel & Kamenica (2015) | Suspense vs surprise; the big question's uncertainty should fall steadily |
| Wilmot & Keller (2020) | Forward-looking suspense predicts human ratings best |
| Gruber & Ranganath (2019) | A close can start the next cycle of curiosity |
| Zhang et al. (2025), *Verbalized Sampling* | How to get a model off its most likely answer without touching temperature |
| Yang et al. (2022, 2023), *Re3* and *DOC* | Plan first, then write; detailed plans beat loose ones |
| Zheng et al. (2023) | AI judges and position bias; compare in pairs, swap the order |
| Verga et al. (2024) | A panel of different judges beats one big judge |
| Stureborg et al. (2024) | AI judges prefer familiar, low-surprise text |

---

[Back to the README](../README.md)
