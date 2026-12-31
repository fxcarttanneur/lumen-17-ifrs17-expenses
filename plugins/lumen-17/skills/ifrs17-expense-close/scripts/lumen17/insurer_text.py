"""Marks a figure that the insurer's own words bring into a report.

Texts from ``policy.json`` or an input file are printed as they are. A figure in one does not come from the
calculation, so the report says so right behind the text:

    ... after the tariff change of 4% [Entered by the insurer, not from Lumen: 4%]

IFRS and IAS references are left alone. Names and labels, such as "Fleet 24", are printed elsewhere and not marked.
"""

from __future__ import annotations

import re

from .number_words import _WORDS

_PARAGRAPH = r"[A-D]{0,2}\d{1,3}[A-Z]?(?:\([a-z]{1,4}\))*"
REFERENCE = re.compile(rf"\b(?:(?:IFRS|IAS) ?\d{{1,2}}(?:[.:] ?{_PARAGRAPH}(?:[-\u2013]{_PARAGRAPH})?)?"
                       r"|(?:[Pp]illar|Säule|[Pp]ilier|[Pp]ilastro) 3 ?[ab]"
                       r"|B\d{1,3}[A-Z]?(?:\([a-z]{1,4}\))*)(?![\w%]|[.,]\d)")
_FIELD = re.compile(r"\{[A-Za-z_]+\}")          # a figure that code fills in later
_TOKEN = re.compile(r"[^\s;\[\](){}]+")
_MARK = re.compile(r" ?\[Entered by the insurer, not from Lumen: ([^\[\]]*)\]")


def figures(text: str) -> list[str]:
    """The numbers in ``text``, in digits or in words, in the order in which they appear."""
    rest = _FIELD.sub(lambda m: " " * len(m[0]), REFERENCE.sub(lambda m: " " * len(m[0]), text))
    found = [(m.start(), m[0].strip(".,:!?\"'")) for m in _TOKEN.finditer(rest) if any(ch.isnumeric() for ch in m[0])]
    found += [(m.start(), m[0]) for m in _WORDS.finditer(rest)]
    return list(dict.fromkeys(t for _, t in sorted(found)))


def mark(text: str) -> str:
    """``text`` with its own figures named behind it, or unchanged if it has none."""
    own = figures(text)
    return f"{text} [Entered by the insurer, not from Lumen: {'; '.join(own)}]" if own else text


def unmarked(text: str, reviewed: str | None = None) -> str:
    """``text`` without the marks and the figures that they name. With ``reviewed``, only marks that are in it count."""
    out, at = "", 0
    for m in _MARK.finditer(text):
        out, at = out + text[at:m.start()], m.end()
        if reviewed is not None and m[0].strip() not in reviewed:
            out += m[0]
            continue
        for t in reversed(m[1].split("; ")):
            hits = list(re.finditer(rf"(?<![\w.,'’+\u2212-]){re.escape(t)}(?![\w%]|[.,'’]\d)", out))
            if hits:                         # the last one: the insurer's text stands right before its mark
                out = out[:hits[-1].start()] + " " + out[hits[-1].end():]
    return out + text[at:]
