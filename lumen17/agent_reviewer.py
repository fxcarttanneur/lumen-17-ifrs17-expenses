"""AI Governance Agent: exception triage and the CFO / Chief Actuary narrative.

The agent reads a closed month's Audit Pack and writes a ``review/`` folder:

    proposals.json   one proposal per exception: bucket, confidence, rationale, evidence
    decisions.json   the controller's form: every decision starts as "pending"
    agent_run.json   how the proposals were made: the mode and, in llm mode, the model that answered
    REVIEW.md        executive summary, alerts, variance tables and the proposals

It never changes the books. The deterministic engine stays the only thing that
computes numbers; a proposal takes effect only after a person approves it in
``decisions.json`` and ``python -m lumen17.lock`` re-runs the close.

Two modes
---------
* **offline** (default, free, fully reproducible): approved-mapping register first,
  then the vendor's own posting history in the same cost centre, classified with
  transparent keyword rules. With too little evidence it keeps the P&L default.
* **llm** (``llm_review.py``, when its API key is set, or ``--mode llm``): the same evidence is
  sent to a large language model, which returns structured proposals and a short commentary. The model types no figure:
  it names one and code writes it. Anything malformed, and any text with a figure of the model's own, is thrown away and
  the offline result stays; ``agent_run.json`` says why. Strict mode (``strict.py``) refuses this mode.

    python -m lumen17.agent_reviewer --pack output/2026-07 --data data/synthetic [--mode llm]
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from decimal import Decimal
from pathlib import Path

import pandas as pd

from .allocator import is_vague
from . import config as C
from . import strict
from .config import Bucket

APPLY_KEY = "apply_key"
BUCKET_LABELS = {Bucket.ATTR_ACQ.value: "attributable acquisition costs", Bucket.ATTR_MAINT.value: "attributable maintenance costs",
                 Bucket.NON_ATTR.value: "non-attributable costs"}
CHOICES = [b.value for b in Bucket] + [APPLY_KEY]
# An AI says high, medium or low. The value is ours: ``_finish`` compares it with the insurer's ``min_confidence``.
AI_LEVELS = {"high": 0.85, "medium": 0.60, "low": 0.30}

# --------------------------------------------------------------------------- #
# Transparent keyword rules (IFRS 17.B65 / B66). Order matters: first match wins,
# and the insurer's own rules in ``policy.json`` come before these.
# --------------------------------------------------------------------------- #
RULES: list[tuple[str, str, str]] = [
    (r"m&a|due diligence|data room|group strategy|investor|brand|sponsorship|board governance",
     Bucket.NON_ATTR.value, "corporate activity not related to fulfilling insurance contracts (B66(d))"),
    (r"capital optimi|\bsst\b|solvency ii|internal model", Bucket.NON_ATTR.value,
     "capital management and regulatory capital modelling, not contract fulfilment (B66(d))"),
    (r"new business|underwrit|commission|pricing|onboarding|quote", Bucket.ATTR_ACQ.value,
     "selling, underwriting and starting groups of contracts: insurance acquisition cash flows (B65(e))"),
    (r"policy admin|servicing|claim|reserving|ifrs 17 fcf|experience study|premium collection|policy wording|statement",
     Bucket.ATTR_MAINT.value, "claims handling and policy administration and maintenance (B65(f), B65(h))"),
    (r"hosting|compute|storage|licen[cs]e|software|cloud", APPLY_KEY,
     "shared infrastructure: split with the cost centre's signed-off key (B65(l))"),
]


def classify_text(description: str) -> tuple[str, str] | None:
    d = description.lower()
    for words, choice, why in C.OWN_RULES:
        if any(w in d for w in words):
            return choice, why
    for pattern, choice, why in RULES if C.STANDARD_RULES else ():
        if re.search(pattern, d):
            return choice, why
    return None


@dataclass
class Proposal:
    posting_id: str
    cost_center: str
    amount: str
    description: str
    vendor: str
    current_bucket: str
    proposed: str
    confidence: float
    rationale: str
    evidence: list[str]
    recommend: str          # "reclassify" | "keep_default"
    source: str             # "register" | "vendor_history" | "insufficient_evidence" | "llm"


# --------------------------------------------------------------------------- #
# Offline triage
# --------------------------------------------------------------------------- #
def load_register(path: Path) -> pd.DataFrame:
    cols = ["cost_center", "vendor", "description", "decision", "approved_by", "approved_at", "month"]
    if path.exists():
        return pd.read_csv(path, dtype=str, keep_default_na=False)
    return pd.DataFrame(columns=cols)


def vendor_history(gl: pd.DataFrame, cost_center: str, vendor: str, up_to_month: str) -> list[tuple[str, str]]:
    h = gl[(gl["cost_center"] == cost_center) & (gl["vendor"] == vendor) & (gl["month"] <= up_to_month)]
    return [(r.posting_id, r.description) for r in h.itertuples(index=False) if not is_vague(r.description)]


def _finish(p: Proposal) -> Proposal:
    p.recommend = ("reclassify" if p.proposed != Bucket.NON_ATTR.value and p.confidence >= C.MIN_CONFIDENCE
                   else "keep_default")
    return p


def triage_offline(exc: dict, gl: pd.DataFrame, register: pd.DataFrame) -> Proposal:
    base = dict(posting_id=exc["posting_id"], cost_center=exc["cost_center"], amount=exc["amount"],
                description=exc["description"], vendor=exc["vendor"], current_bucket=exc["default_bucket"],
                evidence=[], recommend="keep_default")

    # 1. a mapping a controller already approved for the same centre, vendor and text
    hit = register[(register["cost_center"] == exc["cost_center"]) & (register["vendor"] == exc["vendor"])
                   & (register["description"].str.lower() == exc["description"].lower())]
    if len(hit) and is_vague(exc["description"]):
        # A vague text ("Misc", an invoice number) does not show that this posting is like the
        # approved one: record the precedent as evidence, but do not rely on it.
        last = hit.iloc[-1]
        base["evidence"].append(f"precedent: {last['approved_by']} approved {exc['vendor']} / "
                                f"'{exc['description']}' as {last['decision']} for {last['month']}")
    elif len(hit):
        last = hit.iloc[-1]
        return _finish(Proposal(**base, proposed=last["decision"], confidence=0.95, source="register",
                                rationale=f"Same vendor and description approved as {last['decision']} by "
                                          f"{last['approved_by']} for {last['month']}."))

    # 2. what this vendor's clearly described postings in the same centre were for
    if exc["vendor"].lower() not in C.UNINFORMATIVE_VENDORS:
        votes: dict[str, list[str]] = {}
        why: dict[str, str] = {}
        for pid, desc in vendor_history(gl, exc["cost_center"], exc["vendor"], exc["month"]):
            c = classify_text(desc)
            if c:
                votes.setdefault(c[0], []).append(f"{pid}: {desc}")
                why[c[0]] = c[1]
        n = sum(len(v) for v in votes.values())
        if n >= 3:
            best = max(votes, key=lambda k: (len(votes[k]), k))
            share = len(votes[best]) / n
            if share < 0.6:
                mix = ", ".join(f"{len(v)} {k.replace('_', ' ')}" for k, v in sorted(votes.items()))
                return _finish(Proposal(
                    **base, proposed=Bucket.NON_ATTR.value, confidence=0.35, source="vendor_history",
                    rationale=f"{exc['vendor']} is used for mixed purposes in {C.CC_BY_CODE[exc['cost_center']].name} "
                              f"({mix}), so its history does not show what this posting was for. Keep the P&L "
                              "default and ask the cost-centre owner for the invoice."))
            conf = round(min(0.9, 0.4 + 0.5 * share), 2)
            return _finish(Proposal(
                **{**base, "evidence": base["evidence"] + votes[best][:5]}, proposed=best, confidence=conf, source="vendor_history",
                rationale=f"{len(votes[best])} of {n} clearly described postings from {exc['vendor']} in "
                          f"{C.CC_BY_CODE[exc['cost_center']].name} were {best.replace('_', ' ')}: {why[best]}."))

    # 3. not enough evidence: keep the conservative default
    return _finish(Proposal(**base, proposed=Bucket.NON_ATTR.value, confidence=0.30, source="insufficient_evidence",
                            rationale="The description and vendor give no evidence of contract fulfilment. Keep the "
                                      "P&L default and ask the cost-centre owner for the invoice."))


# --------------------------------------------------------------------------- #
# Narrative
# --------------------------------------------------------------------------- #
def _amount(x) -> str:
    return f"{C.CURRENCY} {Decimal(str(x)):,.2f}"


def build_facts(pack: Path) -> dict:
    man = json.loads((pack / "run_manifest.json").read_text(encoding="utf-8"))
    controls = json.loads((pack / "controls.json").read_text(encoding="utf-8"))
    var = pd.read_csv(pack / "variance.csv", dtype=str)
    fc = pd.read_csv(pack / "forecast.csv", dtype=str)
    return {
        "month": man["month"], "gl_total": man["gl_total"], "bucket_totals": man["bucket_totals"],
        "exceptions": man["n_exceptions"], "exceptions_amount": man["exceptions_amount"],
        "alerts": [c for c in controls if c["status"] == "alert"],
        "reconciliation": "pass" if all(c["status"] == "pass" for c in controls
                                        if c["control"].startswith("reconciliation")) else "fail",
        "variance": var.to_dict(orient="records"),
        "forecast": fc[["quarter", "forecast_unit_cost"]].to_dict(orient="records"),
    }


def _without_vendor(p: Proposal) -> str:
    """The rationale without the vendor's name, which comes from the ledger."""
    head = f"{p.vendor} is used for"
    text = f"This vendor is used for{p.rationale[len(head):]}" if p.rationale.startswith(head) else p.rationale
    return text.replace(f" postings from {p.vendor} in ", " postings from this vendor in ", 1)


