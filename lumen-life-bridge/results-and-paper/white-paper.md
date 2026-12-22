# White paper

_White paper on Lumen-Life-Bridge. Written for the CFO, the Chief Actuary and the Head of Financial Reporting. All data is synthetic._

## 1. Summary

Swiss life insurers in an IFRS group close the same contracts twice. Dividends are tied by law to the statutory accounts, while investors read the IFRS 17 ones. That is a condition management works under, so it needs to understand the difference between the two results. In practice that explanation is often assembled by hand after both closes, with an "other" line to make it add up.

Lumen-Life-Bridge replaces that work with one run. It values the same groups of contracts on both bases and explains the gap in equity and profit with six defined drivers. It has no balancing line. On the synthetic 2026 book, IFRS 17 profit is CHF 17.03m against CHF 9.84m statutory, and every cent of the difference is assigned to a driver, a group and a quarter.

## 2. Why the two results differ

The two bases answer different questions. Swiss statutory accounts ask whether the company can meet its obligations with a margin of safety. IFRS 17 asks how much profit the service provided this year has earned. Four consequences follow.

**Prudence is implicit in one and explicit in the other.** The statutory reserve builds margins into its interest, claims and expense assumptions. IFRS 17 takes a best estimate and shows a separate risk adjustment.

**Profit on new business is recognised differently.** Statutory accounts expense acquisition costs at issue, so a growing company shows a loss on good business. IFRS 17 shows no gain and no loss on a profitable group at issue, and carries the expected profit as a contractual service margin.

**Interest rates reach only one liability.** The statutory reserve keeps its tariff rate. The IFRS 17 best estimate is revalued every quarter, and so are the bonds under IFRS 9.

**Unit-linked charges are counted at different times.** The statutory reserve equals the funds. The IFRS 17 best estimate also counts the charges the insurer expects to take in future.

## 3. The method

### 3.1 One set of contracts, two independent lenses

The IFRS 17 lens reads the best estimate, risk adjustment, CSM and results of 17 Swiss groups from Lumen-AoM. The statutory lens rolls its own reserve forward on prudent assumptions, using the same premiums, claims and expenses. Neither is derived from the other. If the statutory reserve were the best estimate plus a margin, the bridge would explain nothing.

### 3.2 Six drivers

| Driver | What it measures                                                                                                  |
| ------ | ----------------------------------------------------------------------------------------------------------------- |
| D1     | the statutory reserve above the best estimate: prudence on term and endowment, future fund charges on unit-linked |
| D2     | the IFRS 17 risk adjustment                                                                                       |
| D3     | future acquisition loadings, less any capitalised acquisition costs                                               |
| D4     | the CSM, profit not yet earned                                                                                    |
| D5     | bonds at fair value against amortised cost                                                                        |
| D6     | deferred tax on the five drivers above                                                                            |

The formulas are in [chapter 2](../reference/02-bridge-mathematics.md). The profit bridge is the movement of the equity bridge, less what IFRS 17 and IFRS 9 record in other comprehensive income.

Acquisition costs need care. It is tempting to present them and the CSM as two separate deferrals. Under IFRS 17 they are not: acquisition costs are part of the cash flows and reduce the CSM. The definitions above avoid counting them twice.

### 3.3 The bases change timing, not total profit

When the last contract ends, both liabilities are zero and every driver is zero. Total comprehensive income over the life of the book is then the same on both bases. Income that IFRS shows earlier than the statutory accounts is income it will not show again later.

## 4. Swiss rules that shape the result

**No Zillmer deduction.** AVO art. 65 and AVO-FINMA art. 36 do not allow the reserve to be reduced for unrecovered acquisition costs, except in some foreign branches. A bridge that starts from a Zillmerised reserve would be wrong here.

**Capitalisation is possible, as an asset.** FINMA Circular 2024/2 allows it for individual life under conditions. Applied to both new cohorts without testing those conditions, it would raise the 2026 statutory profit to CHF 13.00m and leave IFRS 17 unchanged.

**The technical rate is capped.** Tariffs in CHF outside occupational pensions may use at most 0.35% since 1 September 2024.

**Dividends depend on the statutory accounts.** This is a condition set by law and not a finding of the bridge. Life insurers allocate at least 10% of profit to the legal reserve until it reaches half of the statutory capital. Solvency requirements can restrict dividends further.

## 5. Results for 2026

