"""Turn the insurer's own extracts into the input files of the close.

    python -m lumen17.mapping --data my-data --extracts extracts --period 2027-01

``mapping.json`` in the data folder says, for each input file, which extract it comes from and how the two
differ. Everything is converted before anything is written, so a mistake leaves the folder as it was.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd

from . import strict
from .config import CENT
from .setup_file import TEXT as A_TEXT
from .setup_file import SetupError, check
from .templates import HEADERS, MONEY, TEXT

_ONE_CHAR = (lambda x: isinstance(x, str) and len(x) == 1, "one character")
_DICT = (lambda x: isinstance(x, dict), "names with their values")
OPTIONS = {"delimiter": _ONE_CHAR, "decimal": _ONE_CHAR, "thousands": _ONE_CHAR, "encoding": A_TEXT, "columns": _DICT,
           "values": _DICT, "factor": _DICT, "where": _DICT}


_CODE = re.compile(r"[\w.,:/+-]{1,24}")


def _show(value: str) -> str:
    """A code or a number as it stands. Anything longer may be free text from outside, so it is not repeated."""
    return repr(value) if _CODE.fullmatch(value) else "a longer text"


def columns(extracts: Path, codes: list[str]) -> list[str]:
    """What a mapping needs to know of the extracts: their column names, and the codes in the columns named."""
    out, found = [], set()
    for path in sorted(extracts.glob("*.csv")):
        raw = path.read_bytes()
        try:
            text, encoding = raw.decode("utf-8-sig"), "utf-8"
        except UnicodeDecodeError:
            text, encoding = raw.decode("cp1252", errors="replace"), "cp1252"
        first = text.split("\n", 1)[0]
        delimiter = max(";,\t|", key=first.count)
        head, *rows = [r for r in csv.reader(text.splitlines(), delimiter=delimiter) if r] or [[]]
        out += [f"{path.name}: {len(rows)} rows, delimiter {delimiter!r}, {encoding}", f"  columns: {', '.join(head)}"]
        for name in (c for c in codes if c in head):
            found.add(name)
            i = head.index(name)
            values = {r[i].strip() for r in rows if len(r) > i}
            short = sorted(v for v in values if _CODE.fullmatch(v))
            other = len(values) - len(short)
            out.append(f"  codes in {name}: {', '.join(short[:200])}" + (" ..." if len(short) > 200 else "")
                       + (f" ({other} other values are not codes and are not shown)" if other else ""))
    return out + [f"no extract has a column {c}" for c in codes if c not in found]


def _exact(text: str, rule: dict, column: str, constant: bool) -> str:
    """The number in plain form. Amounts keep two decimals and are never rounded."""
    if not constant:
        text = text.replace(rule["thousands"], "") if "thousands" in rule else text
        text = text.replace(rule.get("decimal", "."), ".")
    value = Decimal(text) * Decimal(str(rule.get("factor", {}).get(column, 1)))
    if not value.is_finite():
        raise InvalidOperation
    if column in MONEY:
        if value != value.quantize(CENT):
            raise ValueError("more than two decimals")
        value = value.quantize(CENT)
    return f"{value:f}"


def convert(name: str, rule: dict, extracts: Path, period: str) -> tuple[pd.DataFrame, list[str]]:
    """One input file, with the problems found."""
    wanted, empty = HEADERS[name], pd.DataFrame(columns=list(HEADERS[name]))
    problems = check(rule, {"source": A_TEXT}, OPTIONS)
    if problems:
        return empty, problems
    path = extracts / rule["source"].replace("{period}", period)
    if not path.is_file():
        return empty, [f"{path} is missing"]
    with path.open(encoding=rule.get("encoding", "utf-8-sig"), newline="") as fh:
        head, *lines = [r for r in csv.reader(fh, delimiter=rule.get("delimiter", ",")) if r] or [[]]
    problems += [f"row {i} has {len(r)} cells, the header has {len(head)}" for i, r in enumerate(lines, 2) if len(r) != len(head)]
    if problems:
        return empty, problems
    raw = pd.DataFrame(lines, columns=head, dtype=str)
    problems += [f"where: {path.name} has no column {c}" for c in rule.get("where", {}) if c not in raw]
    for part in ("columns", "values", "factor"):
        problems += [f"{part}: {c} is not a column of the input file" for c in rule.get(part, {}) if c not in wanted]
    problems += [f"factor: {c} is a text" for c in rule.get("factor", {}) if c in TEXT]
    if problems:
        return empty, problems
    for column, allowed in rule.get("where", {}).items():
        raw = raw[raw[column].str.strip().isin([str(a) for a in allowed])]

    out = {}
    for column in wanted:
        origin = rule.get("columns", {}).get(column, column)
        constant = isinstance(origin, dict)
        if constant and set(origin) != {"constant"}:
            problems.append(f'column {column}: write a fixed value as {{"constant": ...}}')
            continue
        if not constant and origin not in raw:
            problems.append(f"no source for column {column}: {path.name} has no {origin!r}")
            continue
        cells = pd.Series(str(origin["constant"]), index=raw.index) if constant else raw[origin].str.strip()
        codes = rule.get("values", {}).get(column)
        if codes is not None:
            unknown = cells[~cells.isin(list(codes))]
            problems += [f"row {i + 2}, {column}: no translation for {_show(v)}" for i, v in unknown.items()]
            cells = cells.map({k: str(v) for k, v in codes.items()}).fillna("")
        if column not in TEXT:
            done = []
            for i, v in cells.items():
                try:
                    done.append(_exact(v, rule, column, constant or codes is not None) if v else v)
                except InvalidOperation:
                    problems.append(f"row {i + 2}, {column}: {_show(v)} is not a number")
                except ValueError as e:
                    problems.append(f"row {i + 2}, {column}: {_show(v)} has {e}")
            cells = pd.Series(done, dtype=str)
        out[column] = list(cells)
    return (empty, problems) if problems else (pd.DataFrame(out, columns=list(wanted)), [])


def run(data: Path, extracts: Path, period: str = "") -> dict[str, int]:
    """Convert every extract named in ``mapping.json`` and write the input files. Returns the rows of each."""
    rules = json.loads((data / "mapping.json").read_text(encoding="utf-8-sig"))
    frames, problems = {}, []
    for name, rule in rules.items():
        if name.startswith("_"):
            continue
        target = data / name
        if name not in HEADERS:
            problems.append(f"{name} is not an input file. Known: {', '.join(HEADERS)}")
        elif target.is_file() and len(target.read_text(encoding="utf-8").splitlines()) > 1:
            problems.append(f"{target} already holds rows. Start the month in a new folder")
        else:
            frames[name], found = convert(name, rule, extracts, period)
            problems += [f"{name}: {x}" for x in found]
    if problems:
        raise SetupError(problems[:30])
    for name, frame in frames.items():
        frame.to_csv(data / name, index=False, lineterminator="\n", encoding="utf-8")
    return {name: len(frame) for name, frame in frames.items()}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", type=Path, required=True, help="the data folder, with mapping.json")
    ap.add_argument("--extracts", type=Path, required=True, help="folder with the insurer's own files")
    ap.add_argument("--period", default="", help="replaces {period} in the file names of mapping.json")
    a = ap.parse_args(argv)
    strict.refuse_assistant(a.data)
    try:
        done = run(a.data, a.extracts, a.period)
    except (OSError, ValueError, LookupError) as e:  # ValueError covers SetupError, bad JSON and bad encodings
        print(f"Nothing written. {e}", file=sys.stderr)
        return 1
    for name, n in done.items():
        print(f"{name}: {n} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
