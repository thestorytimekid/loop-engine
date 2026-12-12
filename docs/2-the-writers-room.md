# 2 · The writers' room

[← The idea](1-the-idea.md) · Next: [The maths →](3-the-maths.md)

---

`writing-engine` doesn't write a piece. It runs a writers' room. Planners find the question, drafters chase it line by line, a parser checks the structure, blind readers test it, and judges compare. The main model only assembles what wins.

```mermaid
flowchart TB
    subgraph S1 [" 1 · Plan "]
      P1[Planner A<br/><i>through one person</i>]
      P2[Planner B<br/><i>through one object</i>]
      P3[Planner C<br/><i>from the impossible ending</i>]
    end
    subgraph S2 [" 2 · Pick "]
      J1{{Sonnet + Opus judges<br/>every pair, both orders}}
    end
    subgraph S3 [" 3 · Draft "]
      D1[D1: reframe,<br/>hidden cause, zoom]
      D2[D2: reverse,<br/>escalate, twist]
      D3[D3: who, cost,<br/>time jump]
      D4[D4: zoom,<br/>reverse, reframe]
    end
    subgraph S4 [" 4 · Check "]
      PA[Loop parser<br/>per draft]
      ST[[Stack check<br/>script]]
      J2{{Judges rank<br/>passing drafts}}
      R[4 blind readers<br/>sealed, line by line]
    end
    subgraph S5 [" 5-7 · Finish "]
      AS[Assemble the<br/>strongest lines]
      RV[One revision]
      FC[Fact-check<br/>with web search]
      OUT([Script + ledger<br/>+ question map])
    end
    P1 & P2 & P3 --> J1 --> D1 & D2 & D3 & D4
    D1 & D2 & D3 & D4 --> PA --> ST --> J2 --> R --> AS --> RV --> FC --> OUT
```

## The roles

| Step | Who | Model | What they do | Why they exist |
|---|---|---|---|---|
| 1 · Plan | **3 planners**, each from a different angle | Opus | Write a **question ledger**: for each line, what it answers, what it asks, the stakes, and what it holds back. No prose yet. | Plans that say *what to withhold* raise tension. Plain outlines only help coherence. |
| 2 · Pick | **2 judges** | Sonnet, Opus | Compare plans in pairs, in both orders, and keep the best two. | A single model can't be trusted to grade its own plan. |
| 3 · Draft | **4 drafters**, 2 per plan | Opus | Write the chain one line at a time, each with different lead *turn types*. | Running the same prompt four times gives four near-copies. Different turns give real choices. |
| 4 · Check | **Loop parser**, one per draft | Sonnet | Labels every line: what it opens, what it closes, whether the answer was expected, whether it lands at once. | The structure is checkable. So check it. |
| | **Stack check** | a script | Turns the labels into pass or fail: an empty stack, four open questions, a line too long, a reel over 150 words. | Rules a script can check shouldn't be left to an AI's judgement. |
| | **4 blind readers** | Sonnet, Haiku | Read the draft one line at a time, never seeing ahead. At each line: what are you waiting to know? What comes next? Would you swipe? | Measures where attention actually drops. |
| 5 · Assemble | the main model | Opus | Starts from the winning draft and swaps in stronger lines from the others, where the checks found a weak spot. | The best piece is often three drafts' best lines. |
| 6 · Revise | the main model | Opus | **One** targeted pass on flagged lines, then the checks again. | Open-ended self-critique flattens writing. One pass, then stop. |
| 6b · Fact-check | **1 checker** with web search | Sonnet | Lists every factual claim, marks it true, wrong or unverifiable. | In testing, a reader doubted a true date. Another time, a draft got one wrong. |

Total: **19 agent calls** in an end-to-end test, about 10 to 15 minutes.

## How each failure gets blocked

Remember the three ways AI fails at loops ([The idea](1-the-idea.md#why-ai-is-bad-at-this)):

**1. It picks the likely answer.** Every drafter, before every line, writes down the three answers a reader would *expect*. Then it lists five ways the line could go with rough odds, and three more that are unlikely (under 10%) but true. It picks from the unlikely set. This is called *verbalized sampling*: asking a model to name the probable answers lets it step away from them. It gave 1.6 to 2.1 times more variety in creative writing with no drop in quality (Zhang et al., 2025).

**2. It answers everything straight away.** The plan comes first, and the plan says what each line *holds back*. The drafter counts the open questions before every line: with three open it must close one first, with only the big question open it must open a new one. Then a script checks the result.

**3. It can't judge surprise.** So nobody is ever asked to score surprise. Readers *guess the next line*, and the guess is compared with what actually came. Judges never score: they only compare two pieces and pick one.

## Five tricks that made the judges trustworthy

These weren't in the original design. Each was forced by a failure in testing.

1. **Both orders, every time.** AI judges prefer whichever piece they read first. In rounds 3 and 4 they did so **15 times out of 20**. Every pair is now judged twice, once each way, and a verdict that flips counts as a tie.
2. **Codenames, never A and B.** Judges shown "A" and "B" filed their evidence under the wrong piece. Each piece now gets a bird's name (Heron, Kestrel, Wren…) and keeps it.
3. **Quote or it doesn't count.** Every piece of evidence must quote the piece it's about. A script throws out any verdict whose quotes don't match the piece it claims to be about.
4. **No Haiku on the bench.** The smallest model flipped its verdict whenever the order changed. It still reads and parses; it never judges.
5. **The writer's taste wins ties.** A short file of the writer's own A/B picks ([taste.md](../src/core/taste.md)) goes to every judge and drafter. With it, a judge agreed with the writer 7 times in 10. Without it, 5.

## Sealed reading

The first blind readers weren't blind: the whole draft was in their brief, so they knew how it ended. Those reads were thrown away.

Now the draft is **sealed** by a script that hides it behind a token. The reader can only ask for one line at a time:

```
python3 engine.py reveal <token> 4      →  prints line 4, and nothing else
```

It must record its curiosity, its guess and its swipe decision for line 4 before it's allowed to ask for line 5. That's as close as an AI can get to hearing a reel once.

## Files, not memory

Every agent writes its output to a file in `run/` and replies only "done". The main model passes file paths around, never contents. This keeps its own working memory small, so it doesn't drift or forget steps over a 19-agent run, and it means every run leaves a complete record. That record is the [data/](../data/) folder in this repo.

```
run/
  brief.json            the topic, format, length, ending
  spines/               3 plans, judge verdicts, ranking
  drafts/               4 drafts
  checks/               parser labels, stack checks, sealed-reader logs, fact-check
  final.json            the assembled piece
  final.md              ready to paste, with its ledger
```

## The math mode adds seven more

`writing-engine-math` runs everything above, then measures every line of the finished piece with seven more agents:

| Agent | Model | Job |
|---|---|---|
| Enumerator | Sonnet | For each question, lists 4-6 answers a reader might expect |
| 3 forecasters | Haiku, Sonnet, Opus | Each sees only the lines up to the question, and bets 100 points across those answers |
| Matcher | Sonnet | Reads the line that answers it, and says which option it was |
| 2 checkers | Sonnet, Opus | Was this answer set up earlier? Is the line understood as intended? |

A script turns those bets into numbers. That's [The maths](3-the-maths.md).

## What it costs

<p align="center"><img src="../figures/cost.svg" alt="Agent calls per reel" width="880"></p>

The rebuild step (rewriting the weak lines the maths finds) is off by default. In testing it cost 40 extra calls and kept the original line 3 times out of 4. More on that in [The experiments](4-the-experiments.md#the-maths-on-a-real-reel).

---

Next: [The maths →](3-the-maths.md)
