# 3. Rate gap and stresses

## Key rates and duration

The main measure is the change in value for one basis point at 1, 2, 5, 10, 20 and 30 years. The pack also gives a duration in years, but only where the liabilities are large enough for that figure to be meaningful.

<!-- BEGIN GENERATED: ladder -->
| CHF thousand for +1 bp, end of 2026 | 1y | 2y | 5y | 10y | 20y | 30y | All |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Life, asset | -6 | -29 | -115 | -296 | -83 | 0 | -529 |
| Life, hedge | -0 | -0 | -1 | -50 | -32 | 0 | -83 |
| Life, liability | 0 | 0 | 3 | 552 | 61 | 0 | 616 |
| Life, net | -6 | -29 | -112 | 206 | -54 | 0 | 4 |
| Non-life and reinsurance, asset | -7 | -34 | -30 | 0 | 0 | 0 | -71 |
| Non-life and reinsurance, liability | 5 | 12 | 28 | 7 | 0 | 0 | 53 |
| Non-life and reinsurance, net | -2 | -22 | -2 | 7 | 0 | 0 | -18 |
| Shareholders' fund, asset | -4 | -20 | -52 | -7 | 0 | 0 | -84 |
| Shareholders' fund, net | -4 | -20 | -52 | -7 | 0 | 0 | -84 |
| Group, net | -12 | -72 | -166 | 205 | -54 | 0 | -99 |
<!-- END GENERATED: ladder -->

<!-- BEGIN GENERATED: gap -->
| Duration in years, end of 2026 | Assets with hedges | Liabilities | Gap |
| :-- | --: | --: | --: |
| Life | 8.5 | 11.0 | -0.1 |
| Non-life and reinsurance | 2.5 | 2.2 | 0.6 |
| Shareholders' fund | not shown | not shown | not shown |
<!-- END GENERATED: gap -->

The total for life business is close to zero, which suggests a matched book, but the individual maturities do not match. The business would gain if only 10-year rates rose, and lose if only 20-year rates did.

Contracts with direct participation features and the funds behind them are left out, because policyholders bear most of the movement.

## Where the sensitivities come from

* **Non-life and reinsurance:** Lumen-PAA and Lumen-RI are run again with each key rate 50 basis points up and down.
* **Life:** Lumen-AoM has one duration for each portfolio. Lumen-ALM spreads it over the two nearest key rates. This is an assumption, and the pack marks it as one.

For non-life and reinsurance, the shortcut can be tested against full runs:

<!-- BEGIN GENERATED: extrapolation -->
| Change of non-life and reinsurance liabilities, CHF million | -100 bp, shortcut | -100 bp, full run | -200 bp, shortcut | -200 bp, full run |
| :-- | --: | --: | --: | --: |
| 2026Q1 | 3.36 | 3.82 | 6.94 | 8.31 |
| 2026Q2 | 4.79 | 4.67 | 11.27 | 9.67 |
| 2026Q3 | 4.92 | 4.92 | 10.11 | 10.13 |
| 2026Q4 | 5.40 | 5.40 | 11.09 | 11.12 |
<!-- END GENERATED: extrapolation -->

The shortcut misses groups that become onerous only outside the calibrated range, so shocks above 50 basis points are marked as extrapolations.

## Stresses

<!-- BEGIN GENERATED: stress -->
| CHF million, end of 2026 | Assets | Hedges | Liabilities | Economic | P&L | OCI | CSM | SST ratio |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Rates +50 bp | -111.15 | -4.02 | +105.48 | -9.69 | -4.71 | +3.84 | -5.69 | 181% |
| Rates -50 bp | +112.77 | +4.32 | -105.55 | +11.54 | +5.03 | -2.39 | +5.69 | 185% |
| Rates +100 bp * | -220.69 | -7.73 | +210.89 | -17.52 | -9.11 | +9.14 | -11.38 | 180% |
| Rates -100 bp * | +227.17 | +8.95 | -211.18 | +24.93 | +10.38 | -3.33 | +11.38 | 188% |
| Rates +200 bp * | -434.90 | -14.23 | +421.49 | -27.63 | -16.96 | +24.08 | -22.76 | 178% |
| Rates -200 bp * | +460.81 | +19.12 | -422.65 | +57.28 | +22.02 | -0.85 | +22.76 | 193% |
| Steeper curve, 50 bp | +70.78 | +0.51 | -62.11 | +9.18 | +1.16 | +1.74 | +3.82 | 185% |
| Flatter curve, 50 bp | -70.45 | -0.51 | +62.07 | -8.89 | -1.15 | -1.52 | -3.82 | 182% |
| Credit spreads +75 bp * | -51.28 | +0.00 | +0.00 | -51.28 | +0.00 | -46.53 | +0.00 | 174% |
| Credit spreads +75 bp, 50% passed on to liabilities * | -51.28 | +0.00 | +25.05 | -26.23 | -0.52 | -20.95 | +0.00 | 178% |
| Credit spreads +150 bp * | -102.56 | +0.00 | +0.00 | -102.56 | +0.00 | -93.05 | +0.00 | 165% |
| Credit spreads +150 bp, 50% passed on to liabilities * | -102.56 | +0.00 | +50.06 | -52.50 | -1.04 | -41.95 | +0.00 | 174% |
| Equities and property -15% | -495.12 | +0.00 | +446.00 | -49.12 | -24.38 | -4.53 | -20.21 | 174% |
| Equities and property -30% | -990.23 | +0.00 | +891.99 | -98.24 | -48.76 | -9.06 | -40.42 | 165% |
| 5% of bonds and mortgages to stage 2 | +0.00 | +0.00 | +0.00 | +0.00 | -3.02 | +2.57 | +0.00 | 183% |

\* Outside the calibrated range of 50 basis points. Immediate effects before tax. Target capital is an input from the insurer and is held constant.
<!-- END GENERATED: stress -->

* **Credit spreads.** Wider spreads reduce the value of the assets. Whether the liabilities fall too depends on how the insurer sets its illiquidity premium. The first case assumes no effect on the liabilities, and the second passes on half of the move.
* **Expected credit losses** cannot be derived from a spread, so the move to stage 2 is a separate assumption. It reduces P&L but has no economic effect of its own.
* **Equities and property.** The insurer's share of a fall in the funds first reduces the CSM of each group, and once that is used up it reduces profit. The margin of one group cannot absorb the loss of another.
* **Guarantees.** The rate stresses leave out the cost of guarantees in participating contracts. That cost rises when rates fall, so the gain shown for lower rates is too high.
* **Target capital** is supplied by the insurer and stays the same in every stress, so the stressed SST ratios are only an indication.
* **Bonds inside the funds** are included in the rate stresses but not in the spread stresses.
