# LLM Judges for Open/Close Loop Writing: Reliability and Design

## Key findings

1. **Pairwise beats absolute scoring for subjective quality, but only if you swap positions.** Strong judges agree with human experts on pairwise preferences about as often as humans agree with each other (about 85% vs 81-82% on non-tie MT-Bench votes). However, verdicts often flip when the two answers swap places. GPT-4 kept the same verdict after a swap only 65% of the time [source: Zheng et al. 2023, https://arxiv.org/abs/2306.05685].
2. **On creative writing, judges are much weaker than on chat or QA.** The best off-the-shelf judge matched human story preferences 73% of the time on LitBench, and trained pairwise reward models reached 78% [source: Fein et al. 2025, https://arxiv.org/abs/2507.00769]. On the expert-designed TTCW creativity tests, LLM judges correlated with experts at close to zero [source: Chakrabarty et al. 2024, https://arxiv.org/abs/2309.14556].
3. **LLMs can tell that a text is trying to create suspense, but they cannot track how much suspense it has, or how suspense rises and falls, the way humans do** [source: 2025 suspense replication study, https://arxiv.org/abs/2508.15794]. A "tension curve" produced by an LLM should therefore be treated as a relative signal, not a measurement.
4. **Predicting engagement from text alone is weak.** Pure-LLM methods could not reliably pick the winning Upworthy headline, and prompting reportedly topped out around 65% on pairs [source: Ye, Yoganarasimhan & Zheng, LOLA, https://arxiv.org/abs/2406.02611]. A single generic-reader prompt ranked headlines *better* than a ten-persona panel [source: https://arxiv.org/abs/2609.25010].
5. **Judges favour their own writing and "familiar" (low-perplexity) text, and they bunch their scores on a few values.** Self-preference grows with how well a model recognises its own outputs [source: Panickssery et al. 2024, https://arxiv.org/abs/2404.13076]. GPT-4 favoured low-perplexity summaries more than experts did and showed round-number score bias [source: Stureborg et al. 2024, https://arxiv.org/abs/2405.01724]. Non-expert humans and LLM judges both rated LLM stories as more creative than human ones, while experts did not [source: Ismayilzada et al. 2024, https://arxiv.org/abs/2411.02316].
6. **Fixes with evidence behind them:**
   - Swap positions and treat split verdicts as ties [source: Zheng 2023; Wang et al. 2023, https://arxiv.org/abs/2305.17926].
   - Use a panel of judges from different model families [source: Verga et al. 2024, https://arxiv.org/abs/2404.18796].
   - Have the judge explain before it rates, rather than outputting a bare number [source: Chiang & Lee 2023, https://arxiv.org/abs/2310.05657].
   - Use short scales: 0-5 aligned best with humans and 0-10 worst [source: https://arxiv.org/abs/2601.03444].
   - Use reference answers and rubrics [source: Prometheus, https://arxiv.org/abs/2310.08491].
   - Aggregate pairwise results with Bradley-Terry rather than online Elo [source: Chatbot Arena, https://arxiv.org/abs/2403.04132].

## Evidence by question

### 1. LLM-as-a-judge formats

- **Zheng et al. (MT-Bench)** define three formats: pairwise comparison, single-answer grading and reference-guided grading [source: https://arxiv.org/abs/2306.05685].
  - Pairwise catches small differences but grows quadratically with the number of candidates. Single-answer grading scales but misses fine differences.
  - Position consistency was 65% for GPT-4, 46% for GPT-3.5 and 24% for Claude-v1. Few-shot examples raised it to 77.5%, 55% and 64%.
  - A "repetitive list" padding attack fooled GPT-3.5 and Claude-v1 91% of the time but GPT-4 only 9%.
  - Self-enhancement was about +10% win rate for GPT-4 and +25% for Claude-v1.
  - On maths, the GPT-4 judge failed 70% of the time with the default prompt, 30% with chain-of-thought and 15% when given a reference answer.
- **G-Eval** asks the model to generate evaluation steps (auto-CoT), fill in a form, and then takes a probability-weighted average over the score tokens. It reached Spearman 0.514 with humans on summarisation. The authors also warn that LLM judges may favour LLM-written text [source: Liu et al. 2023, https://arxiv.org/abs/2303.16634].
  - The probability weighting needs token log-probabilities, which a Claude Code subagent cannot read. Repeated sampling with a mean or median is the practical substitute [inference].
- **Prometheus** showed that a rubric plus a reference answer scored 5 makes evaluation much better. With hand-written rubrics it reached Pearson 0.897 with humans, on par with GPT-4 [source: Kim et al. 2023, https://arxiv.org/abs/2310.08491].
- **Which format suits creative writing.** LitBench frames the task as pairwise comparison and still tops out at 73-78% agreement [source: https://arxiv.org/abs/2507.00769]. PairS reports that uncertainty-guided pairwise ranking clearly beats direct scoring on long-form generation and produces more transitive rankings [source: Liu et al. 2024, https://arxiv.org/abs/2403.16950]. Taken together: use pairwise comparison for "which line is better", and categorical or binary pointwise checks for structural properties [inference].

### 2. Self-preference, score compression, miscalibration

- **Self-preference.** GPT-4, GPT-3.5 and Llama 2 favoured their own summaries, and the strength of that bias rose linearly with self-recognition ability [source: https://arxiv.org/abs/2404.13076]. A follow-up reports that long reasoning before the verdict reduces harmful self-preference [source: https://arxiv.org/abs/2504.03846].
  - This matters directly for our skill: Claude would write the lines and Claude would judge them [inference].
- **Score compression.**
  - Judges overuse certain scores and round numbers, give different scores for prompt changes that humans would consider irrelevant, and prefer familiar, low-perplexity text [source: https://arxiv.org/abs/2405.01724].
  - Scale choice changes absolute agreement with humans even when each group is internally reliable. 0-5 was best and 0-10 consistently worst [source: https://arxiv.org/abs/2601.03444].
  - Rubric order, score labels and the score of the reference answer all shift judge scores [source: https://arxiv.org/abs/2506.22316].
  - Familiarity bias is a specific risk for our task. Surprise is what we want, and surprise is by definition high-perplexity, so a judge may systematically under-reward the most surprising "close" [inference].
- **Self-inconsistency.** Repeated runs of the same judge agree poorly with each other. On MT-Bench, Krippendorff's alpha across three runs was 0.27-0.56. Turning off sampling makes outputs identical but lowers agreement with humans [source: Haldar & Hockenmaier 2025, https://arxiv.org/abs/2510.27106].
- **Fixes with evidence:**
  - **Swap positions and calibrate across orders** (Balanced Position Calibration). **Ask for several pieces of evidence before the rating** (Multiple Evidence Calibration) [source: https://arxiv.org/abs/2305.17926].
  - **Use a panel of three small judges from different model families.** This beat a single GPT-4 judge on human correlation, reduced intra-model bias and cost seven times less [source: https://arxiv.org/abs/2404.18796].
  - **Explain or analyse, then rate.** This beat number-only output. G-Eval's auto-generated evaluation steps did *not* reliably help, partly because they mostly restated the criteria [source: https://arxiv.org/abs/2310.05657].
  - **Anchors in comparative scoring.** When comparing against a fixed anchor, a middling anchor is informative and a best or worst anchor is not. The choice of anchor mattered about as much as the choice of judge model [source: https://arxiv.org/abs/2603.16848].

### 3. Can LLMs predict interest, suspense, curiosity?

- **Suspense.**
  - Wilmot & Keller modelled sentence-level suspense as uncertainty reduction over a language model's story representations and got near-human accuracy against human sentence-by-sentence annotations [source: https://aclanthology.org/2020.acl-main.161/].
  - Simply asking LLMs to rate suspense is weaker. They detect suspense intent but fail on relative levels and on how suspense changes over time [source: https://arxiv.org/abs/2508.15794].
  - Lesson: a model-derived number such as "how many plausible next lines are there" is more principled than a model's self-reported suspense rating [inference].
- **Engagement from expectations.** Using LLM-generated imagined continuations to model readers' forward-looking expectations explained reading engagement beyond the content already read [source: Fong & Gui, https://arxiv.org/abs/2412.15239]. This is the closest empirical support for "open loops drive continued reading" [inference].
- **Reader dynamics.** A small model trained to predict low-dimensional reader-response trajectories, used to steer a writer LLM, improved fidelity to human stories by 12-35%. The authors note that LLM stories lack engaging reader dynamics [source: https://arxiv.org/abs/2611.00469].
- **Click-through and virality.**
  - LLMs alone are poor at picking Upworthy winners [source: https://arxiv.org/abs/2406.02611].
  - LLM agents predicting individual reactions to posts were beaten by TF-IDF classifiers [source: https://arxiv.org/abs/2604.19787].
  - Zero-shot LLMs underperformed BERT at predicting engagement actions on X [source: https://arxiv.org/abs/2502.12073].
- **Creativity.**
  - TTCW: experts agreed only moderately with each other (Fleiss kappa 0.41). LLM judges were near zero against experts. Human New Yorker stories passed 84.7% of tests vs 28-30% for GPT-4 and Claude stories [source: https://arxiv.org/abs/2309.14556].
  - LLM judges and non-experts overrate LLM stories [source: https://arxiv.org/abs/2411.02316].
  - LLMs are good at system-level story ranking but weak per story, and they struggle to explain their ratings [source: Chhun et al., https://arxiv.org/abs/2405.13769].

### 4. Simulating a reader

- No study we found validates line-by-line drop-off prediction by an LLM. Psycholinguistic work shows LLM predictability tracks word-level reading time [source: https://arxiv.org/abs/2311.07484], but that is processing effort, not abandonment [inference].
- The persona evidence cuts against elaborate panels. A generic reader beat a ten-persona panel at headline ranking, with Kendall tau gaps of +0.22 and +0.26 and top-1 of 55-62% vs 39-42% [source: https://arxiv.org/abs/2609.25010]. Richer personas did not reliably improve engagement prediction [source: https://arxiv.org/abs/2606.18263].
- The main failure we expect is "I'd keep reading" acquiescence. This follows from the same skew toward favourable scores and familiar text [inference from https://arxiv.org/abs/2405.01724]. It is better to have the reader *do a task* whose output can be checked:
  - state the question it is currently holding;
  - predict the next line;
  - spend a fixed budget of "swipes".

  Swipes should be read from those outputs, not from a self-reported "would you continue" [inference].

### 5. Turning judgments into numbers

- **Bradley-Terry over Elo.** Arena moved from online Elo to Bradley-Terry because Elo depends on battle order and is noisy [source: https://arxiv.org/abs/2403.04132].
- **Avoid all-pairs comparisons.** Uncertainty-guided search (PairS) gets a maximum-likelihood ranking without comparing every pair [source: https://arxiv.org/abs/2403.16950].
- **Measure agreement with the right statistic.**
  - Use ICC or Krippendorff's alpha for absolute agreement. Pearson hides calibration shifts [source: https://arxiv.org/abs/2601.03444].
  - Use Cohen's kappa for the user against the judge on categorical labels, and Kendall tau for rankings [inference].
- **How many judges.** Three different-family judges beat one big judge [source: https://arxiv.org/abs/2404.18796]. Self-reliability estimates were stable from 3 to 5 runs [source: https://arxiv.org/abs/2510.27106]. Start with 3 judges × 2 orders = 6 verdicts per pair, and add more only if agreement is low [inference].
- **Calibrating to the user.**
  - Criteria drift: people refine what they mean by "good" while grading, so rubrics must be revised after the user rates real outputs [source: Shankar et al. 2024, https://arxiv.org/abs/2404.12272].
  - A 13B model matched GPT-4 when given rubrics plus reference answers [source: https://arxiv.org/abs/2310.08491]. So the user's rated examples should become the rubric's anchor examples [inference].
  - Process: hold out part of the user's ratings, then check judge-vs-user agreement against how consistent the user is with themselves when re-rating a repeat subset [inference].

## Judge designs

These are all [inference], built from the findings above. Shared rules for every judge:

- No authorship information.
- Lines normalised to plain text.
- Evidence fields come before scores.
- Categorical anchors, never 1-10.
- Temperature above 0, with k samples aggregated by median or majority.

### A. Loop parser (pointwise, categorical)

Prompt structure:

1. Definitions of OPEN (raises a question the reader now wants answered), CLOSE (answers a previously opened question) and BOTH. Give two labelled example lines for each label.
2. The script, with each line numbered.
3. Instructions:
   - Maintain a ledger of open questions.
   - For each line, quote the exact question it closes (by ID) and phrase the question it opens as a literal question ending in "?".
   - If you cannot write the question, the line does not open one.

```json
{"lines":[{"i":3,"closes":["Q2"],"close_type":"expected|unexpected|none",
"opens":{"id":"Q4","question":"Why would a bank refuse free money?","specificity":"vague|specific|pointed"},
"label":"open|close|both|neither"}],
"ledger_end":[{"id":"Q4","status":"open"}],"dangling":["Q1"]}
```

### B. Line scorer (pointwise, 0-3 anchored, used as a filter, not a ranker)

Prompt structure:

- Context: the previous lines plus the parser's ledger.
- Candidate: a single line.
- Four dimensions, each 0-3, and each level has a one-sentence definition plus an anchor line taken from the user's rated examples:
  - **surprise_of_close**: is the answer real but not the one the reader predicted?
  - **specificity_of_open**
  - **stakes_delta**: is the new question higher-stakes than the last?
  - **coherence**
- Before scoring, the judge must write its **predicted_next** (the most likely next line it expected before seeing the candidate). This turns surprise into a comparison against its own prediction rather than a feeling.

```json
{"predicted_next":"...","evidence":{"close":"...","open":"...","stakes":"..."},
"scores":{"surprise_of_close":2,"specificity_of_open":3,"stakes_delta":1,"coherence":3},
"hard_fail":null}
```

### C. Pairwise comparer (the main ranker for beam search)

Prompt structure:

- Shared context, then candidate lines A and B.
- The criterion: "after this line, which leaves the reader with a sharper, higher-stakes question while having paid off the previous one?"
- Each candidate must get **two evidence bullets** before the verdict.
- A tie is allowed.
- Every pair is run as A/B and B/A. A verdict that flips counts as a tie.

```json
{"evidence_A":["...","..."],"evidence_B":["...","..."],
"winner":"A|B|tie","margin":"slight|clear|decisive"}
```

### D. Blind reader (evaluation-time only)

Prompt structure:

- Reveal one line per turn.
- Persona: a single generic scroller (no demographic panel), told that "most viewers leave within the first three lines; you have 2 swipes to spend across 10 scripts".
- Each turn the reader must output:
  - the question it is holding, verbatim (or "none");
  - its guess at the next line;
  - curiosity on a 0-3 scale;
  - whether it swipes now.
- Scoring is derived:
  - drop-off = the first line where held_question is "none" *or* swipe is true;
  - its next-line guess is checked against the real next line, giving a surprise measure the reader cannot inflate.

```json
{"i":4,"held_question":"What did the bank do with the money?","next_line_guess":"...",
"curiosity":"0|1|2|3","swipe":false,"why_one_clause":"..."}
```

### Math variant

- Beam score is the sum of Bradley-Terry log-strengths from the pairwise comparer, gated by the line scorer's hard_fail.
- Tension curve per line: (number of open ledger questions weighted by specificity) + stakes rank.
- Plot the tension curve only as ranks or relative values across drafts. Never compare raw values between scripts [inference from https://arxiv.org/abs/2508.15794].

## What this means for the skill

- Rank, don't rate. Use pairwise comparisons with position swaps, aggregate them with Bradley-Terry, and keep pointwise scores for structural gates (the parser and hard fails).
- Fight self-preference structurally. Claude Code subagents are all Claude, so mix model tiers (Haiku, Sonnet, Opus) and judge prompts. Strip stylistic tells before judging. Weight evidence-first reasoning [source: https://arxiv.org/abs/2504.03846; inference].
- Make surprise measurable: compare against the judge's own predicted next line instead of asking "how surprising is this?" [inference, motivated by https://aclanthology.org/2020.acl-main.161/].
- The user is the ground truth. Collect about 30-50 user pairwise choices and 10-20 lines with labels. Turn them into rubric anchors. Report judge-user agreement (kappa or tau) next to the user's own consistency on re-rated repeats, and revise the rubric for criteria drift [inference; https://arxiv.org/abs/2404.12272].
- Expect a ceiling of roughly 70-80% agreement with human taste on creative pairs. Treat judge wins under "clear" margin as noise [inference from https://arxiv.org/abs/2507.00769].

## Open questions

- Does the familiarity bias penalise the most surprising "closes"? Test this by correlating judge scores with line perplexity proxies on user-rated lines.
- Is "can the reader state a held question" a valid proxy for retention? It needs a check against real reel retention curves if the user has analytics.
- How much do Claude-only panels lose compared with cross-family panels? Run a one-off check with a non-Claude model if one is available.
- What is the best anchor line for comparative scoring? The evidence says a mid-quality one, but how do we pick it from the user's examples?
- Will written posts and spoken reels need separate rubrics?

## Sources with URLs

1. Zheng et al. 2023, Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena: https://arxiv.org/abs/2306.05685
2. Liu et al. 2023, G-Eval: https://arxiv.org/abs/2303.16634
3. Kim et al. 2023, Prometheus: https://arxiv.org/abs/2310.08491
4. Wang et al. 2023, Large Language Models are not Fair Evaluators: https://arxiv.org/abs/2305.17926
5. Panickssery, Bowman & Feng 2024, LLM Evaluators Recognize and Favor Their Own Generations: https://arxiv.org/abs/2404.13076
6. Do LLM Evaluators Prefer Themselves (2025): https://arxiv.org/abs/2504.03846
7. Stureborg et al. 2024, LLMs are Inconsistent and Biased Evaluators: https://arxiv.org/abs/2405.01724
8. Chiang & Lee 2023, A Closer Look into Automatic Evaluation Using LLMs: https://arxiv.org/abs/2310.05657
9. Verga et al. 2024, Replacing Judges with Juries (PoLL): https://arxiv.org/abs/2404.18796
10. Grading-scale and human-LLM alignment (2026): https://arxiv.org/abs/2601.03444
11. Evaluating Scoring Bias in LLM-as-a-Judge (2025): https://arxiv.org/abs/2506.22316
12. Haldar & Hockenmaier 2025, Rating Roulette: https://arxiv.org/abs/2510.27106
13. Mediocrity is the Key for LLM-as-a-Judge Anchor Selection: https://arxiv.org/abs/2603.16848
14. Chakrabarty et al. 2024, Art or Artifice (TTCW): https://arxiv.org/abs/2309.14556
15. Ismayilzada, Stevenson & van der Plas 2024, Evaluating Creative Short Story Generation: https://arxiv.org/abs/2411.02316
16. Fein et al. 2025, LitBench: https://arxiv.org/abs/2507.00769
17. Chhun et al. 2024, Do Language Models Enjoy Their Own Stories?: https://arxiv.org/abs/2405.13769
18. Wilmot & Keller 2020, Modelling Suspense as Uncertainty Reduction: https://aclanthology.org/2020.acl-main.161/
19. Do LMs agree with humans on suspense (2025): https://arxiv.org/abs/2508.15794
20. Fong & Gui, Modeling Story Expectations to Understand Engagement: https://arxiv.org/abs/2412.15239
21. Trajectory-guided story generation / readerly dynamics: https://arxiv.org/abs/2611.00469
22. Ye, Yoganarasimhan & Zheng, LOLA (Upworthy headlines): https://arxiv.org/abs/2406.02611
23. Synthetic personas vs generic reader, headline ranking: https://arxiv.org/abs/2609.25010
24. Persona complexity and engagement prediction: https://arxiv.org/abs/2606.18263
25. Persona agents predicting post reactions: https://arxiv.org/abs/2604.19787
26. Can LLMs Simulate Social Media Engagement?: https://arxiv.org/abs/2502.12073
27. Psychometric Predictive Power of LLMs (reading times): https://arxiv.org/abs/2311.07484
28. Chiang et al. 2024, Chatbot Arena (Bradley-Terry): https://arxiv.org/abs/2403.04132
29. Liu et al. 2024, PairS (Aligning with Human Judgement): https://arxiv.org/abs/2403.16950
30. Shankar et al. 2024, Who Validates the Validators? (criteria drift): https://arxiv.org/abs/2404.12272
