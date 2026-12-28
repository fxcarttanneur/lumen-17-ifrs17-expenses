"""The AI never types a figure: it names one, and code writes it.

The language model gets the figures as a list of keys, such as ``gl_total``, and refers to them as ``{{gl_total}}``.
``problems`` refuses a text that holds a digit or a spelled-out number of the AI's own, or a key that does not exist.
``render`` then puts in the figures from the run. ``{{key|abs}}`` leaves out the sign, for "fell by".

Digits remain allowed in IFRS and IAS references, in "pillar 3a" and in names that the run itself supplies, such as a posting or group
id. No rule can tell whether the right figure was named, so a person still has to read the text.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from typing import NamedTuple

from .number_words import own_numbers


class Fact(NamedTuple):
    label: str
    text: str


Facts = dict[str, Fact]
PLACEHOLDER = re.compile(r"\{\{\s*([^{}|]+?)\s*(\|\s*abs)?\s*\}\}")
_PARAGRAPH = r"[A-D]{0,2}\d{1,3}[A-Z]?(?:\([a-z]{1,4}\))*"
_REFERENCE = re.compile(rf"\b(?:(?:IFRS|IAS) ?\d{{1,2}}(?:[.:] ?{_PARAGRAPH}(?:[-\u2013]{_PARAGRAPH})?)?"
                        r"|(?:[Pp]illar|Säule|[Pp]ilier|[Pp]ilastro) 3 ?[ab]"
                        r"|B\d{1,3}[A-Z]?(?:\([a-z]{1,4}\))*)(?![\w%]|[.,]\d)")


def _is_name(name: str) -> bool:
    """A real name or id: a bare number, or a unit such as "5 M", would let a figure through."""
    return len(name) >= 4 and sum(ch.isalpha() for ch in name) >= 2


def problems(text: str, facts: Facts, names: Iterable[str] = ()) -> list[str]:
    """Why ``text`` cannot be used, or an empty list. The reasons never repeat a figure of the AI."""
    unknown = sorted({m[1] for m in PLACEHOLDER.finditer(text) if m[1] not in facts})
    bad = [f"it names a figure that does not exist: {k[:60]}" for k in unknown]
    rest = PLACEHOLDER.sub(" ", text)
    if "{{" in rest or "}}" in rest:
        bad.append("it has a placeholder that cannot be read")
    for name in sorted({n for n in names if _is_name(n)}, key=len, reverse=True):
        rest = re.sub(rf"(?<!\w){re.escape(name)}(?!\w)", " ", rest)
    rest = _REFERENCE.sub(" ", rest)
    return bad + own_numbers(rest)


def render(text: str, facts: Facts) -> str:
    def figure(m: re.Match) -> str:
        shown = facts[m[1]].text
        return re.sub(r"(^|\s)[-+\u2212](?=\d)", r"\1", shown) if m[2] else shown
    return PLACEHOLDER.sub(figure, text)


def for_model(facts: Facts) -> dict[str, dict[str, str]]:
    return {k: f._asdict() for k, f in facts.items()}


RULE = """Figures: never type a number, in digits or in words. Name the figure instead, as {{key}} with a key from the
list of figures you are given, and the program writes it. Use {{key|abs}} to leave out the sign, as in "fell by
{{key|abs}}". The currency and the percent sign are part of the figure. References such as IFRS 17.B65 are allowed. A
text that types a number, or names a key that is not in the list, is thrown away."""
