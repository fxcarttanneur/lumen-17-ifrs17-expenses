# Appendix A. Data schema

CSV files in UTF-8. Amounts are CHF with two decimals. `goc` is the group of contracts.

## A.1 From Lumen-AoM

In `src/lumen_life_bridge/data/lumen_aom/`, with `provenance.json` (version, commit, DOI and hashes).

| File                | One row per          | Columns                                                                                     |
| ------------------- | -------------------- | ------------------------------------------------------------------------------------------- |
| `aom_groups.csv`    | quarter, group, step | portfolio, meas\_model, currency, bel, ra, csm, lc, isr, ifie, oci, lrc                     |
| `cash_flows.csv`    | quarter, group       | expected and actual premiums, claims and expenses                                           |
| `group_drivers.csv` | quarter, group       | portfolio, model, locked-in rate, entity share, fund values, coverage-unit ratio (`cu_pct`) |
| `new_business.csv`  | group issued in 2026 | quarter, present values of premiums and outflows, ra                                        |

## A.2 Statutory extracts

In `data/synthetic/`, written by `data_generator.py` with seed 17 and listed with their hashes in `manifest.json`.

| File                    | One row per    | Columns                                                                                             |
| ----------------------- | -------------- | --------------------------------------------------------------------------------------------------- |
| `statutory_opening.csv` | group          | tariff\_rate, reserve, zillmer\_deduction, acquisition\_loading\_pv, assets\_book, unrealised\_gain |
| `statutory_ledger.csv`  | quarter, group | premiums, claims, expenses                                                                          |
| `acquisition_costs.csv` | quarter, group | acquisition\_costs                                                                                  |
| `market.csv`            | quarter        | current\_rate\_open, current\_rate\_close                                                           |

`incidents/` holds the two seeded errors.

## A.3 Audit Pack

In `output/<quarter>/`.

| File                                 | Content                                      |
| ------------------------------------ | -------------------------------------------- |
| `bridge.csv`                         | equity and profit bridge                     |
| `bridge_groups.csv`                  | balances, results and drivers of every group |
| `bridge.xlsx`                        | the bridge with live formulas                |
| `controls.json`, `flagged.json`      | control results and flagged movements        |
| `bridge_facts.json`, `commentary.md` | facts and proposed commentary                |
| `run_manifest.json`                  | status, versions and hashes                  |

`output/2026/` holds `year_bridge.csv` and `year_bridge_by_portfolio.csv`.
