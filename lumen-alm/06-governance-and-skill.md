# 6. Governance and the AI skill

## Who does what

| Role | Does | Does not |
| --- | --- | --- |
| Engine | calculates, controls, drafts text by rules | decide |
| AI skill | runs the engine, explains results, records decisions a person has given | calculate or change a figure, fill in a decision or a name |
| Named person | decides on every flagged item and approves the pack | |

## What is flagged for review

The engine flags material drivers, unexplained amounts and rate gaps above their limits, a solvency ratio below the internal limit, an unexplained amount in the solvency bridge, and any entity whose planned dividend exceeds its statutory amount. The insurer sets the thresholds in `policy.json`, along with names, segments and scenarios (see [chapter 7](07-make-it-your-own.md)).

## Approval

The reviewer records `approve`, `edit` or `reject` for each item and enters their name. The engine then runs the quarter again and refuses the approval if any input or output differs from the reviewed pack. An approved pack cannot be overwritten.

## Run times

<!-- BEGIN GENERATED: run-times -->
| Median time in milliseconds | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Validate, attribute, stress, bridge, control | 12.1 | 9.9 | 12.3 | 12.5 |
| Write the pack, Excel included | 27.8 | 31.8 | 29.4 | 32.0 |
| **One quarter** | 41.2 | 43.3 | 44.1 | 44.8 |
| One more stress | 0.5 | 0.6 | 0.6 | 0.6 |

Measured by `scripts/benchmark.py` with version 1.2.0, on Linux x86_64 with Python 3.13.18: 15 runs after one warm-up pass. Reading the outputs of the other modules is not included.
<!-- END GENERATED: run-times -->
