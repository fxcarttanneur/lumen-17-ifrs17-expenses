"""Q1-Q4 2026 case study for the white paper.

Runs the full monthly cycle twelve times (close -> review agent -> simulated controller
-> lock), times each stage, and runs two counterfactuals:

* **No fallback rule**: vague grey-area postings are split by the hybrid keys instead of
  going to P&L, i.e. what a mapping workbook that ignores descriptions would do.
* **Undetected key drift**: the Actuarial key shift of Q3 measured as allocation drift, and
  its illustrative effect on the attributable maintenance unit cost used in the fulfilment cash flows.

The controller is *simulated*: it accepts the agent's recommendation when the agent
recommends a reclassification and keeps the P&L default otherwise. This isolates the
mechanics; it says nothing about how often a real controller would agree.

    python case_study/run_case_study.py            # writes docs/case_study/ (needs matplotlib)
    python case_study/run_case_study.py --check    # fails if the committed results are stale
    python case_study/run_case_study.py --figures  # redraws the charts from the committed results

``--check`` recomputes every accounting figure and compares the result files with the committed ones. Run times and
the machine they were measured on differ from run to run, so it takes those from the committed files. The charts are
not compared.
"""

from __future__ import annotations

import argparse
import json
import platform
import shutil
import sys
import tempfile
import time
from decimal import Decimal
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lumen17 import agent_reviewer, lock  # noqa: E402
from lumen17.allocator import allocate_month, keys_as_shares, keys_for_month, plan_keys  # noqa: E402
from lumen17.config import Bucket  # noqa: E402
from lumen17.controls_and_forecast import run_ae  # noqa: E402
from lumen17.pipeline import close_month  # noqa: E402
from lumen17.schemas import load_inputs  # noqa: E402

DATA = ROOT / "data" / "synthetic"
OUT = ROOT / "docs" / "case_study"
MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]
D = Decimal
ZERO = D("0.00")
TIMINGS = ["t_close_s", "t_agent_s", "t_lock_s"]

# Illustrative valuation assumptions for the unit-cost sensitivity (not from IFRS 17)
REMAINING_YEARS = 12
DISCOUNT_RATE = D("0.02")


def annuity(years: int, rate: Decimal) -> Decimal:
    v = 1 / (1 + rate)
    return sum((v ** t for t in range(1, years + 1)), D(0))


def simulated_controller(pack: Path) -> None:
    path = pack / "review" / "decisions.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    d["approved_by"] = "Simulated controller (case study)"
    for entry in d["decisions"].values():
        entry["decision"] = entry["agent_proposal"] if entry["agent_recommendation"] == "reclassify" \
            else Bucket.NON_ATTR.value
    path.write_text(json.dumps(d, indent=2), encoding="utf-8", newline="\n")


def run_cycle(work: Path) -> pd.DataFrame:
    inputs = load_inputs(DATA)
    register = work / "approved_mappings.csv"
    rows = []
    for m in MONTHS:
        t0 = time.perf_counter()
        man = close_month(DATA, m, work, inputs)
        t1 = time.perf_counter()
        agent = agent_reviewer.review(work / m, DATA, "offline", register)
        t2 = time.perf_counter()
        simulated_controller(work / m)
        locked = lock.lock(work / m, DATA, register)
        t3 = time.perf_counter()
        controls = json.loads((work / m / "final" / "controls.json").read_text(encoding="utf-8"))
        recon = [c for c in controls if c["control"].startswith("reconciliation")]
        rows.append({
            "month": m,
            "gl_total": D(man["gl_total"]),
            "acq_before": D(man["bucket_totals"]["attributable_acquisition"]),
            "maint_before": D(man["bucket_totals"]["attributable_maintenance"]),
            "pnl_before": D(man["bucket_totals"]["non_attributable"]),
            "acq_final": D(locked["bucket_totals"]["attributable_acquisition"]),
            "maint_final": D(locked["bucket_totals"]["attributable_maintenance"]),
            "pnl_final": D(locked["bucket_totals"]["non_attributable"]),
            "n_postings": man["n_postings"],
            "n_exceptions": man["n_exceptions"],
            "exceptions_amount": D(man["exceptions_amount"]),
            "agent_reclassify": agent["n_reclassify"],
            "reclassified": locked["reclassified"],
            "alerts": "; ".join(man["alerts"]),
            "recon_checks": len(recon),
            "recon_max_abs_diff": max(abs(D(c["value"])) for c in recon),
            "t_close_s": round(t1 - t0, 3),
            "t_agent_s": round(t2 - t1, 3),
            "t_lock_s": round(t3 - t2, 3),
        })
    return pd.DataFrame(rows)


