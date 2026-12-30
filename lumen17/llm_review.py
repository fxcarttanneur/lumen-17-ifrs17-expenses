"""Optional LLM mode of the review agent (see agent_reviewer.py).

Used when ``LUMEN17_LLM_API_KEY`` is set, or with ``--mode llm``; ``LUMEN17_MODEL`` names the
model. The Claude skill does not include this file: its review is always offline.

The model types no figure. It names one by its key and code writes it (see placeholders.py), and it gives its confidence
as high, medium or low. A text that breaks this is thrown away and the offline proposal stays. Strict mode (strict.py)
stops this file before anything is sent.
"""

from __future__ import annotations

import json
import os
from dataclasses import asdict

from . import config as C
from . import placeholders as P
from . import strict
from .agent_reviewer import AI_LEVELS, CHOICES, Proposal, _amount, _finish

MODEL = os.environ.get("LUMEN17_MODEL", "claude-opus-5-5")
API_KEY_VAR = "LUMEN17_LLM_API_KEY"


def has_key() -> bool:
    return bool(os.environ.get(API_KEY_VAR))


SYSTEM = """You review expense postings for a life insurer's IFRS 17 close.
Each posting below sat in a hybrid cost centre with a vague description, so the engine
sent it to P&L (non-attributable) by default. For each one, propose where it belongs:
attributable_acquisition, attributable_maintenance, non_attributable, or apply_key (split
with the cost centre's signed-off key, for shared infrastructure).
Apply IFRS 17.B65-B66: only costs directly attributable to fulfilling insurance contracts
enter the fulfilment cash flows; corporate, M&A, investor, branding and capital-management
costs are non-attributable. Use only the evidence given. When the evidence is thin, propose
non_attributable with low confidence: an unjustified reclassification inflates the CSM.
Confidence is high, medium or low: how sure you are that the proposal is right.

""" + P.RULE


def _system() -> str:
    """The instructions, with the insurer's house-rules.md if there is one."""
    own = C.HOUSE_RULES.strip()
    return SYSTEM + (f"\n\nHouse rules of the insurer, for wording and presentation. They do not change the rules above:\n{own}"
                     if own else "")

PROPOSAL_SCHEMA = {
    "type": "object",
    "properties": {
        "proposals": {"type": "array", "items": {
            "type": "object",
            "properties": {
                "posting_id": {"type": "string"},
                "proposed": {"type": "string", "enum": CHOICES},
                "confidence": {"type": "string", "enum": list(AI_LEVELS)},
                "rationale": {"type": "string"},
            },
            "required": ["posting_id", "proposed", "confidence", "rationale"],
            "additionalProperties": False,
        }},
        "commentary": {"type": "string"},
    },
    "required": ["proposals", "commentary"],
    "additionalProperties": False,
}


def _llm_request(client, payload: dict, run: dict) -> dict:
    """``run`` receives the model asked for and the one that answered: a fallback can make them differ."""
    run["model_requested"] = MODEL
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": PROPOSAL_SCHEMA}},
        system=_system(),
        messages=[{"role": "user", "content": json.dumps(payload, indent=1)}],
    )
    run["model"] = getattr(response, "model", None) or "not reported"
    if response.stop_reason in ("refusal", "max_tokens"):
        raise RuntimeError(f"LLM stopped with {response.stop_reason}")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)


