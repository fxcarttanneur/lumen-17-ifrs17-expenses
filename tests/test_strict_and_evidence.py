"""Strict mode (no AI takes part) and the evidence pack for the insurer's own AI governance."""

import json
import re
import shutil
from pathlib import Path

import pytest

from lumen17 import config, evidence, pipeline, strict
from lumen17.data_generator import GeneratorConfig, generate
from lumen17.evidence_facts import FACTS

MAY_CALL_AN_AI = {"llm_review.py"}


def demo(folder):
    generate(GeneratorConfig(year=2026, seed=17, out=folder))


def close(data, out):
    return pipeline.main(["--data", str(data), "--out", str(out), "--month", "2026-02"])


PACK, OUTPUT = "2026-02", "run_manifest.json"


@pytest.fixture(autouse=True)
def nobody_set_anything(monkeypatch):
    for name in (strict.VARIABLE, *strict.ASSISTANT):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(strict, "_started_by_assistant", False)
    yield
    config.use_demo()


@pytest.fixture(scope="module")
def data(tmp_path_factory):
    folder = tmp_path_factory.mktemp("data") / "in"
    demo(folder)
    return folder


@pytest.fixture(scope="module")
def pack(data, tmp_path_factory):
    out = tmp_path_factory.mktemp("closed")
    with pytest.MonkeyPatch.context() as mp:
        for name in (strict.VARIABLE, *strict.ASSISTANT):
            mp.delenv(name, raising=False)
        assert close(data, out) == 0
    return out / PACK


# ---- strict mode ---- #
def test_either_switch_is_enough_and_only_true_values_count(tmp_path, monkeypatch):
    assert not strict.on(tmp_path)
    strict.refuse_ai(tmp_path)
    (tmp_path / "policy.json").write_text('{"no_ai": true}', encoding="utf-8")
    assert strict.on(tmp_path) and strict.on(policy={"no_ai": True}) and not strict.on(policy={"no_ai": False})
    monkeypatch.setenv(strict.VARIABLE, "0")
    assert not strict.on()
    monkeypatch.setenv(strict.VARIABLE, "1")
    with pytest.raises(strict.AIBlocked, match="Nothing was sent"):
        strict.refuse_ai()
    assert not issubclass(strict.AIBlocked, Exception)  # an "AI unavailable" handler cannot swallow it


@pytest.mark.parametrize("marker", [*strict.ASSISTANT, "launcher"])
def test_an_assistant_cannot_run_a_strict_close(data, tmp_path, monkeypatch, marker):
    monkeypatch.setenv(strict.VARIABLE, "1")
    strict.from_assistant() if marker == "launcher" else monkeypatch.setenv(marker, "1")
    with pytest.raises(strict.AIBlocked, match="Nothing was run"):
        close(data, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_the_setting_reaches_the_record_of_the_close(tmp_path):
    folder = tmp_path / "in"
    demo(folder)
    path = folder / "policy.json"
    policy = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    path.write_text(json.dumps({**policy, "no_ai": True}), encoding="utf-8")
    assert close(folder, tmp_path / "out") == 0
    assert json.loads((tmp_path / "out" / PACK / OUTPUT).read_text(encoding="utf-8"))["no_ai"] is True
    assert evidence.collect(tmp_path / "out" / PACK)["strict_mode"]


def test_without_the_setting_nothing_is_recorded(pack):
    assert "no_ai" not in json.loads((pack / OUTPUT).read_text(encoding="utf-8"))


def test_only_the_named_files_can_reach_a_network_or_an_ai():
    found = {p.name for p in Path(strict.__file__).parent.rglob("*.py")
             if re.search(r"^\s*(import|from) +(anthropic|openai|requests|httpx|aiohttp|urllib|http|socket|subprocess|smtplib|ftplib)\b",
                          p.read_text(encoding="utf-8"), re.M)}
    assert found == MAY_CALL_AN_AI
    assert bool(FACTS["ai"]) == bool(MAY_CALL_AN_AI)


# ---- evidence pack ---- #
JUNIT = ('<testsuites><testsuite tests="3" failures="1" errors="0" skipped="1" timestamp="2026-12-28T10:00:00">'
         '<testcase classname="t" name="ok"/><testcase classname="t" name="bad"><failure/></testcase>'
         '<testcase classname="t" name="left"><skipped/></testcase></testsuite></testsuites>')


def test_evidence_is_read_from_the_close_and_gaps_are_said(pack, tmp_path):
    (tmp_path / "junit.xml").write_text(JUNIT, encoding="utf-8")
    out = tmp_path / "evidence"
    assert evidence.main(["--pack", str(pack), "--out", str(out), "--tests", str(tmp_path / "junit.xml")]) == 0
    text = (out / evidence.PACK_FILE).read_text(encoding="utf-8")
    assert "3 automated tests: 1 passed, 1 failed, 1 skipped" in text and "- t.bad" in text
    assert "not a certificate" in text and "No independent party has reviewed" in text and "None recorded." in text
    assert all(limit in text for limit in FACTS["limits"]) and "synthetic data only" in text
    controls = evidence.collect(pack)["controls"]
    assert controls and all(f"| {c['id']} | {c['name']} | {c['result']} |" in text for c in controls)
    entry = json.loads((out / evidence.INVENTORY_FILE).read_text(encoding="utf-8"))
    assert entry["contains_ai"] == bool(FACTS["ai"]) and not any(entry["to_be_completed_by_the_insurer"].values())
    assert entry["ai_used_in_this_close"] is (None if FACTS["ai"] else False)  # nothing recorded is not "no"
    assert "Not supplied" in evidence.render(evidence.collect(pack))


def test_evidence_never_overwrites_the_insurers_entries_or_touches_the_close(pack, tmp_path, capsys):
    before = {p: p.read_bytes() for p in pack.rglob("*") if p.is_file()}
    args = ["--pack", str(pack), "--out", str(tmp_path / "e")]
    assert evidence.main(args) == 0 and evidence.main(args) == 1
    assert "may hold the insurer's own entries" in capsys.readouterr().err
    assert evidence.main(["--pack", str(pack), "--out", str(pack / "evidence")]) == 1
    assert evidence.main(["--pack", str(tmp_path / "nothing"), "--out", str(tmp_path / "f")]) == 1
    assert {p: p.read_bytes() for p in pack.rglob("*") if p.is_file()} == before


def test_evidence_names_a_file_changed_after_the_run(pack, tmp_path):
    copy = tmp_path / "copy"
    shutil.copytree(pack, copy)
    assert evidence.collect(copy)["changed_after_the_run"] == []
    name = sorted(json.loads((copy / OUTPUT).read_text(encoding="utf-8")).get("outputs") or
                  json.loads((copy / OUTPUT).read_text(encoding="utf-8"))["output_sha256"])[0]
    (copy / name).write_bytes((copy / name).read_bytes() + b" ")
    assert name in evidence.render(evidence.collect(copy)).split("Files changed after the run")[1].splitlines()[0]
