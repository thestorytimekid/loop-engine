# data

Every test run, exactly as the agents wrote it. Nothing has been edited except two withheld topic lines in `topics.md` (the writer's own stories, not yet run).

| Folder | What's in it |
|---|---|
| `r02/` | Round 2: aeroplane windows. Plans, 4 drafts, parser and reader output, 6 head-to-head verdicts |
| `r03/T3, T5, T7` | Round 3: Laika, lighthouse, Mars. A full end-to-end run each, plus 4 head-to-head verdicts |
| `r03/T2, T6` | Plain-Claude baselines for two topics not yet run through the engine |
| `r04/T3, T5` | Round 4: Laika and lighthouse rerun after the length and judge fixes |
| `r05/T3m` | Round 5: the maths layer on the Laika reel. `run/math/` has every forecast, match, check and the report |
| `unit/` | Small hand-made inputs used to test the scripts |
| `ab-picks-key.json` | The writer's 20 A/B picks between real draft lines |
| `calib-*.json` | A judge's picks on the 10 held-back pairs, with and without the taste file |
| `h2h.py` | Writes the head-to-head judge briefs and tallies the verdicts |

Inside each run: `brief.json` (the job), `spines/` (plans and plan verdicts), `drafts/`, `checks/` (parser, stack, readers, fact-check), `raw/` (the exact prompt each agent got), `final.json` / `final.md`, and `log.md` (where the instructions broke, written by the agent that ran it).