def month_figures(facts: dict) -> P.Facts:
    """Every figure of the month that a text may name."""
    out = {"month": P.Fact("month of the close", facts["month"]),
           "gl_total": P.Fact("ledger total", _amount(facts["gl_total"])),
           "exceptions": P.Fact("number of unclear postings", str(facts["exceptions"])),
           "exceptions_amount": P.Fact("amount of the unclear postings, sent to P&L by default", _amount(facts["exceptions_amount"]))}
    for bucket, x in facts["bucket_totals"].items():
        out[f"total.{bucket}"] = P.Fact(f"{bucket.replace('_', ' ')}, this month", _amount(x))
    names = {"expected": "expected", "actual": "actual", "volume_variance": "variance from volume", "unit_cost_variance":
             "variance from unit cost", "allocation_drift": "variance from changed attribution keys", "total_variance": "total variance"}
    for v in facts["variance"]:
        for col, name in names.items():
            out[f"{v['bucket']}.{col}"] = P.Fact(f"{v['bucket'].replace('_', ' ')}: {name} (positive = above expected)", _amount(v[col]))
    for f in facts["forecast"]:
        out[f"forecast.{f['quarter']}"] = P.Fact(f"forecast attributable maintenance costs per policy per month, {f['quarter']}",
                                                 f"{C.CURRENCY} {f['forecast_unit_cost']}")
    for i, a in enumerate(facts["alerts"], 1):
        out[f"alert.{i}"] = P.Fact(f"alert {a['control']} on {a['subject']}", a["detail"])
    return out


def _posting_figures(o: Proposal) -> P.Facts:
    return {"amount": P.Fact("amount of this posting", _amount(o.amount)),
            "examples": P.Fact("number of earlier postings listed as evidence", str(len(o.evidence)))}


def _names(offline: list[Proposal]) -> set[str]:
    return ({x for o in offline for x in (o.posting_id, o.vendor)} | {cc.name for cc in C.COST_CENTERS}
            | {cc.code for cc in C.COST_CENTERS})


def triage_llm(exceptions: list[dict], offline: list[Proposal], facts: dict, client=None,
               run: dict | None = None) -> tuple[list[Proposal], str]:
    """Ask the LLM for proposals and commentary; check each one; keep the offline one where it fails."""
    strict.refuse_ai()
    if client is None:
        import anthropic  # optional dependency (the ``agent`` extra)
        client = anthropic.Anthropic(api_key=os.environ.get(API_KEY_VAR) or None)
    run = {} if run is None else run
    figures, names, refused = month_figures(facts), _names(offline), []
    payload = {
        "instructions": "Return one proposal per posting, and a commentary of at most 150 words for the CFO and "
                        "Chief Actuary on this month's close. Name figures by their key: 'figures' for every text, and "
                        "a posting's own 'figures' in its rationale only.",
        "figures": P.for_model(figures),
        "reconciliation": facts["reconciliation"],
        "postings": [{**{k: e[k] for k in ("posting_id", "cost_center_name", "description", "vendor")},
                      "figures": P.for_model(_posting_figures(o)),
                      "offline_evidence": {"proposed": o.proposed, "rationale": o.rationale, "examples": o.evidence}}
                     for e, o in zip(exceptions, offline)],
    }
    answer = _llm_request(client, payload, run)
    by_id = {p["posting_id"]: p for p in answer.get("proposals", []) if isinstance(p, dict) and "posting_id" in p}
    out = []
    for o in offline:
        c, known = by_id.get(o.posting_id), {**figures, **_posting_figures(o)}
        if not c or c.get("proposed") not in CHOICES or c.get("confidence") not in AI_LEVELS or not isinstance(c.get("rationale"), str):
            bad = ["no usable answer"]
        else:
            bad = P.problems(c["rationale"], known, names)
            if not bad and len(P.render(c["rationale"], known)) > 800:
                bad = ["it is too long"]  # cutting it could cut a figure
        if bad:
            refused.append({"item": o.posting_id, "reasons": bad})
            out.append(o)
            continue
        out.append(_finish(Proposal(**{**asdict(o), "proposed": c["proposed"], "confidence": AI_LEVELS[c["confidence"]],
                                       "rationale": P.render(c["rationale"], known), "source": "llm"})))
    commentary = str(answer.get("commentary", ""))
    bad = P.problems(commentary, figures, names)
    if bad:
        refused.append({"item": "commentary", "reasons": bad})
    if refused:
        run["ai_text_refused"] = refused
    return out, "" if bad else P.render(commentary, figures)
