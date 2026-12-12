# src

One source, two tools. `build.sh` assembles both skills into `dist/`.

| Path | What it is |
|---|---|
| `core/method.md` | The open-and-close loop method, in full |
| `core/examples.md` | 16 annotated example chains, each source-checked |
| `core/taste.md` | The writer's taste, written from their A/B picks |
| `core/formats.md`, `core/record.md` | Reel and post rules; the file formats every agent writes |
| `core/agents/` | Briefs for the planner, drafter, parser, reader and judge |
| `core/scripts/engine.py` | Every deterministic step: dedupe, tally, stack check, seal and reveal, render |
| `modules/judge/` | `writing-engine`'s procedure |
| `modules/math/` | `writing-engine-math`'s procedure, the maths, four more agent briefs, and `measure.py` |

```bash
./build.sh    # writes dist/writing-engine and dist/writing-engine-math
```