def counterfactual_no_fallback() -> pd.DataFrame:
    inp = load_inputs(DATA)
    rows = []
    for m in MONTHS:
        k = keys_as_shares(keys_for_month(inp.attribution_keys, m))
        with_rule = allocate_month(inp.gl_trial_balance, inp.support_drivers, k, inp.portfolio, m).bucket_totals()
        without = allocate_month(inp.gl_trial_balance, inp.support_drivers, k, inp.portfolio, m,
                                 apply_fallback=False).bucket_totals()
        attr = lambda t: t[Bucket.ATTR_ACQ] + t[Bucket.ATTR_MAINT]  # noqa: E731
        rows.append({"month": m, "attributable_with_rule": attr(with_rule), "attributable_without_rule": attr(without),
                     "unevidenced_attributable": attr(without) - attr(with_rule)})
    return pd.DataFrame(rows)


def variance_table() -> pd.DataFrame:
    inp = load_inputs(DATA)
    pk = plan_keys(inp.attribution_keys, 2026)
    out = []
    for m in MONTHS:
        _, var = run_ae(inp, keys_as_shares(keys_for_month(inp.attribution_keys, m)), pk, m)
        out.append(var)
    return pd.concat(out, ignore_index=True)


def drift_sensitivity(var: pd.DataFrame) -> dict:
    """How much the Q3 key shift moves the attributable maintenance unit cost, and an illustrative PV."""
    mt = var[var["bucket"] == Bucket.ATTR_MAINT.value]
    q3q4 = mt[mt["month"] >= "2026-07"]
    drift = sum(q3q4["allocation_drift"], ZERO)
    policies = sum(q3q4["volume_actual"])
    du = drift / policies  # CHF per policy per month
    year_end_if = int(mt[mt["month"] == "2026-12"]["volume_actual"].iloc[0])
    pv = du * 12 * year_end_if * annuity(REMAINING_YEARS, DISCOUNT_RATE)
    return {
        "q3_q4_maintenance_allocation_drift": str(drift.quantize(D("0.01"))),
        "unit_cost_effect_per_policy_month": str(du.quantize(D("0.0001"))),
        "year_end_policies_in_force": year_end_if,
        "illustrative_years": REMAINING_YEARS,
        "illustrative_discount_rate": str(DISCOUNT_RATE),
        "illustrative_pv_of_future_maintenance_cost_change": str(pv.quantize(D("1"))),
        "note": "Illustrative only: flat in-force, no lapses, constant unit cost. Shows the order of magnitude a "
                "4-point key change carries into the expense assumption behind the fulfilment cash flows.",
    }


# --------------------------------------------------------------------------- #
# Figures
#
# One message per chart: the title states it, the subtitle says what is measured and in which unit, every
# series is labelled next to its bars, and the last line gives the source. Titles are computed from the data.
# --------------------------------------------------------------------------- #
INK, MUTED = "#0b2620", "#5b6b66"
ACQ, MNT, NON = "#00734f", "#45a88f", "#dd6f4c"  # the same bucket has the same colour in every Lumen chart
CONTEXT, HIGHLIGHT = "#b4bfbb", "#dd6f4c"
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SOURCE = "Source: Lumen-17 case study, synthetic data from an invented life insurer"


