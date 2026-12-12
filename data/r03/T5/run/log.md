# Run log: writing-engine, T5 (lighthouse letter, fiction reel)

Request: "Write a storytelling reel about: A lighthouse keeper receives a letter addressed to someone who died 50 years ago. It's a fiction."
Skill: `dist/writing-engine/SKILL.md`. Run folder: `evals/r03/T5/run`.
Total wall time (from the successful planner launch to render): about 8 min 45 s (525 s). There was an earlier 5.5-hour stall first; see Step 1.

## Agent calls

| Step | Agent | Model | Result |
|---|---|---|---|
| 1 | planner-A, B, C (first try) | opus | all 3 died on a usage-limit error (HTTP 429), no output |
| 1 | planner-A, B, C (retry) | opus | done |
| 2 | spine judge, order ab, all 3 pairs | sonnet | done |
| 2 | spine judge, order ba, all 3 pairs | opus | done |
| 3 | drafter D1, D2 (spine A), D3, D4 (spine C) | opus | done |
| 4 | parser D1-D4 | haiku | done |
| 4 | reader D4 + D2, one each | sonnet | done (D4-sonnet admits it fetched lines 7 and 8 together once) |
| 4 | reader D4 + D2, one each | haiku | done |
| 6 | parser on final | haiku | done |
| 6 | fresh blind reader on final | opus | done |

Successful agent calls: **19** (3 planners, 2 spine judges, 4 drafters, 5 parsers, 5 readers). Including the 3 that died on the usage limit: **22** launched.
No draft judges ran (see Step 4). No fact-check ran (fiction, Step 6b skipped as the skill says).

## Steps

**Step 0, brief (instant).** Topic, fiction, reel, 10 lines, ending "close". Wrote `brief.json`.
- Unclear: Step 0 says to work out the *material type*, but the `brief.json` schema in record.md has no field for it (`{topic, format, lines_target, ending, notes}`). The planner brief has no `{MATERIAL}` placeholder either; it says "follow the material rule for the material type *in the notes*". So I added a `material` field to brief.json and also wrote "Material type: fiction" into `{NOTES}`, which is the only route into the planners.
- The drafter brief has no material or topic placeholder at all. Drafters only learn it's fiction if it's in the spine. I put "fiction" into `{FORMAT}` ("reel (10 lines, fiction, ending: close the long loop)") so they'd know.

**Step 1, plan (161 s on the retry).** 3 planners, opus, angles A/B/C as written. Dedupe kept 3/3.
- Missing: no model is given for planners or drafters. I used opus.
- The first launch hit the account's 5-hour usage limit; all 3 planners died with nothing written. The run resumed hours later when the coordinator said the limit had reset. Not an instruction problem, but the skill has no guidance on partial failure or resuming (it could, since the files are the memory).
- Spine A: a boy (Davey) the keeper saved writes from a hospice, never told Tom died. Spine B: a 74-year-old answering a marriage proposal lost in the post for 50 years. Spine C: every keeper since 1976 has answered Mairi's letters as the dead man.

**Step 2, pick spines (42 s).** One sonnet judge did all 3 pairs in order ab, one opus judge did all 3 in order ba. Tally: A 1.5, C 1.5, B 0. One disagreement (A vs C: sonnet chose A, opus chose C). Kept A and C.
- Contradiction: Step 2 says "each judge does all its pairs in one call", but `agents/judge.md` is built for exactly one pair (`{A}`, `{B}`, one verdict object). I wrote a wrapper (`raw/mkjudge.py`) that keeps the criterion, context and steps but swaps in a "Pairs" section and asks for a JSON array.
- Missing: the judge output shape has no `a`, `b` or `order` fields, but `engine.py tally` needs them. The skill says "write the verdicts in the tally format (see engine.py help)", but `engine.py -h` does not show the format; it's only in the `cmd_tally` docstring inside the code. I read the code and asked judges to include `a`, `b`, `order`.
- `{CONTEXT}` isn't defined anywhere for this step. I gave the topic, format and ending.
- The tie (A = C) didn't matter because both made the top 2. Had it mattered, the tie rule ("more w=3 questions") would have favoured A (5 vs 2).

**Step 3, draft (78 s).** D1/D2 on spine A, D3/D4 on spine C, with the turn sets as given.
- Naming conflict: SKILL.md says `drafts/D1.json`; record.md says `drafts/drafter-N.json`. I followed SKILL.md. Likewise readers: record.md says `checks/reader-N-M.json`, SKILL.md globs `checks/reader-*`. I used `reader-<draft>-<model>.json`.

