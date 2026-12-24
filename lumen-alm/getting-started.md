# Getting started

> **Commercial module, not part of the free edition.** These steps are for users who have a copy of the package. Run the commands from its folder.

Lumen-ALM needs Python 3.11 or later and numpy. Excel output also needs openpyxl.

## 1. Install

```bash
pip install -e ".[dev]"
```

## 2. Run the synthetic year

```bash
python -m lumen_alm.data_generator --out data/synthetic
python -m lumen_alm.pipeline --data data/synthetic --year 2026 --out output     # or --quarter 2026Q2
```

The pack for each quarter is written to `output/<quarter>/`. Open `alm_pack.md` first.

| Status | Meaning | Exit code |
| --- | --- | --- |
| `clean` | pack complete, nothing above a threshold | 0 |
| `needs_review` | pack complete, with items for a person to decide | 0 |
| `blocked` | a control on the result failed; do not use the figures | 1 |
| refused | the inputs failed a check; only `integrity_exceptions.json` is written | 2 |

## 3. Connect the other modules

If you have Lumen Suite Pro, `lumen run all` runs every module and connects Lumen-ALM to them. You can also do it by hand:

```bash
python -m lumen_alm.connect --data data/synthetic --suite lumen_runs
```

See [chapter 5](05-connected-modules.md).

## 4. Ask a what-if

```bash
python -m lumen_alm.whatif --quarter 2026Q4 --rates -75 --spread 50 --pass-through 0.5 --market -0.10
```

Rates and spreads are in basis points. The answer is printed on screen and no file is written.

## 5. Decide and approve

Fill in `review/decisions.json`: a name in `approved_by`, and `approve`, `edit` or `reject` for each item. Then:

```bash
python -m lumen_alm.approve --pack output/2026Q2 --data data/synthetic --check
python -m lumen_alm.approve --pack output/2026Q2 --data data/synthetic
```

The approval step runs the quarter again and refuses if an input or an output has changed since the review.

## 6. Use your own data

```bash
python -m lumen_alm.templates --quarter 2027Q1 --out my-data --currencies EUR,CHF --modules Prophet,ResQ
python -m lumen_alm.templates --quarter 2027Q1 --out my-data --seal    # after filling them in
```

Fill in `policy.json` first; [chapter 7](07-make-it-your-own.md) explains each setting and also shows how to convert your own extracts, so that you do not have to fill in the files by hand. [Appendix A](appendix-a-data-schema.md) describes each file. Sealing stores the SHA-256 of every file, so the run stops if one is changed afterwards.

## 7. Use the AI skill

`python scripts/build_skill.py` writes `dist/ifrs17-alm-attribution.zip`, ready to upload as a skill. The engine is included, so nothing else has to be installed.