| CHF millions                              | Equity at the close |    Profit |
| ----------------------------------------- | ------------------: | --------: |
| **Swiss statutory**                       |           **54.83** |  **9.84** |
| D1 Removal of statutory prudence margins  |              202.43 |    -22.25 |
| D2 Risk adjustment                        |              -37.66 |     -1.23 |
| D3 Acquisition costs                      |               17.32 |      2.73 |
| D4 Unearned profit (CSM)                  |             -181.71 |      6.62 |
| D5 Asset basis (IFRS 9 against book cost) |               27.31 |     18.17 |
| D6 Deferred tax                           |               -4.15 |     -0.61 |
| Less OCI after tax                        |                0.00 |      3.76 |
| **IFRS 17**                               |           **78.36** | **17.03** |

By quarter:

CHF millions.

| Quarter | Statutory equity | IFRS 17 equity | Statutory profit | IFRS 17 profit | OCI after tax | Flags | Blocking failures |
| ------- | ---------------: | -------------: | ---------------: | -------------: | ------------: | ----: | ----------------: |
| 2026Q1  |            46.50 |          69.44 |             1.51 |           4.36 |         -0.01 |    30 |                 0 |
| 2026Q2  |            48.11 |          70.40 |             1.61 |           3.12 |         -2.17 |    43 |                 0 |
| 2026Q3  |            51.34 |          74.29 |             3.24 |           4.30 |         -0.40 |    30 |                 0 |
| 2026Q4  |            54.83 |          78.36 |             3.48 |           5.26 |         -1.19 |    27 |                 0 |

By portfolio:

| CHF millions                              | Term life | Endowment | Unit-linked |     Total |
| ----------------------------------------- | --------: | --------: | ----------: | --------: |
| **Swiss statutory**                       |  **0.58** |  **6.50** |    **2.76** |  **9.84** |
| D1 Removal of statutory prudence margins  |      6.75 |    -27.85 |       -1.15 |    -22.25 |
| D2 Risk adjustment                        |     -1.66 |     -0.91 |        1.34 |     -1.23 |
| D3 Acquisition costs                      |      1.09 |      1.65 |        0.00 |      2.73 |
| D4 Unearned profit (CSM)                  |     -4.05 |      2.93 |        7.74 |      6.62 |
| D5 Asset basis (IFRS 9 against book cost) |      0.44 |     17.73 |        0.00 |     18.17 |
| D6 Deferred tax                           |     -0.39 |      0.97 |       -1.19 |     -0.61 |
| Less OCI after tax                        |     -0.57 |      4.33 |        0.00 |      3.76 |
| **IFRS 17**                               |  **2.20** |  **5.34** |    **9.50** | **17.03** |

Unit-linked produces most of the profit gap, through the release of the CSM (D4). Endowment carries the largest movements, because falling rates cut D1 and raise D5. The two partly cancel, and the effect of rates goes to other comprehensive income and not to profit. The second quarter shows it best: D1 moves by CHF -23.75m and D5 by CHF 19.79m in a single quarter.

The [executive case study](case_study.md) explains the difference for management.

## 6. Controls and governance

Ten controls run on every quarter. Nine can block it and one flags movements for the commentary. The most important are the tie to Lumen-AoM (BRG-01), the same groups and cash flows on both sides (BRG-02), and the equity and profit bridges without a balancing item (BRG-04 and BRG-05). Two planted errors, a missing group and a Zillmerised reserve, are each stopped by one control.

The CFO commentary is drafted from fixed templates. A check refuses any amount that is not in the run's facts file, and a named person approves the text. Details are in [chapter 6](../reference/06-commentary-governance.md).

## 7. Effect on the close

On stated assumptions, the CFO could sign off both results at WD8 instead of WD12. These are **estimates**, not observations, and [chapter 5](../reference/05-close-acceleration.md) lists them.

What the repository measures is run time. One quarter takes 24 to 27 ms, and the full year 0.13 s, on a book of 17 groups.

## 8. Limits

* The data is synthetic. The size of each driver follows from the assumptions in `config.py`.
* Statutory reserves are set by group. There is no policy file and no cash-flow projection.
* The split of D1 between interest and other margins is an approximation. Its total is exact.
* The 2026 groups are taken to include their acquisition costs, unpaid at the year end. Lumen-AoM does not state this.
* Out of scope: occupational pensions, guaranteed unit-linked, policyholder bonuses, reinsurance, expected credit losses, claims incurred but not settled, solvency capital and foreign entities.

## 9. Reproduce

```bash
pip install -e ".[dev]"
python -m lumen_life_bridge.data_generator
python -m lumen_life_bridge.pipeline --year 2026
pytest
```

The appendices give the [data schema](../appendices/appendix-a-data-schema.md), the [controls](../appendices/appendix-b-controls.md) and the [references](../appendices/appendix-c-references.md).
