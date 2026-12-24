# Files

Paths are relative to the work folder (`lumen17-work` by default). Amounts have exactly two decimals, in the currency of `policy.json`
(CHF in the demo).

## Which file answers which question

| Question | File |
|---|---|
| Totals, status and alerts of a month | `output/<month>/run_manifest.json` |
| Did the ledger reconcile? Is a key stale or drifting? | `output/<month>/controls.json` |
| Where did one posting go, and by which rule? | `output/<month>/allocation_ledger.csv` (filter on `posting_id`) |
| How was a cost centre split? | `output/<month>/bucket_by_cost_center.csv` |
| Cost by product, cohort and profitability group | `output/<month>/groups_of_contracts.csv` |
| How the support centres (Facilities and HR in the demo) were spread | `output/<month>/stage1_cascade.csv` |
| Which postings were unclear? | `output/<month>/review/REVIEW.md`; `exceptions.json` has their ledger texts, so do not open it |
| Why did actual differ from expected? | `output/<month>/variance.csv` |
| Unit-cost outlook | `output/<month>/forecast.csv` |
| Proposals, confidence and reasons | `output/<month>/review/REVIEW.md` |
| The same with descriptions and vendors, for the person to open | `output/<month>/review/REVIEW_WITH_TEXTS.md` |
| Decisions and approver | `output/<month>/review/decisions.json` |
| Figures after sign-off | `output/<month>/final/`, same files plus `csm_input.csv` and `lock_manifest.json` |
| Decisions kept as precedents | `governance/approved_mappings.csv` |

## Inputs (`data/`)

| File | Contents |
|---|---|
| `gl_trial_balance.csv` | postings: id, date, month, GL account, cost centre, amount, currency, description, vendor |
| `plan.csv` | expected expense by cost centre and month |
| `portfolio.csv` | policies in force and new business by group of contracts, plan and actual |
| `support_drivers.csv` | quantities by which each support centre is spread, such as square metres or full-time equivalents |
| `attribution_keys.csv` | keys of the hybrid centres, with study date, owner and sign-off |
| `cost_centers.csv` | the cost centres: `cost_center`, `name`, `role`, `default_bucket` |
| `policy.json` | the other settings, see [customise.md](customise.md) |
