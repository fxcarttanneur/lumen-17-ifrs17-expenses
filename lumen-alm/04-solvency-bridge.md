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
| Discounting of liabilities | -31.00 | -34.00 | -34.00 | -36.00 |
| Own deferred taxes, left out of the SST | 35.00 | 35.00 | 35.00 | 35.00 |
| Planned dividends | -60.00 | -60.00 | -60.00 | -60.00 |
| **Calculated** | 902.78 | 934.44 | 1,040.71 | 1,015.76 |
| Not explained | 0.40 | -0.60 | 0.30 | 0.50 |
| **Risk-bearing capital, supplied** | 903.18 | 933.84 | 1,041.01 | 1,016.26 |
| Target capital | 530.00 | 545.00 | 550.00 | 555.00 |
| SST ratio | 170% | 171% | 189% | 183% |
| Internal limit | 180% | 180% | 180% | 180% |
<!-- END GENERATED: bridge -->

* The CSM is a liability under IFRS 17 and not under the SST, so it comes back.
* The risk adjustment is replaced by the market value margin.
* Assets at amortised cost are taken to fair value.
* The insurer's own taxes stay outside the SST balance sheet (AVO, article 32). So no tax is deducted, and deferred taxes in IFRS equity are taken out.
* Planned dividends are deducted, and so are intangible assets, own shares held at own risk and latent property taxes, if there are any (AVO, article 32). The insurer lists them.
* Differences in discounting are supplied by the insurer.
* Whatever is left is shown as "Not explained". Above a limit it goes to a person.

The terms follow the regime in `solvency.json`: SST, Solvency II or another one. Under Solvency II, the insurer supplies eligible own funds, the solvency capital requirement, the risk margin and a tax rate. Without solvency figures the bridge is left out.

The ratio formula is an input. This version supports one: risk-bearing capital over target capital, with the market value margin counted among the liabilities. It follows articles 30 and 39 of the Swiss insurance supervision ordinance (AVO), as in force on 26 February 2026.

## Indicators, not advice

Two indicators ask a question. The first compares the ratio with the insurer's own limit. The second compares each entity's planned dividend with the distributable amount from its statutory accounts. Dividends depend on those accounts and not on IFRS profit. The engine never says whether a dividend can be paid.

In the stresses, target capital is held constant. In reality it would change, so a stressed ratio is an indication.
