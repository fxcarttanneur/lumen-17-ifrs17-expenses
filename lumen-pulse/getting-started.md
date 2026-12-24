# Getting started

> **Commercial module, not part of the free edition.** These steps are for users who have a copy of the package. Run the commands from its folder.

Lumen-Pulse needs Python 3.11 or later and numpy. Excel output also needs openpyxl.

## 1. Install

```bash
pip install -e ".[dev]"
```

## 2. Run the synthetic year

```bash
python -m lumen_pulse.data_generator --out data/synthetic
python -m lumen_pulse.pipeline --data data/synthetic --year 2026 --out output     # or --quarter 2026Q3
```

Each quarter gets a pack in `output/<quarter>/`. Start with `flash_pack.md`.

| Status | Meaning | Exit code |
| --- | --- | --- |
| `clean` | flash complete, nothing above a threshold | 0 |
| `needs_review` | flash complete, with items for a person to decide | 0 |
| `blocked` | a control on the result failed; do not use the figures | 1 |
| refused | the inputs are not ready; only `readiness_exceptions.json` is written | 2 |

## 3. Ask a what-if

```bash
python -m lumen_pulse.whatif --quarter 2026Q4 --rates 40 --funds -10 --claims 5
```

Rates are in basis points and everything else in percent. The answer is printed and nothing is written.

## 4. Decide and approve

Fill in `review/decisions.json`: a name in `approved_by`, and `approve`, `edit` or `reject` for each item. Then:

```bash
python -m lumen_pulse.approve --pack output/2026Q3 --data data/synthetic --check
python -m lumen_pulse.approve --pack output/2026Q3 --data data/synthetic
```

The approval runs the flash again and refuses if an input or an output has changed. An approved flash is still an estimate.

## 5. Compare with the final close

Put the final figures in `final/actuals.csv` in the quarter's input folder and run the quarter again in another output folder. `actual_vs_flash.csv` gives the error of each line. The synthetic data already contains the final figures, and the flash never reads them.

## 6. Use your own data

```bash
python -m lumen_pulse.templates --quarter 2027Q1 --out my-data           # empty files with the right headers
python -m lumen_pulse.templates --quarter 2027Q1 --out my-data --seal    # after filling them in
```

[Chapter 7](07-make-it-your-own.md) takes you through the set-up: your thresholds, source systems, stresses and names, how to convert your own extracts, and what to do if you write only life or only non-life. [Appendix A](appendix-a-data-schema.md) describes each file. The seal stores the SHA-256 of every file, so a later change stops the flash.

## 7. Replay an incident

`data/synthetic/incidents/` holds five altered files: a curve without a tenor, a stale curve, a file changed after hand-over, a blocked upstream module and a break between Lumen-CSM and Lumen-AoM. The tests run 2026Q3 with each one, and each is stopped by one control.

## 8. Use the AI skill

`python scripts/build_skill.py` writes `dist/ifrs17-flash-close.zip`, ready to upload as a skill. It contains the engine, so it needs no other installation.
