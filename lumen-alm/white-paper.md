# Economic or accounting?

*White paper on Lumen-ALM. All figures are from a synthetic insurer.*

## Summary

An insurer's net financial result is its investment income less the finance expense on its insurance liabilities. Both IFRS 9 and IFRS 17 leave the insurer some choice about where a change in value is booked, and the choices made on the two sides rarely line up. Someone who reads only the P&L therefore cannot tell whether assets and liabilities have really drifted apart or whether the difference comes from the accounting.

This paper describes an engine that separates the two effects. It splits the result by driver, sets it against an economic result and explains the difference cause by cause. In the synthetic year used here, reported P&L differs from the economic result in every quarter, by up to about CHF 8 million, sometimes above it and sometimes below.

## 1. Four common misreadings

**Including the CSM in the duration gap.** Under the general model the CSM accretes interest at a locked-in rate, so it does not react when current rates move. If it is added to the liabilities, they look longer or shorter than they are. The gap should be measured on the fulfilment cash flows.

**Taking a small total gap for a matched book.** A long position at one maturity and a short one at another can cancel out in the total and still cost money as soon as the curve changes shape.

**Reading wider spreads as higher credit losses.** A wider spread lowers fair value immediately, whereas expected credit losses depend on credit risk and on the stage of the asset. Either can move without the other, and they are booked in different places.

**Crediting a bond sale with an improved result.** When a bond at fair value through OCI is sold, a gain that already existed moves from OCI to P&L. The insurer is no better off than it was the day before.

## 2. The method

The result of each holding, hedge and group of contracts is split into seven drivers: carry, interest rates, credit, markets, exchange rates, realised gains, and an unexplained remainder. Each driver has a P&L part and an OCI part, and together they add up to the booked result to the cent.

For the economic result, every asset counts with its full fair value return, and the finance effect on the fulfilment cash flows is deducted. It can differ from P&L for five reasons, which the first table in section 3 lists.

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

Q2 shows the problem best. Rates fell by 40 basis points, which raised the value of both bonds and liabilities, and most of that went to OCI. The swap used to lengthen the assets, however, is booked in P&L, as is the gain on the bonds that were sold.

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

Of the CHF 12.35 million in P&L, CHF 2.70 million came from the sale and CHF 3.37 million from the swap, while the loss that the swap was meant to offset sits in OCI. Hedge accounting could reduce this mismatch, but this version does not model it.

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

The life business hardly reacts to a parallel shift, but it is exposed to a change in the shape of the curve. A single duration figure would not have shown that.

## 5. One set of interest rates

Measuring a gap only makes sense if assets and liabilities are valued on the same interest rates. The modules of this series were built one after the other, and between them they use three different rate paths for 2026. A real group can run into the same problem when its life, non-life and investment teams take their curves from different systems.

<!-- BEGIN GENERATED: paths -->
| Change of the CHF curve, basis points | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | Year |
| :-- | --: | --: | --: | --: | --: |
| Lumen-AoM (life) | +5 | -40 | +5 | -10 | -40 |
| Lumen-PAA (non-life) | +6 | +6 | +4 | -60 | -44 |
| Lumen-RI (reinsurance held) | +2 | +5 | -9 | -76 | -78 |
| **Common path in Lumen-ALM** | +5 | -40 | +5 | -10 | -40 |
<!-- END GENERATED: paths -->

If the modules report different curves, the engine refuses to run. For this demonstration, the non-life and reinsurance modules were run again on the path used for life business.

## 6. Solvency

The insurer supplies both its risk-bearing capital and its target capital from its own solvency calculation. The engine reconciles IFRS equity to the risk-bearing capital and shows any amount it cannot explain. It does not calculate or check target capital. Under the Swiss Solvency Test, the insurer's own taxes stay outside the balance sheet and planned dividends are deducted. The engine also compares the ratio with the insurer's own limit, and planned dividends with the distributable amounts from the statutory accounts. It raises these points for someone to look at and does not say whether a dividend can be paid.

## 7. Responsibility

The draft commentary is generated by fixed rules, and every number in it is checked against the calculated figures. An AI assistant can run the engine, explain the output and record the decisions people make, but the calculations stay in the engine and the decisions stay with the reviewer. A named person approves the pack.

## 8. Limits

* All data is synthetic. The liabilities come from books built for different insurers; assets, hedges and solvency figures are made up. The year illustrates the method and says nothing about any real insurer.
* Life key rates rest on one duration for each portfolio, without a second-order term.
* The stresses leave out the effect of rates on guarantees in participating contracts.
* Hedge accounting, options and tax on the financial result are not modelled, and the insurer has to supply its risk-bearing capital and target capital.
* The group result adds a flash estimate that uses the original rate paths of the non-life modules.
* The IFRS paragraphs were read in the EU text and, for the application guidance, in the Australian text, which has the same paragraph numbers. The Swiss ordinance was read as in force on 26 February 2026.
* No saving of working time was measured, and none is claimed.

This paper is not accounting, actuarial, investment or audit advice.
