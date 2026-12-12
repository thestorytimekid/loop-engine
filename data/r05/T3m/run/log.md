# Run log: writing-engine, T3 (Laika)

Started 13:03 IST, 2026-12-12. Orchestrator: Claude Opus (me). All agents run as `general-purpose` sub-agents.

## Step 0: Brief (~1 min, no agents)
Topic "How a dog called Laika ended up in orbit", material `true`, reel, 10 lines, 140 words, ending `close` (all defaults; the user said "true story"). Wrote `brief.json`.

## Step 1: Plan (3 agents, ~5 min wall clock)
- planner-A (opus), planner-B (opus), planner-C (opus), in parallel. 284 s / 203 s / 238 s.
- All three wrote their JSON files directly. `dedupe` kept 3/3.
- Long loops: A "how little time did she have?" (Yazdovsky's afternoon); B "what happened when her seven days of food ran out?"; C "how does a stray end up first in orbit?".

## Step 2: Pick spines (2 agents, ~40 s)
- spinejudge-sonnet (sonnet, order ab, 3 pairs in one call, 22 s), spinejudge-opus (opus, order ba, codenames swapped, 28 s).
- Tally: planner-B 2.0, planner-C 1.0, planner-A 0.0. 0 disagreements. **1 verdict dropped**: opus pair A-v-B ("quotes don't match Kestrel"). Cause was my own rendering: the judge quoted labels I had added when turning the spine JSON into readable text ("(stakes w=1)", "opens Q9:"), and the quote check compares against the raw JSON. The dropped verdict agreed with sonnet's anyway (B over A).
- Kept: planner-B (seven days of food), planner-C (stray off a Moscow street).
- Side incident: the session scratchpad is shared with other runs, and my helper `fill.py` there was overwritten by another session's file mid-run (drafter prompts silently weren't written). Moved my helpers into `run/raw/tools/`.

## Step 3: Draft (4 agents, ~2.5 min)
- D1, D2 on planner-B; D3, D4 on planner-C; all opus, parallel. 115 s / 139 s / 145 s / 116 s. All wrote files directly.
- Word counts: D1 136, D2 136, D3 131, D4 132. All 10 lines.

## Step 4: Check
### Parsers (4 agents, sonnet, ~45 s)
- parser-D1..D4 (sonnet), parallel, 26-33 s each. Then `stack --chain --format reel` on each.
- **No draft passed.** Hard problems: D1 1 (line 4 UNASKED), D2 4 (4 open at lines 5 and 8, line 4 UNASKED, Q3 never paid), D3 1 (Q6 "why take a doomed dog home?" never paid), D4 2 (EMPTY STACK at line 5, Q4 never paid).
- Rule "if none passes, rank by fewest hard, then fewest soft": D3 (1 hard, 1 soft), D1 (1 hard, 8 soft), D4 (2, 7), D2 (4, 10). Winner D3, runner-up D1. No tie, so no draft judges were needed.
### Readers, first attempt (4 agents, failed)
- reader-D3-sonnet, reader-D3-haiku, reader-D1-sonnet, reader-D1-haiku all died at once with HTTP 429 ("5-hour limit"). No output. Paused about 4 h until the coordinator said the limit had reset (resumed 17:39). The skill has no guidance on rate limits or resuming; I resumed from the files, which worked because the run folder holds all state.
### Readers, second attempt (4 agents, ~55 s)
- reader-D3-sonnet, reader-D3-haiku, reader-D1-sonnet, reader-D1-haiku. All four read to the end. Mean curiosity D3 2.2/2.3, D1 2.1/2.5. Nobody was `lost`. Only "low" line in each was line 10, the last line, where `held_question` is "none" because the story is over; that's the script counting the end as a low line, not a real weakness.

## Step 5: Assemble (2 judge agents)
- Weak lines in D3: line 6 (parser: "takes a beat"; opens "why take a doomed dog home?" which is never paid, the one hard problem) and line 10 (expected close; all three D3/D1 readers who held nothing rated it 0-1, though that is end-of-piece).
- Candidates from other drafts: line 6 <- D1 line 5 ("Before launch, a scientist took her home, because she had so little time left.", which pays the "why" inside the line); line 10 <- D4 line 10.
- The skill says "ask the judges" but gives no format for comparing single lines. I built three whole-piece variants (V0 = D3 as is, V6 = D3 with D1's line, V10 = D3 with D4's ending) and ran the pairwise judges (sonnet ab, opus ba, swapped codenames, default criterion) on all three pairs.
- Result (V0 2.0, V10 0.75, V6 0.25; 0 dropped, 0 disagreements): both judges kept D3's own lines. `final.json` = D3 unchanged at this point (copy in `raw/final-pre-revision.json`).

