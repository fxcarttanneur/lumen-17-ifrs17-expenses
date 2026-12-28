"""Optional LLM mode of the review agent (see agent_reviewer.py).

Used when ``LUMEN17_LLM_API_KEY`` is set, or with ``--mode llm``; ``LUMEN17_MODEL`` names the
model. The Claude skill does not include this file: its review is always offline.
"""

from __future__ import annotations

import json
import os
import re
from dataclasses import asdict
from decimal import Decimal

from . import config as C
from .agent_reviewer import CHOICES, Proposal, _finish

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
Confidence is your probability that the proposal is right."""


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
                "confidence": {"type": "number"},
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


def triage_llm(exceptions: list[dict], offline: list[Proposal], facts: dict, client=None,
               run: dict | None = None) -> tuple[list[Proposal], str]:
    """Ask the LLM for proposals and commentary; validate; fall back per item to offline."""
    if client is None:
        import anthropic  # optional dependency (the ``agent`` extra)
        client = anthropic.Anthropic(api_key=os.environ.get(API_KEY_VAR) or None)
    payload = {
        "instructions": "Return one proposal per posting, and a commentary of at most 150 words for the CFO and "
                        "Chief Actuary on this month's close. Quote figures exactly as written in 'facts'.",
        "facts": facts,
        "postings": [{**{k: e[k] for k in ("posting_id", "cost_center_name", "amount", "description", "vendor")},
                      "offline_evidence": {"proposed": o.proposed, "confidence": o.confidence,
                                           "rationale": o.rationale, "examples": o.evidence}}
                     for e, o in zip(exceptions, offline)],
    }
    answer = _llm_request(client, payload, {} if run is None else run)
    by_id = {p["posting_id"]: p for p in answer.get("proposals", []) if isinstance(p, dict)}
    out = []
    for o in offline:
        c = by_id.get(o.posting_id)
        if not c or c.get("proposed") not in CHOICES or not isinstance(c.get("confidence"), (int, float)) \
                or not 0 <= c["confidence"] <= 1:
            out.append(o)  # malformed or missing: keep the offline proposal
            continue
        out.append(_finish(Proposal(**{**asdict(o), "proposed": c["proposed"], "confidence": round(float(c["confidence"]), 2),
                                       "rationale": str(c["rationale"])[:800], "source": "llm"})))
    commentary = str(answer.get("commentary", ""))
    return out, commentary if figures_are_grounded(commentary, facts) else ""


_NUMBER = re.compile(r"(?<![\w.])\d[\d,']*(?:\.\d+)?")


def _numbers(text: str) -> set[Decimal]:
    out = set()
    for token in _NUMBER.findall(text):
        try:
            out.add(Decimal(token.replace(",", "").replace("'", "")))
        except Exception:
            pass
    return out


def figures_are_grounded(text: str, facts: dict) -> bool:
    """True if every figure in ``text`` with 4 or more digits equals a number in the facts.

    Numbers are compared as whole values (``2345`` does not match ``12345.67``); amounts may be
    rounded to whole francs. Shorter figures (percentages, "3.2m") are not checked.
    """
    known = _numbers(json.dumps(facts))
    known |= {k.quantize(Decimal("1")) for k in known}
    for value in _numbers(text):
        if len(str(abs(value)).replace(".", "").lstrip("0")) >= 4 and value not in known:
            return False
    return True
