# Economic or accounting?

*White paper on Lumen-ALM. All figures are from a synthetic insurer.*

## Summary

An insurer's net financial result is investment income less the finance expense on its insurance liabilities. IFRS 9 and IFRS 17 each offer choices about where changes in value are booked. The two sides rarely line up, and the reader of the P&L cannot tell a real gap between assets and liabilities from an accounting one.

This paper describes an engine that separates the two. It splits the result by driver, compares it with an economic result, and names the causes of the difference. In the synthetic year of this paper, the economic result and the reported P&L differ in every quarter, by up to CHF 8 million, in both directions.

## 1. Four shortcuts that fail

**"The duration gap includes the CSM."** Under the general model, the CSM accretes at a locked-in rate and does not react to current rates. Adding it to the liabilities makes them look longer or shorter than they are. The gap has to be measured on the fulfilment cash flows.

**"The total gap is small, so the book is matched."** Offsetting positions at different maturities add up to little. A change in the shape of the curve brings them out.

**"Wider spreads mean higher credit losses."** A wider spread lowers fair value at once. Expected credit losses follow credit risk and stages. One can move without the other, and they are booked in different places.

**"The sale of bonds improved the result."** For bonds at fair value through OCI, a sale moves an existing gain from OCI to P&L. Nothing is earned.

## 2. The method

Each holding, hedge and group of contracts gets seven drivers: carry, interest rates, credit, markets, exchange rates, realised gains, and whatever remains unexplained. Every driver has a P&L part and an OCI part. The parts add up to the booked result to the cent.

The economic result takes every asset at its full fair value return and deducts the finance effect on the fulfilment cash flows. The difference to the P&L has five possible causes, listed below.

Sensitivities come from full runs of the source models for non-life business and reinsurance, and from duration assumptions for life business. [Chapter 2](02-attribution.md) has the details.

## 3. One year

<!-- BEGIN GENERATED: mismatch -->
| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Economic result | 11.31 | 7.51 | 2.18 | -9.71 |
| Gains and losses on assets booked in OCI | +1.11 | -14.55 | +4.72 | -4.69 |
| Interest rate effects on liabilities booked in OCI | -2.82 | +23.57 | -3.15 | +6.12 |
| Translation of foreign entities, booked in OCI | -0.19 | -0.16 | +0.40 | +0.86 |
| Fair value of assets at amortised cost, not booked | +0.06 | -1.70 | +0.76 | -0.70 |
| Finance effects taken to the CSM | -4.85 | -2.31 | -1.26 | +6.46 |
| **Booked in P&L** | 4.62 | 12.35 | 3.65 | -1.66 |
<!-- END GENERATED: mismatch -->

Q2 is the instructive quarter. The 40 basis point fall in rates raised the value of bonds and liabilities alike, mostly in OCI. The swap that lengthens the assets is booked in P&L, and so is the gain on the bonds sold.

<!-- BEGIN GENERATED: q2 -->
| CHF million, 2026Q2 | Investments P&L | Investments OCI | Hedges P&L | Insurance finance P&L | Insurance finance OCI | Net P&L | Net OCI |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| Carry | 5.80 | -0.10 | 0.09 | -1.84 | -0.06 | 4.05 | -0.16 |
| Interest rates | 0.00 | 22.81 | 3.37 | 0.09 | -24.49 | 3.46 | -1.68 |
| Credit spreads and expected credit losses | -0.01 | -5.06 | 0.00 | 0.00 | 0.00 | -0.01 | -5.06 |
| Equities, property and funds | 115.36 | 0.40 | 0.00 | -113.17 | 0.00 | 2.18 | 0.40 |
| Exchange rates and guarantee hedge | 0.35 | 7.07 | -0.35 | 0.05 | -6.90 | 0.04 | 0.16 |
| Realised gains (moved from OCI) | 2.70 | -2.70 | 0.00 | 0.00 | 0.00 | 2.70 | -2.70 |
| Unexplained | 0.00 | -0.80 | -0.05 | -0.01 | 0.98 | -0.07 | 0.18 |
| **Booked** | 124.19 | 21.62 | 3.07 | -114.90 | -30.47 | 12.35 | -8.85 |
<!-- END GENERATED: q2 -->

Of the CHF 12.35 million in P&L, CHF 2.70 million came from the sale and CHF 3.37 million from the swap. The loss that the swap was meant to offset is in OCI. Hedge accounting could reduce this mismatch. This version does not model it.

## 4. The gap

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

Life business is almost neutral to a parallel shift and exposed to the shape of the curve. A single duration figure would have hidden this.

## 5. One economy

The gap can be measured only if both sides see the same interest rates. The modules of this series were built one after the other and use three different rate paths for 2026. The same can happen in a real group, where life, non-life and investment teams take their curves from different systems.

<!-- BEGIN GENERATED: paths -->
| Change of the CHF curve, basis points | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | Year |
| :-- | --: | --: | --: | --: | --: |
| Lumen-AoM (life) | +5 | -40 | +5 | -10 | -40 |
| Lumen-PAA (non-life) | +6 | +6 | +4 | -60 | -44 |
| Lumen-RI (reinsurance held) | +2 | +5 | -9 | -76 | -78 |
| **Common path in Lumen-ALM** | +5 | -40 | +5 | -10 | -40 |
<!-- END GENERATED: paths -->

The engine refuses to run if the modules report different curves. For the demonstration, the non-life and reinsurance modules were run again on one path.

## 6. Solvency

The engine explains the way from IFRS equity to the risk-bearing capital supplied by the insurer, and shows what it cannot explain. Under the Swiss Solvency Test, the insurer's own taxes stay outside the balance sheet and planned dividends are deducted. It compares the ratio with the insurer's own limit, and planned dividends with the statutory amounts. These are questions for a person. The engine does not say whether a dividend can be paid.

## 7. Responsibility

The commentary is written by rules, and every number in it is checked against the calculated figures. An AI assistant can run the engine, explain the output and record decisions. It does not calculate and it does not decide. A named person approves the pack.

## 8. Limits

* All data is synthetic. The liabilities come from books built for different insurers; assets, hedges and solvency figures are made up. The year shows how the method works and says nothing about a real insurer.
* Life key rates rest on one duration for each portfolio, without a second-order term.
* The effect of rates on guarantees in participating contracts is not in the stresses.
* No hedge accounting, no options, no tax on the financial result. Solvency capital is supplied, not calculated.
* The group result adds a flash estimate that uses the original rate paths of the non-life modules.
* The IFRS paragraphs were read in the EU text and, for the application guidance, in the Australian text, which has the same paragraph numbers. The Swiss ordinance was read as in force on 26 February 2026.
* No saving of working time is claimed, because none was observed.

This paper is not accounting, actuarial, investment or audit advice.
