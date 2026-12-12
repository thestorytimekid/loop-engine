# 3 · The maths

[← The writers' room](2-the-writers-room.md) · Next: [The experiments →](4-the-experiments.md)

---

No maths background needed. Every formula here is built from one simple act: **asking readers to bet**.

## Why bets, not ratings

The obvious way to measure a line is to ask an AI, "How surprising is this, from 1 to 10?" That fails. AI judges bunch their scores on a few numbers, change them when the wording of the question changes, and, worst of all for us, **prefer predictable text** (Stureborg et al., 2024). Surprise is exactly what they under-reward.

So we never ask anyone how good a line is. We watch what readers *do*:

1. An **enumerator** lists the 4 to 6 answers a reader might expect to a question, plus "other".
2. Three **forecasters** (one each of Haiku, Sonnet and Opus) read the story *only up to the line that asks the question*. Each spreads **100 points** across the answers, by how likely they think each one is.
3. A **matcher** reads the line that actually answers it, and says which option it was.

Here are two real questions from the Laika reel, with the three forecasters' points averaged:

<p align="center"><img src="../figures/forecasts.svg" alt="How surprise is measured from forecasts" width="880"></p>

On the left, everyone saw the answer coming: 89 of 100 points on "a dog". On the right, readers were less sure, and the answer still went to their top guess. Everything below is arithmetic on bets like these.

## Step 1 · How sure are readers? → p

Turn the points into shares that add up to 1. The biggest share is **p**, readers' confidence in their best guess.

> Left question: p = 0.89. Right question: p = 0.62.

## Step 2 · How uncertain are they overall? → H

p only looks at the top answer. To capture the whole spread we use **entropy**, the standard measure of uncertainty from information theory:

$$
H = -\frac{1}{\ln K}\sum_{k=1}^{K} p_k \ln p_k
$$

- $p_k$ is the share of points on answer $k$, and $K$ is how many answers there are.
- Dividing by $\ln K$ squeezes it onto a 0-to-1 scale.
- **H = 0** means all points on one answer: no uncertainty at all.
- **H = 1** means points spread perfectly evenly: readers have no idea.

> Left question: H = 0.29 (pretty sure). Right question: H = 0.71 (quite torn).

## Step 3 · Suspense → S

How much pull does an open question have? The research says curiosity peaks when people feel about 50% sure (Kang et al., 2009). The simplest curve with that shape is:

$$
s(p) = 4\cdot p\cdot (1-p)
$$

At p = 0.5 it equals 1, its peak. At p = 0 or p = 1 it's zero. The 4 just stretches the peak up to 1.

<p align="center"><img src="../figures/functions.svg" alt="Suspense and surprise curves" width="880"></p>

A line's **suspense S** is the average of $s(p)$ over the short questions the reader is holding at that moment, weighted by how much each one matters (its stakes, $w$, below):

$$
S_t = \frac{\sum_{q \in \text{held}} w_q \cdot 4p_q(1-p_q)}{\sum_{q \in \text{held}} w_q}
$$

It's an *average*, not a sum, on purpose. A sum would reward stacking up more and more open questions, and the method says never hold more than three.

## Step 4 · Surprise of an answer → C (payoff)

When a line answers a question, look up how many points readers had put on the answer that came. Call that share $q$.

$$
\text{surprise} = 1 - q
$$

If readers had put 89% on it, surprise is 0.11. If they'd put 5% on it, surprise is 0.95. The **payoff C** of a line is the surprise of each question it answers, weighted by stakes. A line that answers two questions at once gets a 25% bonus for each extra one (psychologists call a single answer that fills several gaps an *epiphany*), capped at 1:

$$
C_t = \min\Big(1,\ \overline{(1-q)\cdot w}\ \times\ \big(1 + 0.25\cdot (n_{\text{closed}}-1)\big)\Big)
$$

## Step 5 · Pull of the new question → P

A good new question is uncertain, specific, and matters:

$$
P_t = H \times \text{Spec} \times w
$$

**Spec** (specificity) is 1 if readers could name at least two real answers *and* put under 30% on "other"; otherwise 0.3. That's how a vague question ("what happened next?") gets punished: readers can't name the answers, so they pile points on "other".

## Step 6 · Stakes → w

Each question gets a stakes value from 0 to 3 when the piece is planned, and it's fixed for the run so lines can be compared fairly. It's divided by 3 to sit on a 0-to-1 scale. In the Laika reel, early questions are w = 2 (*how did they build a ship in four weeks?*) and later ones are w = 3 (*who would be sent on a one-way trip?*). Stakes should rise.

## Step 7 · The big question's schedule → G

The long loop (the big question) shouldn't be answered all at once, and shouldn't be left untouched until the end either. Economists who modelled suspense found the ideal is a **steady fall** in uncertainty, with the full answer only at the end (Ely, Frankel & Kamenica, 2015).

So the forecasters bet on the big question three times: at line 1, a third of the way in, and two-thirds of the way in. **G** measures how close the real uncertainty is to a straight line falling to zero:

$$
G_t = 1 - \Big| H_{\text{long}}(t) - H_{\text{long}}(1)\cdot\Big(1 - \frac{t-1}{n-1}\Big) \Big|
$$

<p align="center"><img src="../figures/long-loop.svg" alt="Long-loop uncertainty" width="880"></p>

In the Laika reel, uncertainty fell from 0.51 to 0.42 by line 4, then barely moved (0.40 at line 7). Readers had largely guessed the dog dies. The reel's surprise isn't *whether* she died but *how fast and why*, which the short loops carried.

## Step 8 · Tension → T

This is the line on the chart. It adds up everything the reader is holding, each question weighted by how much it matters and how unsure they are:

$$
T_t = \sum_{q \in \text{held}} w_q \cdot H_q
$$

This is nearly the exact formula two behavioural economists proposed for how curiosity works in the mind: attention on each open question, times the uncertainty about it (Golman & Loewenstein, 2014).

<p align="center"><img src="../figures/tension.svg" alt="Tension curve" width="880"></p>

**What a good curve looks like:** a sawtooth. It climbs as questions open, dips a little at each payoff, and never goes flat before the end. Then it drops to zero on the last line, when the big question is answered.

## Step 9 · One score per line → L

$$
L = 0.35\cdot S + 0.30\cdot C + 0.20\cdot P + 0.15\cdot G
$$

…but only if the line passes every **gate**. Fail one, and L = 0, whatever else it scores.

| Gate | What it checks | Why it's a gate, not a score |
|---|---|---|
| **Planted** | Two checkers agree the earlier lines set the answer up (at least 2 out of 3) | A surprise that comes from nowhere isn't a twist. It's a cheat. |
| **Understood** | A checker restates the line, and it matches what was meant | Otherwise the maths would reward cryptic lines, which are "surprising" only because nobody understands them |
| **At most 3 open** | The stack never holds four questions | Four is one too many to hold by ear |
| **Nothing stale** | No short question held for more than 4 lines without progress | The reader forgets it |
| **Never empty** | At least one question open on every line but the last | With nothing to wonder about, they leave |

The weights (0.35, 0.30, 0.20, 0.15) are starting guesses. Suspense gets the most because forward-looking suspense is the best-supported predictor of how people rate a story (Wilmot & Keller, 2020).

<p align="center"><img src="../figures/line-scores.svg" alt="Per-line measurements" width="880"></p>

## Worked example: line 4

> **3.** He wanted it up by the Revolution's fortieth anniversary. *Something had to go.*<br>
> **4.** **The way home.** Whoever rode Sputnik 2 up was never coming down.

Line 4 answers two questions (Q3: *what had to go?* and Q2: *how did they build a ship in four weeks?*) and opens one (Q4: *who would be sent on a one-way trip?*).

| | Working | Result |
|---|---|---|
| **S** | Held short question: Q4, with p = 0.89. $4 \times 0.89 \times 0.11$ | **0.40** |
| **C** | Q3: readers put 0.62 on "the re-entry system", which is what came. Surprise $0.38 \times \tfrac{2}{3} = 0.25$. Q2 matched "other": surprise $0.87 \times \tfrac{2}{3} = 0.58$. Average 0.42, × 1.25 for closing two | **0.52** |
| **P** | Q4: H = 0.29, Spec = 1, w = 3/3 = 1. $0.29 \times 1 \times 1$ | **0.29** |
| **G** | Big-question uncertainty at line 4 = 0.42. Ideal = $0.51 \times (1 - 3/9) = 0.34$. $1 - 0.08$ | **≈ 0.91** |
| **L** | $0.35(0.40) + 0.30(0.52) + 0.20(0.29) + 0.15(0.91)$ | **0.49** |

Two honest notes on this line:

- **Its new question is too easy.** Readers put 89 points on "a dog". Low H, so low pull. The maths flagged line 4 as weak for exactly that reason.
- **Q2 shows a flaw in the maths.** Line 4 never actually says how the ship got built in four weeks, so the matcher picked "other", and that scores as a *big* surprise. The formula rewarded a line for not answering. This is logged as an open problem in [What we learned](5-what-we-learned.md).

## Why L filters but doesn't decide

Every one of these numbers comes from AI agents, and the agents are the same kind of model as the writer. So "surprising" partly means "unusual for Claude". The gates guard against the worst of that, but the numbers are still noisy.

So L never picks the winner on its own. When the maths rebuilds a line, L cuts the candidates down to four, and then pairwise judges (both orders, codenames) choose among them. Measurement narrows; comparison decides.

## How much to trust each part

| Part | Trust | Basis |
|---|---|---|
| Tension T, suspense S, the 50/50 peak | **Strong** | Golman & Loewenstein 2014; Ely et al. 2015; Kang et al. 2009; Wilmot & Keller 2020 |
| Surprise C, the bonus for closing two at once | **Moderate** | Itti & Baldi; Kang's memory findings |
| The weights, the gates, the straight-line schedule | **Heuristic** | Reasoned, not yet fitted to real audiences |
| Any single number on its own | **Relative only** | Compare drafts of the same piece. Never read L as a grade. |

The full derivation, with every source, is in [research/02-curiosity-science.md](../research/02-curiosity-science.md) and [research/SYNTHESIS.md](../research/SYNTHESIS.md). The code is 180 lines: [measure.py](../src/modules/math/scripts/measure.py).

---

Next: [The experiments →](4-the-experiments.md)
