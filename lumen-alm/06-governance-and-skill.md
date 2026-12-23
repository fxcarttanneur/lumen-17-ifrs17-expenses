# 6. Governance and the AI skill

## Who does what

| Role | Does | Does not |
| --- | --- | --- |
| Engine | calculates, controls, drafts text by rules | decide |
| AI skill | runs the engine, explains results, records decisions a person has given | calculate or change a figure, fill in a decision or a name |
| Named person | decides on every flagged item and approves the pack | |

## What reaches a person

Material drivers, unexplained amounts above the limit, rate gaps above the limit, a solvency ratio below the internal limit, an unexplained amount in the bridge, and an entity whose planned dividend exceeds its statutory amount. The thresholds are the insurer's own, in `policy.json`. So are the names, segments and scenarios: see [chapter 7](07-make-it-your-own.md).

## Approval

A person records `approve`, `edit` or `reject` for each item and signs with a name. The engine then runs the quarter again. If one input or output differs from the reviewed pack, the approval is refused. An approved pack cannot be overwritten.

## Run times

<!-- BEGIN GENERATED: run-times -->
| Median time in milliseconds | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Validate, attribute, stress, bridge, control | 11.7 | 12.1 | 12.2 | 12.2 |
| Write the pack, Excel included | 27.0 | 29.5 | 29.6 | 30.3 |
| **One quarter** | 38.8 | 41.4 | 41.8 | 42.9 |
| One more stress | 0.6 | 0.6 | 0.6 | 0.6 |

Measured by `scripts/benchmark.py` with version 1.1.0, on Linux x86_64 with Python 3.13.18: 15 runs after one warm-up pass. Reading the outputs of the other modules is not included.
<!-- END GENERATED: run-times -->
