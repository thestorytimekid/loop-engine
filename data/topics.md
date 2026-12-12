# Eval topics (cook build rounds)

Eight topics, chosen to be as different as possible, so the engine is tested as a storytelling machine for any subject. Each is run through the skill and through plain Claude (the baseline) using the same one-line brief.

| # | Format | Material | Topic | Why it's here |
|---|---|---|---|---|
| T1 | reel | true | Why aeroplane windows are round | A technical topic that has to become a story (round 2 smoke test) |
| T2 | reel | true | The invention of the Post-it note | A business story: failure turned into a product |
| T3 | reel | true | How a dog called Laika ended up in orbit | History with heavy stakes and a sad truth to handle with care |
| T4 | reel | writer's own | *(withheld: the writer's own story; not run yet)* | The writer's own material: no invented details allowed |
| T5 | reel | fiction | A lighthouse keeper receives a letter addressed to someone who died 50 years ago | Fiction, where the loops are free to invent |
| T6 | reel | true | Why we have a leap year | An abstract, number-heavy topic that needs a person found inside it |
| T7 | post | true | The Mars Climate Orbiter and the units mix-up | A written post with the fold rule |
| T8 | post | writer's own | *(withheld: the writer's own story; not run yet)* | A personal post |

## Pass bar (from BRIEF.md)
- **Structure:** the stack check is clean on 8 of 8.
- **Head to head:** the skill beats the baseline on at least 6 of 8 topics. Each topic is judged by Sonnet and Opus, each in both orders (4 verdicts). The skill wins a topic with 3 or more of the 4. A 2-2 split counts as a tie, not a win. Haiku was dropped as a judge in round 2 because its verdict flipped when the order changed.
- **Baseline:** Opus with a fair one-line brief that asks for the most gripping piece it can write ("hold attention from the first line to the last"). The baseline gets the same topic, material type and length.
- **End to end:** from round 3, each skill run is done by a fresh Opus agent that has only the built skill folder. It runs the skill by its instructions alone, which tests whether the instructions stand up without me.
- **The writer's picks:** the user's A/B choices agree with the judges.
- **Diagnostic only:** where the blind readers drop off.
