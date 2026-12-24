# 6. Governance and the AI skill

## 6.1 Who does what

| Role | May | May not |
| --- | --- | --- |
| Engine | calculate, control, draft commentary from its own figures | fill in a missing input, or post to a ledger |
| AI skill | run the engine, explain results, help map data, record decisions a person has given | calculate or adjust a figure, decide, or supply an approver's name |
| Named person | enter events, approve, reword or reject each flagged item, approve the flash | approve with an open item or after a file has changed |

Rules write the commentary, with no language model involved. A control checks that every number in it exists in the calculated figures. It names a cause only when the inputs contain one, and otherwise asks for confirmation from the business.

## 6.2 What is flagged

* a movement or plan variance of CHF 1.0 million or more;
* a movement or plan variance of 3% or more, if it is at least CHF 0.1 million;
* every event entered by a person.

These are the demo's limits. You set your own in [`policy.json`](07-make-it-your-own.md).

## 6.3 The estimate label

Every flash report, table and data file carries `[FLASH ESTIMATE - T-5 + WD1 DELTA]`. The manifest holds the SHA-256 of every input and output.

## 6.4 Approval

The approval needs a name and a decision on every item. It runs the flash again and compares it with the reviewed one. The approved wording and tables are written to `final/`. An approved quarter cannot be overwritten in the same folder.

Text for investor relations is internal preparation. A flash estimate can be inside information, so the disclosure function has to review any use.

## 6.5 The commercial skill

`ifrs17-flash-close` packages the engine for AI assistants that support skills. [Chapter 7](07-make-it-your-own.md) shows how to set it up for your company. The engine makes no network call. The files the assistant reads are handled under the terms of the AI service it runs on, so check those before you use confidential data.

## 6.6 Run times (measured)

<!-- BEGIN GENERATED: run-times -->
| Median time in seconds | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Validate, calculate the flash, run all what-ifs, control | 0.13 | 0.14 | 0.14 | 0.14 |
| Write the pack, Excel included | 0.28 | 0.28 | 0.35 | 0.29 |
| **One flash close** | 0.41 | 0.42 | 0.47 | 0.43 |
| One more what-if with a three-year runway | 0.01 | 0.01 | 0.01 | 0.01 |

Measured by `scripts/benchmark.py` with version 1.0.0, on Windows ARM64 with Python 3.13.14: 15 runs after one warm-up pass.
<!-- END GENERATED: run-times -->

The synthetic group has a few dozen groups of contracts. On a real book, preparing the extracts will take far longer than the calculation.

## 6.7 What the CFO gains in time

The flash is designed for WD2 and the final close of this series is on WD7. The gain is an estimate five working days earlier. No saving of working hours is claimed, because none has been observed: a flash is an extra step that somebody has to prepare and review.
