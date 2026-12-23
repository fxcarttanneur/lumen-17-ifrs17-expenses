# 3. Rate gap and stresses

## Key rates before duration

The main measure is the change in value for one basis point at 1, 2, 5, 10, 20 and 30 years. A duration in years is a second view, shown only where the liability is large enough for the figure to mean something.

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

The life business looks matched: its total is close to zero. It is not matched at each point of the curve. It would gain if 10-year rates rose alone and lose if 20-year rates did.

Contracts with direct participation features and their funds are left out, because policyholders bear most of the movement.

## Where the sensitivities come from

* **Non-life and reinsurance:** Lumen-PAA and Lumen-RI are run again with each key rate 50 basis points up and down.
* **Life:** Lumen-AoM has one duration for each portfolio. Lumen-ALM places it on the two nearest key rates. This is an assumption and is marked as such.

The first source can be tested against full runs:

<!-- BEGIN GENERATED: extrapolation -->
| Change of non-life and reinsurance liabilities, CHF million | -100 bp, shortcut | -100 bp, full run | -200 bp, shortcut | -200 bp, full run |
| :-- | --: | --: | --: | --: |
| 2026Q1 | 3.36 | 3.82 | 6.94 | 8.31 |
| 2026Q2 | 4.79 | 4.67 | 11.27 | 9.67 |
| 2026Q3 | 4.92 | 4.92 | 10.11 | 10.13 |
| 2026Q4 | 5.40 | 5.40 | 11.09 | 11.12 |
<!-- END GENERATED: extrapolation -->

The shortcut misses groups that turn onerous only beyond the calibrated range. Shocks above 50 basis points are therefore marked as extrapolations.

## Stresses

<!-- BEGIN GENERATED: stress -->
| CHF million, end of 2026 | Assets | Hedges | Liabilities | Economic | P&L | OCI | CSM | SST ratio |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Rates +50 bp | -111.15 | -4.02 | +105.48 | -9.69 | -4.71 | +3.84 | -5.69 | 183% |
| Rates -50 bp | +112.77 | +4.32 | -105.55 | +11.54 | +5.03 | -2.39 | +5.69 | 186% |
| Rates +100 bp * | -220.69 | -7.73 | +210.89 | -17.52 | -9.11 | +9.14 | -11.38 | 181% |
| Rates -100 bp * | +227.17 | +8.95 | -211.18 | +24.93 | +10.38 | -3.33 | +11.38 | 188% |
| Rates +200 bp * | -434.90 | -14.23 | +421.49 | -27.63 | -16.96 | +24.08 | -22.76 | 180% |
| Rates -200 bp * | +460.81 | +19.12 | -422.65 | +57.28 | +22.02 | -0.85 | +22.76 | 193% |
| Steeper curve, 50 bp | +70.78 | +0.51 | -62.11 | +9.18 | +1.16 | +1.74 | +3.82 | 186% |
| Flatter curve, 50 bp | -70.45 | -0.51 | +62.07 | -8.89 | -1.15 | -1.52 | -3.82 | 183% |
| Credit spreads +75 bp * | -51.28 | +0.00 | +0.00 | -51.28 | +0.00 | -46.53 | +0.00 | 176% |
| Credit spreads +75 bp, 50% passed on to liabilities * | -51.28 | +0.00 | +25.05 | -26.23 | -0.52 | -20.95 | +0.00 | 180% |
| Credit spreads +150 bp * | -102.56 | +0.00 | +0.00 | -102.56 | +0.00 | -93.05 | +0.00 | 168% |
| Credit spreads +150 bp, 50% passed on to liabilities * | -102.56 | +0.00 | +50.06 | -52.50 | -1.04 | -41.95 | +0.00 | 176% |
| Equities and property -15% | -495.12 | +0.00 | +446.00 | -49.12 | -24.38 | -4.53 | -20.21 | 176% |
| Equities and property -30% | -990.23 | +0.00 | +891.99 | -98.24 | -48.76 | -9.06 | -40.42 | 169% |
| 5% of bonds and mortgages to stage 2 | +0.00 | +0.00 | +0.00 | +0.00 | -3.02 | +2.57 | +0.00 | 184% |

\* Outside the calibrated range of 50 basis points. Immediate effects before tax, except the ratio. Target capital is held constant.
<!-- END GENERATED: stress -->

* **Credit spreads.** Assets lose value. How much the liabilities gain depends on how the insurer sets its illiquidity premium. The first case assumes nothing, the second passes on half.
* **Expected credit losses** do not follow from a spread. The move to stage 2 is a separate assumption. It hits P&L and has no economic effect of its own.
* **Equities and property.** The insurer's share of a fall in the funds reduces the CSM of each group until it is used up. After that it hits profit. One group's margin does not cover another's loss.
* **Guarantees.** The rate stresses leave out the cost of guarantees in participating contracts. It rises when rates fall, so the gain shown for lower rates is too favourable.
* **Bonds inside the funds** are part of the rate stresses but not of the spread stresses.
