"""Read ``policy.json``, the insurer's own set-up, and refuse what the engine does not know."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

POLICY = "policy.json"
Rule = tuple[Callable[[Any], bool], str]


class SetupError(ValueError):
    """The set-up or an input file cannot be used. Every problem found is listed."""

    def __init__(self, problems: list[str]) -> None:
        self.problems = problems
        super().__init__(f"{len(problems)} problem(s) with the set-up:\n  " + "\n  ".join(problems))


def number(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and abs(x) < float("inf")


TEXT: Rule = (lambda x: isinstance(x, str) and bool(x.strip()), "a text")
FLAG: Rule = (lambda x: isinstance(x, bool), "true or false")
YEAR: Rule = (lambda x: isinstance(x, int) and 1990 <= x <= 2200, "a year")
CURRENCY: Rule = (lambda x: isinstance(x, str) and len(x) == 3 and x.isalpha() and x.isupper(), "a currency code such as EUR")
AMOUNT: Rule = (lambda x: number(x) and x >= 0, "a number of zero or more")
SHARE: Rule = (lambda x: number(x) and 0 <= x <= 1, "a share from 0 to 1")
TEXTS: Rule = (lambda x: isinstance(x, list) and all(isinstance(v, str) and v.strip() for v in x) and len(set(x)) == len(x),
               "a list of texts, each once")
NAMES: Rule = (lambda x: isinstance(x, dict) and all(isinstance(v, str) and v.strip() for v in x.values()), "names with their text")


def each(rule: Rule, n: int | None = None, total: float | None = None) -> Rule:
    """A list in which every entry follows ``rule``, with ``n`` entries that add up to ``total``."""
    what = f"a list of {n if n else 'one or more'} values, each {rule[1]}" + (f", adding up to {total:g}" if total else "")
    return (lambda x: isinstance(x, list) and bool(x) and (n is None or len(x) == n) and all(rule[0](v) for v in x)
            and (total is None or abs(sum(x) - total) < 1e-9)), what


def one_of(*known: str) -> Rule:
    return (lambda x: x in known), f"one of {', '.join(known)}"


def clean(d: dict) -> dict:
    """Without the comments, which are keys that start with an underscore."""
    return {k: v for k, v in d.items() if not k.startswith("_")}


def check(d: Any, required: dict[str, Rule], optional: dict[str, Rule] | None = None, where: str = "") -> list[str]:
    if not isinstance(d, dict):
        return [f"{where or POLICY}: names with their values are expected"]
    optional, d, at = optional or {}, clean(d), f"{where}: " if where else ""
    bad = [f"{at}{k} is not a known setting. Known: {', '.join([*required, *optional])}" for k in d if k not in required and k not in optional]
    bad += [f"{at}{k} is missing" for k in required if k not in d]
    return bad + [f"{at}{k} has to be {rule[1]}" for k, rule in (required | optional).items() if k in d and not rule[0](d[k])]


def read(folder: Path | str) -> dict:
    path = Path(folder) / POLICY
    if not path.is_file():
        raise SetupError([f"{path} is missing. It holds the insurer's set-up: write an empty one with the templates command"])
    try:
        d = json.loads(path.read_text(encoding="utf-8-sig"))
    except ValueError as e:
        raise SetupError([f"{path} is not valid JSON: {e}"]) from e
    if not isinstance(d, dict):
        raise SetupError([f"{path}: names with their values are expected"])
    return clean(d)


def write(folder: Path | str, policy: dict) -> None:
    Path(folder).mkdir(parents=True, exist_ok=True)
    (Path(folder) / POLICY).write_text(json.dumps(policy, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
