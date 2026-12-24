# Appendix A. Data schema

CSV, UTF-8, quarters as `2026Q3`, amounts with at most two decimals and no thousands separator. Results: income positive. Balances: liability positive. Amounts are in the currency of the group of contracts.

## A.1 Inputs, one folder a quarter

| File | Columns or keys | Notes |
|---|---|---|
| `lumen_aom_groups.csv`, `lumen_paa_summary.csv`, `lumen_ri_summary.csv` | unit, portfolio, currency, model, `open_*`, `t5_*`, `volume_*`, exposure, rate_tenor, fund_value, entity_share, release_rate | `open_`: liability, csm, ra, lc. `t5_` and `volume_`: also revenue, service_result, finance_pl, oci, cash. Volume is the ordinary movement to T-5, without market effects and one-off events. Model: GMM or VFA, PAA, REINSURANCE HELD |
| `lumen_csm_summary.csv` | unit, csm_open, lc_open, csm_t5, lc_t5 | has to agree with `lumen_aom_groups.csv` to the cent |
| `sensitivities.csv` | unit, measure, per_bp, per_bp2, calibrated_on, range_bp | effect of one basis point, first and second order |
| `onerous_test.csv` | unit, pv_claims, pv_admin, ra, pv_future_premiums, lrc, loss_component, unpaid_claims_and_ra | one row for each PAA group |
| `market_data_wd1.json` | t5_date, wd1_date, curve_t5, curve_wd1, fund_return_since_t5, fx | curves with tenors 1 to 30; fx with opening, t5, average_t5, closing, average for each foreign currency |
| `budget_plan_baseline.json` | quarter, runway | plan of the quarter, planning assumptions by life portfolio |
| `events.json` | unit, measure, amount, reason, entered_by | a list, empty if nothing happened; measure is service_result |
| `readiness.json` | version, commit, quarter, status, run | one entry for each system in `upstream`, which is Lumen-CSM, Lumen-AoM, Lumen-PAA and Lumen-RI unless `policy.json` says otherwise; status clean, needs_review or locked |
| `manifest.json` | quarter, sha256 | written by the seal step |
| `policy.json` (above the quarter folders) | entity, currency, thresholds, band assumptions, optional settings | see [chapter 7](07-make-it-your-own.md) |
| `mapping.json` (above the quarter folders) | one rule for each CSV file | optional, see [chapter 7](07-make-it-your-own.md) |

## A.2 Final close

`final/actuals.csv` has unit, currency, revenue, service_result, finance_pl, oci, cash, liability, csm, ra and lc. `final/known_items.csv` (unit, kind, service_result, reason) is optional and names the causes of an error. The flash never reads this folder.

## A.3 Outputs

| Question | File |
|---|---|
| Summary | `flash_pack.md`, `flash_pack.xlsx` (needs openpyxl) |
| Draft commentary and questions | `cfo_narrative.md`, `cfo_narrative.json` |
| What moved the figures since T-5? | `flash_bridge.csv`, by group `flash_groups.csv` |
| Which formula, input and calibration date? | `whitebox_sensitivities.csv` |
| Against plan and the previous quarter? | `plan_variance.csv`, `drivers.csv` |
| Next years, stresses, closest groups | `runway.csv`, `stress_matrix.csv`, `tipping_points.csv` |
| What will the final close need? | `lumen_flash_audit.json` |
| What goes to group reporting? | `lumen_group_summary.json` |
| Did the controls pass, which inputs were used? | `controls.json`, `run_manifest.json` |
| Items to decide, and the decisions | `review/flagged.json`, `review/decisions.json` |
| Approved files and the approver | `final/` |
| How good was the flash? | `actual_vs_flash.csv`, `actual_vs_flash.json`, once `final/actuals.csv` is in the input folder |
| Why were the inputs refused? | `readiness_exceptions.json` |
