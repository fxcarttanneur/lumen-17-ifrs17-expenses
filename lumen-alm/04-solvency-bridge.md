# 4. Solvency bridge

Under the Swiss Solvency Test (SST), the ratio compares risk-bearing capital with target capital. Both are inputs: the insurer takes them from its own SST calculation and enters them in `solvency.json`. Lumen-ALM explains how IFRS equity leads to the supplied risk-bearing capital, but it has no model for target capital and does not check that figure.

In the synthetic data both figures are made up. They are not derived from the demo's assets, liabilities or stresses, so the ratios below show the layout and say nothing about solvency.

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
| **Target capital, supplied** | 530.00 | 545.00 | 550.00 | 555.00 |
| SST ratio | 170% | 171% | 189% | 183% |
| Internal limit | 180% | 180% | 180% | 180% |
<!-- END GENERATED: bridge -->

* The CSM is a liability under IFRS 17 but not under the SST, so it is added back.
* The risk adjustment is replaced by the market value margin.
* Assets at amortised cost are taken to fair value.
* The insurer's own taxes stay outside the SST balance sheet (AVO, article 32). The bridge therefore deducts no tax on the differences and takes out the deferred taxes contained in IFRS equity.
* Planned dividends are deducted, and so are intangible assets, own shares held at own risk and latent property taxes, if there are any (AVO, article 32). The insurer lists them.
* Differences in discounting are supplied by the insurer.
* Any remaining difference is shown as "Not explained" and flagged for review if it exceeds a limit.

The terms follow the regime in `solvency.json`: SST, Solvency II or another one. Under Solvency II, the insurer supplies eligible own funds, the solvency capital requirement, the risk margin and a tax rate. Without solvency figures the bridge is left out.

The ratio formula is part of the input, and this version supports one: risk-bearing capital divided by target capital, with the market value margin counted among the liabilities. This follows articles 30 and 39 of the Swiss insurance supervision ordinance (AVO), as in force on 26 February 2026.

## Two indicators

The pack compares the ratio with the insurer's own limit, and each entity's planned dividend with the distributable amount in its statutory accounts, because dividends depend on those accounts and not on IFRS profit. Both are prompts for review. The engine never says whether a dividend can be paid.

The stresses change the risk-bearing capital only and keep the supplied target capital constant. In practice target capital would change as well, so read a stressed ratio as an indication only.
