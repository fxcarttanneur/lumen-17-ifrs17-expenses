# Appendix A. Data schema

The close reads `policy.json` and six CSV files from the folder given by `--data` (`data/synthetic/` by default).
`python -m lumen17.data_generator` writes them for the example, with `manifest.json`, which holds the
seed and a SHA-256 of each file. `schemas.load_inputs` reads every column as text, so amounts keep their exact digits,
and `schemas.validate_inputs` blocks the run if a required column is missing or a rule below is broken. [Chapter 7](07-make-it-your-own.md)
explains `policy.json` and how to fill the files with your own data.

| File | Rows | Contents |
|---|---:|---|
| `gl_trial_balance.csv` | 1,521 | expense postings, the ledger to allocate |
| `portfolio.csv` | 384 | policies in force and new business by group of contracts, plan and actual |
| `plan.csv` | 144 | planned expense by cost centre |
| `support_drivers.csv` | 252 | Stage 1 drivers: square metres and full-time equivalents |
| `attribution_keys.csv` | 12 | Stage 2 keys of the hybrid cost centres, with sign-off |
| `cost_centers.csv` | 12 | the cost centres and where their cost goes |
| `policy.json` | | currency, products, thresholds and the other settings |

Months are written `YYYY-MM`, dates `YYYY-MM-DD`, and one run is in one currency (CHF in the example). Every
column listed in A.1 to A.6 is required; other columns are ignored.

## A.1 `gl_trial_balance.csv`: expense postings

| Column | Description | Rule |
|---|---|---|
| `posting_id` | identifier of the posting | unique |
| `posting_date` | date of the posting | falls inside `month` |
| `month` | month being closed | `YYYY-MM` |
| `gl_account` | natural account | |
| `cost_center` | cost-centre code | in `cost_centers.csv` |
| `amount` | amount | exactly two decimals |
| `currency` | currency | the one in `policy.json` |
| `description` | free text; a vague one in a hybrid centre triggers the conservative default | |
| `vendor` | counterparty, used by the review agent as evidence | |

## A.2 `portfolio.csv`: groups of contracts

One row per month and group of contracts. A group is a product, an annual cohort and a profitability group.

| Column | Description | Rule |
|---|---|---|
| `month` | month | one row per month and group |
| `product` | `TERM` or `ENDOW` in the example | in `policy.json` |
| `cohort` | issue year, or a shorter period such as `2027Q1` | a year is not in the future |
| `profitability_group` | `ONEROUS` or `REMAINING` in the example | in `policy.json` |
| `plan_policies_in_force`, `policies_in_force` | policies in force, plan and actual; the driver for attributable maintenance costs | whole number, not negative |
| `plan_new_business`, `new_business` | new policies, plan and actual; the driver for attributable acquisition costs | whole number, not negative |

## A.3 `plan.csv`: planned expense

| Column | Description | Rule |
|---|---|---|
| `month`, `cost_center` | month and cost centre | one row per pair, known cost centre |
| `planned_amount` | planned expense | exactly two decimals |
| `currency` | currency | |

## A.4 `support_drivers.csv`: Stage 1 drivers

| Column | Description | Rule |
|---|---|---|
| `month` | month | |
| `provider` | support centre sending cost (`FAC` or `HR` in the example) | in `support_order` of `policy.json`, with something to allocate to |
| `receiver` | cost centre receiving it | known, and not a support centre already cascaded |
| `basis` | what the driver measures: `sqm` for Facilities, `fte` for HR | |
| `value` | driver quantity | whole number, not negative |

## A.5 `attribution_keys.csv`: Stage 2 keys

| Column | Description | Rule |
|---|---|---|
| `cost_center` | hybrid cost centre (`ITC`, `ACT` or `LEG` in the example) | exactly one key for each centre in the month closed, in the earlier months of the ledger and in January |
| `valid_from`, `valid_to` | period the key applies to | valid period |
| `attributable_acquisition`, `attributable_maintenance`, `non_attributable` | shares of the three buckets | each between 0 and 1, summing to exactly 1 |
| `basis` | kind of study behind the key | |
| `study_date` | date of the study | required; older at month end than `key_max_age_days` (180 in the example) raises an alert |
| `owner` | person responsible for the key | required |
| `signed_off_at` | time of the sign-off | required, no later than the end of the period |

## A.6 `cost_centers.csv`: cost centres

| Column | Description | Rule |
|---|---|---|
| `cost_center` | code | unique; letters, digits, underscores, points or hyphens |
| `name` | name in the reports | required |
| `role` | `operational` or `support` | support centres are the ones in `support_order` |
| `default_bucket` | the bucket that takes all of the cost, or empty | empty for hybrid and support centres |

The example has two more columns, `tier` and `gl_account`, for information.

## A.7 Outputs

Each month gets a folder with the Audit Pack:

| File | Contents |
|---|---|
| `allocation_ledger.csv` | every piece of every posting, with its bucket and the rule applied |
| `bucket_by_cost_center.csv` | cost centre by IFRS 17 bucket |
| `groups_of_contracts.csv` | attributable cost by group of contracts |
| `stage1_cascade.csv` | flows out of the support centres |
| `exceptions.json` | postings sent to profit or loss by the conservative default |
| `controls.json` | results of the reconciliations and alerts |
| `variance.csv` | three-way actual versus expected |
| `forecast.csv` | attributable maintenance unit cost, four quarters ahead |
| `run_manifest.json` | status, totals and hashes |

The review agent adds `review/`, and the lock adds `final/` with `csm_input.csv`, the file the CSM calculation reads.
