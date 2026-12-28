"""Evidence pack: what an insurer needs to list, test and review this module as part of its own AI governance.

    python -m lumen17.evidence --pack output/2026-07 [--tests junit.xml] [--out evidence/NAME]

It writes two files:

* ``evidence_pack.md``         purpose, limits, controls of this close, tests, AI model, approval and file fingerprints
* ``ai_inventory_entry.json``  a draft entry for the insurer's AI inventory; what only the insurer can say is left empty

Everything about the close is read from its files, and everything about the module from ``evidence_facts.py``. What is not
there is reported as missing and never filled in. ``--tests`` takes the result of ``python -m pytest --junitxml junit.xml``.
The pack supports a review and does not replace one. It is not a certificate and no authority has approved it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import __version__, strict
from .evidence_facts import FACTS

PACK_FILE, INVENTORY_FILE = "evidence_pack.md", "ai_inventory_entry.json"
MANIFESTS = ("run_manifest.json", "audit_pack.json")
GUIDANCE = "FINMA Guidance 08/2024"
FOR_THE_INSURER = ("owner", "definition_of_ai_applied", "risk_class_and_reason", "personal_data_assessment", "ai_provider_and_contract",
                   "reason_for_the_choice_of_model", "outsourcing_assessment", "tests_on_own_data", "independent_reviewer",
                   "date_of_independent_review", "next_review_due")


class EvidenceError(Exception):
    pass


def _json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as e:
        raise EvidenceError(f"cannot read {path}: {e}") from e


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --------------------------------------------------------------------------- #
# What the files of the close say
# --------------------------------------------------------------------------- #
def read_controls(pack: Path, manifest: dict) -> list[dict[str, str]]:
    rows = _json(pack / "controls.json") or manifest.get("controls") or []
    out = []
    for c in rows:
        result = next((c[k] for k in ("status", "result", "passed") if k in c), "not stated")
        if isinstance(result, bool):
            result = "pass" if result else "fail"
        name = next((c[k] for k in ("title", "name", "subject", "stage") if c.get(k)), "")
        ident = next((c[k] for k in ("control_id", "id", "control") if c.get(k)), "")
        if "id" in c and "control" in c:
            name = c["control"]
        out.append({"id": str(ident), "name": str(name), "result": str(result).lower()})
    count = Counter(tuple(c.values()) for c in out)  # a control that runs once per period and line is one row
    return [{"id": i, "name": n, "result": r + (f" ({k} checks)" if k > 1 else "")} for (i, n, r), k in count.items()]


def read_ai(pack: Path, governance: Path | None) -> dict[str, Any]:
    """How the texts were written, as recorded at the time. ``used`` is None when nothing was recorded."""
    if not FACTS["ai"]:
        return {"used": False, "record": "this module contains no AI"}
    run = _json(pack / "review" / "agent_run.json")
    if run:
        mode = str(run.get("mode", "not recorded"))
        if not mode.startswith("llm") and run.get("model_requested"):
            mode += ". A model was asked and none of its text was used, but data may have been sent"
        return {"used": mode.startswith("llm"), "record": mode,
                **{k: run[k] for k in ("model", "model_requested", "ai_text_refused") if k in run}}
    found = []
    for path in sorted(governance.glob("cfo_commentary_*.json")) if governance and governance.is_dir() else []:
        d = _json(path)
        if isinstance(d, dict) and ("source" in d or "engine" in d):
            how = str(d.get("source") or d["engine"])
            found.append({"used": not how.startswith("offline"), "record": how,
                          **{k: d[k] for k in ("model", "model_requested") if d.get(k)}})
    if found:  # several years: one text by an AI is enough to say that an AI was used
        return next((f for f in found if f["used"]), found[-1])
    return {"used": None, "record": "no record found: the review step has not run, or its folder was not given"}


def read_approval(pack: Path, governance: Path | None) -> dict[str, Any] | None:
    found = [p for p in (pack / "final" / "lock_manifest.json", pack / "final" / "approval.json") if p.is_file()]
    if governance:
        found += sorted((governance / "approvals").glob("*.json"))
    if not found:
        return None
    d = _json(found[-1])
    return {"approved_by": d.get("approved_by", "not recorded"), "at": d.get("approved_at") or d.get("locked_at") or "not recorded",
            "file": found[-1].name}


def read_tests(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as e:
        raise EvidenceError(f"cannot read the test results {path}: {e}") from e
    suites = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
    if not suites:
        raise EvidenceError(f"{path} holds no test results in JUnit format")
    n = {k: sum(int(s.get(k, 0)) for s in suites) for k in ("tests", "failures", "errors", "skipped")}
    failed = [f"{c.get('classname')}.{c.get('name')}" for s in suites for c in s.findall("testcase")
              if c.find("failure") is not None or c.find("error") is not None]
    return {**n, "passed": n["tests"] - n["failures"] - n["errors"] - n["skipped"], "failed_tests": failed,
            "run_at": suites[0].get("timestamp", "not stated"), "sha256": _sha256(path)}


def changed_files(pack: Path, manifest: dict) -> list[str]:
    outputs = manifest.get("outputs") or manifest.get("output_sha256") or {}
    return sorted(f for f, h in outputs.items() if not (pack / f).is_file() or _sha256(pack / f) != h)


def collect(pack: Path, governance: Path | None = None, tests: Path | None = None) -> dict[str, Any]:
    manifest = next((m for m in (_json(pack / n) for n in MANIFESTS) if m), None)
    if not isinstance(manifest, dict):
        raise EvidenceError(f"{pack} is not a closed folder: it has none of {', '.join(MANIFESTS)}")
    files = {p.relative_to(pack).as_posix(): p for p in pack.rglob("*") if p.is_file()}
    if governance and governance.is_dir():
        files |= {f"{governance.name}/{p.relative_to(governance).as_posix()}": p for p in governance.rglob("*") if p.is_file()}
    periods = manifest.get("reporting_periods")
    return {
        "module": FACTS["name"],
        "engine_version": str(manifest.get("engine_version") or manifest.get("version") or manifest.get("generated_by")
                              or f"not recorded (installed now: {__version__})"),
        "period": manifest.get("month") or manifest.get("quarter") or (f"{periods[0]} to {periods[-1]}" if periods else pack.name),
        "status": manifest.get("status", "not stated"),
        "run_at": manifest.get("run_at", "not recorded"),
        "strict_mode": strict.in_files(pack),
        "controls": read_controls(pack, manifest),
        "changed_after_the_run": changed_files(pack, manifest),
        "hashes_recorded": bool(manifest.get("outputs") or manifest.get("output_sha256")),
        "ai": read_ai(pack, governance),
        "approval": read_approval(pack, governance),
        "tests": read_tests(tests),
        "files": {n: _sha256(p) for n, p in sorted(files.items())},
        "written_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


# --------------------------------------------------------------------------- #
# The two documents
# --------------------------------------------------------------------------- #
def inventory_entry(e: dict[str, Any]) -> dict[str, Any]:
    ai = e["ai"]
    return {
        "note": f"Draft for the insurer's AI inventory ({GUIDANCE}, section 2.2), written by code. The empty fields are for the "
                "insurer. A module without AI is listed as well, because the insurer decides how broadly it defines AI.",
        "application": e["module"], "version": e["engine_version"], "purpose": FACTS["purpose"], "users": FACTS["users"],
        "contains_ai": bool(FACTS["ai"]), "ai_is_optional": bool(FACTS["ai"]) or None,
        "ai_functions": FACTS["ai"], "assistant_skill_exists": FACTS["skill"],
        "strict_mode_in_this_close": e["strict_mode"],
        "ai_used_in_this_close": ai["used"], "ai_record_of_this_close": {k: v for k, v in ai.items() if k != "used"},
        "calculates_figures_with_ai": False, "human_decision": FACTS["decision"], "limits": FACTS["limits"],
        "to_be_completed_by_the_insurer": dict.fromkeys(FOR_THE_INSURER, ""),
    }


def _bullets(rows: list[str]) -> list[str]:
    return [f"- {r}" for r in rows]


def render(e: dict[str, Any]) -> str:
    ai, tests, approval = e["ai"], e["tests"], e["approval"]
    ran = {True: "yes", False: "no", None: "not known"}[ai["used"]]
    lines = [
        f"# Evidence pack: {e['module']}, {e['period']}", "",
        f"Written by code on {e['written_at']} from the files of the close. It supports the insurer's own assessment against "
        f"{GUIDANCE}. It is not a certificate. No independent party has reviewed this module, unless the insurer adds such a "
        "review.", "",
        "## 1. Purpose and use", "", FACTS["purpose"], "", f"**Users:** {FACTS['users']}", "",
        f"**Decision by a person:** {FACTS['decision']}", "",
        "## 2. AI in this module", ""]
    if FACTS["ai"]:
        for f in FACTS["ai"]:
            lines += [f"- **{f['function']}** Runs only {f['on_when']}. Sent to the AI provider: {f['data_sent']}. "
                      f"Safeguard: {f['safeguard']}"]
        lines += ["", "Code calculates every figure. The AI writes text, and code puts the figures into it."]
    else:
        lines.append("The engine contains no AI. Code calculates every figure and fills fixed text templates.")
    if FACTS["skill"]:
        lines += ["", "The module can also be used through an AI assistant. The assistant then reads results, they go to its provider, "
                      "and nothing checks what it says in a chat."]
    lines += ["", "| This close | |", "|---|---|", f"| AI used | {ran} |", f"| Recorded as | {ai['record']} |"]
    if ai["used"]:
        lines += [f"| Model that answered | {ai.get('model', 'see the line above')} |",
                  f"| Model asked for | {ai.get('model_requested', 'see above, or not recorded')} |"]
    if ai.get("ai_text_refused"):
        lines.append(f"| AI texts refused by the check | {len(ai['ai_text_refused'])}, listed in `review/agent_run.json` |")
    lines += [f"| Strict mode (no AI at all) | {'on' if e['strict_mode'] else 'not recorded as on'} |", "",
              "## 3. Data and where it runs", "", FACTS["data"], "", "## 4. Limits", "", *_bullets(FACTS["limits"]), "",
              "## 5. Controls of this close", "",
              f"Version {e['engine_version']}. Run at {e['run_at']}. Status: **{str(e['status']).replace('_', ' ')}**.", ""]
    if e["controls"]:
        lines += ["| Control | What | Result |", "|---|---|---|"]
        lines += [f"| {c['id']} | {c['name']} | {c['result']} |" for c in e["controls"]]
    else:
        lines.append("No control results found.")
    if e["hashes_recorded"]:
        lines += ["", f"**Files changed after the run: {', '.join(e['changed_after_the_run'])}.**" if e["changed_after_the_run"]
                  else "Every output file still has the fingerprint that the run recorded."]
    lines += ["", "## 6. Tests", ""]
    if tests:
        lines += [f"{tests['tests']} automated tests: {tests['passed']} passed, {tests['failures'] + tests['errors']} failed, "
                  f"{tests['skipped']} skipped. Run at {tests['run_at']}. They use synthetic data.", "",
                  "The version of the code that was tested is not in the test file. Keep it with this pack."]
        lines += ["", "Failed:", "", *_bullets(tests["failed_tests"])] if tests["failed_tests"] else []
    else:
        lines.append("Not supplied. Run `python -m pytest --junitxml junit.xml` in the module's folder and add `--tests junit.xml`.")
    lines += ["", "## 7. Approval", ""]
    lines.append(f"{approval['approved_by']}, {approval['at']} (`{approval['file']}`). The name was typed in and does not prove "
                 "identity." if approval else "None recorded.")
    model = "the record in section 2" if FACTS["ai"] else "no AI in the engine"
    lines += ["", f"## 8. {GUIDANCE}, area by area", "", "| Area | Evidence here | Still needed from the insurer |", "|---|---|---|",
              "| Governance (2.1) | Section 1: what code, AI and people do | AI policy, named owners, contract with any AI provider |",
              f"| Inventory and risk classification (2.2) | `{INVENTORY_FILE}` | Risk class and the empty fields |",
              "| Data quality (2.3) | Controls in section 5, fingerprints in section 9 | Ownership and quality of the source extracts |",
              "| Tests and monitoring (2.4) | Section 6 | Tests on own data, thresholds, periodic monitoring |",
              f"| Documentation (2.5) | Sections 1 to 4, and {model} | Reason for the choice of an AI model, fallback plan |",
              "| Explainability (2.6) | Code that can be run again, results per control | Explanation of each AI proposal that it accepts |",
              "| Independent review (2.7) | Code and tests that a reviewer can run | The review itself |", "",
              "## 9. File fingerprints (SHA-256)", "", "| File | SHA-256 |", "|---|---|",
              *[f"| `{n}` | `{h}` |" for n, h in e["files"].items()], ""]
    return "\n".join(lines)


def write(pack: Path, out: Path, governance: Path | None = None, tests: Path | None = None) -> dict[str, Any]:
    if (out / INVENTORY_FILE).exists():
        raise EvidenceError(f"{out / INVENTORY_FILE} exists and may hold the insurer's own entries: use another --out folder")
    if out.resolve().is_relative_to(pack.resolve()):
        raise EvidenceError("--out has to be outside the closed folder, which stays as it is")
    e = collect(pack, governance, tests)
    out.mkdir(parents=True, exist_ok=True)
    (out / PACK_FILE).write_text(render(e), encoding="utf-8", newline="\n")
    (out / INVENTORY_FILE).write_text(json.dumps(inventory_entry(e), indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return e


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, required=True, help="folder of the close, e.g. " + FACTS["example"])
    ap.add_argument("--governance", type=Path, help="folder of the commentary and approvals, for modules that keep them apart")
    ap.add_argument("--tests", type=Path, help="test results in JUnit format")
    ap.add_argument("--out", type=Path, help="default: evidence/<name of the closed folder>")
    a = ap.parse_args(argv)
    strict.refuse_assistant(a.pack)
    out = a.out or Path("evidence") / a.pack.resolve().name
    try:
        write(a.pack, out, a.governance, a.tests)
    except EvidenceError as e:
        print(f"Nothing written. {e}", file=sys.stderr)
        return 1
    print(f"Wrote {out / PACK_FILE} and {out / INVENTORY_FILE}. Fill in the empty fields of the inventory entry.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
