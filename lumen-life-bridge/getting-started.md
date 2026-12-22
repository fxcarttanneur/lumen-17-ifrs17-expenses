# Getting started

You need Python 3.11 or later. From a copy of the repository:

```bash
pip install -e ".[dev]"
```

## Close the year

```bash
python -m lumen_life_bridge.pipeline --year 2026
```

Each quarter's Audit Pack is in `output/<quarter>/`. Open `commentary.md` for the proposed CFO commentary and `bridge.xlsx` for the bridge with live formulas. `output/2026/` holds the year.

## Replay an incident

```bash
python -m lumen_life_bridge.pipeline --incident 2026Q3_group_missing --out output/incident
```

The quarter is blocked by BRG-02 and no commentary is written. `2026Q1_zillmerised_reserve` is blocked by BRG-07.

## Capitalise acquisition costs

```bash
python -m lumen_life_bridge.pipeline --capitalise-acquisition-costs --out output/capitalised
```

This shows the alternative statutory treatment of [chapter 4](reference/04-swiss-statutory-lens.md). IFRS 17 does not change.

## Change an assumption

The synthetic assumptions are in `src/lumen_life_bridge/config.py`. After a change:

```bash
python -m lumen_life_bridge.data_generator
python -m lumen_life_bridge.docs_tables
pytest
```

The second command rewrites every result in these pages. The sentences around them are written by hand, so read them again after a change.

## Refresh the Lumen-AoM figures

```bash
python scripts/import_lumen_aom.py --help
```

The script runs Lumen-AoM's 2026 close and copies the 17 groups with their provenance.
