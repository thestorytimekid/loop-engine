# Multi-agent generate-score-select pipelines for loop-based short-form writing

## Key findings

1. **A plan should come first, then picking among candidates.** Every story system with measured gains separates planning from drafting. Re3 adds reranking of continuations on top of its plan. DOC moves the creative work into a detailed outline. Agents' Room splits planning and writing across specialist agents. [source: Re3, DOC, Agents' Room; URLs below]
2. **Search over steps helps creative text, but only modestly.** In Tree of Thoughts' creative-writing task, generating 5 candidates and voting at each of 2 steps raised GPT-4 coherence scores from 6.93 (CoT) to 7.56. Humans preferred ToT over CoT 41 to 21 (38 ties). A plain iterative-refine baseline was also effective on that task. [source: Yao et al. 2023, https://arxiv.org/abs/2305.10601]
3. **The judge is the weak link.** No LLM tested correlated positively with expert creativity judgments (TTCW). LLM judges show position, verbosity and self-preference bias, and models prefer their own text partly because they recognize it. [source: Chakrabarty et al.; Zheng et al.; Panickssery et al.]
4. **Best-of-N saturates with an imperfect verifier.** The verifier's false-positive rate caps accuracy whatever the compute. The optimal number of samples is often under 10. Optimizing hard against a proxy scorer can lower true quality (Goodhart). [source: Stroebl et al. 2024; Gao et al. 2022]
5. **Diversity collapses by default.** LLM stories repeat the same plot elements across generations and across models. RLHF-tuned models homogenize co-written text. **Verbalized sampling** (asking for several candidates with probabilities) raises creative-writing diversity 1.6 to 2.1 times without needing temperature. [source: Echoes in AI; Padmakumar & He; Zhang et al. 2025]
6. **Self-critique without outside signal is unreliable.** Intrinsic self-correction can make reasoning worse. Self-reflection suffers "Degeneration of Thought", meaning the model stops producing new ideas once it is confident. Self-Refine's roughly 20% gains came on tasks where feedback was concrete. [source: Huang et al.; Liang et al.; Madaan et al.]
7. **Multi-agent works when spending tokens buys quality.** Anthropic's research system beat a single agent by 90.2% but used about 15 times the tokens of chat. Token usage alone explained 80% of the variance. Vague subagent briefs caused duplicated work. [source: Anthropic, multi-agent research system]

## Evidence by question

### 1. Generate-then-rank, self-consistency, ToT and beam search for creative text

