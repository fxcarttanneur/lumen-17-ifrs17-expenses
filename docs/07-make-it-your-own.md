# 7. Make it your own

The insurer in these pages is made up. To close your own expense ledger, you fill in a data folder. You don't touch the code, and an update of Lumen-17 leaves your folder alone.

## 7.1 A close on your own data

```bash
python -m lumen17.templates --out my-data          # empty files with the right headers
python -m lumen17.mapping --data my-data --extracts extracts --period 2027-02
python -m lumen17.pipeline --data my-data --month 2027-02 --out my-output
```

Fill in `policy.json` and `cost_centers.csv` first; the rest depends on them. The mapping step is optional, and you can also fill the files in yourself. [Appendix A](appendix-a-data-schema.md) lists every column.

Load the year to date, not just the month you are closing. The forecast looks back over the earlier months, and the variance analysis compares with the keys in force in January. If a month or a key is missing, the run stops and names it.

Next month, start a new folder and copy `policy.json`, `cost_centers.csv` and `mapping.json` into it.

Keep real ledger data out of a public repository. The code runs on your own machine and only the optional LLM mode sends anything elsewhere.

## 7.2 Your cost centres

One line per centre in `cost_centers.csv`:

| `role` | `default_bucket` | What happens to the cost |
| --- | --- | --- |
| `operational` | `attributable_acquisition` or `attributable_maintenance` | all of it goes to the fulfilment cash flows |
| `operational` | `non_attributable` | all of it goes to P&L |
| `operational` | empty | a hybrid centre: split with a signed-off key from `attribution_keys.csv` |
| `support` | empty | passed on to the other centres with the drivers in `support_drivers.csv` |

You can have as many of each as you need, or no support centre at all.

## 7.3 policy.json

| Setting | What to enter |
| --- | --- |
| `entity`, `currency` | your name, and the one currency of the ledger |
| `support_order` | your support centres, in the order they are passed on. A centre can't send cost back to one that comes earlier |
| `products` | codes and names, such as `{"RISK": "Term life"}` |
| `profitability_groups` | the groups within a cohort, such as `["ONEROUS", "REMAINING"]` |
| `key_max_age_days` | how old a key study may be before you get an alert |
| `key_drift_limit` | how far the attributable share of a key may rise in a quarter: 0.03 is three points |
| `expense_inflation` | yearly rate for the unit-cost forecast |
| `unclear_postings` | the words that tell you nothing: whole descriptions such as "Misc", and the words that start a credit note or a bare invoice number. Add the ones in your own language |
| `review` (optional) | rules for the review agent, see 7.5 |
| `holidays` (optional) | dates such as `"2027-01-01"`, for `python -m lumen17.calendar_utils --nth-working-day 3 --data my-data` |
| `no_ai` (optional) | `true` for strict mode: no AI takes part in the close, see [6.7](06-ai-governance-controls.md) |

Cohorts are free text, so quarterly cohorts such as `2027Q1` work too. Misspell a setting and the run stops with the list of settings it knows. A key that starts with an underscore is a note to yourself and is skipped.

## 7.4 Your own extracts

Your ledger won't export these exact columns. Describe the differences once, in `mapping.json`:

```json
{
  "gl_trial_balance.csv": {
    "source": "ledger-{period}.csv", "delimiter": ";", "decimal": ",", "thousands": ".",
    "columns": {"posting_id": "Beleg", "posting_date": "Datum", "month": "Monat", "gl_account": "Konto",
                "cost_center": "KST", "amount": "Betrag", "currency": {"constant": "EUR"},
                "description": "Text", "vendor": "Kreditor"},
    "values": {"cost_center": {"4500": "IT", "4900": "ADMIN"}},
    "where": {"Status": ["posted"]}
  }
}
```

Columns that already have the right name can be left out. `values` translates codes, `factor` changes units, `where` keeps only some rows and `constant` fills a whole column. If a column, a code or a number can't be read, you get the row number and no file is written. The step doesn't total rows or join files, so do that in the extract.

## 7.5 Your own review rules

The review agent looks at what a vendor's clearly described postings were for. Out of the box it knows English words. Your own come first:

```json
"review": {
  "rules": [{"words": ["Antragsprüfung"], "decision": "attributable_acquisition", "reason": "new business (B65(e))"}],
  "standard_rules": false,
  "uninformative_vendors": ["Diverse"],
  "min_confidence": 0.8
}
```

A decision is one of the three buckets or `apply_key`. Set `standard_rules` to `false` if the English words don't suit your ledger. Below `min_confidence` the agent recommends keeping the cost in P&L. If a reason holds a figure of its own, the review says behind it that the insurer entered it, for example `[Entered by the insurer, not from Lumen: 4%]`.

If you want the results in another language or for another audience, write that in `house-rules.md`, next to `policy.json`. The Claude skill and the LLM mode read it. It can change the wording, never a figure or a decision.

## 7.6 What you can't change

The three IFRS 17 buckets, the four allocation stages and the reconciliation to the cent are the same for everyone. Unclear postings in a hybrid centre always go to P&L first, and only a named person can move them. Closes are monthly, the year runs from January to December, and attributable acquisition costs follow new business while attributable maintenance costs follow policies in force. The reports are in English.
