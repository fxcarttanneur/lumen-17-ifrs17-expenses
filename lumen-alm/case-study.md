# Case study: Alpina Demo Group, 2026

> Written by `scripts/build_docs.py` from runs on synthetic data. Do not edit by hand.

The liabilities come from runs of Lumen-CSM, Lumen-AoM, Lumen-PAA and Lumen-RI. Assets, hedges and solvency figures, target capital included, are made up. The books were built for different insurers, so the group total is an illustration.

## The year

| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Net financial result in P&L | 4.62 | 12.35 | 3.65 | -1.66 |
| Net financial result in OCI | 1.90 | -8.85 | -1.97 | -2.29 |
| Economic result | 11.31 | 7.51 | 2.18 | -9.71 |
| Accounting mismatch in P&L | -6.70 | +4.85 | +1.47 | +8.05 |
| SST ratio, from supplied capital and target capital | 170% | 171% | 189% | 183% |

Q2 is the most interesting quarter. Rates fell by 40 basis points and some bonds were sold at a gain, so P&L came out well above the economic result.

## P&L by driver

| Net P&L, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Carry | +3.86 | +4.05 | +4.06 | +4.11 |
| Interest rates | -0.42 | +3.46 | -0.45 | +0.90 |
| Credit spreads and expected credit losses | -0.02 | -0.01 | -0.35 | -0.01 |
| Equities, property and funds | +1.14 | +2.18 | +0.44 | -5.90 |
| Exchange rates and guarantee hedge | +0.05 | +0.04 | -0.06 | -0.75 |
| Realised gains (moved from OCI) | +0.00 | +2.70 | +0.00 | +0.00 |
| Unexplained | +0.01 | -0.07 | +0.00 | -0.01 |
| **Booked** | 4.62 | 12.35 | 3.65 | -1.66 |

## OCI by driver

| Net OCI, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Carry | -0.17 | -0.16 | -0.67 | -0.52 |
| Interest rates | -0.27 | -1.68 | +0.34 | -1.54 |
| Credit spreads and expected credit losses | +1.85 | -5.06 | -1.82 | +2.45 |
| Equities, property and funds | +0.24 | +0.40 | +0.34 | -1.64 |
| Exchange rates and guarantee hedge | +0.19 | +0.16 | -0.40 | -0.86 |
| Realised gains (moved from OCI) | +0.00 | -2.70 | +0.00 | +0.00 |
| Unexplained | +0.06 | +0.18 | +0.23 | -0.18 |
| **Booked** | 1.90 | -8.85 | -1.97 | -2.29 |

## From the economic result to P&L

| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Economic result | 11.31 | 7.51 | 2.18 | -9.71 |
| Gains and losses on assets booked in OCI | +1.11 | -14.55 | +4.72 | -4.69 |
| Interest rate effects on liabilities booked in OCI | -2.82 | +23.57 | -3.15 | +6.12 |
| Translation of foreign entities, booked in OCI | -0.19 | -0.16 | +0.40 | +0.86 |
| Fair value of assets at amortised cost, not booked | +0.06 | -1.70 | +0.76 | -0.70 |
| Finance effects taken to the CSM | -4.85 | -2.31 | -1.26 | +6.46 |
| **Booked in P&L** | 4.62 | 12.35 | 3.65 | -1.66 |

## Q2 in detail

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

## Unexplained

| Unexplained, P&L and OCI, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Assets | +0.04 | -0.80 | +0.21 | -0.25 |
| Hedges | +0.01 | -0.05 | +0.01 | -0.01 |
| Liabilities | +0.02 | +0.97 | +0.02 | +0.07 |
| **Net** | +0.06 | +0.12 | +0.24 | -0.20 |

The bond sensitivities are measured at the opening, when each bond was a quarter longer. In Q2, when rates moved most, this leaves a visible remainder on both sides. It is shown separately and not spread over the other drivers.

## Interest rate position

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

| Duration in years, end of 2026 | Assets with hedges | Liabilities | Gap |
| :-- | --: | --: | --: |
| Life | 8.5 | 11.0 | -0.1 |
| Non-life and reinsurance | 2.5 | 2.2 | 0.6 |
| Shareholders' fund | not shown | not shown | not shown |

## Stresses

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

## From IFRS equity to solvency capital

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

Risk-bearing capital and target capital are inputs that the insurer supplies. Lumen-ALM does not calculate them. In this demo both are made up, so the ratios show the layout and say nothing about solvency.

Alpina Life EU plans a dividend above its statutory amount in every quarter. The pack flags this for review and draws no conclusion.

## Group result with Lumen-Pulse

| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Insurance service result, Lumen-Pulse flash estimate | 7.98 | 35.61 | 11.40 | 12.60 |
| Net financial result, Lumen-ALM | 4.62 | 12.35 | 3.65 | -1.66 |
| **Group result before other expenses and tax** | 12.60 | 47.97 | 15.05 | 10.94 |

## One rate path

| Change of the CHF curve, basis points | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | Year |
| :-- | --: | --: | --: | --: | --: |
| Lumen-AoM (life) | +5 | -40 | +5 | -10 | -40 |
| Lumen-PAA (non-life) | +6 | +6 | +4 | -60 | -44 |
| Lumen-RI (reinsurance held) | +2 | +5 | -9 | -76 | -78 |
| **Common path in Lumen-ALM** | +5 | -40 | +5 | -10 | -40 |

| Finance result, P&L and OCI, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Non-life, gross, as published by the module | -0.11 | -0.17 | -0.29 | -3.07 |
| Non-life, gross, on the common path | -0.14 | -1.49 | -0.04 | -0.71 |
| Reinsurance held, as published by the module | 0.00 | 0.05 | 0.19 | 0.63 |
| Reinsurance held, on the common path | 0.00 | 0.14 | 0.05 | 0.16 |

## Controls and review

| Quarter | Controls passed | Status | Items to decide |
| :-- | --: | --: | --: |
| 2026Q1 | 12 of 12 | needs_review | 11 |
| 2026Q2 | 12 of 12 | needs_review | 15 |
| 2026Q3 | 12 of 12 | needs_review | 12 |
| 2026Q4 | 12 of 12 | needs_review | 13 |

## Draft commentary for Q2

As proposed by the engine, before a person's decision:

- The net financial result for 2026Q2 is CHF 12.35m in P&L and -8.85m in OCI. The largest driver in P&L is carry, +4.05m. Added to the Lumen-Pulse flash estimate of the insurance service result, 35.61m, it gives a group result of 47.97m before other expenses and tax.
- With assets and liabilities at current value and the CSM left out, the result is 7.51m. The accounting mismatch is +4.85m, and its largest cause is 'Interest rate effects on liabilities booked in OCI' with +23.57m.
- Interest rates moved the assets by +22.81m and the liabilities by -24.49m in OCI. +3.46m went through P&L.
- One basis point more on every rate changes economic value by CHF -121,900. The net figure hides a gap of +193,570 at 10 years.
- The stress with the largest loss is 'Credit spreads +150 bp': -98.98m of economic value and the SST ratio at 153%. Target capital is supplied by the insurer and held constant. Before the stress, the ratio is 171%, below the internal limit of 180%.