def render_review(facts: dict, proposals: list[Proposal], commentary: str, mode: str, texts: bool = True) -> str:
    """``texts=False`` leaves out what others wrote in the ledger: descriptions and vendor names."""
    bt = facts["bucket_totals"]
    lines = [
        f"# IFRS 17 expense close: {facts['month']}",
        "",
        f"Generated by the Lumen-17 review agent ({mode} mode). Nothing below changes the books until a controller "
        "approves it in `decisions.json` and the lock step runs.",
        "",
        "## Summary",
        "",
        f"- Ledger total {_amount(facts['gl_total'])}, reconciliation **{facts['reconciliation']}** (to the cent).",
        f"- Attributable acquisition costs {_amount(bt['attributable_acquisition'])}, attributable maintenance costs "
        f"{_amount(bt['attributable_maintenance'])}, non-attributable costs (P&L) {_amount(bt['non_attributable'])}.",
        f"- {facts['exceptions']} posting(s), {_amount(facts['exceptions_amount'])}, sent to P&L by the conservative "
        "default because their description was vague.",
    ]
    if commentary:
        lines += ["", "## Commentary", "", commentary]
    lines += ["", "## Alerts", ""]
    if facts["alerts"]:
        lines += [f"- **{a['control']} / {a['subject']}**: {a['detail']}" for a in facts["alerts"]]
    else:
        lines.append("- None.")
    lines += ["", "## Actual vs expected", "",
              "| Bucket | Expected | Actual | Volume | Unit cost | Allocation drift | Total |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for v in facts["variance"]:
        lines.append(f"| {BUCKET_LABELS[v['bucket']]} | {Decimal(v['expected']):,.2f} | {Decimal(v['actual']):,.2f} "
                     f"| {Decimal(v['volume_variance']):,.2f} | {Decimal(v['unit_cost_variance']):,.2f} "
                     f"| {Decimal(v['allocation_drift']):,.2f} | {Decimal(v['total_variance']):,.2f} |")
    lines += ["", "Positive = actual above expected. Allocation drift is the effect of changed attribution keys alone.",
              "", f"## Attributable maintenance unit-cost forecast ({C.CURRENCY} per policy per month)", "",
              "| " + " | ".join(f["quarter"] for f in facts["forecast"]) + " |",
              "|" + "---:|" * len(facts["forecast"]),
              "| " + " | ".join(f["forecast_unit_cost"] for f in facts["forecast"]) + " |",
              "", "## Exception proposals", ""]
    if proposals:
        head, rule = ("Description | Vendor", "---|---") if texts else ("Description", "---")
        lines += [f"| Posting | Centre | Amount | {head} | Proposal | Confidence | Recommendation |",
                  f"|---|---|---:|{rule}|---|---:|---|"]
        for p in proposals:
            said = (f"{p.description or '(blank)'} | {p.vendor}" if texts
                    else "unclear" if p.description.strip() else "blank")
            sure = next((k for k, v in AI_LEVELS.items() if v == p.confidence), "") if p.source == "llm" else f"{p.confidence:.0%}"
            lines.append(f"| {p.posting_id} | {p.cost_center} | {Decimal(p.amount):,.2f} | {said} "
                         f"| {p.proposed} | {sure} | {p.recommend} |")
        lines += ["", "### Rationale", ""]
        lines += [f"- **{p.posting_id}**: {p.rationale if texts else _without_vendor(p)}" for p in proposals]
    else:
        lines.append("No exceptions this month.")
    lines += ["", "## How to approve", "",
              "Edit `decisions.json` in this pull request. For each posting set `decision` to one of "
              f"{', '.join(f'`{c}`' for c in CHOICES)} (`{Bucket.NON_ATTR.value}` keeps the default), "
              "fill in `approved_by`, and merge. The lock step then re-runs the close with your decisions, "
              "checks the reconciliation again, and writes the final CSM input.", ""]
    return "\n".join(lines)


def review(pack: Path, data_dir: Path, mode: str = "offline", register_path: Path | None = None, client=None,
           split_texts: bool = False) -> dict:
    """``split_texts`` keeps ledger texts out of REVIEW.md and writes them to REVIEW_WITH_TEXTS.md, for a person to open."""
    if mode == "llm":
        strict.refuse_ai(data_dir, pack)
    C.configure_from(data_dir)
    gl = pd.read_csv(data_dir / "gl_trial_balance.csv", dtype=str, keep_default_na=False)
    exceptions = json.loads((pack / "exceptions.json").read_text(encoding="utf-8"))
    register = load_register(register_path or Path("governance/approved_mappings.csv"))
    proposals = [triage_offline(e, gl, register) for e in exceptions]
    facts = build_facts(pack)
    commentary, used, run = "", "offline", {}
    if mode == "llm":
        try:
            from .llm_review import triage_llm
            proposals, commentary = triage_llm(exceptions, proposals, facts, client, run)
            n_llm = sum(p.source == "llm" for p in proposals)
            used = f"llm ({n_llm} of {len(proposals)} proposals)" if proposals else "llm"
        except Exception as err:  # network, auth, refusal, malformed JSON: stay offline
            commentary, used = "", f"offline (LLM unavailable: {type(err).__name__})"

    out = pack / "review"
    out.mkdir(exist_ok=True)
    (out / "proposals.json").write_text(json.dumps([asdict(p) for p in proposals], indent=2) + "\n", encoding="utf-8", newline="\n")
    decisions = {"month": facts["month"], "approved_by": "", "decisions": {
        p.posting_id: {"decision": "pending", "agent_proposal": p.proposed, "agent_confidence": p.confidence,
                       "agent_recommendation": p.recommend} for p in proposals}}
    (out / "decisions.json").write_text(json.dumps(decisions, indent=2) + "\n", encoding="utf-8", newline="\n")
    (out / "agent_run.json").write_text(json.dumps({"mode": used, **run, **strict.record(data_dir, pack)}, indent=2) + "\n", encoding="utf-8", newline="\n")
    shown = used + (f", model {run['model']}" if "model" in run else "")
    full = render_review(facts, proposals, commentary, shown)
    if split_texts:
        (out / "REVIEW_WITH_TEXTS.md").write_text(full, encoding="utf-8", newline="\n")
        full = render_review(facts, proposals, commentary, shown, texts=False)
    (out / "REVIEW.md").write_text(full, encoding="utf-8", newline="\n")
    return {"mode": used, "n_proposals": len(proposals),
            "n_reclassify": sum(p.recommend == "reclassify" for p in proposals)}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description="Lumen-17 review agent")
    ap.add_argument("--pack", type=Path, required=True, help="Audit Pack folder, e.g. output/2026-07")
    ap.add_argument("--data", type=Path, default=Path("data/synthetic"))
    ap.add_argument("--register", type=Path, default=Path("governance/approved_mappings.csv"))
    ap.add_argument("--mode", choices=["offline", "llm", "auto"], default="auto",
                    help="auto = llm when its API key is set (see llm_review.py), else offline; always offline in strict mode")
    ap.add_argument("--split-texts", action="store_true",
                    help="leave descriptions and vendor names out of REVIEW.md; REVIEW_WITH_TEXTS.md has them")
    args = ap.parse_args(argv)
    strict.refuse_assistant(args.data, args.pack)
    mode = "offline" if args.mode == "auto" and strict.on(args.data, args.pack) else args.mode
    if mode == "auto":
        try:
            from .llm_review import has_key
            mode = "llm" if has_key() else "offline"
        except ImportError:  # the Claude skill ships without the LLM mode
            mode = "offline"
    print(json.dumps(review(args.pack, args.data, mode, args.register, split_texts=args.split_texts)))


if __name__ == "__main__":
    main()
