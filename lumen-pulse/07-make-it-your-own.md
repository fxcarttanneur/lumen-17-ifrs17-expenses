# 7. Make it your own

The composite group in these pages is made up. To run a flash on your own book, you fill in a data folder. You don't touch the code, and an update of the module leaves your folder alone.

## 7.1 A flash on your own data

```bash
python -m lumen_pulse.templates --quarter 2027Q1 --out my-data --currencies GBP,USD --modules Prophet,ResQ
python -m lumen_pulse.mapping --quarter 2027Q1 --data my-data --extracts extracts
python -m lumen_pulse.templates --quarter 2027Q1 --out my-data --seal      # once every file is filled in
python -m lumen_pulse.pipeline --quarter 2027Q1 --data my-data --out my-output
```

The first command writes empty files with the right headers. Put the group currency first, and name the systems that hand over figures. The mapping step is optional; you can also fill the files in yourself. [Appendix A](appendix-a-data-schema.md) describes each file. Sealing writes the hash of each file to `manifest.json`, and a file that changes afterwards stops the flash.

The file names mention the Lumen modules because the demo feeds on them. You don't need those modules. `lumen_aom_groups.csv` takes the life groups from any valuation system, `lumen_paa_summary.csv` the non-life ones and `lumen_ri_summary.csv` reinsurance held.

Next quarter, run the same commands with the new quarter. `policy.json` and `mapping.json` stay where they are.

## 7.2 policy.json

The template leaves the thresholds empty, so you can't adopt one of the example's by accident.

| Setting | What to enter |
| --- | --- |
| `entity`, `currency` | your name and the group currency |
| `accuracy_target`, `accuracy_floor` | how close the flash should be to the final close: a share, and an amount below which a miss doesn't count |
| `materiality_absolute`, `materiality_relative`, `materiality_minimum` | a movement goes to a person above the absolute amount, or above the relative share and the minimum |
| `band_confidence`, `stub_sigma`, `market_model_error`, `event_sigma` | the assumptions behind the band, see [chapter 3](03-accuracy-and-band.md) |
| `calibrated_range_bp`, `max_calibration_age_days` | how far and how long a sensitivity may be used before PUL-08 warns |
| `final_close_working_day` | the working day of your final close |
| `upstream` (optional) | the systems that have to report in `readiness.json`. The four Lumen modules if you leave it out |
| `omit` (optional) | input files you don't have, see 7.3 |
| `holidays` (optional) | public holidays, as `"2027-01-01"`. They no longer count as working days |
| `stresses` (optional) | your own stresses, see 7.4 |
| `labels` (optional) | your words in the reports, see 7.5 |

Amounts are in whole units of the group currency. Misspell a setting and the run stops with the list of settings it knows. A key that starts with an underscore is a note to yourself and is skipped.

## 7.3 If you don't write every line of business

Name the files you don't have in `omit` and delete the empty ones that the template wrote. From the next quarter on, the template skips them. The flash then leaves out that part of the business in every table and sentence:

| Your business | `omit` |
| --- | --- |
| No life | `lumen_aom_groups.csv`, `lumen_csm_summary.csv` |
| No non-life | `lumen_paa_summary.csv`, `lumen_ri_summary.csv` |
| No reinsurance held | `lumen_ri_summary.csv` |
| Only one source for the CSM | `lumen_csm_summary.csv` |

In the last case nothing compares the CSM with a second source, so PUL-05 reads `not_checked`. The pack names every file you left out.

## 7.4 Your own stresses

```json
"stresses": [
  {"name": "Winter storm", "claims": 0.3},
  {"name": "Gilt shock", "rates_bp": 60, "funds": -0.08}
]
```

A stress can combine `rates_bp` (basis points), `funds`, `mass_lapse`, `lapse`, `claims` and `new_business_margin`. All but the first are shares, so 0.3 means 30%. Your list replaces the twelve standard stresses. Shifts beyond the calibrated range of your sensitivities are marked as extrapolations.

## 7.5 Your own words

`labels` renames things in the flash pack, the narrative and the what-if. You can set:

* `title`, the heading of the pack;
* `life`, `nonlife` and `reinsurance`, the segments;
* `revenue`, `service_result`, `finance_pl`, `oci`, `cash`, `liability`, `csm`, `ra` and `lc`, the lines;
* `t5`, `stub`, `rates`, `funds`, `events`, `floor` and `fx`, the steps from T-5 to WD2;
* `csm_source` and `group_source`, the two systems that PUL-05 compares.

CSV and JSON files keep the original codes, because the next tool in the chain reads them.

## 7.6 Your own extracts

Your systems won't export these exact columns. Describe the differences once, in `mapping.json`, next to `policy.json`:

```json
{
  "sensitivities.csv": {
    "source": "sens-{quarter}.csv", "delimiter": ";", "decimal": ",",
    "where": {"Status": ["final"]},
    "columns": {"unit": "Class", "measure": "Item", "per_bp": "Delta",
                "per_bp2": {"constant": 0}, "range_bp": {"constant": 50}, "calibrated_on": "Date"},
    "values": {"measure": {"LIAB": "liability", "OCI": "oci"}},
    "factor": {"per_bp": 1000}
  }
}
```

Columns that already have the right name can be left out. `values` translates codes, `factor` changes units or turns a sign, `where` keeps only some rows and `constant` fills a whole column. If a column, a code or a number can't be read, you get the row number and no file is written. The step doesn't total rows or join files, so do that in the extract. The JSON files you complete by hand.

The final close arrives days later. Give `final/actuals.csv` its own rule and run the mapping again with `--final`. This also works after the seal, and it changes none of the flash inputs.

## 7.7 The AI skill

The skill works from the same folder, and an update of the skill doesn't overwrite it. Ask it to set the module up for your company: it goes through the settings with you and proposes the mapping from your extracts. You confirm every threshold and every translation.

Put your presentation wishes in `house-rules.md` in the data folder, in plain words: the language, the reader, the order, the terms you use. The skill reads it before it presents a flash. It can't use that file to change a figure, switch off a control, or drop the estimate label or a warning.

## 7.8 What you can't change

The flash method, the eleven controls and the estimate label are the same for everyone. Quarters are calendar quarters, curves run from 1 to 30 years, and the runway covers five years. The models are GMM and VFA for life, PAA for non-life, and reinsurance held. You can't keep reinsurance held without non-life, because its runway follows non-life revenue. The files are in English; the skill can present them in another language with the same figures.
