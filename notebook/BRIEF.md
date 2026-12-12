# BRIEF: loop-engine (research phase, cook use #1)

## Target
A research synthesis that explains how to make LLMs reliably write in ONE framework: the open/close loop method from `refs/V01-transcript.srt`.
Rule of the method: every line closes the question the previous line opened, and opens a new one; the reader never runs out of something to wonder about.

## Deliverables of this phase
- `research/01-llm-generation.md` (how LLMs predict; escaping the high-probability, predictable answer)
- `research/02-curiosity-science.md` (information gap, Zeigarnik, suspense, Bayesian surprise, the math)
- `research/03-multi-agent-pipelines.md` (generate, score and select architectures; sampling; beam over beats)
- `research/04-llm-judges.md` (LLMs as blind readers and retention judges: reliability, bias, calibration)
- `research/SYNTHESIS.md` (mixed, gap-checked by zero-context critics)

## Final product (later phase, cook use #2)
Two standalone skills:
- `writing-engine`: multi-subagent loop writing (reels + written posts), judgment-based.
- `writing-engine-math`: the same pipeline plus a measured layer (loop stack parser, tension curve, surprisal and pull scores, beam search over beats). Can be switched on or off.

## Bar (research phase)
- Each research file: every claim tagged [source] / [inference]; there's a "what this means for the skill" section; at least 8 real sources where the field has them.
- SYNTHESIS: zero-context critics find no unanswered design question that blocks the build.

## Bar (build phase, set now)
1. Structure (measured): loop parser passes: the stack is never empty before the final line, depth 2-3, every line closes and opens.
2. Retention (eyeballed, blind): critics read line by line and mark where they'd stop; the skill beats baseline Claude on the same topic and lands within 1-2 lines of the end.
3. Formats: reels (a loop every 2-4 s of speech) and written posts (a loop per line break, the strongest open before the fold).

## Rules
- No other videos. One framework only, go deep.
- Positive structure over don't-lists.
- Publish nothing. Install to ~/.claude/skills only after the user approves samples.

## Time
Hard cap of about 4h of active work. Started 2026-12-11 02:57 IST.
