# Cook ledger: loop-engine

Started: 2026-12-11 02:57 IST
Time: floor none | cap ~4h
Bar: see BRIEF.md (research bar, then build bar)
Gate: research synthesis approved [yes, 2026-12-11] | skills approved [yes] | installed [yes]

## Decisions
- 02:57 Adapted Cook from visual matching to text: refs = transcript, stills = research files / generated scripts, critics = zero-context readers.
- 02:57 4 research subagents in parallel, each writing its own file in research/.
- 03:20 Math variant split into audit (default, ~30 calls) and search (full beam, ~100-130 calls), because the critics' honest recount showed full search costs about 8x my first estimate.

- 2026-12-11 User answers: synthesis approved; math default = audit (search on request); ~20 A/B calibration picks OK; commit loop-engine now (no push).

## User feedback inbox
- "two skills ... writing engine, writing engine math ... turn on and off" | open
- "multi-sub-agent process so it gets enough thinking before the skill writes anything" | open
- "it will be used to write storytelling reels which could be on any topic" | in progress: method + planner angles + material rules done (18:55); examples + eval topics in round 3

---

## Round 01 (research)
Time: 02:57 to 03:20 | elapsed ~0.4h
Focus: research fan-out (4 agents), then synthesis, then zero-context critics

Changes:
- research/01-04 written (109 sources in total, every claim tagged)
- research/SYNTHESIS.md written, then sections 3-8 rewritten after the critics

Critics (eyeballed, 2 zero-context, Sonnet + Opus): 8 + 4 blocking gaps -> all 12 addressed (see SYNTHESIS section 8)
Not checked: re-critique of the revised synthesis; whether model choice per agent is honoured in this setup (test in build round 1)
Stop check (research phase): synthesis written [yes] | blocking gaps open [0] | user approved [no] -> waiting at the gate
Next focus: user review of SYNTHESIS, then build round 1 (core/, harness, writing-engine first)

## Paused
2026-12-11: paused by the user at the gate. Folder restored from git snapshot 98ecdd8 after it went missing (frames image not restored: media). Waiting on 3 answers: (1) approve SYNTHESIS, (2) math default = audit or full search, (3) OK to send ~20 A/B calibration picks. Resume: read BRIEF, research/SYNTHESIS.md, this file; then start build round 1 (core/, harness, writing-engine).

Resumed 2026-12-11: answers in. Starting build round 1.

---

## Round 02 (build + first live run)
Time: 18:34 to 18:50 (date command; the clock reading looks short, check it in round 3)
Focus: build core + both skills, then one live run of writing-engine (reel, "Why aeroplane windows are round") vs plain Claude

Built:
- core/: method, examples (6 chains + 1 contrast; research asked for 15-40, so more to add), formats, record, 5 agent briefs, engine.py
- modules/judge (writing-engine), modules/math (SKILL, math.md, 4 briefs, measure.py), build.sh -> dist/ (64K + 104K)

Measured (unit tests, evals/unit/):
- stack: the reel's own chain passes "( )( )( )(", the flat chain fails at line 2 with an empty stack. PASS
- measure.py on synthetic forecasts: sensible S/C/P/G; bug fixed (line 1 always flagged); long loop now named by the parser
- tally: bug fixed (per-judge grouping made every one-order judge a tie); now pools all verdicts per pair

Decisions:
- 18:40 Partial answers ("advances") added. Planner C showed that a long loop held from line 1 leaves line 2 nothing to close. A partial answer counts as a payoff and keeps the question open.
- 18:45 Judges batch all pairs in one call (1 call per judge instead of 1 per pair). This cut the spine judging from 6 calls to 2.
- 18:45 Agents write their JSON straight to run/ files and the main model passes file paths, not contents. This keeps the main model's context small.
- 18:52 Head-to-head judges are now sonnet + opus x 2 orders. Haiku dropped as a judge because it showed position bias; it stays for parsing.
- 18:52 Added a fact-check step for true stories (research agent with web search) before delivery.
- 18:46 Drafter prompts are filled into run/raw/prompt-*.txt and each agent is told to read its file. This saves the main model from re-sending the full brief.

Live run so far: 3 planners (A story, B mechanism, C counterintuitive) -> judges j1 sonnet ab + j2 opus ba agreed on all 3 pairs: A > C > B. Kept A and C. 4 drafters running.

Live run, T1 "Why aeroplane windows are round" (reel), full results:
- Spines: A (person) > C (outcome) > B (object/mechanism). Judges j1 sonnet + j2 opus agreed 3/3.
- Drafts (stack check, measured): D1 FAIL (4 open, line 7) | D2 PASS ( ( )( ( )( )( )( )( )) ), 5 unexpected closes | D3 FAIL (4 open) | D4 FAIL (4 open, lines 7-8). None ever emptied the stack.
- Baseline, plain Claude (measured): FAIL. 4 open on lines 5, 6 and 8; 1 question never paid off; 1 unexpected close; 5 lines that open or close nothing.
- Blind readers (sealed, line by line; eyeballed): skill curiosity mean 2.2 / 2.1, baseline 1.9 / 2.3. Both sag at lines 8-9 (mechanism explained) and land flat on the last line.
- Head to head (eyeballed, 3 judges x 2 orders): skill wins 5/6. Opus and Sonnet chose the skill in both orders. Haiku flipped with position (ab: skill; ba: baseline), which is position bias.
- Cost, skill only: 3 planners + 2 spine judges + 4 drafters + 4 parsers + 2 readers = 15 calls (revision step not yet exercised).

