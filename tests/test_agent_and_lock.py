import json
import shutil
from datetime import date
from decimal import Decimal
from types import SimpleNamespace

import pytest

from lumen17 import agent_reviewer as ag
from lumen17 import lock as lk
from lumen17.calendar_utils import nth_working_day, previous_month
from lumen17.pipeline import close_month

D = Decimal


@pytest.fixture
def pack(data_dir, tmp_path):
    close_month(data_dir, "2026-02", tmp_path)
    return tmp_path / "2026-02"


def run_offline(pack, data_dir, tmp_path):
    return ag.review(pack, data_dir, "offline", tmp_path / "register.csv")


# ---- keyword rules ---------------------------------------------------------- #
@pytest.mark.parametrize("text,expected", [
    ("M&A data room cloud workspace", "non_attributable"),
    ("SST capital optimisation study", "non_attributable"),
    ("Pricing actuary salaries", "attributable_acquisition"),
    ("Reserving model run - IFRS 17 FCF", "attributable_maintenance"),
    ("Policy admin system hosting", "attributable_maintenance"),
    ("Cloud storage", "apply_key"),
])
def test_rules(text, expected):
    assert ag.classify_text(text)[0] == expected


# ---- offline triage ---------------------------------------------------------- #
def test_review_writes_forms_and_keeps_everything_pending(pack, data_dir, tmp_path):
    res = run_offline(pack, data_dir, tmp_path)
    exc = json.loads((pack / "exceptions.json").read_text())
    dec = json.loads((pack / "review" / "decisions.json").read_text())
    assert res["n_proposals"] == len(exc) > 0
    assert set(dec["decisions"]) == {e["posting_id"] for e in exc}
    assert all(v["decision"] == "pending" for v in dec["decisions"].values())
    md = (pack / "review" / "REVIEW.md").read_text()
    assert "reconciliation **pass**" in md and "How to approve" in md


def test_unknown_vendor_keeps_pnl_default(data_dir):
    gl = __import__("pandas").read_csv(data_dir / "gl_trial_balance.csv", dtype=str, keep_default_na=False)
    exc = {"posting_id": "X", "month": "2026-05", "cost_center": "ITC", "amount": "10.00", "description": "Misc",
           "vendor": "Various", "default_bucket": "non_attributable"}
    p = ag.triage_offline(exc, gl, ag.load_register(data_dir / "none.csv"))
    assert p.proposed == "non_attributable" and p.recommend == "keep_default"


def test_register_match_wins(data_dir, tmp_path):
    import pandas as pd
    reg = pd.DataFrame([{"cost_center": "ITC", "vendor": "Azure", "description": "Sundry",
                         "decision": "attributable_maintenance", "approved_by": "Controller",
                         "approved_at": "2026-02-05", "month": "2026-01"}])
    gl = pd.read_csv(data_dir / "gl_trial_balance.csv", dtype=str, keep_default_na=False)
    exc = {"posting_id": "X", "month": "2026-05", "cost_center": "ITC", "amount": "10.00", "description": "Sundry",
           "vendor": "Azure", "default_bucket": "non_attributable"}
    p = ag.triage_offline({**exc, "description": "Azure hosting policy admin system"}, gl,
                          reg.assign(description="Azure hosting policy admin system"))
    assert (p.source, p.proposed, p.recommend) == ("register", "attributable_maintenance", "reclassify")


def test_register_precedent_on_vague_text_is_evidence_only(data_dir):
    import pandas as pd
    reg = pd.DataFrame([{"cost_center": "ITC", "vendor": "Azure", "description": "Sundry",
                         "decision": "attributable_maintenance", "approved_by": "Controller",
                         "approved_at": "2026-02-05", "month": "2026-01"}])
    gl = pd.read_csv(data_dir / "gl_trial_balance.csv", dtype=str, keep_default_na=False)
    exc = {"posting_id": "X", "month": "2026-05", "cost_center": "ITC", "amount": "10.00", "description": "Sundry",
           "vendor": "Azure", "default_bucket": "non_attributable"}
    p = ag.triage_offline(exc, gl, reg)
    assert p.source != "register"
    assert any(e.startswith("precedent:") for e in p.evidence)


