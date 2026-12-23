"""Command line of the ifrs17-expense-close skill: runs the bundled Lumen-17 engine.

    python lumen.py data                    write the synthetic insurer's input files
    python lumen.py close 2026-07           close a month (or a whole year: close 2026)
    python lumen.py review 2026-07          propose a treatment for each exception
    python lumen.py check 2026-07           is every decision made and signed?
    python lumen.py lock 2026-07            apply the decisions and lock the month

Everything is written under --work (default ./lumen17-work). The review always uses the
engine's offline rules, so nothing here calls a network service or needs an API key.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # the skill folder may be read-only
sys.path.insert(0, str(Path(__file__).resolve().parent))


def input_hashes(data: Path) -> dict[str, str]:
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(data.glob("*.csv"))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["data", "close", "review", "check", "lock"])
    ap.add_argument("period", nargs="?", help="YYYY-MM, or YYYY for close and data (data defaults to 2026)")
    ap.add_argument("--work", type=Path, default=Path("lumen17-work"))
    ap.add_argument("--data", type=Path, help="input folder (default <work>/data)")
    args = ap.parse_args(argv)

    if sys.version_info < (3, 11):
        print("Lumen-17 needs Python 3.11 or later.", file=sys.stderr)
        return 3
    try:
        import numpy  # noqa: F401
        import pandas  # noqa: F401
    except ImportError as e:
        print(f"Missing package: {e.name}. Install with: python -m pip install numpy pandas", file=sys.stderr)
        return 3

    period = args.period or ("2026" if args.command == "data" else "")
    is_year = re.fullmatch(r"\d{4}", period) is not None
    is_month = re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", period) is not None
    if not (is_month or (is_year and args.command in ("data", "close"))) or (args.command == "data" and not is_year):
        ap.error(f"{args.command}: {period or 'no period'!r} is not a valid period")

    data = args.data or args.work / "data"
    out = args.work / "output"
    pack = out / period
    hashes = args.work / "input_hashes"  # one file per closed month, checked again at the lock
    register = args.work / "governance" / "approved_mappings.csv"

    if args.command == "data":
        if data.exists() and any(data.iterdir()):
            print(f"{data} already holds files. Use another --work or --data folder.", file=sys.stderr)
            return 1
        from lumen17 import data_generator
        data_generator.main(["--year", period, "--seed", "17", "--out", str(data)])
        return 0

    if not (data / "gl_trial_balance.csv").exists():
        print(f"No input files in {data}. Run the data command first.", file=sys.stderr)
        return 1

    if args.command == "close":
        months = [pack] if is_month else sorted(out.glob(f"{period}-*"))
        touched = [p.name for p in months if (p / "review").exists()]
        if touched:
            print(f"Already reviewed or locked: {', '.join(touched)}. Use another --work folder to run again.",
                  file=sys.stderr)
            return 1
        from lumen17 import pipeline
        from lumen17.schemas import GovernanceError
        try:
            code = pipeline.main(["--data", str(data), "--out", str(out),
                                  "--month" if is_month else "--year", period])
        except GovernanceError as e:
            print(e, file=sys.stderr)
            return 2
        if code == 0:
            hashes.mkdir(parents=True, exist_ok=True)
            for m in [period] if is_month else [f"{period}-{i:02d}" for i in range(1, 13)]:
                (hashes / f"{m}.json").write_text(json.dumps(input_hashes(data), indent=2) + "\n")
        return code

    if not (pack / "run_manifest.json").exists():
        print(f"{period} is not closed yet. Run the close command first.", file=sys.stderr)
        return 1

    if args.command == "review":
        if (pack / "review" / "decisions.json").exists():
            print(f"{period} already has a review. Running it again would erase the decisions.", file=sys.stderr)
            return 1
        from lumen17 import agent_reviewer
        agent_reviewer.main(["--pack", str(pack), "--data", str(data), "--register", str(register),
                             "--mode", "offline"])
        return 0

    recorded = hashes / f"{period}.json"
    if not recorded.exists() or json.loads(recorded.read_text()) != input_hashes(data):
        print(f"The input files are not the ones {period} was closed on. Close it again in another --work folder.",
              file=sys.stderr)
        return 2

    from lumen17 import lock
    extra = ["--check"] if args.command == "check" else []
    return lock.main(["--pack", str(pack), "--data", str(data), "--register", str(register), *extra])


if __name__ == "__main__":
    sys.exit(main())
