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

Each quarter gets a pack in `output/<quarter>/`. Start with `alm_pack.md`.

| Status | Meaning | Exit code |
| --- | --- | --- |
| `clean` | pack complete, nothing above a threshold | 0 |
| `needs_review` | pack complete, with items for a person to decide | 0 |
| `blocked` | a control on the result failed; do not use the figures | 1 |
| refused | the inputs failed a check; only `integrity_exceptions.json` is written | 2 |

## 3. Connect the other modules

With Lumen Suite Pro, `lumen run all` runs every module and connects Lumen-ALM to them. By hand:

```bash
python -m lumen_alm.connect --data data/synthetic --suite lumen_runs
```

See [chapter 5](05-connected-modules.md).

## 4. Ask a what-if

```bash
python -m lumen_alm.whatif --quarter 2026Q4 --rates -75 --spread 50 --pass-through 0.5 --market -0.10
```

Rates and spreads are in basis points. The answer is printed and nothing is written.

## 5. Decide and approve

Fill in `review/decisions.json`: a name in `approved_by`, and `approve`, `edit` or `reject` for each item. Then:

```bash
python -m lumen_alm.approve --pack output/2026Q2 --data data/synthetic --check
python -m lumen_alm.approve --pack output/2026Q2 --data data/synthetic
```

The approval runs the quarter again and refuses if an input or an output has changed.

## 6. Use your own data

```bash
python -m lumen_alm.templates --quarter 2027Q1 --out my-data --currencies EUR,CHF --modules Prophet,ResQ
python -m lumen_alm.templates --quarter 2027Q1 --out my-data --seal    # after filling them in
```

[Appendix A](appendix-a-data-schema.md) describes each file. The seal stores the SHA-256 of every file, so a later change stops the run. Fill in `policy.json` first: [chapter 7](07-make-it-your-own.md) explains each setting, and how to convert your own extracts instead of filling in files by hand.

## 7. Use the AI skill

`python scripts/build_skill.py` writes `dist/ifrs17-alm-attribution.zip`, ready to upload as a skill. It contains the engine, so it needs no other installation.