# ---- LLM mode with a stub client (no network) -------------------------------- #
class StubClient:
    def __init__(self, payload):
        text = json.dumps(payload)
        msg = SimpleNamespace(stop_reason="end_turn", content=[SimpleNamespace(type="text", text=text)],
                              model="model-that-answered")
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: msg))


def _answer(exc, rationale="A platform cost, {{amount}} in all.", confidence="medium", commentary="The ledger holds {{gl_total}}."):
    return {"proposals": [{"posting_id": exc[0]["posting_id"], "proposed": "apply_key", "confidence": confidence,
                           "rationale": rationale}], "commentary": commentary}


def _llm(pack, data_dir, tmp_path, **kw):
    exc = json.loads((pack / "exceptions.json").read_text())
    ag.review(pack, data_dir, "llm", tmp_path / "r.csv", client=StubClient(_answer(exc, **kw)))
    first = json.loads((pack / "review" / "proposals.json").read_text())[0]
    run = json.loads((pack / "review" / "agent_run.json").read_text())
    return exc[0], first, run, (pack / "review" / "REVIEW.md").read_text()


def test_code_writes_the_figures_that_the_model_names(pack, data_dir, tmp_path):
    exc, first, run, md = _llm(pack, data_dir, tmp_path)
    assert (first["proposed"], first["source"], first["confidence"]) == ("apply_key", "llm", ag.AI_LEVELS["medium"])
    assert first["rationale"] == f"A platform cost, {ag._amount(exc['amount'])} in all."
    total = json.loads((pack / "run_manifest.json").read_text())["gl_total"]
    assert f"The ledger holds {ag._amount(total)}." in md and "{{" not in md
    others = {r["item"] for r in run["ai_text_refused"]}
    assert exc["posting_id"] not in others and "commentary" not in others  # postings without an answer are listed


@pytest.mark.parametrize("text", [
    "About 7% of the cost.", "It costs CHF 12.", "Seen 3 times before.", "Roughly twelve such invoices.",
    "Half of it is IT.", "Hosting. " * 100 + "{{amount}}", "Total {{invented.key}}.", "Amount {{amount}} and 5 more.",
])
def test_a_reason_with_a_figure_of_its_own_is_refused(pack, data_dir, tmp_path, text):
    exc, first, run, md = _llm(pack, data_dir, tmp_path, rationale=text)
    assert first["source"] != "llm" and text not in md
    assert any(r["item"] == exc["posting_id"] and r["reasons"] for r in run["ai_text_refused"])


@pytest.mark.parametrize("text", ["Costs rose by CHF 987,654.32.", "Costs rose by 4%.", "Costs doubled to {{nothing}}."])
def test_a_commentary_with_a_figure_of_its_own_is_refused(pack, data_dir, tmp_path, text):
    _, _, run, md = _llm(pack, data_dir, tmp_path, commentary=text)
    assert text not in md and "commentary" in {r["item"] for r in run["ai_text_refused"]}


@pytest.mark.parametrize("confidence", [0.8, "certain", None])
def test_the_model_gives_no_confidence_figure(pack, data_dir, tmp_path, confidence):
    assert _llm(pack, data_dir, tmp_path, confidence=confidence)[1]["source"] != "llm"


def test_references_to_the_standard_are_not_figures():
    from lumen17 import placeholders as P
    facts = {"x": P.Fact("a cost", "CHF -1,200.00")}
    assert P.problems("Under IFRS 17.B65(e) the cost of {{x|abs}} is attributable.", facts, set()) == []
    assert "-" not in P.render("{{x|abs}}", facts) and "1,200.00" in P.render("{{x}}", facts)


def test_strict_mode_calls_no_model(pack, data_dir, tmp_path, monkeypatch):
    called = []
    client = SimpleNamespace(beta=SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: called.append(kw))))
    monkeypatch.setenv("LUMEN_NO_AI", "1")
    monkeypatch.setenv("LUMEN17_LLM_API_KEY", "not-a-key")
    with pytest.raises(SystemExit, match="Nothing was sent"):
        ag.review(pack, data_dir, "llm", tmp_path / "r.csv", client=client)
    assert not called and not (pack / "review" / "agent_run.json").exists()
    ag.main(["--pack", str(pack), "--data", str(data_dir), "--register", str(tmp_path / "r.csv")])  # offline
    assert json.loads((pack / "review" / "agent_run.json").read_text()) == {"mode": "offline", "no_ai": True}


