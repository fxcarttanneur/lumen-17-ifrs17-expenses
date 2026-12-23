# 4. Solvency bridge

Under the Swiss Solvency Test (SST), the ratio compares risk-bearing capital with target capital. Lumen-ALM does not calculate either. The insurer supplies both, and the engine explains the way from IFRS equity to the supplied capital.

<!-- BEGIN GENERATED: bridge -->
| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| IFRS equity | 488.15 | 530.92 | 644.33 | 646.33 |
| CSM, not a liability in the SST | 443.53 | 436.20 | 430.58 | 405.39 |
| Risk adjustment, replaced by the market value margin | 114.33 | 114.85 | 115.09 | 116.62 |
| Market value margin | -88.00 | -91.00 | -92.00 | -94.00 |
| Assets at amortised cost, to fair value | 0.77 | 2.47 | 1.71 | 2.42 |
| Tax on these differences | -70.59 | -69.38 | -68.31 | -64.56 |
| Discounting of liabilities, after tax | -31.00 | -34.00 | -34.00 | -36.00 |
| **Calculated** | 857.18 | 890.06 | 997.41 | 976.19 |
| Not explained | 0.40 | -0.60 | 0.30 | 0.50 |
| **Risk-bearing capital, supplied** | 857.58 | 889.46 | 997.71 | 976.69 |
| Target capital | 505.00 | 520.00 | 525.00 | 530.00 |
| SST ratio | 170% | 171% | 190% | 184% |
| Internal limit | 180% | 180% | 180% | 180% |
<!-- END GENERATED: bridge -->

* The CSM is a liability under IFRS 17 and not under the SST, so it comes back, less tax.
* The risk adjustment is replaced by the market value margin.
* Assets at amortised cost are taken to fair value.
* Differences in discounting are supplied by the insurer.
* Whatever is left is shown as "Not explained". Above a limit it goes to a person.

The terms follow the regime in `solvency.json`: SST, Solvency II or another one. Under Solvency II, the insurer supplies eligible own funds, the solvency capital requirement and the risk margin. Without solvency figures the bridge is left out.

The ratio formula is an input. This version supports one: risk-bearing capital over target capital, with the market value margin counted among the liabilities. It follows the text that revised the Swiss insurance supervision ordinance (article 39). Check the current ordinance before you rely on it.

## Indicators, not advice

Two indicators ask a question. The first compares the ratio with the insurer's own limit. The second compares each entity's planned dividend with the distributable amount from its statutory accounts. Dividends depend on those accounts and not on IFRS profit. The engine never says whether a dividend can be paid.

In the stresses, target capital is held constant. In reality it would change, so a stressed ratio is an indication.
