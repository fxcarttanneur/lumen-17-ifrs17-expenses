# 2. Attribution and mismatch

## Seven drivers

| Driver | What it holds |
| --- | --- |
| Carry | income at book yield, less interest accreted on the liabilities |
| Interest rates | moves of the risk-free curve, key rate by key rate, with a second-order term |
| Credit | moves of credit spreads, expected credit losses, moves of the illiquidity premium of the liabilities |
| Equities, property and funds | returns, less the part passed on to policyholders |
| Exchange rates and guarantee hedge | currency effects, forwards, and the cost and hedge of guarantees |
| Realised gains | a sale of bonds moves a gain from OCI to P&L; the net effect is zero |
| Unexplained | the rest, always shown |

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

## Where each effect is booked

| Item | P&L | OCI |
| --- | --- | --- |
| Bonds at fair value through OCI | interest, expected credit losses, realised gains | other changes in fair value |
| Mortgages at amortised cost | interest, expected credit losses | nothing; the change in fair value is not booked |
| Equities and funds at fair value through P&L, investment property under the fair value model | everything | nothing |
| Strategic equities, OCI option | dividends | everything else, without later transfer to P&L |
| Swaps, forwards | everything; no hedge accounting in this version | nothing |
| Life contracts, general model | interest at the locked-in rate (IFRS 17.B131) | effect of current rates (OCI option, IFRS 17.88); without the option, everything is in P&L |
| Contracts with direct participation features | everything that is not in the CSM | nothing in this example |
| Non-life claims | interest at the rate of the date the claim was incurred (IFRS 17.B133) | effect of current rates |
| Reinsurance held | everything in this example | nothing |

For bonds at fair value through OCI, the loss allowance is booked in OCI and does not reduce the carrying amount (IFRS 9.5.5.2). EUR bonds held by the Swiss entity send the exchange difference on their amortised cost to P&L and the rest to OCI (IFRS 9.B5.7.2A). The EUR entity is translated through OCI (IAS 21.39).

## Economic result

For the economic result, every asset counts with its full fair value return, and the finance effect on the fulfilment cash flows is deducted. The CSM is left out because it is not a cash obligation and, under the general model, does not move with current rates.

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

A mismatch does not mean that something was booked wrongly. It tells the reader which part of the result does not represent value created or lost.

## Unexplained

The engine estimates each effect from sensitivities, while the synthetic data values every bond in full. The two never agree exactly, and the difference is shown here.

<!-- BEGIN GENERATED: unexplained -->
| Unexplained, P&L and OCI, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Assets | +0.04 | -0.80 | +0.21 | -0.25 |
| Hedges | +0.01 | -0.05 | +0.01 | -0.01 |
| Liabilities | +0.02 | +0.97 | +0.02 | +0.07 |
| **Net** | +0.06 | +0.12 | +0.24 | -0.20 |
<!-- END GENERATED: unexplained -->

Amounts above a limit set in the policy file are flagged for review. In Q2 both assets and liabilities exceed it. The asset sensitivities were measured at the opening and are a quarter old by the closing date, and the life durations have no second-order term.
