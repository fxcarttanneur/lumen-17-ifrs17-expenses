"""Set-up of the expense close, and the synthetic life insurer used as the example.

``configure`` replaces the example with the insurer's own set-up: the cost centres of
``cost_centers.csv`` and the settings of ``policy.json``. Every run does this when it reads its
inputs, so read these names as ``config.NAME`` at the time of use. Fixed for everyone are the
three IFRS 17 buckets and the three-tier logic. Monthly inputs live in the other data files.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from enum import Enum
from pathlib import Path
import re
from typing import Any

from . import setup_file as F
from .insurer_text import mark

CURRENCY = "CHF"
CENT = Decimal("0.01")
ONE = Decimal("1.00")


class Bucket(str, Enum):
    """IFRS 17 destination of an expense (IFRS 17.B65-B66)."""

    ATTR_ACQ = "attributable_acquisition"   # insurance acquisition cash flows -> FCF / CSM
    ATTR_MAINT = "attributable_maintenance"  # policy administration & maintenance -> FCF / CSM
    NON_ATTR = "non_attributable"            # B66(d): expensed in P&L as incurred


class Tier(str, Enum):
    PURE_ATTRIBUTABLE = "T1"
    PURE_NON_ATTRIBUTABLE = "T2"
    HYBRID = "T3"


class Role(str, Enum):
    SUPPORT = "support"          # cascaded out in Stage 1 (step-down)
    OPERATIONAL = "operational"  # receives Stage 1 costs; split in Stage 2


@dataclass(frozen=True)
class CostCenter:
    code: str
    name: str
    tier: Tier
    role: Role
    gl_account: str
    monthly_base: int = 0        # example only: planned monthly run-rate, whole CHF
    fte: int = 0                 # example only: Stage 1 driver for HR
    sqm: int = 0                 # example only: Stage 1 driver for Facilities
    default_bucket: Bucket | None = None  # fixed bucket for T1 / T2


COST_CENTERS: tuple[CostCenter, ...] = (
    # Tier 1 - pure attributable
    CostCenter("UW", "Underwriting", Tier.PURE_ATTRIBUTABLE, Role.OPERATIONAL, "6100", 420_000, 38, 760, Bucket.ATTR_ACQ),
    CostCenter("ACQCOM", "Acquisition Commissions", Tier.PURE_ATTRIBUTABLE, Role.OPERATIONAL, "6500", 1_850_000, 0, 0, Bucket.ATTR_ACQ),
    CostCenter("CLM", "Claims", Tier.PURE_ATTRIBUTABLE, Role.OPERATIONAL, "6100", 610_000, 55, 1_100, Bucket.ATTR_MAINT),
    CostCenter("POLADM", "Policy Administration", Tier.PURE_ATTRIBUTABLE, Role.OPERATIONAL, "6100", 380_000, 42, 840, Bucket.ATTR_MAINT),
    # Tier 2 - pure non-attributable
    CostCenter("MNA", "M&A and Group Strategy", Tier.PURE_NON_ATTRIBUTABLE, Role.OPERATIONAL, "6400", 150_000, 6, 120, Bucket.NON_ATTR),
    CostCenter("IR", "Investor Relations", Tier.PURE_NON_ATTRIBUTABLE, Role.OPERATIONAL, "6400", 90_000, 4, 80, Bucket.NON_ATTR),
    CostCenter("BRAND", "Group Branding", Tier.PURE_NON_ATTRIBUTABLE, Role.OPERATIONAL, "6700", 210_000, 7, 140, Bucket.NON_ATTR),
    # Tier 3 - hybrid, operational (split by attribution keys in Stage 2)
    CostCenter("ITC", "IT Cloud Infrastructure", Tier.HYBRID, Role.OPERATIONAL, "6200", 720_000, 24, 480),
    CostCenter("ACT", "Actuarial & Risk", Tier.HYBRID, Role.OPERATIONAL, "6100", 540_000, 31, 620),
    CostCenter("LEG", "Legal & Compliance", Tier.HYBRID, Role.OPERATIONAL, "6400", 260_000, 12, 240),
    # Tier 3 - hybrid, support (cascaded in Stage 1)
    CostCenter("FAC", "Facilities", Tier.HYBRID, Role.SUPPORT, "6300", 480_000, 9, 180),
    CostCenter("HR", "Human Resources", Tier.HYBRID, Role.SUPPORT, "6100", 310_000, 14, 280),
)

CC_BY_CODE = {cc.code: cc for cc in COST_CENTERS}

# Step-down order: Facilities is cascaded first (it also serves HR), then HR.
SUPPORT_ORDER: tuple[str, ...] = ("FAC", "HR")
SUPPORT_DRIVER_BASIS = {"FAC": "sqm", "HR": "fte"}

HYBRID_OPERATIONAL = tuple(cc.code for cc in COST_CENTERS if cc.tier is Tier.HYBRID and cc.role is Role.OPERATIONAL)

# Portfolio structure
PRODUCTS = ("TERM", "ENDOW")
PRODUCT_NAMES = {"TERM": "Term Life", "ENDOW": "Endowment"}
PROFITABILITY_GROUPS = ("ONEROUS", "REMAINING")
FIRST_COHORT = 2019

# Governance thresholds (used by schemas.py and controls)
DRIVER_STALENESS_DAYS = 180
DRIFT_THRESHOLD_QOQ = Decimal("0.03")  # +3 percentage points of attributable share

# Descriptions treated as "vague": the conservative default rule sends these to P&L.
VAGUE_DESCRIPTIONS = frozenset({"", "misc", "miscellaneous", "adjustment", "various", "sundry", "tbd", "n/a", "other"})

# Words that open a credit note or a bare invoice number: they say nothing about the purpose.
CREDIT_NOTE_WORDS: tuple[str, ...] = ("credit note",)
INVOICE_WORDS: tuple[str, ...] = ("invoice",)
EXPENSE_INFLATION = Decimal("0.02")   # yearly, for the unit-cost forecast

# --------------------------------------------------------------------------- #
# Set-up of the insurer
# --------------------------------------------------------------------------- #
ENTITY = "Synthetic life insurer"
# Review agent: vendors that say nothing, the insurer's own rules, and whether the standard ones follow.
DEFAULT_UNINFORMATIVE_VENDORS = ("various", "unknown vendor", "internal")
UNINFORMATIVE_VENDORS = frozenset({"", *DEFAULT_UNINFORMATIVE_VENDORS})
MIN_CONFIDENCE = 0.70
OWN_RULES: tuple[tuple[tuple[str, ...], str, str], ...] = ()   # words, decision, reason
STANDARD_RULES = True
HOLIDAYS: frozenset[date] = frozenset()
HOUSE_RULES = ""                      # house-rules.md, for the LLM mode of the review
DECISIONS = (*(b.value for b in Bucket), "apply_key")

DEMO_COST_CENTERS = COST_CENTERS
DEMO_POLICY: dict[str, Any] = {
    "entity": ENTITY, "currency": CURRENCY, "support_order": list(SUPPORT_ORDER), "products": dict(PRODUCT_NAMES),
    "profitability_groups": list(PROFITABILITY_GROUPS), "key_max_age_days": DRIVER_STALENESS_DAYS,
    "key_drift_limit": float(DRIFT_THRESHOLD_QOQ), "expense_inflation": float(EXPENSE_INFLATION),
    "unclear_postings": {"descriptions": sorted(VAGUE_DESCRIPTIONS - {""}), "credit_note_words": list(CREDIT_NOTE_WORDS),
                         "invoice_words": list(INVOICE_WORDS)},
}
_CODE = re.compile(r"[\w.-]+")


def _day(x: Any) -> bool:
    try:
        return isinstance(x, str) and bool(date.fromisoformat(x))
    except ValueError:
        return False


def policy_problems(policy: dict) -> list[str]:
    """Everything that is wrong with ``policy.json``, in the words of the person who wrote it."""
    codes: F.Rule = (lambda x: F.TEXTS[0](x) and all(_CODE.fullmatch(v) for v in x),
                     "a list of codes (letters, digits, underscores, points, hyphens), each once")
    named: F.Rule = (lambda x: F.NAMES[0](x) and bool(F.clean(x)) and all(_CODE.fullmatch(k) for k in F.clean(x)),
                     "codes with their names")
    group: F.Rule = (lambda x: isinstance(x, dict), "names with their values")
    days: F.Rule = (lambda x: isinstance(x, list) and all(_day(v) for v in x), "a list of dates such as 2027-01-01")
    rate: F.Rule = (lambda x: F.number(x) and -1 < x < 1, "a rate such as 0.02")
    age: F.Rule = (lambda x: isinstance(x, int) and not isinstance(x, bool) and x > 0, "a whole number of days")
    rules: F.Rule = (lambda x: isinstance(x, list), "a list of rules")
    bad = F.check(policy, {"entity": F.TEXT, "currency": F.CURRENCY, "support_order": codes, "products": named,
                           "profitability_groups": codes, "key_max_age_days": age, "key_drift_limit": F.SHARE,
                           "expense_inflation": rate, "unclear_postings": group},
                  {"review": group, "holidays": days, "no_ai": F.FLAG})
    if bad:
        return bad
    if not policy["profitability_groups"]:
        bad.append("profitability_groups: name at least one")
    bad += F.check(policy["unclear_postings"],
                   {"descriptions": F.TEXTS, "credit_note_words": F.TEXTS, "invoice_words": F.TEXTS}, where="unclear_postings")
    review = policy.get("review", {})
    found = F.check(review, {}, {"rules": rules, "standard_rules": F.FLAG, "uninformative_vendors": F.TEXTS,
                                 "min_confidence": F.SHARE}, where="review")
    bad += found
    for i, r in enumerate([] if found else review.get("rules", []), 1):
        at = f"review rule {i}"
        wrong = F.check(r, {"words": F.TEXTS, "decision": F.one_of(*DECISIONS), "reason": F.TEXT}, where=at)
        bad += wrong or ([] if r["words"] else [f"{at}: words is empty"])
    return bad


def cost_center_problems(rows: list[dict], policy: dict) -> list[str]:
    """``rows`` of ``cost_centers.csv``: a code, a name, a role and, where the whole cost goes to one bucket, that bucket."""
    bad, codes, support = [], [], []
    for i, r in enumerate(rows, 2):
        at, code = f"cost_centers.csv line {i}: ", r["cost_center"]
        codes.append(code)
        if not _CODE.fullmatch(code):
            bad.append(f"{at}{code!r} is not a code (letters, digits, underscores, points, hyphens)")
        if not r["name"].strip():
            bad.append(f"{at}name is empty")
        if r["role"] not in {x.value for x in Role}:
            bad.append(f"{at}role {r['role']!r} is not one of {', '.join(x.value for x in Role)}")
        if r["default_bucket"] not in {"", *(b.value for b in Bucket)}:
            bad.append(f"{at}default_bucket {r['default_bucket']!r} is not empty or one of {', '.join(b.value for b in Bucket)}")
        if r["role"] == Role.SUPPORT.value:
            support.append(code)
            if r["default_bucket"]:
                bad.append(f"{at}a support centre is passed on to the others, so it has no default_bucket")
    if not rows:
        bad.append("cost_centers.csv has no rows")
    bad += [f"cost_centers.csv: {c} is there more than once" for c in sorted({c for c in codes if codes.count(c) > 1})]
    if sorted(support) != sorted(policy["support_order"]):
        bad.append(f"support_order in policy.json has to list the support centres of cost_centers.csv: {', '.join(support) or 'none'}")
    return bad


def configure(policy: dict, cost_centers: list[dict] | tuple[CostCenter, ...], house_rules: str = "") -> None:
    """Make this the insurer of the run. Raises ``SetupError`` and changes nothing on a problem."""
    global ENTITY, CURRENCY, COST_CENTERS, CC_BY_CODE, SUPPORT_ORDER, HYBRID_OPERATIONAL, PRODUCTS, PRODUCT_NAMES, HOUSE_RULES
    global PROFITABILITY_GROUPS, DRIVER_STALENESS_DAYS, DRIFT_THRESHOLD_QOQ, EXPENSE_INFLATION, VAGUE_DESCRIPTIONS, HOLIDAYS
    global CREDIT_NOTE_WORDS, INVOICE_WORDS, UNINFORMATIVE_VENDORS, MIN_CONFIDENCE, OWN_RULES, STANDARD_RULES
    bad = policy_problems(policy)
    if isinstance(cost_centers, list) and not bad:
        bad = cost_center_problems(cost_centers, policy)
    if bad:
        raise F.SetupError(bad)
    if isinstance(cost_centers, list):
        cost_centers = tuple(_cost_center(r) for r in cost_centers)
    COST_CENTERS, CC_BY_CODE = cost_centers, {cc.code: cc for cc in cost_centers}
    HYBRID_OPERATIONAL = tuple(cc.code for cc in COST_CENTERS if cc.tier is Tier.HYBRID and cc.role is Role.OPERATIONAL)
    ENTITY, CURRENCY, SUPPORT_ORDER = policy["entity"], policy["currency"], tuple(policy["support_order"])
    PRODUCT_NAMES = F.clean(policy["products"])
    PRODUCTS, PROFITABILITY_GROUPS = tuple(PRODUCT_NAMES), tuple(policy["profitability_groups"])
    DRIVER_STALENESS_DAYS = policy["key_max_age_days"]
    DRIFT_THRESHOLD_QOQ, EXPENSE_INFLATION = (Decimal(str(policy[k])) for k in ("key_drift_limit", "expense_inflation"))
    unclear = {k: tuple(x.strip().lower() for x in v) for k, v in F.clean(policy["unclear_postings"]).items()}
    VAGUE_DESCRIPTIONS = frozenset({"", *unclear["descriptions"]})
    CREDIT_NOTE_WORDS, INVOICE_WORDS = unclear["credit_note_words"], unclear["invoice_words"]
    review = policy.get("review", {})
    UNINFORMATIVE_VENDORS = frozenset({"", *(v.strip().lower() for v in review.get("uninformative_vendors",
                                                                                 DEFAULT_UNINFORMATIVE_VENDORS))})
    MIN_CONFIDENCE, STANDARD_RULES = review.get("min_confidence", 0.70), review.get("standard_rules", True)
    OWN_RULES = tuple((tuple(w.lower() for w in r["words"]), r["decision"], mark(r["reason"])) for r in review.get("rules", []))
    HOLIDAYS = frozenset(date.fromisoformat(d) for d in policy.get("holidays", []))
    HOUSE_RULES = house_rules


def _cost_center(row: dict) -> CostCenter:
    bucket = Bucket(row["default_bucket"]) if row["default_bucket"] else None
    tier = (Tier.HYBRID if bucket is None else Tier.PURE_NON_ATTRIBUTABLE if bucket is Bucket.NON_ATTR
            else Tier.PURE_ATTRIBUTABLE)
    return CostCenter(row["cost_center"], row["name"], tier, Role(row["role"]), row.get("gl_account", ""), default_bucket=bucket)


def configure_from(folder: Path | str) -> None:
    """Read ``policy.json``, ``cost_centers.csv`` and, if there is one, ``house-rules.md`` from the data folder."""
    folder = Path(folder)
    policy, path, own = F.read(folder), folder / "cost_centers.csv", folder / "house-rules.md"
    if not path.is_file():
        raise F.SetupError([f"{path} is missing"])
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = [{k: v or "" for k, v in r.items() if k} for r in reader]
        gap = [c for c in ("cost_center", "name", "role", "default_bucket") if c not in (reader.fieldnames or [])]
    if gap:
        raise F.SetupError([f"cost_centers.csv has no column {c}" for c in gap])
    configure(policy, rows, own.read_text(encoding="utf-8") if own.is_file() else "")


def use_demo() -> None:
    """Back to the example."""
    configure(DEMO_POLICY, DEMO_COST_CENTERS)


use_demo()