def test_llm_failure_falls_back_to_offline(pack, data_dir, tmp_path):
    class Broken:
        beta = SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: (_ for _ in ()).throw(RuntimeError("x"))))
    res = ag.review(pack, data_dir, "llm", tmp_path / "r.csv", client=Broken())
    assert res["mode"].startswith("offline (LLM unavailable")


def test_the_model_that_answered_is_recorded_up_to_the_lock(pack, data_dir, tmp_path):
    from lumen17 import llm_review
    reg = tmp_path / "r.csv"
    ag.review(pack, data_dir, "llm", reg, client=StubClient({"proposals": [], "commentary": ""}))
    run = json.loads((pack / "review" / "agent_run.json").read_text())
    assert (run["model"], run["model_requested"]) == ("model-that-answered", llm_review.MODEL)
    assert "model model-that-answered mode" in (pack / "review" / "REVIEW.md").read_text()

    path = pack / "review" / "decisions.json"
    d = json.loads(path.read_text())
    d["approved_by"] = "Test Controller"
    for e in d["decisions"].values():
        e["decision"] = "non_attributable"
    path.write_text(json.dumps(d))
    assert lk.lock(pack, data_dir, reg)["review_agent"] == run


def test_the_evidence_pack_shows_which_model_was_used_or_only_asked(pack, data_dir, tmp_path):
    from lumen17 import evidence
    _llm(pack, data_dir, tmp_path, commentary="Up 4%.")
    text = evidence.render(evidence.collect(pack))
    assert "| AI used | yes |" in text and "| Model that answered | model-that-answered |" in text
    assert "| AI texts refused by the check |" in text and "Up 4%" not in text

    class Broken:
        beta = SimpleNamespace(messages=SimpleNamespace(create=lambda **kw: (_ for _ in ()).throw(RuntimeError("x"))))
    ag.review(pack, data_dir, "llm", tmp_path / "r.csv", client=Broken())
    text = evidence.render(evidence.collect(pack))
    assert "| AI used | no |" in text and "data may have been sent" in text


def test_offline_review_records_that_no_model_was_used(pack, data_dir, tmp_path):
    ag.review(pack, data_dir, "offline", tmp_path / "r.csv")
    assert json.loads((pack / "review" / "agent_run.json").read_text()) == {"mode": "offline"}


# ---- lock --------------------------------------------------------------------- #
def _decide(pack, choice, approver="A. Controller"):
    path = pack / "review" / "decisions.json"
    d = json.loads(path.read_text())
    d["approved_by"] = approver
    for v in d["decisions"].values():
        v["decision"] = choice
    path.write_text(json.dumps(d))


