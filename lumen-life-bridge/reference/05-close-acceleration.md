# 5. Close acceleration

This chapter keeps two kinds of number apart. **Estimates** are assumptions about a manual close and a deployment of this approach. They sit in `src/lumen_life_bridge/estimates.py`, so you can replace them with your own. **Measurements** are run times of this repository.

## 5.1 The close calendar (estimate)

|                                    | Before | After |
| ---------------------------------- | ------ | ----- |
| IFRS 17 and statutory inputs ready | WD7    | WD7   |
| CFO sign-off on both results       | WD12   | WD8   |
| Working days saved                 |        | 4     |

| Activity                               | Before (estimate) | After (estimate) | What drives it                                                                              |
| -------------------------------------- | ----------------- | ---------------- | ------------------------------------------------------------------------------------------- |
| Statutory to IFRS 17 bridge            | 3 working days    | under 2 hours    | two closes reconciled in spreadsheets replaced by one run on the same groups and cash flows |
| Explaining a difference to the auditor | 1 working day     | real time        | every driver opens to its group in bridge\_groups.csv and the Excel view                    |
| CFO commentary on the two results      | WD12              | WD8              | commentary proposed with the close and approved, not written after it                       |

The inputs do not arrive earlier. The saving is in the days after them, when two results are usually reconciled in spreadsheets.

## 5.2 Run times (measured)

Measured on Linux 6.18.44-fc-v4990, x86\_64 with Python 3.13.18, 15 runs per quarter after one warm-up pass.

| Stage (median ms)                                 | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| ------------------------------------------------- | -----: | -----: | -----: | -----: |
| Ingest and validate (8 extracts, manifest hashes) |      7 |      8 |      8 |      8 |
| Both lenses, bridge and BRG-01 to BRG-09          |      2 |      2 |      2 |      2 |
| Facts, commentary and BRG-10                      |      0 |      0 |      0 |      0 |
| White-box Excel workbook                          |     14 |     14 |     15 |     14 |
| **Total, one quarter**                            | **24** | **25** | **27** | **25** |

One quarter takes 24 to 27 ms (median) from reading the extracts to the Excel workbook, and the full year 0.13 s. The book has only 17 groups. On a real book, extracting the data would take far longer than the bridge.
