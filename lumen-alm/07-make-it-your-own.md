# 7. Make it your own

The synthetic group is an example. Your company, its systems and its wording go into up to three files that stay with your data, so an update of the module does not touch them. No code has to be changed.

| File, next to the quarter folders | Holds |
| --- | --- |
| `policy.json` | your set-up: structure, thresholds, stresses, names |
| `mapping.json` | how your extracts become input files (optional) |
| `house-rules.md` | how the AI skill should present results: language, audience, order, wording (optional) |

## 7.1 Settings in policy.json

| Setting | Meaning | Example |
| --- | --- | --- |
| `entity`, `currency` | name in the pack, group currency | `"EUR"` |
| `entity_currency` | functional currency of every entity | `{"FR": "EUR", "CH": "CHF"}` |
| `segments` | your segments, in the order of the tables | `["Savings", "Protection", "Own funds"]` |
| `asset_classes` | each class and its treatment: `debt`, `cash`, `market` or `fund` | `{"Private debt": "debt", "Infrastructure": "market"}` |
| `hedge_types` | each type and its treatment: `rates`, `fx`, `guarantee` or `market` | `{"Swaption": "rates"}` |
| `materiality_relative`, `materiality_absolute`, `materiality_minimum` | when a driver goes to a person | `0.1`, `1000000`, `250000` |
| `unexplained_limit`, `rate_gap_limit_per_bp` | limits in the group currency | `500000`, `50000` |
| `calibrated_range_bp`, `max_calibration_age_days` | how far and how long a sensitivity may be used | `50`, `100` |
| `stress_parallel_bp`, `stress_twist_bp`, `stress_spread_bp`, `stress_market`, `illiquidity_pass_through`, `stage2_share`, `stage2_loss` | the standard stresses; an empty list or 0 leaves one out | `[25, -25]` |
| `scenarios` (optional) | your own stresses, see below | |
| `labels` (optional) | other names for the title, drivers, sides, causes and solvency terms | `{"rates": "Taux", "title": "Note ALM"}` |
| `omit` (optional) | files you do not supply: `hedges.csv`, `upstream_published.csv`, `csm_check.json`, `solvency.json` | `["solvency.json"]` |

A setting that the engine does not know is refused, so a typing error cannot pass unnoticed. A file that is missing without being in `omit` stops the run.

## 7.2 Your own scenarios

```json
"scenarios": [
  {"name": "Stagflation", "parallel": 80, "spread": 100, "pass_through": 0.3, "market": -0.25},
  {"name": "Hump at 10 years", "key_rates": {"5": 20, "10": 40, "20": 20}}
]
```

Rates and spreads are in basis points, shares are fractions. `key_rates` go by year: 1, 2, 5, 10, 20 and 30. `twist`, `stage2_share` and `stage2_loss` can be used as well. Scenarios apply to all currencies.

## 7.3 Your own systems

The column `module` in `liabilities.csv` names the system each group comes from, for example Prophet or ResQ. For each of them, `readiness.json` needs a status and the curve used, and `market_data.json` the change in illiquidity premium, 0 if there was none. Lumen modules are not needed. Without Lumen-Pulse there is no group result.

## 7.4 Your own extracts

`mapping.json` describes how your files become input files. It is used again every quarter.

```json
{
  "assets.csv": {
    "source": "positions_{quarter}.csv", "delimiter": ";", "decimal": ",", "thousands": "'",
    "columns": {"holding": "ISIN", "entity": {"constant": "FR"}},
    "values": {"category": {"JV-OCI": "FVOCI", "JV-R": "FVPL"}},
    "factor": {"close_fair": 1000},
    "where": {"status": ["active"]}
  }
}
```

```bash
python -m lumen_alm.mapping --quarter 2027Q1 --extracts extracts --out my-data
```

A column with the same name needs no rule. `encoding` is needed only for files that are not UTF-8. Nothing is guessed: a column without a source, a code without a translation or a cell that is not a number stops the step, and no file is written. The mapping does not add up rows or join files.

## 7.5 What stays fixed

* The accounting logic, the seven drivers, the five causes and the twelve controls.
* Calendar quarters, curves with yearly tenors from 1 to 30 years, and the six key rates.
* An entity outside the group currency can hold items in its own currency only. Liabilities have to be in the functional currency of their entity.
* Contracts with direct participation features have their finance result in P&L.
* The commentary is written in English. The AI skill can present it in another language, with the figures unchanged.
