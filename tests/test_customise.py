"""The set-up belongs to the insurer. A second, invented insurer runs without a change to the code: five cost centres, one
support centre, German postings in euros, its own review rules, and only the first two months of 2027."""

import csv
import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest

from lumen17 import agent_reviewer, calendar_utils, mapping, pipeline, templates
from lumen17 import config as C

SKILL = Path(__file__).resolve().parents[1] / "plugins/lumen-17/skills/ifrs17-expense-close/scripts/lumen.py"
POLICY = {
    "_note": "keys that start with an underscore are comments",
    "entity": "Muster Leben (made up)", "currency": "EUR", "support_order": ["Verwaltung"],
    "products": {"Risiko": "Risikoleben"}, "profitability_groups": ["all"], "key_max_age_days": 400, "key_drift_limit": 0.1,
    "expense_inflation": 0.0,
    "unclear_postings": {"descriptions": ["Diverses", "Sonstiges"], "credit_note_words": ["Gutschrift"],
                         "invoice_words": ["Rechnung", "Rechnung Nr."]},
    "review": {"rules": [{"words": ["Antragsprüfung"], "decision": "attributable_acquisition", "reason": "Neugeschäft (B65(e))"}],
               "standard_rules": False, "uninformative_vendors": ["Diverse"], "min_confidence": 0.8},
    "holidays": ["2027-01-01"],
}
CENTRES = [("Vertrieb", "Vertrieb", "operational", "attributable_acquisition"),
           ("Schaden", "Leistungsabteilung", "operational", "attributable_maintenance"),
           ("Strategie", "Strategie", "operational", "non_attributable"),
           ("IT-1", "IT", "operational", ""), ("Verwaltung", "Verwaltung", "support", "")]


@pytest.fixture(autouse=True)
def back_to_the_example():
    yield
    C.use_demo()


def write(path: Path, cols, rows, delimiter: str = ",") -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=delimiter)
        w.writerow(cols)
        w.writerows(rows)


@pytest.fixture
def insurer(tmp_path: Path) -> Path:
    data, ext, months = tmp_path / "data", tmp_path / "extracts", ("2027-01", "2027-02")
    ext.mkdir()
    assert templates.main(["--out", str(data)]) == 0
    (data / "policy.json").write_text(json.dumps(POLICY), encoding="utf-8")
    texts = ["Diverses", "Rechnung Nr. 4711", *["Antragsprüfung Portal"] * 3]
    write(ext / "sachkonten-2027-02.csv", ("Beleg", "Datum", "Monat", "KST", "Betrag", "Text", "Kreditor", "Status"),
          [r for m in months for r in (
              (f"{m}-V", f"{m}-05", m, "4100", "1.000,00", "Provision", "Makler", "gebucht"),
              (f"{m}-S", f"{m}-05", m, "4200", "500,00", "Gehälter", "Lohn", "gebucht"),
              (f"{m}-X", f"{m}-05", m, "4300", "200,00", "Beratung", "Berater", "gebucht"),
              (f"{m}-Z", f"{m}-05", m, "4300", "999,00", "Entwurf", "Berater", "offen"),
              (f"{m}-A", f"{m}-05", m, "4900", "400,00", "Miete", "Vermieter", "gebucht"),
              *((f"{m}-I{i}", f"{m}-06", m, "4500", "100,00", t, "Softhaus", "gebucht") for i, t in enumerate(texts)))], ";")
    kst = {"4100": "Vertrieb", "4200": "Schaden", "4300": "Strategie", "4500": "IT-1", "4900": "Verwaltung"}
    (data / "mapping.json").write_text(json.dumps({"gl_trial_balance.csv": {
        "source": "sachkonten-{period}.csv", "delimiter": ";", "decimal": ",", "thousands": ".",
        "columns": {"posting_id": "Beleg", "posting_date": "Datum", "month": "Monat", "gl_account": "KST", "cost_center": "KST",
                    "amount": "Betrag", "currency": {"constant": "EUR"}, "description": "Text", "vendor": "Kreditor"},
        "values": {"cost_center": kst}, "where": {"Status": ["gebucht"]}}}), encoding="utf-8")
    assert mapping.main(["--data", str(data), "--extracts", str(ext), "--period", "2027-02"]) == 0
    head = templates.HEADERS
    write(data / "cost_centers.csv", head["cost_centers.csv"], CENTRES)
    write(data / "portfolio.csv", head["portfolio.csv"],
          [(m, "Risiko", c, "all", "100", "100", n, n) for m in months for c, n in (("2026", "0"), ("2027Q1", "10"))])
    write(data / "plan.csv", head["plan.csv"], [(m, c[0], "500.00", "EUR") for m in months for c in CENTRES])
    write(data / "support_drivers.csv", head["support_drivers.csv"],
          [(m, "Verwaltung", c, "Köpfe", "1") for m in months for c in ("Vertrieb", "Schaden", "Strategie", "IT-1")])
    write(data / "attribution_keys.csv", head["attribution_keys.csv"],
          [("IT-1", "2027-01-01", "2027-12-31", "0.50", "0.30", "0.20", "Studie", "2026-06-30", "CIO", "2026-12-20T09:00:00Z")])
    return data


