# The science of curiosity, suspense and attention, and how to score it

## Key findings

1. **Curiosity is attention-weighted uncertainty about a specific question.** Loewenstein's information-gap theory has a formal successor, Golman & Loewenstein. In it, every "activated question" i carries an attention weight w_i, and the mind carries a cost of w_i x H(pi_i), where H is the entropy of the beliefs about the answer. That is almost exactly the draft's tension sum T_t. The draft is well grounded here. [source: Golman & Loewenstein 2014, https://www.cmu.edu/dietrich/sds/docs/golman/golman_loewenstein_curiosity.pdf]
2. **Curiosity peaks at medium confidence.** Kang et al. fitted curiosity = 0.49 - 0.39P + 4.77P(1-P), where P is confidence in one's own guess. Curiosity peaked near P = 0.5, with r = .44 against P(1-P). An open question should therefore have two to four live, plausible answers, not zero and not "anything". [source: Kang et al. 2009, https://www.cmu.edu/dietrich/sds/docs/loewenstein/WickCandleLearning.pdf]
3. **Suspense is forward-looking and surprise is backward-looking.** Ely, Frankel & Kamenica define them as different quantities. On human sentence-level suspense ratings, the forward measure ("how much could the next line move me?") clearly beats backward surprise. It scored Kendall tau .62 against .39-.45 for surprise, which is close to the human ceiling of .65. [source: Ely et al. 2015 via slides, http://www.renjiezhongecon.com/presentation/Suspense%20and%20Surprise.pdf; Wilmot & Keller 2020, https://arxiv.org/abs/2004.14905]
4. **Suspense is best spread evenly.** Utility is concave in per-period suspense, so the optimal policy has constant suspense in every period, lets uncertainty about the main question fall steadily, and reveals the answer only at the end. In the draft, the "rising floor" belongs in stakes (w), not in entropy (H). [source: Ely et al. 2015 via slides]
5. **A close starts the next open.** In the PACE framework, delivering the target information can create new prediction errors that start a new curiosity cycle. In Golman & Loewenstein's "belief resolution effect", attention spikes when an answer lands and then falls *below its prior level*. A close with no new open is therefore the drop-off point. [source: Gruber & Ranganath 2019, https://pmc.ncbi.nlm.nih.gov/articles/PMC6891259; Golman & Loewenstein 2014]
6. **The Zeigarnik effect is weak; the Ovsiankina effect holds up.** A 2025 meta-analysis found no general memory advantage for unfinished tasks, but did find a general tendency to resume interrupted tasks. "Open loops stick in memory" is folklore. "People want to finish what was interrupted" is defensible. [source: Ghibellini & Meier 2025, https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html]
7. **Empty curiosity gaps carry a cost, but the measured effects are small.** Clickbait headlines lower perceived credibility and quality only slightly, and a large experiment found null effects on trust. The evidence for "betrayal leads to distrust" is real but modest. The stronger argument for paying off every gap is that an unpaid gap gives no surprise and so cannot start the next open. [source: Molyneux & Coddington 2020, https://scholarshare.temple.edu/entities/publication/0f000984-ccd7-461a-881c-6b8df9539452; Munger et al. 2020, https://csmapnyu.org/research/academic-research/the-null-effects-of-clickbait-headlines-on-polarization-trust-and-learning] [inference]
8. **The hard numbers on short-form drop-off are mostly from industry.** Feed content gets roughly 1.4-1.7 seconds of attention. Platform retention-curve statistics in blogs are unverified. Treat "first 2-3 seconds" as a sound heuristic, not a measured law. [source: Facebook figure via ITWeb, https://www.itweb.co.za/article/mobile-content-easier-to-consume-recall/VKA3WwMdVeRvrydZ; Lumen/Ofcom 2023, https://www.ofcom.org.uk/__data/assets/pdf_file/0031/281299/annex-1-attention-to-news-on-social-media.pdf]

## Evidence by question

### 1. Information gaps, the inverted U, specificity, and reward

- **Loewenstein (1994):** curiosity is a deprivation that arises when attention lands on a gap in knowledge. It needs some prior knowledge to be primed. [source: Loewenstein 1994 as summarised in Golman & Loewenstein 2014 and PBS, https://www.pbs.org/wgbh/nova/article/how-to-stimulate-curiosity/]
- **Golman & Loewenstein's formal model:**
  - Utility is u(pi, w) = sum_x pi_X(x) v_X(x) + sum_i w_i [ sum_A pi_i(A) v_i(A) - H(pi_i) ].
  - Curiosity is the attention-weighted expected reduction in entropy.
  - The attention weight w_i rises with three factors. The first is **importance** (gamma_i), meaning how much your utility depends on the answer, so raising the stakes raises it. The second is **salience** (sigma_i), meaning priming, knowing the answer is knowable, or knowing that others know it. The third is **surprise**, defined as the KL divergence between new and prior beliefs (from Itti & Baldi).
  - Importance and salience reinforce each other (a positive cross-partial).
  - Their third driver of curiosity is **epiphany**: one answer that fills several gaps at once. [source: Golman & Loewenstein 2014]
- **Specificity:** an information gap is a specific question with a known set of possible answers. [source: Golman & Loewenstein, https://www.cmu.edu/dietrich/sds/docs/golman/Information%20Gaps--Golman%20and%20Loewenstein.pdf] In a script, "what happened next?" is a weak gap and "why the airport?" is a strong one. [inference]
- **Inverted U:** see Key finding 2. In a follow-up, more curious subjects spent scarce tokens or waiting time to see answers. When a subject had guessed wrong (a surprising answer), curiosity boosted memory for the correct answer 1-2 weeks later. [source: Kang et al. 2009] In lottery tasks, curiosity also rises with outcome uncertainty for both gains and losses. [source: van Lieshout et al. 2018, https://roshancools.squarespace.com/s/Induction-and-Relief-of-Curiosity-Elicit-Parietal-and-Frontal-Activity.pdf] Dubey & Griffiths derive the inverted U from a rational value-of-information account. [source: Dubey & Griffiths 2020, https://arxiv.org/abs/1705.04351]
- **Curiosity as reward:** high-curiosity states raise midbrain and nucleus accumbens activity. They also improve memory for the target answer and for incidental material seen while curious. [source: Gruber, Gelman & Ranganath 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC4252494] Kidd & Hayden review information-seeking as intrinsically rewarding and note that the definitions are still contested. [source: Kidd & Hayden 2015, https://pmc.ncbi.nlm.nih.gov/articles/PMC4635443] PACE adds a caveat: a prediction error can produce anxiety instead of curiosity, depending on how it is appraised. [source: Gruber & Ranganath 2019]

### 2. Zeigarnik and Ovsiankina

- **Ghibellini & Meier's meta-analysis (2025)** found that the Ovsiankina effect (resuming interrupted tasks) is a general tendency, while the Zeigarnik recall advantage "lacks universal validity". The authors suggest it depends on situational factors: the experimenter's authority, the demands of the task, and how involved participants were. [source: Ghibellini & Meier 2025, https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html]
- Secondary summaries report an interrupted-to-completed recall ratio of about 0.99 and a resumption rate of about 67%. These figures are unverified against the full text. [source: https://www.spacedaily.com/j-v-the-zeigarnik-effect-helps-explain-why-unfinished-goals-can-feel-louder-than-completed-ones-but-modern-research-suggests-the-minds-pull-toward-open-loops-is-far-more-conditional-than-the/]
- **Implication for the skill:** do not justify loops with "the brain can't forget open loops". Use the reward and entropy account in section 1, plus the Ovsiankina urge to finish, which needs the viewer to be involved first. [inference]

### 3. Formal models of suspense and surprise

**Ely, Frankel & Kamenica (2015).** Let mu_t be the audience's belief vector over outcomes omega at time t.

- **Suspense at t** = E_t[ sum_omega (mu_{t+1}^omega - mu_t^omega)^2 ], meaning the expected variance of the next period's belief.
- **Surprise at t** = || mu_t - mu_{t-1} ||, meaning how far the belief actually moved. In the binary case it is |mu_t - mu_{t-1}|.
- Total utility = sum_t u(.), where u is increasing, strictly concave, and u(0) = 0.
- **Variance budget:** any fully revealing policy has the same expected total of variances, Phi(mu_0) = sum_omega mu^omega (1 - mu^omega). Concavity means the budget is best spread evenly.
- **Suspense-optimal policy:** Phi(mu_t) = ((T - t)/T) x Phi(mu_0). This gives constant suspense of u(Phi(mu_0)/T) per period. Uncertainty falls steadily and the state is revealed only in the last period. A uniform prior (an even contest) is best, and suspense grows with the number of periods.
- **Plot twists:** under the optimal policy beliefs usually drift smoothly, with rare large reversals.
- **Surprise-optimal policy:** residual uncertainty can go up as well as down. It accepts some chance of early resolution in return for pushing beliefs back to the middle to set up later surprises.
- **Importance weights:** a state-weighted version, alpha_omega, captures outcomes the audience cares about more.

[source: Ely et al. 2015, JPE 123(1), https://econpapers.repec.org/RePEc:ucp:jpolec:doi:10.1086/677350; formulas taken from Zhong's slides, http://www.renjiezhongecon.com/presentation/Suspense%20and%20Surprise.pdf]

**Itti & Baldi.**

- Bayesian surprise = KL( P(M|D) || P(M) ), measured in "wows" (log base 2).
- In video, 72% of gaze shifts went to locations more surprising than average, rising to 84% where all observers agreed. The model predicted gaze at an ordinal-dominance score of about 0.7, against about 0.8 for agreement between humans.

[source: Itti & Baldi 2009/2010, https://ilab.usc.edu/publications/Itti_Baldi09vr.html, https://ilab.usc.edu/publications/Baldi_Itti10nn.html]

**Wilmot & Keller (2020).** Their measures:

- Hale surprise = -log P(e_t).
- Ely surprise = ||e_t - e_{t-1}||^2 over sentence embeddings.
- Ely uncertainty reduction U_t = sum_i P(e^i_{t+1}) ||e_t - e^i_{t+1}||^2. The candidate continuations are sampled from a language model and weighted by a softmax over similarity.
- An optional sentiment weight alpha_t doubles the score for negative events.

Results on WritingPrompts stories:

| Measure | Kendall tau | Spearman rho |
|---|---|---|
| Ely uncertainty reduction | .62 | .71 |
| Human ceiling | .65 | .71 |
| Hale surprise | .45 | .52 |
| Ely surprise | .39 | .50 |
| Hale entropy reduction | about .05 | — |

So the forward-looking measure is best. [source: Wilmot & Keller 2020, https://arxiv.org/abs/2004.14905]

**Dramatis.** Suspense rises as the reader's best "escape plan" for the protagonist becomes less likely to work. Stakes therefore equal a threatened outcome with a low perceived chance of escape. [source: O'Neill & Riedl 2014, https://faculty.cc.gatech.edu/~riedl/pubs/oneill-aaai14.pdf]

**Brewer & Lichtenstein's structural-affect theory** links the order of narration to the feeling it produces:

- **Suspense:** show the initiating event, then delay the outcome.
- **Curiosity:** show the outcome first, then withhold how it came about.
- **Surprise:** withhold key information, then reveal it unexpectedly.

[source: Brewer & Lichtenstein 1982, https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf; summary in AAAI82, https://cdn.aaai.org/AAAI/1982/AAAI82-063.pdf] Later work found that the three feelings mix rather than appear in pure form. [source: summary of the 2000 Poetics study via search; inference] These are three distinct kinds of opening:

- "My brother went missing" is a suspense open.
- "He got married in Vegas. Here's how a missing-person report led there" is a curiosity open.
- A reveal that recasts earlier lines is a surprise close.

[inference]

**"Surprising yet inevitable".** Tobin argues that satisfying twists make earlier clues "make fresh sense", and that they exploit the curse of knowledge and the way first interpretations limit what readers consider. Hindsight coherence is therefore a real, separate construct, and the skill should score it. [source: Tobin 2018 via NPR, https://www.npr.org/2018/10/29/661878959/spoiler-alert-the-psychology-of-surprise-endings]

**Spoilers.** Leavitt & Christenfeld's "spoilers don't spoil" result did not replicate well. Some follow-ups found that spoilers lowered suspense and enjoyment. Suspense matters, but it is not the only source of enjoyment. [source: https://wordpressua.uark.edu/whlevine/?p=122; https://www.psychologicalscience.org/news/releases/spoiler-alert-stories-are-not-spoiled-byspoilers.html]

### 4. Short-form attention and the curiosity gap

- **Forward reference.** Blom & Hansen analysed 100,000 Danish headlines. They found forward reference (discourse deixis such as "this", and cataphora such as "here's why") used as a deliberate lure, tied to commercialisation and tabloid style. [source: Blom & Hansen 2015, https://www.ucviden.dk/da/publications/click-bait-forward-reference-as-lure-in-online-news-headlines/]
- **Relevance.** Scott explains clickbait through relevance theory: the headline promises relevance it then has to deliver. [source: Scott 2021, https://eprints.kingston.ac.uk/47719]
- **Backlash.** Clickbait lowers perceived credibility and quality, with small effects. [source: Molyneux & Coddington 2020] Readers engaged more with non-clickbait in one study, and other studies found the opposite. [source: CHI 2021 review, https://pike.psu.edu/publications/chi21.pdf] Munger et al. found null effects on trust, learning and polarisation. [source: Munger et al. 2020]
- **What this means:** fake gaps are not reliably punished in one-shot experiments. The cost probably builds up across repeated exposure to the same creator. That is an untested inference, and it is the relevant one for a creator's account. [inference]
- **Attention windows.** Mobile feed content is processed in about 1.7 seconds, and feed content can be recalled after 0.25 seconds of exposure. [source: ITWeb report of Facebook / Fors-Marsh tests] In a 2023 mock-feed study, only 49% of news posts were viewed at all, for 1.4 seconds on average. [source: Lumen for Ofcom 2023] I found no peer-reviewed retention curves for TikTok or Reels. Blog claims (for example that "50-60% of drop-offs happen in the first 3 seconds") are unverified. [source: https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention; inference]

### 5. Verdict on the draft formalism

| Draft element | Verdict |
|---|---|
| T_t = sum (care x entropy) | **Well grounded.** It is the Golman-Loewenstein attention-weighted entropy term. Care = w_i = f(importance, salience). |
| Sawtooth with rising floor | **Correct it.** Ely et al. say uncertainty about the long loop should fall steadily, with suspense per line roughly constant (no dead lines and no single spike). What rises is w (stakes and care). T can rise only if w grows faster than H shrinks. |
| Close = high surprisal | **Partly right.** Backward surprise predicts suspense only moderately (tau about .45). It matters more for memory (Kang) and attention capture (Itti & Baldi). Use KL or the belief jump (Ely surprise) rather than raw token surprisal, because surprisal also rewards non-sequiturs. |
| "Surprising yet inevitable" | **Keep it as a gate, not a multiplier.** Coherence below a threshold should veto a line; above it, extra coherence adds little. [inference, from Tobin] |
| Bayesian surprise as the engine of the next question | **Supported** by PACE (new prediction errors start a new cycle) and by Golman-Loewenstein (surprise raises the attention weight). |
| Bracket stack, never empty | **Supported in spirit** by the belief-resolution effect. Fix two details. First, a line is usually ")(" (close one, open one), and a single close can pop several items at once ("epiphany", which should score highly). Second, closes can be partial: entropy drops without reaching zero. |
| Depth 2-3 | **Heuristic.** No direct evidence. It is consistent with limits on working memory and attention [inference]. |
| argmax(surprise x pull x coherence) | **Restructure it.** Lead with forward suspense (the strongest empirical predictor) and treat coherence as a gate (formulas below). |

## Proposed math

**State after line t.** The set of open questions is Q_t. Each open question q has:

- w_q in [0,10]: care, meaning importance x salience. It is about stakes for the viewer or the character, and it rises if the question is primed or the answer is clearly knowable.
- p_q: the probability of the viewer's leading guess. Plausibility mass is spread over the k_q plausible answers.
- H_q in [0,10]: uncertainty. The estimate is 10 x (normalised entropy over plausible answers) x specificity factor. The factor is 0 if the question is vague ("you won't believe what happened").

**1. Tension (well grounded):**
T_t = sum_{q in Q_t} w_q x H_q

**2. Forward suspense (well grounded, best predictor):**
S_fwd(t) = E[ belief movement at line t+1 ] ≈ sum_q w_q x 4 p_q (1 - p_q)

This is Ely suspense in the binary case, rescaled to 0-1 per question. Kang's P(1-P) fits curiosity with the same term.

- **LLM judge:** "Before reading the next line, how much could it swing your best guess? (0-10)".
- **Script:** sample N = 20 continuations from an LLM, embed them, and compute the Wilmot-Keller U_t = sum_i P_i ||e_t - e_{t+1}^i||^2.

**3. Close payoff (surprise is moderately grounded; the coherence gate is heuristic):**
C_t = sum_{q closed or reduced at t} w_q x Surp_q x 1[Coh_q >= 6] x (1 + 0.5 x (n_popped - 1))

- Surp_q in [0,10] is the belief jump. It can be estimated as KL(posterior || prior) over the plausible answers. Judge prompt: "How unlike your leading guess is this answer?"
- Coh_q in [0,10] is hindsight coherence. Judge prompt: "Re-reading the earlier lines, does this answer feel planted and inevitable?"
- n_popped counts how many loops the line resolves (the epiphany bonus).

**4. Open pull (heuristic):**
P_t = sum_{q opened at t} w_q x H_q x Spec_q / 10

- Spec_q in [0,10]: can you name the 2-4 candidate answers?
- Stakes escalation: Delta_w = w_new - mean(w of the questions just closed). Require Delta_w >= 0 on average across the piece.

**5. Line score:**
L_t = gate(Coh >= 6, open stack non-empty unless t = last line, no orphaned opens) x [ a x S_fwd(t) + b x C_t + c x P_t ]

Starting weights are a = 0.4, b = 0.35, c = 0.25. They are heuristic and should be fitted on retention data. Next-line choice = argmax over candidates of L_t.

**6. Whole-piece checks:**

- Min-suspense: min_t S_fwd(t) >= theta. This follows Ely's concave utility, which favours even spread and no flat lines.
- The long loop's H falls steadily, roughly in proportion to (T - t)/T, and closes at the final line.
- Mean w trends upward.
- Every open is closed somewhere (payoff fidelity).
- The hook line's S_fwd should sit in the top decile. Peak uncertainty is p ≈ 0.5, so the first open should set up a genuine 50/50 or a 3-4 way split.

**Groundedness:**

- **Strong:** T (Golman-Loewenstein), S_fwd (Ely; Wilmot-Keller), the inverted U (Kang).
- **Moderate:** Surp (Itti-Baldi, Kang memory), the epiphany bonus.
- **Heuristic:** the coherence threshold, the weights a/b/c, depth 2-3, the escalation rule, and the 0-10 scale mappings.

## What this means for the skill

1. Write each open as a specific question with 2-4 plausible answers, close to 50/50. Ban vague cataphora ("what happened next will shock you") unless a specific question sits behind it. [inference from Kang; Golman-Loewenstein; Blom & Hansen]
2. Never let a close stand alone. The same line, or the very next one, must open a question with stakes at least as high. The belief-resolution dip is the scroll point. [Golman-Loewenstein; PACE]
3. Keep the long loop's uncertainty falling steadily and pay it off only at the end. Small loops supply per-line suspense, with an occasional twist. [Ely et al.]
4. Mix the three kinds of opening: suspense (event, then delay), curiosity (outcome first, then "how?") and surprise (a reveal that recasts earlier lines). [Brewer & Lichtenstein]
5. Prefer closes that answer two loops at once. [Golman-Loewenstein, epiphany]
6. Pay off every gap. Credibility penalties are small but real, and an unpaid gap produces no surprise to start the next question. [Molyneux & Coddington; inference]
7. Run an LLM judge per line on six 0-10 scores: S_fwd, Surp, Coh, Spec, w, H. Optionally validate S_fwd with the embedding-rollout script. [Wilmot & Keller]

## Open questions

- Do the per-line LLM judge scores agree with human ratings? Wilmot-Keller's .62 tau used story-level LMs, not chat-model judges, so this should be checked on about 50 scripts.
- What is the optimal stack depth for 30-60 second reels, given that there is no evidence on depth?
- Does the repeated-exposure distrust cost of fake gaps exist for creators? Nobody has measured it.
- Should negative-valence events be weighted up (Wilmot-Keller's alpha = 2), or does that bias the skill toward grim content?
- Real retention curves are needed to fit a/b/c. The platform data is not public.

## Sources

1. Golman & Loewenstein (2014), Curiosity, Information Gaps, and the Utility of Knowledge: https://www.cmu.edu/dietrich/sds/docs/golman/golman_loewenstein_curiosity.pdf
2. Golman & Loewenstein, Information Gaps: https://www.cmu.edu/dietrich/sds/docs/golman/Information%20Gaps--Golman%20and%20Loewenstein.pdf
3. Kang et al. (2009), The Wick in the Candle of Learning, Psych Science: https://www.cmu.edu/dietrich/sds/docs/loewenstein/WickCandleLearning.pdf
4. Gruber, Gelman & Ranganath (2014), Neuron: https://pmc.ncbi.nlm.nih.gov/articles/PMC4252494
5. Kidd & Hayden (2015), Neuron: https://pmc.ncbi.nlm.nih.gov/articles/PMC4635443
6. Gruber & Ranganath (2019), PACE, TiCS: https://pmc.ncbi.nlm.nih.gov/articles/PMC6891259
7. van Lieshout et al. (2018), J Neurosci: https://roshancools.squarespace.com/s/Induction-and-Relief-of-Curiosity-Elicit-Parietal-and-Frontal-Activity.pdf
8. Dubey & Griffiths (2020), Psych Review (preprint): https://arxiv.org/abs/1705.04351
9. Ghibellini & Meier (2025), Zeigarnik/Ovsiankina meta-analysis: https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html
10. Ely, Frankel & Kamenica (2015), Suspense and Surprise, JPE: https://econpapers.repec.org/RePEc:ucp:jpolec:doi:10.1086/677350 (formulas via http://www.renjiezhongecon.com/presentation/Suspense%20and%20Surprise.pdf)
11. Itti & Baldi (2009), Vision Research: https://ilab.usc.edu/publications/Itti_Baldi09vr.html; Baldi & Itti (2010), Of Bits and Wows: https://ilab.usc.edu/publications/Baldi_Itti10nn.html
12. Wilmot & Keller (2020), ACL: https://arxiv.org/abs/2004.14905
13. O'Neill & Riedl (2014), Dramatis, AAAI: https://faculty.cc.gatech.edu/~riedl/pubs/oneill-aaai14.pdf
14. Brewer & Lichtenstein (1982), Stories Are to Entertain: https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf
15. Tobin (2018), Elements of Surprise, via NPR: https://www.npr.org/2018/10/29/661878959/spoiler-alert-the-psychology-of-surprise-endings
16. Blom & Hansen (2015), J Pragmatics: https://www.ucviden.dk/da/publications/click-bait-forward-reference-as-lure-in-online-news-headlines/
17. Scott (2021), J Pragmatics: https://eprints.kingston.ac.uk/47719
18. Molyneux & Coddington (2020), Journalism Practice: https://scholarshare.temple.edu/entities/publication/0f000984-ccd7-461a-881c-6b8df9539452
19. Munger et al. (2020), POQ: https://csmapnyu.org/research/academic-research/the-null-effects-of-clickbait-headlines-on-polarization-trust-and-learning
20. Spoiler replications: https://wordpressua.uark.edu/whlevine/?p=122
21. Facebook 1.7 s figure (secondary): https://www.itweb.co.za/article/mobile-content-easier-to-consume-recall/VKA3WwMdVeRvrydZ; Lumen/Ofcom 2023: https://www.ofcom.org.uk/__data/assets/pdf_file/0031/281299/annex-1-attention-to-news-on-social-media.pdf
