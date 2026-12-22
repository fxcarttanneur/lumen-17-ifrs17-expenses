# 6. Commentary engine and governance

## 6.1 How the commentary is written

1. The run writes `bridge_facts.json`: every amount and group the text may use.
2. Fixed templates turn the facts into sentences. No language model is involved.
3. BRG-10 checks that each amount and group in the text is in the facts file.
4. The text is marked _PROPOSED_. A named person edits and approves it.

A quarter with a failed control gets no commentary.

The proposed text for the fourth quarter:

* **Headline.** IFRS 17 profit is CHF 5.26m and statutory profit CHF 3.48m: IFRS is CHF 1.77m above statutory. At the close, IFRS 17 equity is CHF 78.36m against statutory equity of CHF 54.83m, a gap of CHF 23.54m.
* **What explains the equity gap.** Effect on equity by driver: prudence margins CHF 202.43m (of which CHF 132.66m is future charges on unit-linked funds, which the statutory reserve leaves out), CSM CHF -181.71m, risk adjustment CHF -37.66m, acquisition costs CHF 17.32m, bonds at fair value CHF 27.31m, deferred tax CHF -4.15m.
* **What moved it this quarter.** Prudence margins CHF -7.24m, risk adjustment CHF 0.62m, acquisition costs CHF -0.33m, CSM CHF 3.08m, bonds CHF 4.57m, deferred tax CHF -0.10m. Of the total, CHF -1.19m went to OCI and not to profit.
* **Statutory profit ahead of IFRS 17.** CH\_ENDOW\_2023\_REMAINING, CHF 0.63m against CHF 0.36m; CH\_ENDOW\_2024\_REMAINING, CHF 0.79m against CHF 0.59m. Check the interest result first: the statutory reserve is credited at the low tariff rate, IFRS 17 accretes at the higher locked-in rate.
* **Condition for dividends.** Swiss law ties dividends to the statutory accounts, whatever IFRS 17 shows. For information, this quarter's statutory profit is CHF 3.13m after CHF 0.35m to the legal reserve. Solvency requirements (SST) can restrict dividends further and are not modelled.

## 6.2 What gets flagged

BRG-09 flags a driver that moves profit by CHF 0.10m or more in one group, or by 5% or more of a portfolio's opening statutory equity. It raised 130 flags over the year. The group threshold is Lumen-AoM's and is low for this bridge, because the prudence margins of the endowment book move by millions each quarter. A real deployment should set its own.

## 6.3 Controls over the year

| Control | Title                                                                                                  | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| ------- | ------------------------------------------------------------------------------------------------------ | ------ | ------ | ------ | ------ |
| BRG-01  | IFRS 17 lens equals Lumen-AoM to the cent                                                              | PASS   | PASS   | PASS   | PASS   |
| BRG-02  | Both lenses hold the same groups and cash flows                                                        | PASS   | PASS   | PASS   | PASS   |
| BRG-03  | Opening equals the previous close on both bases                                                        | PASS   | PASS   | PASS   | PASS   |
| BRG-04  | Equity bridge closes to the cent                                                                       | PASS   | PASS   | PASS   | PASS   |
| BRG-05  | Profit bridge closes to the cent                                                                       | PASS   | PASS   | PASS   | PASS   |
| BRG-06  | CSM and loss component exclusive; loss component counted once                                          | PASS   | PASS   | PASS   | PASS   |
| BRG-07  | Statutory basis: no Zillmer deduction, tariff rate within the maximum, reserve not below best estimate | PASS   | PASS   | PASS   | PASS   |
| BRG-08  | Quarters add up to the year and the income gap equals the change in the equity gap                     | PASS   | PASS   | PASS   | PASS   |
| BRG-09  | Materiality screen for the commentary                                                                  | FLAG   | FLAG   | FLAG   | FLAG   |
| BRG-10  | Commentary figures grounded in the facts                                                               | PASS   | PASS   | PASS   | PASS   |

[Appendix B](../appendices/appendix-b-controls.md) gives the rule behind each control.

## 6.4 Seeded incidents

Two errors are planted in the data to show that the controls work. Each is stopped by one control, before any figure is published.

| Incident                     | Quarter blocked | Stopped by |
| ---------------------------- | --------------- | ---------- |
| `2026Q3_group_missing`       | 2026Q3          | BRG-02     |
| `2026Q1_zillmerised_reserve` | 2026Q1          | BRG-07     |

## 6.5 Audit trail

Each Audit Pack holds a run manifest with the hash of every input and output, the engine version and the Lumen-AoM version used. An input that does not match its recorded hash is refused.
