"""A figure in the insurer's own words is marked in the report."""

import pytest

from lumen17 import insurer_text as I


@pytest.mark.parametrize("text,own", [
    ("Up 37% or 4711.5.", "37%; 4711.5"), ("Rose by two million.", "two; million"), ("Paid CHF12m, or \u00bd.", "CHF12m; \u00bd"),
    ("Tariff {goc} +4%", "+4%"), ("Typed {{37}}", "37")])
def test_a_figure_is_marked(text, own):
    assert I.mark(text) == f"{text} [Entered by the insurer, not from Lumen: {own}]"


@pytest.mark.parametrize("text", ["Ask the service centre.", "New business (B65(e)), IFRS 17.44(c).", "Pillar 3a transfers", "{goc}: {amount}"])
def test_words_references_and_fields_are_not(text):
    assert I.mark(text) == text


def test_unmarked_takes_out_the_insurers_figure_only():
    shown = f"CSM moved 37%. {I.mark('Tariff up 37%')}. Loss CHF 1.20m."
    assert I.unmarked(shown) == "CSM moved 37%. Tariff up  . Loss CHF 1.20m."
    assert "9%" in I.unmarked("x 9% [Entered by the insurer, not from Lumen: 9%]", shown)     # a mark that was not in the report