- **Self-consistency** samples several reasoning paths and takes the majority answer. That only works when answers can be compared exactly, so open-ended text needs an LLM selector instead, as in "universal self-consistency". [source: Wang et al. 2022, https://arxiv.org/abs/2203.11171; Chen et al. 2023, https://arxiv.org/abs/2311.17311]
- **Repeated sampling.** Coverage (whether at least one sample is good) keeps rising for 4 orders of magnitude of samples. Without an automatic verifier, majority vote and reward-model selection plateau. Generation is cheap; **selection** is the bottleneck. [source: Brown et al. 2024, https://arxiv.org/abs/2407.21787]
- **ToT setup for writing.** ToT used depth 2 (plan, then passage), k = 5 candidates and breadth b = 1, with a zero-shot prompt that compares the choices and is sampled 5 times as a vote. Coherence was scored 1 to 10 by GPT-4, averaging 5 scores (SD about 0.56). [source: Yao et al. 2023 PDF, https://arxiv.org/pdf/2305.10601]
  - Lesson: **voting by comparing the choices** is cheap and fits prompt-only pipelines. Vote at the plan level, where choices matter most. [inference]
- **Re3** reranks candidate continuations for plot coherence and relevance to the premise. This added 14 points (coherent plot) and 20 points (premise relevance) in human ratings, against same-length stories from the same base model. [source: Yang et al. 2022, https://arxiv.org/abs/2210.06774] This is beat-level beam search with beam width 1, the closest precedent for a line-by-line loop beam. [inference]
- **Applying this to loops.** Each beat is a natural search step, with state = (beats so far, the currently open question). A good step has to close the parent question and open a sharper one. Both can be checked locally, which makes per-beat scoring more reliable than scoring a whole script. [inference]

### 2. Multi-agent writing systems: what worked, what failed

- **Dramatron** generates hierarchically (log line, characters, plot beats, locations, dialogue) with prompt chaining to keep long-range coherence. 15 theatre and film professionals co-wrote scripts with it and found it useful mainly as a co-creative tool. [source: Mirowski et al. 2022, https://arxiv.org/abs/2209.14958]
- **DOC** beat Re3 by 22.5 points on plot coherence, 28.2 on outline relevance and 20.7 on interestingness, by front-loading detail into the outline. [source: Yang et al. 2022, https://arxiv.org/abs/2212.10077]
- **Agents' Room** structure:
  - 4 planning agents (conflict, character, setting, plot) write to a shared scratchpad.
  - 5 writing agents (exposition through resolution) each write one section.
  - A deterministic orchestrator calls them in order.

  Results:
  - Variants with writing agents beat end-to-end baselines on all four human-rated dimensions.
  - Plan-only variants underperformed, because the single finalizer could not use the plans well.
  - Outputs were more repetitive and used more generic sentence openers than human stories.
  - The LLM judge correlated with humans at only ρ = 0.62 at system level.

  [source: Huot et al. 2024, https://arxiv.org/html/2410.02603v2]
- **Self-Refine** (one model drafts, critiques its own work and revises) gave about 20% absolute average gain over 7 tasks, including with GPT-4. [source: Madaan et al. 2023, https://arxiv.org/abs/2303.17651]
- **Reflexion** keeps textual reflections in memory and reached 91% pass@1 on HumanEval. That feedback came from external signals such as tests. [source: Shinn et al. 2023, https://arxiv.org/abs/2303.11366]
- **Without outside feedback, self-correction can degrade answers.** [source: Huang et al. 2023, https://arxiv.org/abs/2310.01798]
- **Debate.** Multi-agent debate improves reasoning and factuality [source: Du et al. 2023, https://arxiv.org/abs/2305.14325]. Self-reflection gets stuck once the model is confident ("Degeneration of Thought"). Debate needs an adaptive stop, and judges can be unfair when the agents are different LLMs. [source: Liang et al. 2023, https://arxiv.org/abs/2305.19118]
- **CritiqueLLM.** Detailed critiques work better than shallow ones as feedback, and they can improve stronger generators. [source: Ke et al. 2023, https://arxiv.org/abs/2311.18702]
- **Failure modes to design against:**
  - Critics converge on "safe" fixes, and revision loops sand off the surprising line. This follows from the homogenization and Degeneration-of-Thought evidence above, plus RLHF typicality bias. [inference]
  - Judges reward length and fluency over surprise. [source: Zheng et al. 2023, https://arxiv.org/abs/2306.05685]
  - Swapping the order of candidates changes verdicts. [source: Wang et al. 2023, https://arxiv.org/abs/2305.17926]

### 3. Getting genuinely different candidates

- **Homogenization is measurable at every level:**
  - Across generations, LLM stories reuse the same plot elements. Human plots were rarely recreated. [source: Xu et al. 2024, https://arxiv.org/abs/2501.00273]
  - Stories written with AI ideas were individually rated more creative but were more similar to each other. [source: Doshi & Hauser 2024, https://pubmed.ncbi.nlm.nih.gov/38996021/]
  - ChatGPT users produced less semantically distinct ideas than users of another tool. [source: Anderson et al. 2024, https://arxiv.org/abs/2402.01536]
- **Parallel subagents with the same prompt are effectively the same sampler.** Expect near-duplicates. [inference, consistent with Xu et al.]
- **Vary the prompt, not the decoding.** DIV-SE builds different prompts from approaches the LLM itself suggests, and gets better accuracy per unit of cost than fixed-prompt ensembling. [source: Naik et al. 2023, https://arxiv.org/abs/2310.07088]
- **Verbalized sampling.** Asking "give N candidates with probabilities" works against typicality bias, the alignment-time preference for familiar text. It gave 1.6 to 2.1 times more diversity, with larger gains for stronger models. [source: Zhang et al. 2025, https://arxiv.org/abs/2510.01171]
  - Practical variant: ask each generator for 4 to 5 candidates, including at least two low-probability ones. [inference]
- **How to assign diversity across agents:**
  - Give each generator a different **turn type** for how its line closes the open question: reversal, escalation, reveal of motive, reframe of a character, or time jump.
  - Also give each a different **forbidden move**.
  - This is more reliable than personas alone, because a persona changes voice more than structure. [inference]
- **Kill duplicates before judging.** Have a deterministic script cluster candidates by their open question, so judges never spend votes on near-duplicates. [inference]

### 4. Cost and latency

- **Spend:**
  - Multi-agent setups use about 15 times the tokens of chat.
  - Lead agents should launch 3 to 5 subagents in parallel, which cut research time by up to 90%.
  - Effort scaling rules worked: 1 agent for simple tasks, 2 to 4 for comparisons, 10 or more for complex work.
  - Spawning 50 subagents for simple queries was an observed failure.

  [source: Anthropic, https://www.anthropic.com/engineering/multi-agent-research-system]
- **Simplicity first.** Use evaluator-optimizer loops only when the criteria are clear and feedback measurably helps. Use "voting" parallelization for confidence and "sectioning" for focus. [source: Anthropic, https://www.anthropic.com/engineering/building-effective-agents]
- **Diminishing returns:**
  - With an imperfect verifier, the best N is often under 10. [source: Stroebl et al. 2024, https://arxiv.org/abs/2411.17501]
  - Best-of-n against a proxy reward over-optimizes as n grows. [source: Gao et al. 2022, https://arxiv.org/abs/2210.10760]
  - Our scorer is a fallible LLM. Keep N per decision around 4 to 8 and spend the extra budget on **independent judges** rather than more candidates. [inference]
- **Batching.**
  - Batch scoring: one judge sees all candidates for a step. Comparing side by side is better calibrated than scoring each alone, and it cuts the agent count. Run 2 judges on opposite orderings to cancel position bias.
  - Do not batch generation across angles. Putting all angles in one context homogenizes them.

  [inference, supported by Wang et al. 2023 on order effects]
- **Platform facts (Claude Code):**
  - Each subagent has its own context window and system prompt, and can be assigned a cheaper model.
  - At least 20 background subagents can run at once by default.
  - Nesting is allowed up to 3 levels.
  - Results return to the parent as a text summary or completion notice.

  [source: https://code.claude.com/docs/en/sub-agents]
  - So all JSON must be parsed from text. Ask for a single fenced JSON block and validate it with a script. [inference]

## Proposed topologies

Shared rules, all [inference]:
- Every critic is **zero-context**. It sees only the artifact and the rubric, never the brief's "intent" or the other agents' reasoning.
- Candidates are anonymized (A, B, C…) and shuffled for each judge.
- The main model is the only writer of the final text.

### Topology A, "Spine-Fanout-Tribunal" (judgment variant), about 16 agents, 5 serial rounds

```
Main: brief -> angle list (5 turn-type/angle assignments)
R1  [Spine Planner x3]  each: 2 long-loop spines via verbalized sampling   -> 6 spines
    script: dedupe by payoff
R2  [Spine Judge x3]    zero-context, shuffled; rank + pairwise reasons   -> Borda top-2
R3  [Drafter x4]        2 per spine, different register/forbidden move     -> 4 full scripts
R4  [Stack Parser x1]   all 4 drafts: per line {closes?, opens?, question}
    [Blind Reader x4]   one per draft, line-by-line, predicts next line   -> surprise map
R5  Main writes final from best draft + fix list
    [Blind Reader x1]   final check; at most 1 revise loop
```

Spine schema:
```json
{"spine_id":"S1","angle":"reveal_of_motive","hook":"...","long_loop_question":"...",
 "payoff":"...","beats":[{"n":1,"line_gist":"...","opens":"..."}],"probability":0.12}
```

Stack Parser schema, one entry per line:
```json
{"draft":"B","lines":[{"i":3,"text":"...","closes_question_of":2,"close_type":"real|dodge|none",
 "opens":"...","stakes_vs_prev":"higher|same|lower","long_loop_status":"open|closed"}],
 "breaks":[{"i":5,"problem":"opens nothing"}]}
```

Blind Reader schema:
```json
{"draft":"B","per_line":[{"i":2,"my_question":"...","predicted_next":"...","surprise_0_5":4,
 "still_watching":true}],"drop_off_line":null,"verdict":"..."}
```

### Topology B, "Loop Beam" (math variant), about 30 to 36 agents, 2 serial rounds per depth

```
Main: brief -> Planner x1 (hook + long-loop payoff, 3 options) -> Judge x2 pick 1
for depth d in 1..D (D = 5 to 7 beats):
   [Beat Generator x B]  one per surviving beam; K=4 next-line candidates each,
                         each tagged with an assigned turn type + verbalized probability
   script: dedupe -> up to B*K candidates
   [Beat Scorer x2]      zero-context, both see ALL candidates, opposite order
   script: score = w1*close + w2*surprise + w3*escalation + w4*open_sharpness
                   - λ*similarity_to_kept_beams ; hard gates (close=0 or words>limit -> drop)
           keep top B (B=3)
final: Stack Parser x1 + Blind Reader x2 on top-2 complete beams -> Main writes
```

Agent count: about 3 + D×(3+2) + 3, so 28 at D = 5 and 38 at D = 7. To halve it, use 2 beats per step. The full beat chain at each depth is: what the parent opened, then the candidate, then what the candidate opens. Run a long-loop check at each depth: "Is the spine question still unanswered? Did this beat move toward the payoff?"

Beat Scorer schema:
```json
{"step":3,"scores":[{"cand":"C2","closes_parent_0_5":4,"close_is_unexpected_0_5":3,
 "opens_new_0_5":5,"stakes_up_0_5":4,"plausible":true,"long_loop_intact":true,
 "one_line_reason":"..."}]}
```

The script, not an LLM, does the arithmetic, normalization and averaging of the two judges. Use ranks within each step rather than raw values, because the absolute scales of LLM scores drift [inference].

### Topology C, "Lean Tournament" (fast mode), about 8 agents, 3 serial rounds

```
[Drafter x5, one angle each, VS inside] -> script dedupe
-> [Pairwise Judge x2, opposite order, knockout bracket] -> Main writes
-> [Blind Reader x1] check
```

## What this means for the skill

- **Put the compute into planning and selection, not into long revision loops.**
  - Plan-level choices drive quality (DOC, Agents' Room).
  - Revision loops risk making the text blander (Self-Refine needs concrete feedback; intrinsic self-correction can hurt).
  - Cap revision at one targeted pass driven by the Stack Parser and Blind Reader findings. [inference from cited sources]
- **Assign diversity explicitly.** Each generator gets a different turn type, angle and forbidden move, and must use verbalized sampling. Then dedupe with a script. Never fan out the same prompt.
- **Make critics structural, not aesthetic.**
  - LLMs judge "creativity" poorly (TTCW) but can check structure well.
  - Phrase rubric items as local, checkable predicates: "does line i answer the question line i−1 raised?" or "what question is the reader holding now?"
  - "Surprise" comes from the Blind Reader's failed predictions, not from a judge's opinion.
- **De-bias every judgment.**
  - Use shuffled anonymous labels, two judges on opposite orderings, and comparative scoring over all candidates in one view.
  - Have the script aggregate ranks.
  - Generator and judge should be different calls, and ideally the judge is never shown which candidate came from the main model's own draft (self-preference).
- **Keep N small.** 4 to 6 candidates per decision and 2 to 3 judges; more raises Goodhart risk.
- **Brief subagents completely.** Each brief carries the objective, the exact JSON schema, its boundaries and its assigned angle, since vague briefs cause duplicate work (Anthropic).
- **Default to A, offer C for quick posts, and use B only for the math variant.**

## Open questions

- Does the Blind Reader's "predicted_next vs actual" surprise signal match human retention? It needs a small human A/B on about 20 scripts, in line with Anthropic's advice to start evals with roughly 20 cases.
- What are the best weights w1 to w4 and λ in Topology B? Fit them by checking which beams humans prefer.
- Should judges run on a different model (for example Sonnet judging Opus drafts) to reduce self-preference? The evidence suggests yes, but it is untested here.
- Will a beat-level beam produce locally great but globally disjointed scripts? This needs measuring, and per-depth long-loop gating is the proposed fix.
- How much does verbalized sampling's diversity gain survive when a strict loop constraint is applied?

## Sources with URLs

1. Anthropic, "How we built our multi-agent research system": https://www.anthropic.com/engineering/multi-agent-research-system
2. Anthropic, "Building effective agents": https://www.anthropic.com/engineering/building-effective-agents
3. Claude Code subagents docs: https://code.claude.com/docs/en/sub-agents
4. Yao et al. 2023, Tree of Thoughts: https://arxiv.org/abs/2305.10601
5. Wang et al. 2022, Self-Consistency: https://arxiv.org/abs/2203.11171
6. Chen et al. 2023, Universal Self-Consistency: https://arxiv.org/abs/2311.17311
7. Brown et al. 2024, Large Language Monkeys: https://arxiv.org/abs/2407.21787
8. Stroebl et al. 2024, Inference Scaling fLaws: https://arxiv.org/abs/2411.17501
9. Gao, Schulman, Hilton 2022, Reward model overoptimization: https://arxiv.org/abs/2210.10760
10. Yang et al. 2022, Re3: https://arxiv.org/abs/2210.06774
11. Yang et al. 2022, DOC: https://arxiv.org/abs/2212.10077
12. Mirowski et al. 2022, Dramatron: https://arxiv.org/abs/2209.14958
13. Huot et al. 2024, Agents' Room: https://arxiv.org/abs/2410.02603
14. Madaan et al. 2023, Self-Refine: https://arxiv.org/abs/2303.17651
15. Shinn et al. 2023, Reflexion: https://arxiv.org/abs/2303.11366
16. Huang et al. 2023, LLMs cannot self-correct reasoning yet: https://arxiv.org/abs/2310.01798
17. Du et al. 2023, Multiagent debate: https://arxiv.org/abs/2305.14325
18. Liang et al. 2023, Divergent thinking via multi-agent debate: https://arxiv.org/abs/2305.19118
19. Ke et al. 2023, CritiqueLLM: https://arxiv.org/abs/2311.18702
20. Chakrabarty et al. 2023, Art or Artifice (TTCW): https://arxiv.org/abs/2309.14556
21. Zheng et al. 2023, Judging LLM-as-a-judge: https://arxiv.org/abs/2306.05685
22. Wang et al. 2023, LLMs are not fair evaluators: https://arxiv.org/abs/2305.17926
23. Panickssery et al. 2024, LLM evaluators favor their own generations: https://arxiv.org/abs/2404.13076
24. Xu et al. 2024, Echoes in AI: https://arxiv.org/abs/2501.00273
25. Doshi & Hauser 2024, GenAI and collective diversity: https://pubmed.ncbi.nlm.nih.gov/38996021/
26. Anderson et al. 2024, Homogenization effects of LLMs on creative ideation: https://arxiv.org/abs/2402.01536
27. Padmakumar & He 2023, Does writing with LMs reduce content diversity?: https://arxiv.org/abs/2309.05196
28. Naik et al. 2023, Diversity of Thought (DIV-SE): https://arxiv.org/abs/2310.07088
29. Zhang et al. 2025, Verbalized Sampling: https://arxiv.org/abs/2510.01171