Bugs found by running it (all fixed):
1. Drafters overfill the stack (3/4 hit 4 open questions). Drafter now counts open questions before every line.
2. Readers were not blind: the whole piece was in their brief. Added engine.py seal/reveal; readers pull one line at a time. The first 4 reads were discarded as invalid.
3. Reader summary counted "no question held" on the last line as a drop. The last line is now judged as finished.
4. A reader doubted a true fact ("sixteen days later" is right: Comets returned 23 Mar 1954, Naples crash 8 Apr). This shows the need for a fact-check step on true stories.

Not checked: assembly + revision steps (5-6); the math skill live; posts; T2-T8.
Stop check: bar (6/8 topics) [1/1 so far] | parser clean [skill yes] | user A/B [not yet] -> next round
Next focus (round 3): fixes below, then T2, T3, T5, T6 and T7 (true and fiction topics). T4 and T8 wait for the user's real stories.

## Round 03 (build: end-to-end runs)
Time: 18:55 (11 Dec) to 13:05 (12 Dec), with two usage-limit stops | active ~1.5h
Focus: the built skill run end to end by fresh Opus agents on 3 topics, judged against plain Claude

Changes:
- 10 source-checked examples added (core/examples.md 7-16)
- After the runs: length gate in engine.py stack (reel: 16 words a line, 150 in total, hard fail); parser now reports `trigger`, `answers_unasked`, `lands`; readers report `lost`; "Heard once" section in method.md; drafters get hard limits (word budget, say every question out loud, forward in time, one name at a time); planners write beats as facts, not lines; judges see codenames and must quote, and tally throws out verdicts whose quotes are misfiled; rules for one passing draft, none passing and ties; models set (planners and drafters opus, parser sonnet); file names aligned in record.md

Measured (head to head, 4 judges per topic, skill wins at 3 of 4):
- T7 Mars Climate Orbiter post: SKILL 4-0 (all valid, 2 clear, 2 slight)
- T3 Laika reel: 2-2 tie, pure position effect (each judge picked whichever came first)
- T5 lighthouse reel (fiction): 2-2 tie, sonnet for the skill, opus for the baseline: the skill's piece ran 219 words, past a minute
- Running total with r02: skill won T1 and T7, tied T3 and T5, lost none
What the judges said against the skill: too long for a reel; lines that answer questions never asked aloud ("Some navigators did."); muddled middles that jump in time. For it: endings and callbacks.
Caveat: in r03 the codename Heron always meant the skill; fixed for r04 (names swap by model).
Not checked: T2 and T6 (not run, token budget)
Next focus: rerun T3 and T5 with the fixed skill (r04) and judge them

## Round 04 (build: reruns with the round-3 fixes)
Time: 13:05 to 18:30 (12 Dec), with a usage-limit stop | active ~45 min
Focus: rerun the two ties (T3, T5) with the fixed skill; judges now swap codenames by model

Measured:
- T3 Laika: 130 words (was 165), parser pass, 16/16 facts true, 5/5 readers to the end. Head to head SKILL 3-1 (all slight). Was a tie -> now a win.
- T5 lighthouse: 140 words (was 219), parser pass, final reader to the end, curiosity 2.73. Head to head 2-2, and every judge picked whichever piece came first: the test can't separate the two pieces.
- Running total: skill won T1, T3, T7; tied T5; lost none.
Fixes after the runs: each judge now sees every pair in both orders inside the skill (Opus picked whichever plan came first 3 of 3 times); codename fixed per piece; how to show a plan to a judge; line-level choice method; reveal command quoted for spaces; word limits aligned (aim 14, fail at 16); endings no longer flagged as weak lines; one fix-up allowed after revision.
Not checked: T2, T6, math skill live, the personal-story topics.
Next focus: user's call on the cuts; then math audit run, A/B picks, gate

## Round 05 (math skill, audit mode, on the Laika r04 piece)
Measured: 7 measuring calls, mean L 0.48, rebuild flagged lines 1, 4, 6, 10. Rebuild took 30 more calls: line 1 replaced, 4 and 6 kept, new line 10 broke the stack check and was put back. Net: one line changed, and the new line 1 is arguably less clear.
Taste calibration: 20 user A/B picks -> core/taste.md; held-out agreement 5/10 without it, 7/10 with it.
Decision: math skill now measures by default and rebuilds only on request; last line and line-1 flag rules fixed; cost line updated.
