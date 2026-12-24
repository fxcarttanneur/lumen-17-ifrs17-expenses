"""Empty input files with the right headers, and an empty ``policy.json`` to fill in.

    python -m lumen17.templates --out my-data
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import config as C
from . import setup_file as F
from .schemas import REQUIRED_COLUMNS

HEADERS: dict[str, tuple[str, ...]] = {
    "cost_centers.csv": ("cost_center", "name", "role", "default_bucket"),
    **{f"{name}.csv": cols for name, cols in REQUIRED_COLUMNS.items()},
}
MONEY = {"amount", "planned_amount"}  # two decimals
_NUMBERS = MONEY | {"plan_policies_in_force", "policies_in_force", "plan_new_business", "new_business", "value",
                    "attributable_acquisition", "attributable_maintenance", "non_attributable"}
TEXT = {c for cols in HEADERS.values() for c in cols} - _NUMBERS


def empty_policy() -> dict:
    """The settings without values, so that no threshold of the example is taken over unseen.

    The words for unclear postings stay as a start: they are English, and the insurer adds its own."""
    return dict.fromkeys(C.DEMO_POLICY) | {"support_order": [], "products": {}, "profitability_groups": [],
                                           "unclear_postings": C.DEMO_POLICY["unclear_postings"]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, required=True, help="the data folder")
    a = ap.parse_args(argv)
    held = [f for f in (*HEADERS, F.POLICY) if (a.out / f).exists()]
    if held:
        print(f"Nothing written: {a.out} already holds {', '.join(held)}", file=sys.stderr)
        return 1
    F.write(a.out, empty_policy())
    for name, cols in HEADERS.items():
        (a.out / name).write_text(",".join(cols) + "\n", encoding="utf-8", newline="\n")
    print(f"Empty input files written to {a.out}. Fill in policy.json and cost_centers.csv first.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
