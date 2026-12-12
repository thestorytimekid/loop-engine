# 01: How LLMs generate text, and what that means for open-and-close-loop writing

## Key findings

1. **The hypothesis holds up and has direct evidence.** Several groups find that LLM stories resolve uncertainty too early. Zero-shot LLMs "collapse narrative tension through premature resolution": where professional authors leave threads partly open, LLMs close them almost at once [source: Sui et al. 2026, Spoiler Alert, https://arxiv.org/abs/2604.09854]. LLMs also bring turning points in earlier and write less suspense and fewer setbacks than humans [source: Tian et al. 2024, EMNLP, https://arxiv.org/abs/2407.13248]. In a reader-question study, an off-the-shelf GPT writer answered the central question in the very next segment, while the human story kept it open [source: Li et al. 2026, Steering Readerly Dynamics, https://arxiv.org/html/2611.00469].
2. **Post-training makes predictability worse.** RLHF cuts output diversity compared with SFT [source: Kirk et al. 2024, ICLR, https://arxiv.org/abs/2310.06452]. Aligned models settle into low-entropy "attractor states" [source: Mohammadi 2024, https://arxiv.org/abs/2406.05587], and base models beat their aligned versions on randomness and creative originality [source: West & Potts 2025, https://arxiv.org/abs/2505.00047]. One root cause is typicality bias in the preference data: annotators reward familiar text [source: Zhang et al. 2025, Verbalized Sampling, https://arxiv.org/abs/2510.01171].
3. **The gap is measurable and large.** Human fiction is 2 to 4 times more surprising, by negative log-likelihood, than model continuations of the same context. Instruct and "thinking" variants widen the gap, and the gap is biggest in creative writing [source: Sui 2026, https://arxiv.org/abs/2602.16162].
4. **Temperature is not the fix, and Claude Code cannot set it anyway.** Higher temperature gives only a weak gain in novelty and costs coherence [source: Peeperkorn et al. 2024, https://arxiv.org/abs/2405.00492]. Without logit access, diversity has to come from the prompt and the pipeline.
5. **Verbalized sampling is the best-supported prompt-only method for getting off the mode.** It asks for N candidates with probabilities, or for candidates from the low-probability tail. It gives 1.6 to 2.1 times more diversity in creative writing with little or no quality loss, and the gains are larger on stronger models [source: Zhang et al. 2025, https://arxiv.org/html/2510.01171v3].
6. **Planning works when the plan says what to withhold.** Plain outlines improve coherence (Re3, DOC). Tension improves when the plan specifies, beat by beat, what is revealed versus withheld and how stakes rise. In one study this raised late-story tension for Claude Sonnet 4.6 from 0.137 to 0.340 [source: Sui et al. 2026, https://arxiv.org/html/2604.09854v2]. Suspense planning built around a goal, possible actions and the reasons each could fail also beat baselines [source: Xie & Riedl 2024, EACL, https://arxiv.org/abs/2402.17119].
7. **Examples steer harder than rules, and models copy them.** Anthropic calls examples "one of the most reliable ways" to steer format, tone and structure [source: Anthropic prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices]. OpenAI warns that models reuse sample phrases word for word unless told to vary them [source: OpenAI GPT-4.1 guide, https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide].
8. **LLM judges cannot be trusted to grade tension.** LLM judges rate zero-shot AI stories above New Yorker stories on EQ-Bench [source: Sui et al. 2026, https://arxiv.org/abs/2604.09854]. Non-experts and LLMs rate LLM stories as more creative, while experts do not [source: Ismayilzada et al. 2025, https://arxiv.org/abs/2411.02316]. LMs can tell that a text is trying to be suspenseful, but they misjudge how much suspense it has and how it rises and falls [source: Matlin et al. 2025, COLM, https://arxiv.org/abs/2508.15794]. A critic step needs a mechanical test, not "rate the tension 1-10."

## Evidence by question

### 1. Next-token prediction, sampling, and regression to the mode

- At each step an LLM outputs a probability distribution over the next token. Decoding then picks from it: greedy, or sampling shaped by temperature, top-k or top-p. Maximising likelihood produces bland, repetitive text, and human text does not sit on the highest-probability path. That gap is why nucleus (top-p) sampling exists [source: Holtzman et al. 2020, ICLR, https://arxiv.org/abs/1904.09751].
- The loop rule asks, at each line, for an answer the reader did not predict. That is a low-probability continuation, so at the sentence level it runs directly against likelihood maximisation [inference].
- RLHF narrows the distribution. Kirk et al. find that RLHF generalises better than SFT but significantly reduces per-input and cross-input diversity [source: https://arxiv.org/abs/2310.06452]. Aligned Llama-2 models show lower token entropy and clustered embeddings [source: https://arxiv.org/abs/2406.05587]. Aligned models favour "7" in random-number tasks, play more predictable game strategies, and trade poetic originality for pleasantness [source: https://arxiv.org/abs/2505.00047].
- Typicality bias is the mechanism. When responses tie on quality, annotators pick the more familiar one, and the reward model learns "typical = good." Zhang et al. estimate this bias at alpha ≈ 0.57 to 0.65 in HelpSteer [source: https://arxiv.org/html/2510.01171v3].
- Even after sampling, the output stays predictable. Across 28 models, human New Yorker and Tell-Me-A-Story continuations had 2.8 to 8.8 times the perplexity of model continuations. Reasoning variants did not close the gap [source: https://arxiv.org/html/2602.16162v1].
- Anthropic says the same about Claude in its official docs. Its sample prompt says Claude tends "to converge toward generic, 'on distribution' outputs," and that it keeps converging on the same choices across generations [source: Anthropic best practices, frontend section, URL above]. The pattern is admitted in Claude's own docs and should be assumed for writing too [inference].
- Content homogenisation carries over to people. Writers who co-wrote with InstructGPT, though not with base GPT-3, produced less diverse essays [source: Padmakumar & He 2024, ICLR, https://arxiv.org/abs/2309.05196].

### 2. Instructions vs. examples, negative framing

- **Examples are strong steering signals.** Min et al. showed that the format and input distribution of demonstrations drive few-shot gains even when the labels are wrong [source: https://arxiv.org/abs/2202.12837]. Models copy the surface of examples more readily than their deeper logic [inference from Min et al.].
- **Many-shot can override priors.** With hundreds of examples in a long context, ICL overrides pretraining biases that few-shot cannot [source: Agarwal et al. 2024, NeurIPS, https://arxiv.org/abs/2404.11018]. The skill could carry 15 to 40 annotated loop chains rather than 3 [inference].
- **Anthropic's guidance:** use 3 to 5 examples that are relevant, diverse and wrapped in `<example>` tags. Make them vary "enough that Claude doesn't pick up unintended patterns." Explain why a rule exists, since context improves targeting. Tell Claude what to do instead of what not to do. Match the prompt's style to the output you want. Worked examples also shape how Claude reasons in its thinking blocks [source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices].
- **OpenAI's guidance:** newer models follow instructions literally. When instructions conflict, the later one tends to win. Sample phrases get reused verbatim unless the prompt says to vary them. Any behaviour shown in an example should also be stated as a rule. All-caps emphasis can make a model apply a rule "too strictly" [source: https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide].
- **Pink elephant problem:** naming the thing to avoid makes it more likely to appear. Prompting alone handled "avoid X, discuss Y" poorly until the model was fine-tuned for it [source: Castricato et al. 2024, https://arxiv.org/abs/2402.07896]. LMs also handle negation unreliably [source: Truong et al. 2023, https://arxiv.org/abs/2306.08189].
- For the skill, "don't resolve the question" is the weaker instruction. The stronger form is a positive procedure: "Each line must (a) answer the open question with a fact the reader did not guess, and (b) contain a new unanswered detail that raises the stakes" [inference].

### 3. Planning before writing

- **Hierarchical generation:** Fan et al. generated a premise first and then the story conditioned on it. This improved coherence and relevance over flat generation [source: Fan et al. 2018, ACL, https://arxiv.org/abs/1805.04833].
- **Re3** splits writing into Plan, Draft, Rewrite and Edit. It re-prompts each passage with the plan and judged plot coherence improved over direct generation [source: Yang et al. 2022, EMNLP, https://arxiv.org/abs/2210.06774]. **DOC** adds a detailed outliner and a controller that keep the draft on the outline, with large coherence gains over Re3 [source: Yang et al. 2023, https://arxiv.org/abs/2212.10077].
- **Skeleton-of-Thought** writes the outline first and then expands the points in parallel. It speeds up generation and helps some answer types [source: Ning et al. 2024, ICLR, https://arxiv.org/abs/2307.15337]. Parallel expansion breaks the line-to-line dependence that loop chains need, so it is a poor fit here [inference].
- **Chain of thought / explicit planning:** CoT improves multi-step reasoning [source: Wei et al. 2022, https://arxiv.org/abs/2201.11903]. OpenAI reports a 4% SWE-bench gain from induced planning on a non-reasoning model [source: OpenAI GPT-4.1 guide]. Reasoning variants did not recover creative uncertainty [source: https://arxiv.org/html/2602.16162v1], so thinking alone does not create surprise. Planning has to target the right variables [inference].
- **Can models plan what to withhold? Yes, when the plan asks for it.** Xie & Riedl's zero-shot pipeline works in three stages: set up the protagonist, goal and dire outcome; list candidate actions with the reasons each could fail; then generate. It improved suspense in human evaluations [source: https://arxiv.org/abs/2402.17119]. Sui et al.'s "thick plan" specifies for each beat its function, what is revealed or withheld, the tension mechanism and the stakes escalation, and it raised tension measured with 100 sampled endings. The gain was largest for Sonnet 4.6 and smaller or not significant for Opus 4.6 and GPT-5.2. Quality ratings did not drop [source: https://arxiv.org/html/2604.09854v2]. Li et al. use a full/partial/signal/no-new-info choice for each reader question [source: https://arxiv.org/html/2611.00469]. That is close to the loop framework already, though their steering model is fine-tuned and the evidence for this part is qualitative.
- Adding discourse features explicitly (arcs, turning points, arousal) gave more than 40% improvement in diversity, suspense and arousal [source: Tian et al. 2024, https://arxiv.org/abs/2407.13248].

### 4. Getting low-probability but coherent continuations without logit access

- **Logit methods (not available in Claude Code):** contrastive decoding scores tokens by the gap between a strong and a weak model's log-probabilities [source: Li et al. 2023, ACL, https://arxiv.org/abs/2210.15097]. Temperature and top-p tuning are also out of reach. Temperature is a weak lever for novelty anyway and costs coherence [source: https://arxiv.org/abs/2405.00492].
- **Prompt-level methods that work:**
  - *Verbalized sampling:* "Generate 5 candidate next lines with their probabilities", or "sample from the tails, probability < 0.10". VS-CoT, which reasons first, and VS-Multi, which spans several turns, can also raise quality on large models. Diversity rose 1.6 to 2.1 times. After DPO, VS kept 66.8% of base-model diversity versus 23.8% for direct prompting [source: https://arxiv.org/html/2510.01171v3]. Different prompts collapse to different modes, and asking for a distribution brings back the base model's spread [source: same].
  - *Generate N, then select:* best-of-N with a separate selector. It works only if the selector is not biased toward the typical, and LLM judges are (finding 8). LLM evaluators also favour their own generations [source: Panickssery et al. 2024, https://arxiv.org/abs/2404.13076].
  - *Contrastive prompting (a prompt analogue of contrastive decoding):* first ask "what would the reader predict comes next?", list the 3 most obvious answers, then require the line to be none of them and still be true and consistent [inference, based on the mechanism in Li et al. 2023 and the forecasting idea in Sui et al. 2026].
  - *Forecast-based critic:* the 100-Endings method samples predicted endings and measures how often they miss. A prompt-only version: a fresh subagent reads lines 1 to k, writes 5 guesses for line k+1, and the line is accepted only if no guess matches [inference adapted from https://arxiv.org/abs/2604.09854].
  - *Persona and frame shifts:* a different frame changes which mode the model collapses to, which is the stated mechanism behind VS [source: https://arxiv.org/abs/2510.01171]. On its own this gives a different typical answer, not a less typical one [inference].
- **Subagents count as "fresh samples."** A subagent with a clean context gives an independent draw. It also gives an independent forecaster that has not seen the planned answer, which a self-critique cannot be [inference].

### 5. Known LLM weaknesses in suspense, curiosity and tension

- LLM stories have homogeneously happy, simple arcs, turning points that come early, and little suspense or arousal [source: https://arxiv.org/abs/2407.13248].
- LLM stories pass 3 to 10 times fewer Torrance-style creative-writing tests than professional stories [source: Chakrabarty et al. 2024, CHI, https://arxiv.org/abs/2309.14556].
- LLM stories score lower on novelty, surprise and diversity than average human writers [source: https://arxiv.org/abs/2411.02316].
- New Yorker stories keep about 52% of local tension peaks; top LLMs keep about 23%. Zero-shot tension curves "collapse early" [source: https://arxiv.org/html/2604.09854v2].
- LMs misjudge how suspense rises and falls across segments [source: https://arxiv.org/abs/2508.15794].
- Narratology distinguishes curiosity, a gap the reader knows about, from surprise, a gap the reader did not notice. The loop framework is mainly curiosity, with surprise in each close [inference, building on the Brewer & Lichtenstein distinction cited in the WNU 2025 mystery-endings paper, https://aclanthology.org/2025.wnu-1.7].

## What this means for the skill

1. **Use a plan-then-write pipeline, and make the plan a question ledger.** Before any prose, produce a table with one row per line: `closes: <question>` / `answer (true, unguessed)` / `opens: <new question>` / `stakes delta` / `withheld until line N`. Also name the long loop (the master question) and the line where it closes, which should be the last or second-to-last line. This follows the thick plan, Xie & Riedl, and Li et al.'s per-question strategies.
2. **Generate each link with verbalized sampling.** For each step: "List 5 candidate answers to the open question with probabilities. Then list 5 drawn from the tail (p < 0.10) that are still true and consistent with every earlier line." Pick from the tail set. Use the same method for the opening hook.
3. **Run a contrastive "predict the obvious" step before every close.** The writer, or better a subagent, lists what a viewer would expect. The chosen answer must not be on that list, must be plausible looking back, and must create a new question. This replaces the logit-level contrastive decoding we cannot use.
4. **Use a forecaster subagent as the critic, not a 1-10 rater.** Show a fresh subagent lines 1 to k only and ask for (a) its 3 guesses for line k+1 and (b) the question it now wants answered. Fail the line if a guess matches or nearly matches the real line (predictable close), or if the subagent has no burning question (loop not opened). Also check the long loop: at the line before the end, can the subagent guess the ending? It should not be able to. Do not ask an LLM whether a piece is "suspenseful," because the evidence shows LLM judges are miscalibrated on this.
5. **Write rules as positive procedures.** Replace "don't answer everything up front" with "every line ends with something unexplained." Give the reason (viewers scroll away when the question stack is empty), since Anthropic reports that explaining why improves targeting. Name the failure mode once, in a diagnostic section rather than as a ban list, to avoid the pink elephant effect.
6. **Lean on examples, and many of them.** Ship 15 to 40 annotated chains (the brother/Vegas style), each line tagged with the question it closes and opens. Vary topic, length, register and format (reel vs. written post) so the model learns the mechanism rather than the surface. Add an explicit "do not reuse phrasings from examples" instruction, per OpenAI. Each behaviour shown in an example must also appear as a rule.
7. **Keep the writer away from assistant mode.** Frame the writing subagent as a storyteller or scriptwriter, not a helpful assistant. Ask for no preamble, no summary and no closing moral. A moral at the end empties the question stack, and RLHF trains the model to supply one [inference].
8. **Do not rely on extended thinking to create surprise.** Use thinking for the ledger and the checks. The surprise itself comes from sampling the tail and filtering with the forecaster.
9. **Cap the generator-critic loop at 2 or 3 revision rounds per line, then regenerate from scratch.** Iterative self-editing tends to drift back toward typical phrasing [inference].
10. **Avoid:** Skeleton-of-thought parallel expansion (it breaks chain dependency), temperature advice, judge-only quality gates, and long lists of banned clichés.

## Open questions

- Does verbalized sampling's tail mode give lines that are surprising and also true and coherent at the one-line scale, or does it give non-sequiturs? This needs an A/B test on our own examples.
- How well does a forecaster subagent's "guessability" track human retention for short-form content? Spoiler Alert validated the method on literary fiction, not 30-second reels.
- What is the right number of examples before Claude starts copying surface templates (the "My X did Y" opener)? Should examples rotate randomly per run?
- Sui et al. got smaller tension gains on Opus-class models than on Sonnet. Does model choice matter for the writer subagent?
- Can one model hold both roles (writer plus forecaster), or does it need a different model or persona to avoid self-preference?
- For non-narrative content (educational or opinion posts), what counts as a "true but unexpected" close when there is no plot? This needs separate example sets.

## Sources

1. Holtzman et al. 2020, The Curious Case of Neural Text Degeneration. https://arxiv.org/abs/1904.09751
2. Kirk et al. 2024, Understanding the Effects of RLHF on LLM Generalisation and Diversity. https://arxiv.org/abs/2310.06452
3. Mohammadi 2024, Creativity Has Left the Chat: The Price of Debiasing Language Models. https://arxiv.org/abs/2406.05587
4. West & Potts 2025, Base Models Beat Aligned Models at Randomness and Creativity. https://arxiv.org/abs/2505.00047
5. Zhang et al. 2025, Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity. https://arxiv.org/abs/2510.01171
6. Sui 2026, LLMs Exhibit Significantly Lower Uncertainty in Creative Writing Than Professional Writers. https://arxiv.org/abs/2602.16162
7. Sui, Zhu, Cheng, West, So, Long, Holtzman 2026, Spoiler Alert: Narrative Forecasting as a Metric for Tension in LLM Storytelling. https://arxiv.org/abs/2604.09854
8. Li, Zhao, Kapadia, Li 2026, Steering Readerly Dynamics: Trajectory-Guided Story Generation with LLMs. https://arxiv.org/abs/2611.00469
9. Peeperkorn et al. 2024, Is Temperature the Creativity Parameter of Large Language Models? https://arxiv.org/abs/2405.00492
10. Padmakumar & He 2024, Does Writing with Language Models Reduce Content Diversity? https://arxiv.org/abs/2309.05196
11. Min et al. 2022, Rethinking the Role of Demonstrations. https://arxiv.org/abs/2202.12837
12. Agarwal et al. 2024, Many-Shot In-Context Learning. https://arxiv.org/abs/2404.11018
13. Anthropic, Prompting best practices (Claude docs). https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
14. OpenAI, GPT-4.1 Prompting Guide. https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide
15. Castricato et al. 2024, Suppressing Pink Elephants with Direct Principle Feedback. https://arxiv.org/abs/2402.07896
16. Truong et al. 2023, Language Models are not Naysayers. https://arxiv.org/abs/2306.08189
17. Fan, Lewis, Dauphin 2018, Hierarchical Neural Story Generation. https://arxiv.org/abs/1805.04833
18. Yang et al. 2022, Re3: Generating Longer Stories With Recursive Reprompting and Revision. https://arxiv.org/abs/2210.06774
19. Yang et al. 2023, DOC: Improving Long Story Coherence With Detailed Outline Control. https://arxiv.org/abs/2212.10077
20. Ning et al. 2024, Skeleton-of-Thought. https://arxiv.org/abs/2307.15337
21. Wei et al. 2022, Chain-of-Thought Prompting Elicits Reasoning. https://arxiv.org/abs/2201.11903
22. Xie & Riedl 2024, Creating Suspenseful Stories: Iterative Planning with LLMs (EACL). https://arxiv.org/abs/2402.17119
23. Tian et al. 2024, Are Large Language Models Capable of Generating Human-Level Narratives? (EMNLP). https://arxiv.org/abs/2407.13248
24. Li et al. 2023, Contrastive Decoding: Open-ended Text Generation as Optimization. https://arxiv.org/abs/2210.15097
25. Panickssery et al. 2024, LLM Evaluators Recognize and Favor Their Own Generations. https://arxiv.org/abs/2404.13076
26. Chakrabarty et al. 2024, Art or Artifice? Large Language Models and the False Promise of Creativity. https://arxiv.org/abs/2309.14556
27. Ismayilzada et al. 2025, Evaluating Creative Short Story Generation in Humans and LLMs. https://arxiv.org/abs/2411.02316
28. Matlin et al. 2025, Do Language Models Agree with Human Perceptions of Suspense in Stories? (COLM). https://arxiv.org/abs/2508.15794
29. WNU 2025 workshop paper on human vs. LLM mystery endings and surprise. https://aclanthology.org/2025.wnu-1.7