## Step 6: Revision + final check
- Rewrote only line 6 (the parser's flag and the one hard problem): "Her doctor, Vladimir Yazdovsky, took her home to his kids. Her time was short." -> "Her doctor, Vladimir Yazdovsky, took her home to his kids, to say goodbye." The "why take a doomed dog home?" question is now answered in the same line. Line 10 left alone: readers' low score there is end-of-piece, and the judges preferred it to D4's ending.
- Then parser-final (sonnet) and reader-final (opus), in parallel.
- Final stack: **pass**, 0 hard problems. Soft: line 2 closes nothing; line 6 now closes nothing and opens nothing (the fix removed the dangling question but left the line as a pure beat); line 9 "takes a beat to land" (the rocket-stage line). Diagram `( ( ( ))( )(  ( )( )( )))`, depth 1-3 throughout, 0 at the end. Reader-final (opus): read to the end, mean curiosity 2.2, not lost anywhere. Per "revise once only", I stopped here and report the soft problems.
- Agents: parser-final (sonnet, 30 s), reader-final (opus, 54 s).

## Step 6b: Fact-check (1 agent, sonnet, 31 s)
- factcheck (sonnet, general-purpose, web search). 16 claims, all `true`, none wrong or unverifiable. Two caveats noted, no fix needed: "passed forty degrees" comes mostly from secondary write-ups of Malashenkov's 2002 paper; "fourth orbit" (Wikipedia) vs "5-7 hours" (Malashenkov) are consistent. No lines changed. My own note: "to say goodbye" is an interpretation of Yazdovsky's words ("I wanted to do something nice for her"); the checker passed it.

## Step 7: Render (no agents)
- `render final.json --format reel --out final.md`. 10 lines, 130 words.

## Totals
- Agent calls: **26** (22 that did work + 4 readers that died on HTTP 429 and were rerun). Breakdown: planners 3, spine judges 2, drafters 4, parsers 4, readers 4 failed + 4, assembly judges 2, final parser 1, final reader 1, fact-check 1. The skill says "about 20"; without the rate-limit failures it was 22.
- Time: about 15 min of active work (13:03-13:14, then 17:39-17:43). Wall clock 4 h 40 min because of the usage-limit pause.

## Where the instructions were unclear, contradictory, missing or impossible

1. **Judge brief is one pair; the skill says each judge does all its pairs in one call.** `judge.md` has a single `{NAME_1}/{NAME_2}/{PIECE_1}/{PIECE_2}` slot and one line at the bottom saying "write one object per pair as a list". There's no template for several pairs. I wrote a builder that repeats the piece section per pair and lists one pre-filled JSON object per pair. Also, `judge.md` has `{CONTEXT}` and `{OUT_PATH}` placeholders that SKILL.md never mentions; I filled CONTEXT with a one-line note and OUT_PATH with the verdict file.
2. **No rule for how to show a spine to a judge.** Spines are JSON ledgers, not prose. The tally's quote check compares quotes against `json.dumps` of the spine. I rendered spines as readable text with labels like "(stakes w=1)" and "opens Q9:", a judge quoted those labels, and its verdict was thrown out. The skill should say: show the raw beats/questions only, or check quotes against what the judge saw.
3. **Step 5 "ask the judges" for a single line has no method.** The judges are whole-piece pairwise. I built whole-piece variants (D3 / D3 with D1's line 6 / D3 with D4's ending) and ran the normal judge pair on them (2 extra agents). That works but isn't described, and it costs agents the "about 20" budget doesn't count.
4. **No draft passed, so the "none passes" route ran, and it's purely mechanical.** Winner = fewest hard problems, then fewest soft problems. D3 beat D1 on soft count (1 vs 8), which says as much about how strict each parser run was as about the drafts. No judge ever compared the drafts. The rule only calls a judge on an exact tie.
5. **Readers always mark the last line "low".** After the last line nothing is held, so curiosity is 0-1, and `engine.py reader` lists line 10 as a low line every time. Step 5 says to treat low lines as weak. Taken literally, every ending is flagged as weak. I ignored it for line 10 and said so.
6. **One revision with no re-check of the fix's side effects.** Fixing line 6 removed the hard problem but the parser now calls line 6 "closes nothing, opens nothing" (soft). "Revise once only" means it ships like that. I followed the rule and report it.
7. **Changing each brief's output line is left to me, and every brief words it differently.** Planner/drafter/parser say "Return exactly one fenced JSON block ... No other text"; reader says "shaped exactly like this ... and no other text"; judge already writes to `{OUT_PATH}`. I patched each one by hand. One fixed output placeholder in every brief would be safer.
8. **Small contradictions.** Drafter brief says at most 14 words a line; the script's hard limit is 16; formats.md says "roughly 6-14". Step 4's heading says "then judges and 4 blind readers", but judges only run if two or more drafts pass. Step 1 says to "put the material type in {NOTES}" and Step 0 says notes from the user go there too, with no format for doing both.
9. **Parser and plan disagree about the long loop.** The parser named D3's long loop as Q5 ("what will become of Laika?", opened at line 5), not Q1 from line 1, and marked Q1 closed at line 5. The stack check doesn't care, but the method says the long loop opens in line 1. Nothing in the skill says what to do when the parser's long loop isn't the plan's.
10. **The rendered ledger uses the drafter's own labels, not the parser's.** `final.md`'s ledger is whatever closes/opens the drafter wrote (plus my edit to line 6), so it can disagree with the parser's labels that the check actually used.
11. **No guidance on failures and resuming.** All four readers died on a usage limit (HTTP 429). The skill says nothing about retries. Resuming from the run folder worked because the files hold the state, which is a point in the design's favour.
12. **Environment, not the skill:** the session scratchpad is shared between parallel runs, and another run overwrote my helper script there, so drafter prompts silently weren't written. I moved helpers into `run/raw/tools/`.
13. **Fact-check agent and web access:** the skill says "allowed to search the web" but a general-purpose agent may have WebSearch deferred. I told it to load the tools with ToolSearch, and it did.