def test_a_second_insurer_runs_without_a_change_to_the_code(insurer: Path, tmp_path: Path) -> None:
    out = tmp_path / "out"
    assert pipeline.main(["--data", str(insurer), "--month", "2027-02", "--out", str(out)]) == 0
    pack = out / "2027-02"
    manifest = json.loads((pack / "run_manifest.json").read_text())
    # 100 of the support centre to each of the four others; IT: 300 clear + 100 support by key, 200 unclear to P&L
    assert manifest["bucket_totals"] == {"attributable_acquisition": "1300.00", "attributable_maintenance": "720.00",
                                         "non_attributable": "580.00"}
    assert manifest["n_exceptions"] == 2 and manifest["alerts"] == []
    groups = {r["cohort"]: r for r in csv.DictReader((pack / "groups_of_contracts.csv").open())}
    assert groups["2027Q1"]["acquisition"] == "1300.00" and Decimal(groups["2026"]["maintenance"]) == 360
    forecast = list(csv.DictReader((pack / "forecast.csv").open()))
    assert len({r["forecast_unit_cost"] for r in forecast}) == 1        # no inflation

    agent_reviewer.review(pack, insurer, "offline", tmp_path / "register.csv")
    proposals = json.loads((pack / "review" / "proposals.json").read_text())
    assert {p["proposed"] for p in proposals} == {"attributable_acquisition"}
    assert all("Neugeschäft" in p["rationale"] for p in proposals)
    everything = "".join(f.read_text(encoding="utf-8") for f in pack.rglob("*") if f.is_file())
    for word in ("CHF", "FAC", "TERM", "ENDOW", "ONEROUS"):
        assert word not in everything, word


def test_no_support_centre_is_needed(insurer: Path, tmp_path: Path) -> None:
    for name in ("gl_trial_balance", "plan", "cost_centers", "support_drivers"):
        f = insurer / f"{name}.csv"
        f.write_text("".join(x for x in f.read_text(encoding="utf-8").splitlines(True) if "Verwaltung" not in x), encoding="utf-8")
    (insurer / "policy.json").write_text(json.dumps(POLICY | {"support_order": []}), encoding="utf-8")
    assert pipeline.main(["--data", str(insurer), "--month", "2027-02", "--out", str(tmp_path / "o")]) == 0


@pytest.mark.parametrize(("change", "message"), [
    (lambda p: p.update(curency="EUR"), "curency is not a known setting"),
    (lambda p: p.pop("key_drift_limit"), "key_drift_limit is missing"),
    (lambda p: p.update(currency="CHF"), "wrong_currency"),
    (lambda p: p.update(products={"Kapital": "Kapitalleben"}), "unknown_product"),
    (lambda p: p.update(support_order=[]), "support_order in policy.json has to list"),
    (lambda p: p["review"]["rules"][0].update(decision="csm"), "decision has to be one of"),
    (lambda p: p.update(holidays=["1.1.2027"]), "a list of dates"),
])
def test_a_wrong_setting_stops_the_run(insurer: Path, tmp_path: Path, change, message: str, capsys) -> None:
    policy = json.loads(json.dumps(POLICY))
    change(policy)
    (insurer / "policy.json").write_text(json.dumps(policy), encoding="utf-8")
    assert pipeline.main(["--data", str(insurer), "--month", "2027-02", "--out", str(tmp_path / "o")]) == 2
    assert message in capsys.readouterr().err and not (tmp_path / "o").exists()


@pytest.mark.parametrize(("file", "old", "new", "message"), [
    ("cost_centers.csv", "Strategie,Strategie,operational,non_attributable", "Strategie,Strategie,operational,pnl", "default_bucket 'pnl'"),
    ("cost_centers.csv", "Verwaltung,support,", "Verwaltung,support,non_attributable", "so it has no default_bucket"),
    ("support_drivers.csv", "2027-01,Verwaltung", "2026-12,Verwaltung", "no_data_for_close_month: 2027-01"),
    ("attribution_keys.csv", "2027-01-01,2027-12-31", "2027-02-01,2027-12-31", "no_key_for_month: IT-1 2027-01"),
])
def test_a_gap_in_the_files_is_named(insurer: Path, tmp_path: Path, file, old, new, message, capsys) -> None:
    text = (insurer / file).read_text(encoding="utf-8")
    assert old in text
    (insurer / file).write_text(text.replace(old, new), encoding="utf-8")
    assert pipeline.main(["--data", str(insurer), "--month", "2027-02", "--out", str(tmp_path / "o")]) == 2
    assert message in capsys.readouterr().err


