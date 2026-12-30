# Set the skill up for a company

Work through these steps with the person. Ask for a few things at a time, take what their files already show, and confirm
it. Write only what they have told you or confirmed. Where a cost centre goes, the thresholds and the keys are accounting
decisions: explain the choice, do not make it.

1. Run `templates --data <folder>`. This writes empty input files and a `policy.json` to fill in.
2. Fill in `cost_centers.csv` and `policy.json` (below).
3. If they have extracts, run `columns --extracts <folder>` instead of opening the files. It prints the column names. Ask
   which column is which and how amounts are written, then propose `mapping.json`. To translate codes, run it again with
   `--codes <column>` for the cost centre or product column, and let them confirm each translation. Run `map`.
4. Complete the other files from their figures. The attribution keys need a study, a named owner and a sign-off: ask for
   them, and never fill one in yourself.
5. Run `close`. If it stops, it names what is wrong. Compare the first month with one they have already reported.
6. Offer to write `house-rules.md` from what they say about language, audience, length, order and wording.

Every month needs a new folder with `policy.json`, `cost_centers.csv` and `mapping.json` copied into it, and the ledger from
January to the month being closed.

## cost_centers.csv

| role | default_bucket | Treatment |
|---|---|---|
| operational | attributable_acquisition or attributable_maintenance | all to the fulfilment cash flows |
| operational | non_attributable | all to P&L |
| operational | empty | hybrid: split with the signed-off key in `attribution_keys.csv` |
| support | empty | passed on to the other centres with `support_drivers.csv` |

## policy.json

| Key | Content |
|---|---|
| entity, currency | name; the one currency of the ledger |
| support_order | the support centres in the order they are passed on; an empty list if there are none |
| products | codes with names: `{"RISK": "Term life"}` |
| profitability_groups | `["ONEROUS", "REMAINING"]` or their own |
| key_max_age_days, key_drift_limit | when a key raises an alert: age of its study, and rise of the attributable share in a quarter (0.03 is 3 points) |
| expense_inflation | yearly rate for the forecast, such as 0.02 |
| unclear_postings | `descriptions` that say nothing, `credit_note_words`, `invoice_words`. Add the words of their language |
| review (optional) | `rules`: `[{"words": [...], "decision": ..., "reason": ...}]`, checked before the standard ones; `standard_rules`: false drops the English ones; `uninformative_vendors`; `min_confidence` |
| holidays (optional) | dates such as `"2027-01-01"` |

A decision is `attributable_acquisition`, `attributable_maintenance`, `non_attributable` or `apply_key`. Keys that start with
an underscore are comments. Any other unknown key is refused.

## mapping.json

One entry for each CSV input file:

```json
{"gl_trial_balance.csv": {"source": "ledger-{period}.csv", "delimiter": ";", "decimal": ",", "thousands": ".",
  "columns": {"posting_id": "Beleg", "currency": {"constant": "EUR"}},
  "values": {"cost_center": {"4500": "IT"}},
  "factor": {"amount": 1000},
  "where": {"Status": ["posted"]}}}
```

Columns with the same name need no rule. Signs can be turned with a factor of -1. Rows are not added up and files are not
joined: if that is needed, ask for another extract. Amounts are never rounded; more than two decimals are refused.

## What cannot be changed

The three buckets, the four stages, the reconciliation to the cent, and the rule that an unclear posting in a hybrid centre
goes to P&L until a named person decides otherwise. Closes are by calendar month, in one currency. Attributable acquisition costs follow
new business, attributable maintenance costs follow policies in force. The files are written in English. You may present them in another
language, with the same figures.
