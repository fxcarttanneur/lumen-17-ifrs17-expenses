"""Command line of the ifrs17-expense-close skill: runs the bundled Lumen-17 engine.

    python lumen.py data                    write the synthetic insurer's input files
    python lumen.py templates --data my-data                          empty input files for your own insurer
    python lumen.py columns --extracts extracts [--codes COLUMN ...]  column names of your extracts, and codes
    python lumen.py map 2027-01 --data my-data --extracts extracts    turn your extracts into input files
    python lumen.py close 2026-07           close a month (or a whole year: close 2026)
    python lumen.py review 2026-07          propose a treatment for each exception
    python lumen.py check 2026-07           is every decision made and signed?
    python lumen.py lock 2026-07            apply the decisions and lock the month

Everything is written under --work (default ./lumen17-work). The review always uses the
engine's offline rules, so nothing here calls a network service or needs an API key.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # the skill folder may be read-only
sys.path.insert(0, str(Path(__file__).resolve().parent))


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):  # a Windows console may lack a letter of a name: print "?" and go on
            stream.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["data", "templates", "columns", "map", "close", "review", "check", "lock"])
    ap.add_argument("period", nargs="?", help="YYYY-MM, or YYYY for close and data (data defaults to 2026)")
    ap.add_argument("--work", type=Path, default=Path("lumen17-work"))
    ap.add_argument("--data", type=Path, help="input folder (default <work>/data)")
    ap.add_argument("--extracts", type=Path, help="for map: folder with your own files")
    ap.add_argument("--codes", nargs="+", default=[], help="for columns: list the codes these columns hold")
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

    from lumen17 import strict
    strict.from_assistant()
    folder = args.data or args.work / "data"
    if args.command not in ("data", "templates"):  # these two hold nothing of the insurer yet
        strict.refuse_assistant(folder, args.work / "output" / (args.period or ""), args.extracts)

    period = args.period or ("2026" if args.command == "data" else "")
    if args.command == "templates":
        if args.data is None:
            ap.error("templates: name the new folder with --data")
        from lumen17 import templates
        return templates.main(["--out", str(args.data)])
    if args.command == "columns":
        if args.extracts is None or not args.extracts.is_dir():
            ap.error("columns: name the folder with your files with --extracts")
        from lumen17 import mapping
        print("\n".join(mapping.columns(args.extracts, args.codes)) or f"No CSV file in {args.extracts}")
        return 0
    is_year = re.fullmatch(r"\d{4}", period) is not None
    is_month = re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", period) is not None
    if not (is_month or (is_year and args.command in ("data", "close"))) or (args.command == "data" and not is_year):
        ap.error(f"{args.command}: {period or 'no period'!r} is not a valid period")

    data = args.data or args.work / "data"
    out = args.work / "output"
    pack = out / period
    register = args.work / "governance" / "approved_mappings.csv"

    if args.command == "data":
        if data.exists() and any(data.iterdir()):
            print(f"{data} already holds files. Use another --work or --data folder.", file=sys.stderr)
            return 1
        from lumen17 import data_generator
        data_generator.main(["--year", period, "--seed", "17", "--out", str(data)])
        return 0

    if args.command == "map":
        if args.data is None or args.extracts is None:
            ap.error("map: needs --data and --extracts")
        from lumen17 import mapping
        return mapping.main(["--data", str(data), "--extracts", str(args.extracts), "--period", period])

    if not (data / "gl_trial_balance.csv").exists():
        print(f"No input files in {data}. Run the data command for the example, or templates for your own.", file=sys.stderr)
        return 1

    if args.command == "close":
        months = [pack] if is_month else sorted(out.glob(f"{period}-*"))
        touched = [p.name for p in months if (p / "review").exists()]
        if touched:
            print(f"Already reviewed or locked: {', '.join(touched)}. Use another --work folder to run again.",
                  file=sys.stderr)
            return 1
        from lumen17 import pipeline
        return pipeline.main(["--data", str(data), "--out", str(out), "--month" if is_month else "--year", period])

    if not (pack / "run_manifest.json").exists():
        print(f"{period} is not closed yet. Run the close command first.", file=sys.stderr)
        return 1

    if args.command == "review":
        if (pack / "review" / "decisions.json").exists():
            print(f"{period} already has a review. Running it again would erase the decisions.", file=sys.stderr)
            return 1
        from lumen17 import agent_reviewer
        try:
            agent_reviewer.main(["--pack", str(pack), "--data", str(data), "--register", str(register),
                                 "--mode", "offline", "--split-texts"])
        except ValueError as e:  # the set-up changed and is not valid any more
            print(e, file=sys.stderr)
            return 2
        return 0

    from lumen17 import lock
    extra = ["--check"] if args.command == "check" else []
    return lock.main(["--pack", str(pack), "--data", str(data), "--register", str(register), *extra])


if __name__ == "__main__":
    sys.exit(main())
