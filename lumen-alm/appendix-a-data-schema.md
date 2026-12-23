# Appendix A. Data schema

If your extracts look different, [chapter 7](07-make-it-your-own.md) shows how to convert them and what each setting in `policy.json` does.

CSV, UTF-8, quarters as `2026Q3`, amounts with at most two decimals and no thousands separator, in the currency of the item. Results and gains are positive when they are income. Assets and liabilities are both positive; reinsurance held is a negative liability.

## A.1 Inputs, one folder a quarter

| File | Columns or keys | Notes |
|---|---|---|
| `liabilities.csv` | unit, module, segment, portfolio, entity, currency, model, election, entity_share, `open_*`, `close_*`, cash, service_result, finance_pl, finance_oci, carry_pl, carry_oci, fund_pl, guarantee_pl, csm_accretion, csm_fund, csm_guarantee, fund_close | fcf: fulfilment cash flows, or the whole carrying amount without a CSM. Model: GMM, VFA, PAA or REINSURANCE HELD. Election: PL or OCI |
| `liability_sensitivities.csv` | unit, measure, source, k1, k2, k5, k10, k20, k30, per_bp2, calibrated_on, range_bp | effect of one basis point at each key rate on the closing `liability` and on the `finance` result of the quarter. Not needed for VFA |
| `assets.csv` | holding, class, category, segment, portfolio, entity, currency, rating, book_yield, stage2_share, spread_change_bp, equity_weight, opening and closing fair value, book value and allowance, flow, return, income, realised, ecl_charge | category: FVPL, FVOCI, FVOCI-EQUITY, AC or IAS40. Class: any name listed in `policy.json` |
| `asset_sensitivities.csv` | holding, position, carry, key rates, per_bp2, spread_per_bp, calibrated_on, range_bp | one row for the opening, one for the closing position |
| `investment_subledger.csv` | portfolio, category, currency, carrying_amount | control totals |
| `hedges.csv` | hedge, type, segment, currency, notional, open_fair, close_fair, settled, carry, opening and closing key rates | type: any name listed in `policy.json`; amounts in the group currency, at fair value through P&L |
| `upstream_published.csv` | unit, module, service_result, finance_pl, finance_oci | each unit as its module published it, on that module's own rates; can be left out |
| `market_data.json` | opening_date, closing_date, curves, illiquidity_change_bp, fx | curves with tenors 1 to 30 by currency; fx with opening, closing and average |
| `csm_check.json` | CSM by group | from the CSM subledger or Lumen-CSM; has to agree to the cent; can be left out |
| `solvency.json` | regime, ratio_formula, tax_rate, other_ifrs_items, ifrs_equity, market_value_margin, valuation_differences, risk_bearing_capital, target_capital, internal_limit, entities | supplied by the insurer, target_capital included, and not calculated here; under the SST, tax_rate is 0 and deductions such as planned dividends go into valuation_differences; under Solvency II, own funds, SCR and risk margin go into risk_bearing_capital, target_capital and market_value_margin; can be left out |
| `readiness.json` | version, commit, quarter, status, curve | one entry for each system the liabilities come from; status clean, needs_review or locked, and the same curve for all |
| `lumen_group_summary.json` | written by Lumen-Pulse | optional; without it there is no group result |
| `connections.json` | written by `connect` | optional |
| `manifest.json` | quarter, sha256 | written by the seal step |
| `policy.json` (above the quarter folders) | the insurer's set-up | every key is required, except scenarios, labels and omit |
| `mapping.json` (above the quarter folders) | rules to convert the insurer's extracts | optional, used by the mapping step only |

## A.2 Outputs

| Question | File |
|---|---|
| Summary | `alm_pack.md`, `alm_pack.xlsx` (needs openpyxl) |
| Draft commentary | `commentary.json` |
| Which driver moved the result? | `attribution.csv`, by holding and group `attribution_items.csv` |
| Economic or accounting? | `mismatch.csv` |
| Where is the interest rate gap? | `key_rates.csv` |
| What would a shock do? | `stress_matrix.csv` |
| From IFRS equity to solvency capital | `solvency_bridge.csv` |
| Do the modules agree? | `connections.csv`, `module_reconciliation.csv` |
| What goes to group reporting? | `lumen_alm_consolidation.json` |
| Did the controls pass, which inputs were used? | `controls.json`, `run_manifest.json` |
| Items to decide, and the decisions | `review/flagged.json`, `review/decisions.json` |
| Approved files and the approver | `final/` |
| Why were the inputs refused? | `integrity_exceptions.json` |