**Step 4, check (133 s).** Parsers (haiku) + `engine.py stack --ending close`:
- D1 fail (up to 5 questions open; 2 never paid off), D2 fail (2 never paid off), D3 fail (4 open on lines 6-9; 1 never paid off), **D4 pass** (no problems).
- **Big problem: only one draft passed, and the skill doesn't cover it.** It says "a draft that fails is out unless every draft fails" and then "pick the top 2 among the drafts that pass" with pairwise judges. With one pass there's no pair to judge and no runner-up. I made D4 the winner without judging (nothing to compare it with) and took D2 as runner-up, borrowing the skill's own fallback rule "fewest hard problems" (D2 had 1 hard problem; D1 6, D3 5). So the pairwise draft judges never ran.
- **Parser noise worth flagging:** D3 and D4 are almost the same script (same spine, nearly the same lines), yet haiku parsed D3 as failing (4 open questions) and D4 as passing. And in Step 6 haiku parsed the *unchanged* D4 text a second time and gave a different labelling (line 2 now "closes nothing"; 3 expected closes instead of 2). The pass/fail gate rests on one haiku call and isn't stable.
- Unclear: "2 blind readers on the top 2" with "models sonnet and haiku" can mean 2 readers in total (one per draft) or 2 per draft. The cost note ("15 measured before revision") doesn't settle it. I ran both models on both drafts (4 readers) so the two drafts were tested the same way.
- Readers: all 4 read to the end. Mean curiosity D4 2.6/2.6, D2 2.6/2.7. Lowest non-final scores: 2 (D4 line 6 sonnet; D4 lines 8-9 haiku). Final lines scored 0-1, as expected when nothing's left to hold.
- Seal/reveal worked, including paths with spaces once quoted. The token is the hash of the lines *plus the chain path*, so the same text sealed from a different path gets a different token (harmless). Blindness is on the honour system: the readers' own prompt files sit in `run/raw/`, beside `run/drafts/`. One reader (D4-sonnet) admitted it requested lines 7 and 8 at once, so its line 7 entry may be contaminated.

**Step 5, assemble (me, about 1 min).** Started from D4. The skill's "weak line" tests are: parser flagged it, readers dropped there, or curiosity 0-1. No line met them (no stack problems, no drops, no 0-1 before the final line). The parser marked lines 4 and 7 as "expected" closes. I checked the same beats in D3 (same spine); its lines 4 and 7 are the same beats with no stronger version, and D1/D2 tell a different story so their lines can't swap in. D3's line 9 reads differently, but it wasn't flagged, and the skill says my opinion never decides alone, so I didn't swap it. `final.json` = D4 unchanged (with a `source` note).
- Unclear: does an "expected" `close_quality` count as "the parser flagged it"? `engine.py stack` doesn't list it as a problem. I treated it as a soft flag, looked for alternatives, found none better.

**Step 6, revision + final check (50 s).** No lines met the rewrite rule, so no rewrite. I still ran the final check as written: parser (haiku) + stack → **pass**, one soft problem ("line 2: closes nothing"), depth 1-2-3-3-3-3-3-3-2-0, 4 unexpected / 3 expected closes. Fresh blind reader (opus): read to the end, mean curiosity 2.6, 3s through line 8, 2 at line 9, 0 at line 10.
- The new soft flag on line 2 showed up only in this second parse of the same text (the first parse counted line 2 as advancing the long loop). With "revise once only" and no rewrite done, I'm reporting it rather than looping. I think it's parser noise more than a real weakness.

**Step 6b, fact-check.** Skipped: fiction.

**Step 7, format and deliver (instant).** `engine.py render final.json --format reel --out final.md`.
- **Big problem: the piece breaks formats.md's reel rules and nothing in the pipeline catches it.** formats.md says a reel line is "one breath, roughly 6-14 words" and the reel runs 20-60 seconds. Every final line is 18-24 words (about 220 words in total, so roughly 80-90 seconds spoken). Drafters were told to read formats.md, but no check (parser, stack, readers, judges) measures length. Step 7 says "apply formats.md" *after* the final check, and doing that properly means rewriting all 10 lines. That would break "revise once only" and "never report a check you didn't run". I didn't rewrite. I'm reporting it as the main weakness.
- Unclear: what "apply formats.md" means in practice. `render` only prints numbered lines + ledger; it has no on-screen cue support (formats.md's optional [bracket] cues).
- The rendered ledger comes from the *drafter's* own labels in final.json, not the parser's. The drafter claims line 2 closes Q1 and that Q1 is closed again on lines 5, 9 and 10. That's inconsistent with itself and with the parser. The table the user sees isn't the checked one.

## Other notes
- SKILL.md says to read method.md "once before you start". I did, along with formats.md, record.md and the agent briefs (needed for filling placeholders). I didn't read examples.md myself; planners and drafters read it.
- The "change the brief's output line" instruction worked well: I replaced each brief's `## Output` section with a Write-to-absolute-path instruction (`raw/setout.py`). Every agent wrote its file and replied "done"; `extract` was never needed.
- Cost estimate in SKILL.md (16-20 calls, 8-12 min) was accurate here: 19 successful calls, about 9 minutes.
