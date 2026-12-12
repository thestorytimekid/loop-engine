# Math audit: Laika reel

## Measured table (the piece as it stood before the rebuild)

| # | S suspense | C payoff | P pull | G long loop | T tension | L | gates failed |
|---|---|---|---|---|---|---|---|
| 1 | 0.0 | 0.0 | 0.34 | 1.0 | 0.34 | **0.217** | — |
| 2 | 0.93 | 0.0 | 0.61 | 0.97 | 0.93 | **0.592** | — |
| 3 | 0.94 | 0.0 | 0.47 | 0.94 | 1.38 | **0.564** | — |
| 4 | 0.4 | 0.52 | 0.29 | 0.91 | 0.57 | **0.491** | — |
| 5 | 0.75 | 0.11 | 0.98 | 0.87 | 1.25 | **0.622** | — |
| 6 | 0.75 | 0.0 | 0.0 | 0.82 | 1.25 | **0.385** | — |
| 7 | 0.83 | 0.0 | 0.61 | 0.77 | 1.85 | **0.527** | — |
| 8 | 0.71 | 0.35 | 0.47 | 0.71 | 1.71 | **0.557** | — |
| 9 | 0.79 | 0.22 | 0.56 | 0.66 | 1.8 | **0.554** | — |
| 10 | 0.0 | 0.67 | 0.0 | 0.6 | 0 | **0.291** | — |

Tension by line (each # = 0.1):
```
 1 ###                            0.34
 2 #########                      0.93
 3 ##############                 1.38
 4 ######                         0.57
 5 ############                   1.25
 6 ############                   1.25
 7 ##################             1.85
 8 #################              1.71
 9 ##################             1.8
10                                0
```

Mean L 0.48 | weakest line 10 | rebuild [1, 4, 6, 10] | long loop uncertainty 0.51 -> 0.4

Read these numbers relative to other drafts of the same piece, never as absolute grades.


## Rebuild (lines flagged: 1, 4, 6, 10)

| Line | Flagged because | Candidates | Pool kept by L | Judges picked | Result |
|---|---|---|---|---|---|
| 1 | P 0.34 (below 0.4) | 4 | all 4 candidates (original L 0.217 was lowest) | "In 1957, the first passenger to orbit Earth got the seat for being homeless." (3.0 points) | Candidate measured P 0.54-0.57 (not re-measured as a whole piece). **Kept.** |
| 4 | S 0.40, P 0.29 | 4 | 2 passed gates (c11, c12) + original | original (2.0 points) | Candidates scored L 0.87 but the judges preferred the original. **Original kept.** |
| 6 | closes and opens nothing | 4 (one over 14 words, dropped) | n/a, nothing to measure | original (2.5 points, 3 disagreements) | **Original kept.** |
| 10 | last line; S, P are 0 by design | 4 | c12, c11, original, c21 | "Picked because Moscow winters couldn't kill her. Heat did, in five to seven hours." (3.0) | Failed the final structure check (hard problem). **Original restored.** |

After the rebuild the parser and stack check were run: the piece with both new lines 1 and 10 failed (2 empty-stack hard problems). Splitting it: new line 1 + old line 10 **passes** (0 hard problems, 6 soft); old line 1 + new line 10 fails (1 hard problem). Delivered: new line 1 + original line 10.

## What is still weakest
Line 6 ("took her home to his kids, to say goodbye") closes and opens nothing, and line 9's "a rocket stage never came loose" still takes a beat to hear. The new line 1 also says "passenger" and then "her ship" before the listener knows it is a dog.
