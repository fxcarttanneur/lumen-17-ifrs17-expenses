"""Working-day helpers for the monthly schedule.

GitHub Actions cron cannot say "3rd working day", so the workflow fires daily on
days 1-7 and this check lets only the right day through:

    python -m lumen17.calendar_utils --nth-working-day 3        # exit 0 if today is it
    python -m lumen17.calendar_utils --previous-month           # prints YYYY-MM to close

Weekends are left out, and with --data also the ``holidays`` of that folder's policy.json.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

from . import config as C


def is_working_day(d: date) -> bool:
    return d.weekday() < 5 and d not in C.HOLIDAYS


def nth_working_day(year: int, month: int, n: int) -> date:
    if n < 1:
        raise ValueError("n must be 1 or more")
    d, count = date(year, month, 1), 0
    while True:
        if is_working_day(d):
            count += 1
            if count == n:
                return d
        d += timedelta(days=1)


def previous_month(today: date) -> str:
    last = today.replace(day=1) - timedelta(days=1)
    return last.strftime("%Y-%m")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nth-working-day", type=int)
    ap.add_argument("--previous-month", action="store_true")
    ap.add_argument("--today", type=date.fromisoformat, default=date.today())
    ap.add_argument("--data", type=Path, help="data folder, for the holidays in its policy.json")
    a = ap.parse_args(argv)
    if a.data:
        C.configure_from(a.data)
    if a.previous_month:
        print(previous_month(a.today))
        return 0
    if a.nth_working_day is not None:
        if a.nth_working_day < 1:
            ap.error("--nth-working-day must be 1 or more")
        target = nth_working_day(a.today.year, a.today.month, a.nth_working_day)
        print(f"working day {a.nth_working_day} of {a.today:%Y-%m} is {target}; today is {a.today}")
        return 0 if a.today == target else 1
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
