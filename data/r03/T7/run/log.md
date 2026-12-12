# Run log: writing-engine, T7

Request: "Write a storytelling post about: The Mars Climate Orbiter and the units mix-up. It's a true story."
SKILL_DIR: /Users/bhanu/Desktop/Basecamp/code projects/loop-engine/dist/writing-engine
Run folder: /Users/bhanu/Desktop/Basecamp/code projects/loop-engine/evals/r03/T7/run

## Setup (about 1 min)
- Read SKILL.md, method.md, formats.md, record.md, all 5 agent briefs and scripts/engine.py (the `--help` output does not show the tally format, so I had to read the source to find it; SKILL.md says "see `engine.py` help").
- Did NOT read examples.md myself: SKILL.md only tells the orchestrator to read method.md. Planners and drafters are told to read it.

## Step 0: Brief (under 1 min, no agents)
- Format = post (user said "storytelling post"). Material = true story (user said so). Lines = 10, ending = close (defaults).
- Unclear: the defaults line says "storytelling reel, 10 lines". The 10-line default is stated for reels only; for posts I kept 10 (inside the 8-15 post range).
- Unclear: the brief.json schema in record.md has no field for the material type, and the planner brief has no `{MATERIAL}` placeholder; it says "the material type in the notes". So I added a `material` field to brief.json AND wrote the material type into `notes`, which is what reaches the planners.
- Built a small fill script (`raw/fill.py`) to fill placeholders and rewrite each brief's Output section to "write JSON with the Write tool to <abs path>, reply 'done'".

## Step 1: Plan (3 agents)
- Agents: planner-A (person), planner-B (object), planner-C (outcome). general-purpose, model not set (inherits the orchestrator's model, Opus 5.5).
- Wall time: the run was interrupted by a usage-limit pause between filling the prompts and launching. Once launched, the three ran in parallel: 163 s (A), 87 s (B), 121 s (C), so about 2.7 min for the step. (Clock from prompt fill to dedupe reads ~5.5 h because of the pause; that is not skill time.)
- dedupe: kept 3/3.
- Unclear/missing: SKILL.md gives no model for planners (or drafters). I left it unset, i.e. the parent model.
- Unclear: "Save the replies as spines/planner-A.json" conflicts with the "How to run an agent" rule that agents write the file themselves. I followed the latter; the replies were just "done".
- Planners disagreed on a fact already: A uses $327.6 million (the whole Mars Surveyor '98 orbiter+lander programme figure), B uses $125 million (the orbiter). Flagged for the fact-check.
- Planner C wrote a note to itself inside a beat ("Verify against the IEEE Spectrum account...") so planners are unsure of the "dismissed because no form" claim.
- record.md says dedupe output is not listed; dedupe writes a list of file paths, not spines. Fine, just undocumented.

## Step 2: Pick spines (2 agents)
- Agents: spine judge (model sonnet, order ab), spine judge (model opus, order ba). general-purpose. 26 s and 30 s, in parallel: about 0.5 min.
- Tally: A 2.0, B 1.0, C 0.0, 0 disagreements. Kept A (person) and B (object).
- Contradiction: SKILL.md says "Each judge does all its pairs in one call", but agents/judge.md only has slots for one pair ({A}, {B}) and a single-object output. I wrote `raw/judgefill.py`, which keeps the judge brief's criterion and steps but lists all 3 pairs and asks for a JSON array. That is a change to the brief beyond filling placeholders.
- Missing: what to show the judge as a "candidate" for a spine. I passed the spine JSON (long_loop + ledger) with the `angle` field removed, so the judge doesn't see which planner angle it was.
- Missing: SKILL.md says "write the verdicts in the tally format (see engine.py help)", but `engine.py --help` doesn't show it; the format is only in the `cmd_tally` docstring. Also SKILL.md says "run engine.py tally" with no `--out`, which is required. I used spines/ranked.json (from record.md).
- Missing: {CONTEXT} placeholder in judge.md has no value given anywhere. I set it to "(empty)".

## Step 3: Draft (4 agents)
- Agents: D1, D2 on spine A; D3, D4 on spine B. general-purpose, model unset (parent, Opus 5.5). 73, 60, 41, 54 s in parallel: about 1.3 min.
- Missing: the drafter brief has no slot for the spine id, topic, line target or ending; the chain schema wants `"spine": "planner-N"`. I put the spine id and "10 lines" into {FORMAT}.
- Naming conflict: SKILL.md says drafts/D1.json; record.md says drafts/drafter-N.json. I used SKILL.md's names.
- D1 and D2 are near-identical (same spine, the spine was already line-by-line prose). The two-drafters-per-spine design gives little variety when the planner over-writes its beats.
- D3/D4 lines 5 and 6 begin "It wasn't a few." / "Some navigators did." — answers to questions the line before never asks out loud (they live only in the ledger). Expected the parser to catch it.

## Step 4: Check (4 parsers + 2 judges + 4 readers = 10 agents)
- Parsers: 4 x model haiku (D1-D4), parallel, 25-49 s: about 1 min.
- Stack check: ALL FOUR FAILED. Hard problems: D1 5, D2 4, D3 1, D4 1.
  - D1/D2 (spine A): 4-5 questions open at once (lines 4-7) and loops never paid off.
  - D3/D4 (spine B): one never-paid-off question each. D4's is "did it break up in the air or skip into solar orbit?", which is genuinely unknowable: the true story leaves it open, so the stack check punishes an honest fact.
- Rule applied: "every draft fails -> keep the one with the fewest hard problems". **Contradiction / gap:** D3 and D4 tie on 1 hard problem each, and the rule says keep "the one" while the next bullets say "Pick the top 2" and run readers "on the top 2". No tie-break is given. I treated D3 and D4 as the top 2, ran the pairwise judges on them (default criterion) to break the tie, and ran readers on both.
- Draft judges: sonnet (D3 first) and opus (D4 first), 13 s and 16 s. **Both picked "A", i.e. whichever draft was shown first**, so the tally is a 0.5/0.5 tie with 1 disagreement. Worse: in both files the `evidence_A` quotes lines from the candidate shown SECOND (sonnet's evidence_A quotes D4's "Its job was dull"; opus's quotes D3's "Small forces" ending). So the judges' labels are unreliable either way. The skill warns that haiku flips with order; here sonnet and opus did too.
- Readers: 4 agents (sonnet + haiku on each of D3, D4), 33-37 s, parallel. **Ambiguity:** "2 blind readers on the top 2" could mean 2 in total or 2 per draft. I ran 2 per draft (4). All four read to the end. Mean curiosity: D3 1.8/2.0, D4 1.8/1.7. Curiosity sags at lines 8-10 in every read (1 at line 9; readers asking "what's the takeaway?").
- **My mistake:** my fill script rewrote the Output section and dropped the reader's inline schema (`{"lines": [...]}` with `i`), because reader.md states its schema in inline code rather than "using the X schema from record.md". All 4 readers invented their own shape (`entries` / `line`). `engine.py reader` crashed (KeyError 'lines'). I saved the originals as raw/orig-reader-*.json and normalised them (entries->lines, line->i) with raw/normreader.py; no values changed. Patched fill.py for later readers.
- Reader blindness caveat: the topic is famous. Three of four readers guessed "units mix-up" at line 1, so "blind" readers aren't blind to well-known true stories.
- Winner: parser tie, judge tie, readers slightly favour D3 -> D3 wins, D4 runner-up.
- Missing: the seal/reveal store files are dot-files in run/.sealed; nothing stops a reader from opening them, and the token is visible in the brief.
- Missing: where to put draft-judge verdicts. I used checks/judge/.