def pyplot():
    """Imported here so that --check runs without matplotlib."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    installed = set(font_manager.get_font_names())
    family = next((f for f in ("Inter", "Arial", "Liberation Sans") if f in installed), "DejaVu Sans")
    plt.rcParams.update({"font.family": family, "font.size": 9,
                         "text.color": INK, "axes.edgecolor": INK, "xtick.color": INK})
    return plt


def frame(fig, title: str, subtitle: str, note: str = "") -> None:
    """Title, subtitle and source at the same distance from the edges on every chart."""
    h = fig.get_figheight()
    fig.text(0.03, 1 - 0.20 / h, title, fontsize=14, fontweight="bold", va="top")
    fig.text(0.03, 1 - 0.52 / h, subtitle, fontsize=9.5, color=MUTED, va="top")
    fig.text(0.03, 0.14 / h, f"{note} {SOURCE}".strip(), fontsize=7.5, color=MUTED, va="bottom")


def stacked_months(path: Path, height: float, title: str, subtitle: str, note: str, series: list[tuple],
                   decimals: int, label_from: float) -> None:
    """Monthly columns with a total on top. ``series`` holds (label, colour, text colour, values), bottom first."""
    plt = pyplot()
    fig = plt.figure(figsize=(9, height))
    ax = fig.add_axes([0.03, 0.62 / height, 0.77, 1 - 1.62 / height])
    x = range(12)
    base = [0.0] * 12
    ends = []
    for label, color, text, values in series:
        ax.bar(x, values, bottom=base, color=color, width=0.74, edgecolor="white", linewidth=0.8)
        for i, v in enumerate(values):
            if v >= label_from:
                ax.text(i, base[i] + v / 2, f"{v:.{decimals}f}", ha="center", va="center", color=text, fontsize=8.5)
        ends.append((base[-1] + values[-1] / 2, label, color))
        base = [b + v for b, v in zip(base, values)]
    top = max(base)
    for i, total in enumerate(base):
        ax.text(i, total + top * 0.02, f"{total:.{decimals}f}", ha="center", va="bottom", fontweight="bold")
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(0, top * 1.08)
    y_prev = -top
    for y, label, color in ends:  # series names beside the December column, kept apart when a segment is thin
        y = max(y, y_prev + top * 0.13)
        ax.plot([11.66], [y], marker="s", markersize=7, color=color, clip_on=False)
        ax.text(11.88, y, label, va="center", fontsize=9)
        y_prev = y
    ax.set_xticks(list(x), MONTH_NAMES)
    ax.tick_params(length=0)
    ax.set_yticks([])
    ax.spines[["top", "right", "left"]].set_visible(False)
    frame(fig, title, subtitle, note)
    fig.savefig(path, dpi=200)
    plt.close(fig)


def fig_buckets(df: pd.DataFrame, path: Path) -> None:
    acq, mnt, pnl = ([float(v) / 1e6 for v in df[c]] for c in ("acq_final", "maint_final", "pnl_final"))
    shares = [100 * (a + m) / (a + m + p) for a, m, p in zip(acq, mnt, pnl)]
    stacked_months(
        path, 4.6, f"Between {min(shares):.0f}% and {max(shares):.0f}% of each month's expenses are attributable",
        "Expenses after sign-off by month, 2026, CHF million", "Parts may not add up to the total because of rounding.",
        [("Attributable\nacquisition costs", ACQ, "white", acq),
         ("Attributable\nmaintenance costs", MNT, INK, mnt),
         ("Non-attributable\ncosts (P&L)", NON, INK, pnl)], decimals=1, label_from=0.1)


def fig_runtime(df: pd.DataFrame, path: Path) -> None:
    close, agent, locked = (df[c].astype(float).tolist() for c in TIMINGS)
    longest = max(c + a + k for c, a, k in zip(close, agent, locked))
    stacked_months(
        path, 3.9, f"Even the longest monthly cycle takes only {longest:.1f} seconds of machine time",
        "Machine time per monthly cycle, 2026, seconds",
        "Each close recomputes the year to date, so later months take longer.",
        [("Close", INK, "white", close), ("Review agent\n(offline)", "#7d8b86", INK, agent),
         ("Lock after\nsign-off", CONTEXT, INK, locked)], decimals=2, label_from=0.1)


def fig_variance(var: pd.DataFrame, path: Path) -> None:
    mt = var[var["bucket"] == Bucket.ATTR_MAINT.value].reset_index(drop=True)
    drift = sum(float(v) for v in mt["allocation_drift"][6:])
    rows = [("volume_variance", "Volume", CONTEXT), ("unit_cost_variance", "Unit cost", CONTEXT),
            ("allocation_drift", "Allocation drift (keys)", HIGHLIGHT), ("total_variance", "Total", INK)]
    data = [[float(v) / 1e3 for v in mt[col]] for col, _, _ in rows]
    plt = pyplot()
    height = 6.4
    fig = plt.figure(figsize=(9, height))
    # One scale for all four rows: each row is as tall as the range of its own values.
    pad = 22
    spans = [(min(0, min(v)) - pad, max(0, max(v)) + pad) for v in data]
    unit = (height - 1.62) / sum(hi - lo for lo, hi in spans)
    y = height - 1.0
    for (_, label, color), values, (lo, hi) in zip(rows, data, spans):
        y -= (hi - lo) * unit
        ax = fig.add_axes([0.21, y / height, 0.76, (hi - lo) * unit / height])
        ax.bar(range(12), values, color=color, width=0.74)
        ax.axhline(0, color=INK, linewidth=0.7)
        strong = color != CONTEXT
        for i, v in enumerate(values):
            ax.text(i, v + (3 if v >= 0 else -3), f"{v:+.0f}" if round(v) else "0", ha="center",
                    va="bottom" if v >= 0 else "top", fontsize=8.5, color=INK if strong else MUTED,
                    fontweight="bold" if strong else "normal")
        fig.text(0.03, (y - lo * unit) / height, label, va="center", fontsize=9.5,
                fontweight="bold" if strong else "normal")
        ax.set_xlim(-0.5, 11.5)
        ax.set_ylim(lo, hi)
        ax.set_yticks([])
        ax.set_xticks([])
        ax.patch.set_visible(False)
        ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    ax.set_xticks(range(12), MONTH_NAMES)
    ax.tick_params(length=0)
    frame(fig, f"The Actuarial key change added CHF {drift / 1e3:.0f} thousand to maintenance costs",
          "Attributable maintenance costs, actual minus expected, 2026, CHF thousand (plus = higher cost than expected)",
          "Key moved 4 points in Q3; title shows the drift from July. Same scale in all rows.")
    fig.savefig(path, dpi=200)
    plt.close(fig)


def draw_figures(cycle: pd.DataFrame, var: pd.DataFrame) -> None:
    fig_buckets(cycle, OUT / "fig_buckets.png")
    fig_variance(var, OUT / "fig_variance_maintenance.png")
    fig_runtime(cycle, OUT / "fig_runtime.png")


def md_table(df: pd.DataFrame, cols: list[str], money: set[str] = frozenset()) -> str:
    head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    body = ""
    for _, r in df[cols].iterrows():
        cells = [f"{D(str(r[c])):,.2f}" if c in money else str(r[c]) for c in cols]
        body += "| " + " | ".join(cells) + " |\n"
    return head + body


def compute() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, float]:
    work = Path(tempfile.mkdtemp(prefix="lumen17_case_"))
    try:
        t0 = time.perf_counter()
        cycle = run_cycle(work)
        total_seconds = time.perf_counter() - t0
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return cycle, counterfactual_no_fallback(), variance_table(), total_seconds


def render(cycle: pd.DataFrame, nofb: pd.DataFrame, var: pd.DataFrame, total_seconds: float,
           environment: dict) -> dict[str, str]:
    """The text of every result file, by file name."""
    sens = drift_sensitivity(var)
    summary = {
        "environment": environment,
        "months": len(cycle),
        "postings": int(cycle["n_postings"].sum()),
        "gl_total": str(sum(cycle["gl_total"], ZERO)),
        "total_machine_seconds_12_cycles": round(total_seconds, 2),
        "max_machine_seconds_one_cycle": round(float((cycle["t_close_s"] + cycle["t_agent_s"] + cycle["t_lock_s"]).max()), 2),
        "reconciliation_checks": int(cycle["recon_checks"].sum()) * 2,  # before and after lock
        "reconciliation_max_abs_diff": str(max(cycle["recon_max_abs_diff"])),
        "exceptions": int(cycle["n_exceptions"].sum()),
        "exceptions_amount": str(sum(cycle["exceptions_amount"], ZERO)),
        "agent_recommended_reclassifications": int(cycle["agent_reclassify"].sum()),
        "reclassified_amount": str(sum(cycle["pnl_before"] - cycle["pnl_final"], ZERO)),
        "unevidenced_attributable_without_fallback": str(sum(nofb["unevidenced_attributable"], ZERO)),
        "alerts": {m: a for m, a in zip(cycle["month"], cycle["alerts"]) if a},
        "drift_sensitivity": sens,
    }
    md = ["# Case study results (generated)", "",
          "Produced by `python case_study/run_case_study.py`. Do not edit by hand.", "",
          "## Summary", "", "```json", json.dumps(summary, indent=2), "```", "",
          "## Monthly cycle", "",
          md_table(cycle, ["month", "gl_total", "acq_final", "maint_final", "pnl_final", "n_exceptions",
                           "reclassified", "alerts", "recon_max_abs_diff", "t_close_s", "t_agent_s", "t_lock_s"],
                   {"gl_total", "acq_final", "maint_final", "pnl_final"}),
          "## Counterfactual: no conservative fallback", "",
          md_table(nofb, list(nofb.columns), {"attributable_with_rule", "attributable_without_rule",
                                              "unevidenced_attributable"}),
          "## Three-way variance, attributable maintenance costs", "",
          md_table(var[var["bucket"] == Bucket.ATTR_MAINT.value],
                   ["month", "expected", "actual", "volume_variance", "unit_cost_variance", "allocation_drift",
                    "total_variance"],
                   {"expected", "actual", "volume_variance", "unit_cost_variance", "allocation_drift",
                    "total_variance"}),
          "![Buckets](fig_buckets.png)", "", "![Variance](fig_variance_maintenance.png)", "",
          "![Runtime](fig_runtime.png)", ""]
    return {
        "monthly_cycle.csv": cycle.to_csv(index=False, lineterminator="\n"),
        "counterfactual_no_fallback.csv": nofb.to_csv(index=False, lineterminator="\n"),
        "variance.csv": var.to_csv(index=False, lineterminator="\n"),
        "summary.json": json.dumps(summary, indent=2) + "\n",
        "RESULTS.md": "\n".join(md),
    }


def stale_files() -> list[str]:
    """Names of the committed result files whose accounting figures differ from a fresh run."""
    cycle, nofb, var, _ = compute()
    committed = json.loads((OUT / "summary.json").read_text(encoding="utf-8"))
    measured = pd.read_csv(OUT / "monthly_cycle.csv")
    if len(measured) != len(cycle):
        return ["monthly_cycle.csv"]
    cycle[TIMINGS] = measured[TIMINGS]
    files = render(cycle, nofb, var, committed["total_machine_seconds_12_cycles"], committed["environment"])
    return [name for name, text in files.items() if (OUT / name).read_text(encoding="utf-8") != text]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="compare with the committed results, write nothing")
    ap.add_argument("--figures", action="store_true", help="redraw the charts from the committed results, change no figure")
    args = ap.parse_args(argv)
    if args.figures:
        draw_figures(pd.read_csv(OUT / "monthly_cycle.csv"), pd.read_csv(OUT / "variance.csv"))
        return 0
    if args.check:
        stale = stale_files()
        print("docs/case_study is " + (f"stale ({', '.join(stale)}): run case_study/run_case_study.py"
                                       if stale else "current"))
        return 1 if stale else 0
    OUT.mkdir(parents=True, exist_ok=True)
    cycle, nofb, var, total_seconds = compute()
    environment = {"python": platform.python_version(), "machine": platform.machine(), "system": platform.system()}
    files = render(cycle, nofb, var, total_seconds, environment)
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8", newline="\n")
    draw_figures(cycle, var)
    print(files["summary.json"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
