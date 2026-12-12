# SYNTHESIS: loop-engine research (cook round 01)

Sources: 01-llm-generation (29 sources), 02-curiosity-science (21), 03-multi-agent-pipelines (29), 04-llm-judges (30). Claims trace back to those files; [inference] marks my own joins.

## 1. The core finding in one paragraph

Left to itself, a model fails at open and close loops in three predictable ways:
- It picks the likely answer, so a close lands with no surprise.
- Its assistant training resolves everything early, so the question stack empties.
- Its judges prefer familiar, low-surprise text, so a model grading itself rewards the wrong lines.

Rules don't fix any of these. Structure does. Plan the questions before writing any prose. Generate unlikely candidates on purpose. Measure surprise by whether a reader saw the line coming, not by asking anyone how surprising it was. Choose lines by head-to-head comparison, not by giving them scores. [01, 02, 04]

## 2. What the research settles

| Decision | Settled answer | Basis |
|---|---|---|
| Plan or write straight away | Plan first, as a **question ledger**: per line, what it closes, the true-but-unguessed answer, what it opens, how the stakes rise, and what stays held back until when. A plain outline only helps coherence; planning what to reveal and when is what raises tension. | 01 (Sui 2026, Xie & Riedl 2024), 03 (DOC beat Re3 by 21-28 pts) |
| Getting unexpected answers | **Verbalized sampling**: ask for 5 likely answers with probabilities, plus 5 unlikely ones (p<0.10) that are still true and consistent, and choose from the unlikely set. Run a **"predict the obvious"** step before every close. Temperature is unavailable and doesn't help anyway. | 01 (1.6-2.1x diversity at the same quality) |
| Variety across parallel agents | Give each generator a different **turn type, angle and banned move**. Running the same prompt in parallel gives near-duplicates. A script removes duplicates before judging. | 03 |
| Rules or examples | Positive procedures with the reason attached, plus 15-40 annotated example chains. Tell the model not to reuse phrasing from them. Skip long ban-lists, since naming a pattern primes it. | 01 |
| How to judge | **Compare two candidates, don't score one.** Run every pair in both orders, and count a verdict that flips as a tie. Require evidence before the verdict. Use 3 judges across different model tiers (Haiku, Sonnet, Opus). Scales stay at 0-3 with labelled anchors, never 1-10. | 04 (Zheng; PoLL; scale study) |
| Measuring surprise | **Forecast, then compare.** A fresh agent sees lines 1..k and writes what it thinks comes next. A line counts as surprising if the forecasters missed it, and coherent if a separate agent judges it planted. Judges asked directly prefer predictable lines. | 01, 04 (familiarity bias), 02 (Wilmot & Keller: forward suspense τ=.62, near the human ceiling .65) |
| Blind reader | One generic scroller with a task, not a panel of personas. Each line, it states the question it is holding (or "none"), guesses the next line, and decides whether to swipe. Drop-off is the first line where it holds no question or swipes. | 04 (a generic reader beat a 10-persona panel) |
| Revision | At most **one** targeted pass, driven by the parser and reader findings. Open-ended self-critique flattens text. | 03 (Self-Refine failure modes) |
| Breadth | 4-6 candidates per decision. Beyond that the judge's own errors dominate, so spend the spare budget on judges instead. | 03 (best-of-N with imperfect scorers) |
| Parallel line drafting | Never write lines in parallel from a skeleton. Each line depends on the one before, so the chain has to be sequential. | 01 |


## 3. The math, revised after the critics

The theory holds up (Golman & Loewenstein 2014 is nearly the same tension sum). Three corrections come from the research:

1. **The rising floor is in stakes, not uncertainty.** The long loop's uncertainty should fall steadily to the end while stakes rise (Ely, Frankel & Kamenica).
2. **Coherence is a veto, not a multiplier.** A twist that wasn't planted fails outright.
3. **An open is strongest when it splits close to 50/50, or 3-4 ways** (Kang 2009). Vague questions score zero.

Then the critics showed that my first version couldn't be measured. It relied on grouping free-text guesses, three single guesses can't read 50/50, and the scales didn't match. Here is the fixed version.

### How each number is measured (no logits, nothing left to "feel")
- **Answer options.** When a line opens a question, an enumerator agent writes 4-6 distinct possible answers plus "other".
- **p and H.** 3 forecasters (Haiku, Sonnet, Opus, each seeing only the lines so far) each spread 100 points across those options. Average the three. p = the largest share; H = entropy, divided by its maximum so it runs 0-1.
- **The forecast is reused.** This is the key saving: the forecast made when a question opens is the same one used later to score its close. Closes need no new forecast.
- **Surp (surprise of a close).** A matcher agent maps the closing line to one option, or to "other". Surp = 1 − the averaged points on that option. This is measured against the *question's answer*, never a word-for-word next-line guess.
- **Spec (specificity).** The enumerator found at least 2 concrete options, and "other" got under 30% of the points.
- **w (stakes).** Set once at planning, on a labelled 0-3 scale per planned question, rising by plan. It is fixed, so lines can be compared fairly. A stakes tournament runs only as an optional final audit.
- **Planted (coherence).** For shortlisted lines only, 2 separate agents answer "did lines 1..k point to this?" Both must score ≥2 on a 0-3 scale.
- **Understood.** A reader restates the line, and it must match what the ledger intended. This guards against the math rewarding cryptic lines, which would score high just because they're unusual.

