# 3. Accuracy and the band

## 3.1 A target, measured afterwards

Nobody can know on WD2 how accurate a flash is. Lumen-Pulse therefore treats 95% as a target and measures it when the final close arrives, on WD7 in this series:

> target met: error of at most 5% of the final figure, or CHF 1.0 million if that is more

The fixed amount matters when the result is close to zero, where any percentage explodes.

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

## 3.2 Where the errors came from

<!-- BEGIN GENERATED: causes -->
| Final less flash, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Stub claims and experience | +0.65 | -0.39 | -0.29 | -2.43 |
| Event outturn | +0.00 | +0.00 | -0.65 | +0.00 |
| Late decision | +0.00 | +0.00 | -6.76 | +0.00 |
| Market approximation and other | +0.04 | +0.06 | -0.05 | -0.13 |
| **Total** | +0.69 | -0.33 | -7.76 | -2.56 |
<!-- END GENERATED: causes -->

The market approximation is the smallest item. The large errors came from claims and from a decision, which better sensitivities would not have caught.

## 3.3 Look at the right line

<!-- BEGIN GENERATED: lines -->
| Final less flash, group, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | Target met |
| :-- | --: | --: | --: | --: | --: |
| Insurance revenue (non-life) | +0.00 | +0.00 | +0.00 | +0.00 | 4 of 4 |
| Insurance service result | +0.69 | -0.33 | -7.76 | -2.56 | 2 of 4 |
| Insurance finance result in profit or loss | +0.00 | +0.00 | +0.00 | +0.00 | 4 of 4 |
| Insurance finance result in OCI | +0.00 | +0.18 | +0.00 | -0.09 | 4 of 4 |
| Insurance contract liabilities, net of reinsurance assets | -0.69 | +0.15 | +7.76 | +2.61 | 4 of 4 |
| Contractual service margin | -0.04 | -0.06 | +0.08 | +0.12 | 4 of 4 |
<!-- END GENERATED: lines -->

A flash that reports "95% accurate" on liabilities says little, because a small error disappears against a large balance. The service result is the difficult line.

Two rows look better here than they would in practice. Revenue is exact because the synthetic non-life business earns its premium evenly and has no late bookings. The finance result is exact because the synthetic fund return on WD1 is also the final one.

## 3.4 The band

The band combines three errors, taken as independent:

| Error | Assumption in `policy.json` | Demo value |
| --- | --- | --: |
| Claims of the last days | standard deviation, relative to expected claims, by group | 30% |
| Market approximation | standard deviation, relative to the market effect, for all groups together | 10% |
| First estimate of an event | standard deviation, relative to the amount | 20% |

The band is the central 90% of a normal distribution. **These values are assumptions and do not come from a track record.** After some quarters an insurer should replace them with its own errors.

The band leaves out decisions taken after WD2, such as a change of reserves or assumptions. In Q3 that is why the final figure is outside. In Q4 the claims of the last days were outside it. Two misses in four quarters are more than a 90% band should give, but four quarters are too few to judge it.
