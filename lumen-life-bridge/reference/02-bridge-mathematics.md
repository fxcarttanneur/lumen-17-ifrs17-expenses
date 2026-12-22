# 2. Bridge mathematics

All amounts are integer cents, per group of contracts, then added up. A positive driver raises IFRS 17 equity above statutory equity.

## 2.1 Two balance sheets

Both bases hold the same assets, at different values, against different liabilities.

$$E_{stat} = A + DAC - V - P - T$$

$$E_{IFRS} = A + G - (BEL + RA + CSM) - T + DT$$

| Symbol        | Meaning                                                                                                       |
| ------------- | ------------------------------------------------------------------------------------------------------------- |
| $$A$$         | assets at statutory book value                                                                                |
| $$G$$         | unrealised gain on those assets, in the IFRS 9 carrying amount only                                           |
| $$V$$         | statutory reserve                                                                                             |
| $$P$$         | acquisition costs payable: a separate liability in the statutory accounts, still inside the BEL under IFRS 17 |
| $$DAC$$       | capitalised acquisition costs, zero in the base case                                                          |
| $$T$$, $$DT$$ | current tax payable, and deferred tax (asset positive)                                                        |
| $$L$$         | present value of the future premium loadings for acquisition costs, on the statutory basis                    |

## 2.2 Six drivers

| Driver                                   | Formula                                | Usual sign          |
| ---------------------------------------- | -------------------------------------- | ------------------- |
| D1 Removal of statutory prudence margins | $$V - L - (BEL - P)$$                  | +                   |
| D2 Risk adjustment                       | $$-RA$$                                | -                   |
| D3 Acquisition costs                     | $$L - DAC$$                            | +                   |
| D4 Unearned profit                       | $$-CSM$$                               | -                   |
| D5 Asset basis                           | $$G$$                                  | + or -              |
| D6 Deferred tax                          | $$-t \times (D1 + D2 + D3 + D4 + D5)$$ | opposite to the sum |

Add the first five and $$L$$ cancels. What remains is $$V + P - DAC - (BEL + RA + CSM) + G$$, which is the difference between the two balance sheets before deferred tax. The bridge closes because of how the drivers are defined, and no balancing item is needed.

**What D1 contains.** On term and endowment, D1 is prudence: margins on claims, expenses and interest. On unit-linked it is something else. The statutory reserve is the value of the funds, while the BEL is lower because it counts the charges the insurer will take from those funds in future. D1 is then the value of those future charges. The table separates the portfolios for this reason.

| CHF millions                              | Term life | Endowment | Unit-linked |     Total |
| ----------------------------------------- | --------: | --------: | ----------: | --------: |
| **Swiss statutory**                       |  **1.28** | **34.83** |   **18.71** | **54.83** |
| D1 Removal of statutory prudence margins  |     24.33 |     45.44 |      132.66 |    202.43 |
| D2 Risk adjustment                        |     -5.55 |    -16.00 |      -16.11 |    -37.66 |
| D3 Acquisition costs                      |      5.28 |     12.04 |        0.00 |     17.32 |
| D4 Unearned profit (CSM)                  |    -16.59 |    -56.51 |     -108.61 |   -181.71 |
| D5 Asset basis (IFRS 9 against book cost) |      0.66 |     26.65 |        0.00 |     27.31 |
| D6 Deferred tax                           |     -1.22 |     -1.74 |       -1.19 |     -4.15 |
| **IFRS 17**                               |  **8.20** | **44.71** |   **25.45** | **78.36** |

**D3 and D4 are not two separate deferrals.** Under IFRS 17, acquisition costs are part of the fulfilment cash flows and reduce the CSM. D3 only shows the future acquisition loadings that the statutory reserve does not take into account.

**The loss component is a memo.** It is already inside the fulfilment cash flows. Adding it to the liability would count it twice, and BRG-06 checks that this does not happen.

## 2.3 The profit bridge

Statutory equity moves by statutory profit. IFRS equity moves by IFRS profit plus OCI. There are no dividends or capital movements in the year. Hence:

$$Profit_{IFRS} - Profit_{stat} = \Delta(D1 + \dots + D6) - OCI$$

BRG-05 is a real test and not an identity. The IFRS profit on the left comes from the insurance service result, finance result and OCI of Lumen-AoM. The drivers on the right come from the balance sheets.

## 2.4 The bases move profit in time

At the end of a contract's life there is no reserve, no BEL, no RA and no CSM left, so every driver is zero. The cumulative difference in total comprehensive income is then zero as well. The choice of basis changes when profit appears, not how much. On an unfinished book, the cumulative income difference always equals the change in the equity gap, which BRG-08 checks for every group.

The book here covers four quarters and has no projection to the end of the contracts, so this is an argument and not a run-off test.

## 2.5 The approximate part

The total D1 is exact. Its interest part is an estimate for term and endowment: reserve × duration × (current rate - tariff rate), CHF 27.29m at the close. It is reported as a memo and never enters the bridge.