### Line score, every term on a 0-1 scale
- Suspense `S` = the stakes-weighted *mean* (not sum) of 4p(1−p) over held questions, excluding the long loop. Using the mean stops the search piling up opens.
- Close payoff `C` = Surp × w of the closed question, with +25% per extra loop closed, capped at 1.
- Open pull `P` = H × Spec × w of the new question.
- Long-loop schedule `G` = 1 − |H_long(t) − H_long(0)·(1 − t/n)|. The long loop should lose uncertainty steadily.
- `L = gates × (0.35·S + 0.30·C + 0.20·P + 0.15·G)`. The weights are starting guesses, tuned against your A/B picks.
- Gates: planted, understood, at most 3 open questions, no question held for more than 4 lines without progress. A question opened and never paid off is checked on the finished script only.

### L filters, and pairwise judges choose
L only cuts each line's candidates down to 4. Three judges then pick from those 4 by pairwise comparison, both orders, as Section 2 requires. That way the measurements' noise never picks the winner on its own.

### Honest limits
- **Strong:** T, S and the inverted U.
- **Moderate:** Surp and the bonus for closing several loops.
- **Heuristic:** the weights, the gates and the scheduled long-loop decline.
- **Bias:** forecasters and writer are all Claude, so "surprising" partly means "unusual for Claude". That's why the planted and understood gates are there.
- **Chart:** read it relative between drafts only, never as an absolute number.

## 4. Architecture

One source of truth in `core/`, and a build script produces two standalone skills. Every stage reads and writes `run/state.json`. Agents return compact JSON only.

The main model's job is a fixed loop: **script → dispatch agents → script**. It never holds the whole run in its head, which keeps its context from bloating. Line record: `{i, line, closes[], opens{id, question, options[], w}, held_back[], metrics?}`.

Two rules apply to every stage:
- **Tie-break:** better parser and planted result first, then the main model decides.
- **Fallback:** if model choice per agent isn't honoured, use one model tier with 5 forecasters instead of 3.

### writing-engine (judgment): about 15 agent calls, roughly 8-12 minutes
1. **Planners (3, different angles)** write a long-loop spine plus a question ledger. A script removes duplicates, then 2 judges in opposite orders pick the best two.
2. **Drafters (4, 2 per spine)** write the chain one line after another. They use verbalized sampling and "predict the obvious" before every close, and each has its own turn type.
3. **Loop parser (1)** checks the open/close stack. **Blind readers (2)** read line by line and mark drop-off.
4. **Main model** assembles the strongest chain. Wherever the drafts disagree, judges pick per line.
5. **One targeted revision**, a final reader check, then the format pass (reel or post).

### writing-engine-math (measured): two modes
- **Audit (default): about 30 calls, roughly 15-20 minutes.** Run the full writing-engine, then measure every line of the finished script: options, forecasts, matcher, planted, understood. That gives the stack diagram and tension chart. Only lines that fail a gate or sit in the bottom third on L get the beam treatment. Most of the measured signal for a fraction of the cost.
- **Search (full beam): about 100-130 calls, roughly 35-50 minutes, heavy on tokens.**
  - Each beat is one line. Keep 2 partial scripts.
  - Each partial script gets 2 generators × 2 candidates.
  - Measurement is batched per line: 1 enumerator, 3 forecasters, 1 matcher, then 2 planted checks on the shortlist only.
  - L cuts the candidates to 4, then pairwise judges keep the best 2.
  - Partial scripts are ranked by mean L so far.
  - Run over the whole piece: 8-14 lines for a reel, 8-15 for a post.
- **Output:** the script, plus the stack diagram (`stack.py`), the tension and stakes chart (`tension.py`) and the weakest line flagged.

## 5. Build-phase bar (cook round 2 onward)

- **Harness:** 8 test topics (4 reels, 4 posts). Baseline is plain Claude on the same topic.
- **Pass:**
  - The parser is clean on 8 of 8.
  - The skill wins at least 6 of 8 head-to-heads against baseline, judged by 3 judges in both orders with the majority deciding.
  - Your own A/B picks agree.
- **Blind-reader drop-off** is a diagnostic only, not a pass/fail.
- **Calibration:** about 20 quick A/B choices from you during the build. They become the judges' anchor examples and tune the L weights. Your picks overrule the judges.

## 6. Open questions (none blocks the build)
1. Does the measured H match your own sense of curiosity? Your A/B picks will tell us.
2. Do reels and posts need separate rubrics? Start shared, split if the scores diverge.
3. Real cost per piece: measured in build round 1. Budgets above are estimates.
4. Endings: close the long loop, or leave it open for a CTA or part 2? The planner chooses and states it in the ledger.

## 7. Source caveats
- **2026 preprints:** several sources are 2026 preprints (for example arXiv 2604.09854, 2611.00469, 2609.25010). They were checked on arXiv, but some figures came only from search snippets (flagged in 01 and 04).
- **Ely et al. formulas:** taken from the authors' slides, not the journal text.
- **Short-form retention:** almost no hard data exists. The retention bar is a proxy until real reel analytics exist.

## 8. Critic log (cook round 01)
Two critics with no other context, on different models. Between them: 12 gaps, all fixed above.
- Grouping and matching guesses: now multiple choice with a matcher.
- 3 forecasters reading 50/50: now point-spreads, giving continuous values.
- Agent budget: recounted honestly, plus an audit mode.
- Orchestration: state lives on disk.
- w: fixed at planning.
- Scales: all normalised to 0-1.
- Cryptic lines: planted and understood gates.
- Long loop: scheduled decline.
- Score vs compare: L filters, pairwise picks.
- Surprise definition: one definition.
- Tie-breaks and fallback: added.
- Pass threshold: added.
