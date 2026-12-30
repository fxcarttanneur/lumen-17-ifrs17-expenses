"""The committed case study and the figures the white paper quotes from it must match the code."""

import importlib.util
import json
from decimal import Decimal as D
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "docs" / "case_study"
PAPER = ROOT / "docs" / "paper" / "lumen17_white_paper.md"


def test_case_study_results_are_current():
    spec = importlib.util.spec_from_file_location("run_case_study", ROOT / "case_study" / "run_case_study.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.stale_files() == [], "docs/case_study is stale: run python case_study/run_case_study.py"


@pytest.fixture(scope="module")
def summary():
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def chf(x) -> str:
    return f"CHF {D(x):,.0f}"


def million(x) -> D:
    return D(x) / 1_000_000


def test_white_paper_quotes_the_current_results(summary):
    s, sens = summary, summary["drift_sensitivity"]
    cycle = pd.read_csv(RESULTS / "monthly_cycle.csv")
    seconds = cycle[["t_close_s", "t_agent_s", "t_lock_s"]].sum(axis=1)
    var = pd.read_csv(RESULTS / "variance.csv", dtype={"month": str})
    maint = var[var["bucket"] == "attributable_maintenance"].set_index("month")
    acq = var[var["bucket"] == "attributable_acquisition"].set_index("month")
    q2_volume = acq.loc["2026-04":"2026-06", "volume_variance"].abs()
    h2_drift = maint.loc["2026-07":"2026-12", "allocation_drift"]
    total, longest = s["total_machine_seconds_12_cycles"], s["max_machine_seconds_one_cycle"]
    reclassified, exceptions = s["agent_recommended_reclassifications"], s["exceptions"]
    unevidenced = s["unevidenced_attributable_without_fallback"]
    drift = chf(sens["q3_q4_maintenance_allocation_drift"])

    quotes = [
        # abstract
        f"{s['postings']:,} postings totalling CHF {million(s['gl_total']):.1f} million in 2026",
        f"twelve monthly cycles ran in {total:.1f} seconds of machine time in total",
        f"all {s['reconciliation_checks']} reconciliation checks balanced to the cent",
        f"kept CHF {million(unevidenced):.2f} million of unexplained grey-area cost",
        f"as {drift} of attributable maintenance costs over Q3 and Q4",
        # section 6
        f"balanced to the cent, ran in {total:.1f} seconds of machine time in total",
        f"free-text descriptions, CHF {million(s['gl_total']):.1f} million in total",
        f"| {total:.1f} s in total; longest cycle {longest:.1f} s |",
        f"| {s['reconciliation_checks']} run, all at CHF {s['reconciliation_max_abs_diff']} difference |",
        f"| {exceptions} postings, {chf(s['exceptions_amount'])} |",
        f"| {reclassified} postings, {chf(s['reclassified_amount'])} |",
        f"| {chf(unevidenced)} over the year |",
        f"| {drift} of attributable maintenance costs |",
        f"from {seconds.iloc[0]:.2f} s in January to {seconds.iloc[-1]:.2f} s in December",
        f"and {chf(unevidenced)} of cost with no description of its purpose",
        f"reclassifying {reclassified} of the {exceptions} exceptions",
        f"The other {exceptions - reclassified} stayed in profit or loss",
        f"between CHF {round(h2_drift.min(), -3):,.0f} and CHF {round(h2_drift.max(), -3):,.0f} a month from July",
        f"the July variance of {chf(str(maint.loc['2026-07', 'total_variance']))}",
        f"of CHF {round(q2_volume.min(), -3):,.0f} to CHF {round(q2_volume.max(), -3):,.0f} a month",
        f"by CHF {D(sens['unit_cost_effect_per_policy_month']):.2f} per policy per month",
        f"({sens['year_end_policies_in_force']:,} policies, {sens['illustrative_years']} years, "
        f"{D(sens['illustrative_discount_rate']):.0%} discount, no lapses)",
        f"about CHF {million(sens['illustrative_pv_of_future_maintenance_cost_change']):.1f} million of future",
        # conclusion
        f"kept CHF {million(unevidenced):.2f} million of unexplained cost out of the attributable buckets",
    ]
    paper = PAPER.read_text(encoding="utf-8")
    missing = [q for q in quotes if q not in paper]
    assert not missing, "the white paper no longer quotes the case study results; expected: " + "; ".join(missing)


def test_executive_summary_and_data_schema_are_current(summary):
    s = summary
    page = (ROOT / "docs" / "01-executive-summary.md").read_text(encoding="utf-8")
    quotes = [
        f"| Postings | {s['postings']:,} |",
        f"| Ledger total | {chf(s['gl_total'])} |",
        f"difference of CHF {s['reconciliation_max_abs_diff']} | {s['reconciliation_checks']} |",
        f"for review | {s['exceptions']} ({chf(s['exceptions_amount'])}) |",
        f"after review | {s['agent_recommended_reclassifications']} ({chf(s['reclassified_amount'])}) |",
        f"without the default | {chf(s['unevidenced_attributable_without_fallback'])} |",
        f"in Q3 and Q4 | {chf(s['drift_sensitivity']['q3_q4_maintenance_allocation_drift'])} |",
    ]
    schema = (ROOT / "docs" / "appendix-a-data-schema.md").read_text(encoding="utf-8")
    files = json.loads((ROOT / "data" / "synthetic" / "manifest.json").read_text(encoding="utf-8"))["files"]
    missing = [q for q in quotes if q not in page]
    missing += [q for q in (f"| `{f}` | {m['rows']:,} |" for f, m in files.items() if "rows" in m) if q not in schema]
    assert not missing, "chapter 1 or appendix A is stale; expected: " + "; ".join(missing)


def test_white_paper_describes_the_current_alerts(summary):
    """Section 6.2, "Alerts", describes these months in words: rewrite it if this fails."""
    h1 = [f"2026-{m:02d}" for m in range(1, 7)]
    expected = {"driver_staleness:ACT": [*h1, "2026-12"],
                "driver_staleness:LEG": ["2026-05", "2026-06", "2026-12"],
                "key_drift_qoq:ACT": ["2026-07", "2026-08", "2026-09"]}
    fired: dict[str, list[str]] = {}
    for month, alerts in summary["alerts"].items():
        for alert in alerts.split("; "):
            fired.setdefault(alert, []).append(month)
    assert fired == expected