def test_lock_refuses_pending_and_anonymous(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    with pytest.raises(lk.LockError, match="approved_by"):
        lk.lock(pack, data_dir, tmp_path / "register.csv")
    d = json.loads((pack / "review" / "decisions.json").read_text())
    d["approved_by"] = "A. Controller"
    (pack / "review" / "decisions.json").write_text(json.dumps(d))
    with pytest.raises(lk.LockError, match="pending"):
        lk.lock(pack, data_dir, tmp_path / "register.csv")


def test_lock_applies_reclassification_and_still_balances(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    before = json.loads((pack / "run_manifest.json").read_text())
    _decide(pack, "attributable_maintenance")
    m = lk.lock(pack, data_dir, tmp_path / "register.csv")
    exc_total = D(before["exceptions_amount"])
    assert D(m["gl_total"]) == D(before["gl_total"])
    assert D(m["bucket_totals"]["non_attributable"]) == D(before["bucket_totals"]["non_attributable"]) - exc_total
    assert D(m["bucket_totals"]["attributable_maintenance"]) == \
        D(before["bucket_totals"]["attributable_maintenance"]) + exc_total
    assert (pack / "final" / "csm_input.csv").exists()
    assert (tmp_path / "register.csv").read_text().count("\n") == 1 + m["reclassified"]
    with pytest.raises(lk.LockError, match="already locked"):
        lk.lock(pack, data_dir, tmp_path / "register.csv")


def test_lock_keeping_defaults_changes_nothing(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    before = json.loads((pack / "run_manifest.json").read_text())
    _decide(pack, "non_attributable")
    m = lk.lock(pack, data_dir, tmp_path / "register.csv")
    assert m["bucket_totals"] == before["bucket_totals"] and m["reclassified"] == 0


def test_override_only_allowed_on_fallback_postings(data_dir, tmp_path):
    with pytest.raises(ValueError, match="fallback"):
        close_month(data_dir, "2026-02", tmp_path, overrides={"202602-UW-001": "non_attributable"})


# ---- calendar ------------------------------------------------------------------ #
def test_third_working_day():
    assert nth_working_day(2027, 1, 3) == date(2027, 1, 5)   # Fri 1, Mon 4, Tue 5
    assert nth_working_day(2026, 11, 3) == date(2026, 11, 4)  # Sun 1 -> Mon 2, Tue 3, Wed 4
    assert previous_month(date(2027, 1, 5)) == "2026-12"


def test_lock_refuses_missing_or_unknown_decisions(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    path = pack / "review" / "decisions.json"
    d = json.loads(path.read_text())
    d["approved_by"] = "Controller"
    ids = list(d["decisions"])
    for pid in ids:
        d["decisions"][pid]["decision"] = "non_attributable"
    dropped = dict(d, decisions={k: v for k, v in d["decisions"].items() if k != ids[0]})
    path.write_text(json.dumps(dropped))
    with pytest.raises(lk.LockError, match="has no decision"):
        lk.read_decisions(pack)
    extra = dict(d, decisions={**d["decisions"], "GL-999": {"decision": "non_attributable"}})
    path.write_text(json.dumps(extra))
    with pytest.raises(lk.LockError, match="not one of this month"):
        lk.read_decisions(pack)


def test_lock_refuses_changed_inputs(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    path = pack / "review" / "decisions.json"
    d = json.loads(path.read_text())
    d["approved_by"] = "Controller"
    for v in d["decisions"].values():
        v["decision"] = "non_attributable"
    path.write_text(json.dumps(d))
    man = json.loads((pack / "run_manifest.json").read_text())
    man["input_manifest_sha256"] = "0" * 64
    (pack / "run_manifest.json").write_text(json.dumps(man))
    with pytest.raises(lk.LockError, match="input data differ"):
        lk.lock(pack, data_dir, tmp_path / "reg.csv")
    assert not (pack / "final").exists()


@pytest.mark.parametrize("name", ["gl_trial_balance", "attribution_keys", "portfolio", "plan", "support_drivers"])
def test_lock_refuses_an_input_file_edited_after_the_review(name, pack, data_dir, tmp_path):
    data = tmp_path / "data"
    shutil.copytree(data_dir, data)
    run_offline(pack, data, tmp_path)
    _decide(pack, "non_attributable")
    path = data / f"{name}.csv"
    lines = path.read_text().splitlines(keepends=True)
    path.write_text("".join([lines[0], *lines[2:], lines[1]]))  # manifest.json still looks right
    with pytest.raises(lk.LockError, match=f"input data differ.*{name}.csv"):
        lk.lock(pack, data, tmp_path / "reg.csv")
    assert not (pack / "final").exists()


def test_lock_refuses_a_pack_without_input_hashes(pack, data_dir, tmp_path):
    run_offline(pack, data_dir, tmp_path)
    _decide(pack, "non_attributable")
    man = json.loads((pack / "run_manifest.json").read_text())
    del man["input_files_sha256"]
    (pack / "run_manifest.json").write_text(json.dumps(man))
    with pytest.raises(lk.LockError, match="close the month again"):
        lk.lock(pack, data_dir, tmp_path / "reg.csv")


def test_nth_working_day_rejects_non_positive():
    with pytest.raises(ValueError):
        nth_working_day(2026, 7, 0)


def test_earlier_locked_months_feed_the_variance_history(data_dir, tmp_path):
    close_month(data_dir, "2026-01", tmp_path)
    final = tmp_path / "2026-01" / "final"
    final.mkdir(parents=True)
    exc = json.loads((tmp_path / "2026-01" / "exceptions.json").read_text())
    assert exc
    pid = exc[0]["posting_id"]
    (final / "lock_manifest.json").write_text(json.dumps({"decisions": {pid: "attributable_maintenance"}}))
    from lumen17.pipeline import locked_overrides
    assert locked_overrides(tmp_path, "2026-01") == {pid: "attributable_maintenance"}