def test_names_do_not_change_a_figure(data_dir: Path, tmp_path: Path) -> None:
    data = tmp_path / "data"
    shutil.copytree(data_dir, data)
    for f in [*data.glob("*.csv"), data / "policy.json"]:
        text = f.read_text(encoding="utf-8")
        for a, b in {",CHF": ",SEK", '"CHF"': '"SEK"', ",ENDOW,": ",Spar,", '"ENDOW"': '"Spar"', ",MNA,": ",M-1,",
                     "\nMNA,": "\nM-1,"}.items():
            text = text.replace(a, b)
        f.write_text(text, encoding="utf-8")
    totals = []
    for folder in (data, data_dir):
        assert pipeline.main(["--data", str(folder), "--month", "2026-03", "--out", str(tmp_path / folder.name / "out")]) == 0
        manifest = json.loads((tmp_path / folder.name / "out/2026-03/run_manifest.json").read_text())
        totals.append((manifest["bucket_totals"], manifest["gl_total"]))
    assert totals[0] == totals[1]


def test_holidays_move_the_working_day(insurer: Path) -> None:
    C.configure_from(insurer)
    assert calendar_utils.nth_working_day(2027, 1, 1) == date(2027, 1, 4)
    C.use_demo()
    assert calendar_utils.nth_working_day(2027, 1, 1) == date(2027, 1, 1)


def test_house_rules_reach_the_language_model(insurer: Path) -> None:
    from lumen17 import llm_review
    (insurer / "house-rules.md").write_text("Write in German.", encoding="utf-8")
    C.configure_from(insurer)
    assert llm_review._system().endswith("Write in German.") and llm_review._system().startswith(llm_review.SYSTEM)


def test_the_templates_name_every_required_setting(tmp_path: Path) -> None:
    assert templates.main(["--out", str(tmp_path / "x")]) == 0
    problems = C.policy_problems(json.loads((tmp_path / "x" / "policy.json").read_text(encoding="utf-8")))
    assert problems and not any("missing" in x or "known" in x for x in problems)
    assert templates.main(["--out", str(tmp_path / "x")]) == 1


def test_the_skill_closes_the_insurers_own_ledger(insurer: Path, tmp_path: Path) -> None:
    def run(*args):
        return subprocess.run([sys.executable, str(SKILL), *args], cwd=tmp_path, capture_output=True, text=True, encoding="utf-8")
    assert run("templates", "--data", "fresh").returncode == 0 and (tmp_path / "fresh/policy.json").is_file()
    (insurer / "gl_trial_balance.csv").unlink()
    r = run("map", "2027-02", "--data", "data", "--extracts", "extracts")
    assert r.returncode == 0, r.stderr
    r = run("close", "2027-02", "--data", "data")
    assert r.returncode == 0, r.stderr
    assert run("review", "2027-02", "--data", "data").returncode == 0
    (insurer / "policy.json").write_text(json.dumps(POLICY | {"key_drift_limit": 0.2}), encoding="utf-8")
    form = tmp_path / "lumen17-work/output/2027-02/review/decisions.json"
    d = json.loads(form.read_text())
    d["approved_by"] = "Test Controller"
    for entry in d["decisions"].values():
        entry["decision"] = "non_attributable"
    form.write_text(json.dumps(d))
    r = run("lock", "2027-02", "--data", "data")        # the set-up changed after the review
    assert r.returncode == 2 and "policy.json" in r.stderr
    (insurer / "policy.json").write_text("{}", encoding="utf-8")
    r = run("close", "2027-01", "--data", "data")
    assert r.returncode == 2 and "entity is missing" in r.stderr and "Traceback" not in r.stderr


@pytest.mark.parametrize(("change", "message"), [
    (lambda r: r["values"]["cost_center"].pop("4300"), "row 4, cost_center: no translation for '4300'"),
    (lambda r: r["columns"].pop("vendor"), "no source for column vendor"),
    (lambda r: r.pop("decimal"), "is not a number"),
    (lambda r: r.update(factor={"amount": 0.00001}), "more than two decimals"),
    (lambda r: r.update(sep=";"), "sep is not a known setting"),
    (lambda r: r.update(source="none.csv"), "none.csv is missing"),
])
def test_a_mapping_that_does_not_fit_writes_nothing(insurer: Path, tmp_path: Path, change, message: str, capsys) -> None:
    rules = json.loads((insurer / "mapping.json").read_text(encoding="utf-8"))
    change(rules["gl_trial_balance.csv"])
    (insurer / "mapping.json").write_text(json.dumps(rules), encoding="utf-8")
    (insurer / "gl_trial_balance.csv").unlink()
    assert mapping.main(["--data", str(insurer), "--extracts", str(tmp_path / "extracts"), "--period", "2027-02"]) == 1
    assert message in capsys.readouterr().err and not (insurer / "gl_trial_balance.csv").exists()
