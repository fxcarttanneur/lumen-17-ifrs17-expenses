# A flash close that measures itself

*White paper on Lumen-Pulse. All figures are from a synthetic insurer.*

The paper is also available as a PDF on Zenodo: [doi:10.5281/zenodo.25573798](https://doi.org/10.5281/zenodo.25573798). The PDF is licensed under CC BY-NC-ND 4.0, and the software is not part of it.

## Summary

A flash close gives the CFO an IFRS 17 result on working day 2, before the actuarial runs are finished. The calculation is short: a provisional position, a few sensitivities and a run rate. It is harder to say honestly what the figure is worth.

This paper describes an engine for composite insurers that produces the flash with a band, projects the contractual service margin (CSM), answers what-if questions, and then compares itself with the final close. In the synthetic year of this paper the target of 95% was met for the group service result in two of four quarters. The paper looks at why it was missed in the other two.

## 1. Four shortcuts that give a wrong answer

**"The flash is 95% accurate."** Accuracy is known only after the final close. Before that it is a target. It also depends on the line: an error that is invisible in the liabilities can be larger than the service result.

**"Rates moved, so the CSM moved."** Under the general model, changes in interest rates do not adjust the CSM (IFRS 17.B97(a)). They do under the variable fee approach, mainly through fund values (45(b), B112). A flash that applies one rate sensitivity to the whole CSM is wrong for most traditional business.

**"The margin in one line covers the loss in another."** Loss components arise group by group (48, 57). A flash on totals misses the group that has just turned onerous.

**"New business replaces less than 100% of the release, so the margin is shrinking."** The CSM also accretes interest. A book can replace less than 100% with new business and still grow.

## 2. The method

The engine reads the T-5 position of each group and adds the last working days at the run rate, the effect of rates, fund values and exchange rates since T-5, and events entered by a person. Floors stop a CSM or a loss component from going negative. The parts add up to the cent.

<!-- BEGIN GENERATED: bridge -->
| CHF million, group, 2026Q3 | Service result | OCI | CSM | Liabilities |
| :-- | --: | --: | --: | --: |
| T-5 position | 17.19 | 10.44 | 435.03 | 7,021.52 |
| Last working days at the run rate | 1.70 | 0.00 | -0.67 | 1.69 |
| Interest rates since T-5 | 0.07 | 1.89 | 0.00 | -1.94 |
| Fund values since T-5 (VFA) | 0.00 | -0.01 | -3.74 | -69.41 |
| Events entered by a person | -7.53 | 0.00 | 0.00 | 7.53 |
| CSM and loss component floors | -0.03 | 0.00 | 0.00 | 0.03 |
| Exchange rates since T-5 | 0.00 | 1.10 | -0.12 | -1.10 |
| **Flash** | 11.40 | 13.42 | 430.50 | 6,958.32 |
<!-- END GENERATED: bridge -->

Sensitivities for non-life business and reinsurance come from running the source models again with the curve 50 basis points up and down. Life business uses durations. Every effect is listed with its formula, inputs and calibration date. [Chapter 2](02-flash-method.md) has the details.

Before any calculation, five controls check that the inputs are complete, unchanged since hand-over, dated correctly and consistent between modules. A missing curve tenor stops the run. It is never interpolated.

## 3. One year against the final close

<!-- BEGIN GENERATED: accuracy -->
| Group insurance service result, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Flash on WD2 | 7.98 | 35.61 | 11.40 | 12.60 |
| Band, 90% | +/- 1.17 | +/- 1.61 | +/- 2.49 | +/- 1.58 |
| Final close | 8.67 | 35.29 | 3.65 | 10.04 |
| Final less flash | +0.69 | -0.33 | -7.76 | -2.56 |
| Target met | yes | yes | **no** | **no** |
| Final inside the band | yes | yes | **no** | **no** |

The target was met in 2 of 4 quarters and the band held in 2 of 4.
<!-- END GENERATED: accuracy -->

<!-- BEGIN GENERATED: causes -->
| Final less flash, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Stub claims and experience | +0.65 | -0.39 | -0.29 | -2.43 |
| Event outturn | +0.00 | +0.00 | -0.65 | +0.00 |
| Late decision | +0.00 | +0.00 | -6.76 | +0.00 |
| Market approximation and other | +0.04 | +0.06 | -0.05 | -0.13 |
| **Total** | +0.69 | -0.33 | -7.76 | -2.56 |
<!-- END GENERATED: causes -->

What the year shows:

1. **The market approximation caused the smallest errors.** Work on finer sensitivities would not have changed the picture.
2. **The largest error is a reserving decision taken after WD2.** A flash can only be as good as the information that reaches it. What would help is a change in the calendar: bring the reserving committee forward, or ask it on WD2 what it is considering.
3. **The band was too narrow for this year.** It covers claims noise, market approximation and event estimates, and no late decisions. An insurer should set it from its own errors as they accumulate.

## 4. Looking ahead

<!-- BEGIN GENERATED: runway -->
| CHF million, from the 2026Q4 flash | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
| :-- | --: | --: | --: | --: | --: |
| New business CSM | 31.50 | 32.13 | 32.77 | 33.43 | 34.10 |
| Accretion | 8.00 | 8.05 | 8.10 | 8.15 | 8.21 |
| CSM release | 35.99 | 36.49 | 36.99 | 37.50 | 38.02 |
| CSM at year end | 408.78 | 412.47 | 416.35 | 420.44 | 424.73 |
| Life result | 45.19 | 45.57 | 45.98 | 46.41 | 46.87 |
| Non-life result, gross | 26.04 | 26.56 | 27.09 | 27.63 | 28.19 |
| Net cost of reinsurance | -16.74 | -17.07 | -17.42 | -17.76 | -18.12 |
| **Group insurance service result** | 54.49 | 55.06 | 55.65 | 56.28 | 56.94 |
| CSM replacement ratio | 88% | 88% | 89% | 89% | 90% |
| Replacement ratio with accretion | 110% | 110% | 110% | 111% | 111% |
<!-- END GENERATED: runway -->

The runway combines the CSM with planned non-life margins and reinsurance costs. It is a plan calculation: it works out what the plan implies and does not forecast what will happen.

What-ifs start from the same flash position. They answer in well under a second because they use the sensitivities, which makes them less accurate for large shifts:

<!-- BEGIN GENERATED: extrapolation -->
| Non-life gross service result, CHF million | -100 bp, shortcut | -100 bp, full run | -200 bp, shortcut | -200 bp, full run |
| :-- | --: | --: | --: | --: |
| 2026Q1 | -1.57 | -1.91 | -3.46 | -4.35 |
| 2026Q2 | -1.41 | -1.73 | -2.89 | -4.15 |
| 2026Q3 | -2.62 | -2.62 | -5.37 | -5.38 |
| 2026Q4 | -2.44 | -2.44 | -5.01 | -5.02 |
<!-- END GENERATED: extrapolation -->

The shortcut misses groups that turn onerous only beyond the calibrated range. Results beyond 50 basis points are marked as extrapolations.

## 5. Commentary and responsibility

The engine drafts text for three audiences by rules. Every number in it is checked against the calculated figures, and a cause is named only when the inputs contain it. An AI assistant can run the engine, explain the output and record decisions. It does not calculate and it does not decide. A named person approves the flash, and even then it stays an estimate for internal use.

## 6. Limits

* All data is synthetic, and so are the errors. The year shows how the measurement works and says nothing about a real insurer.
* The synthetic group joins books that were built separately. Its reinsurance does not mirror its gross business.
* Insurance lines only: no investment income, other expenses or tax. The total is an aggregation, not a consolidation.
* The effect of interest rates on guarantees in variable fee business is not modelled. The synthetic year counts no public holidays; an insurer can list its own.
* Claims shocks are shown before reinsurance recoveries.
* The upstream modules do not export the input files yet. The demonstration derives them from full runs.
* No saving of working time is claimed, because none was observed.

This paper is not accounting, actuarial, investment or audit advice.
