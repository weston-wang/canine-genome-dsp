"""Machinery inherited, numbers not: both halves made checkable rather than promised."""

import pytest

from canine_dsp.bone import inheritance as inh


def test_no_number_is_carried_from_another_line():
    assert inh.NUMBERS_FROM_OTHER_LINES == ()
    assert inh.findings()["numbers_from_other_lines"] == 0
    assert inh.BRANCHED_FROM.startswith("project/spleen at commit ")


def test_every_component_of_the_reference_is_accounted_for():
    counts = inh.validate()
    assert set(counts) == set(inh.STATUSES)
    assert sum(counts.values()) == len(inh.MACHINERY)
    assert counts[inh.PORTED] > 0 and counts[inh.NOT_YET] > 0
    for name, status, where in inh.MACHINERY:
        assert name and where, name           # a skip without a reason is not a skip


def test_an_unrecognised_status_raises(monkeypatch):
    monkeypatch.setattr(inh, "MACHINERY", (("something", "mostly done", "somewhere"),))
    with pytest.raises(inh.UnknownName, match="unknown status"):
        inh.validate()


def test_a_component_listed_without_a_reason_raises(monkeypatch):
    monkeypatch.setattr(inh, "MACHINERY", (("something", inh.NOT_YET, ""),))
    with pytest.raises(inh.UnknownName, match="no reason given"):
        inh.validate()


def test_the_real_modules_pass_the_source_audit():
    out = inh.source_audit()
    assert out["modules"] >= 5
    assert set(out["imports_seen"]) <= set(inh.ALLOWED_IMPORTS)


def test_an_import_from_another_line_raises():
    with pytest.raises(inh.InheritedNumber, match="imports canine_dsp"):
        inh.source_audit({"bad.py": "import canine_dsp.hsa_toxicity\n"})
    with pytest.raises(inh.InheritedNumber, match="imports from canine_dsp"):
        inh.source_audit({"bad.py": "from canine_dsp.hsa_toxicity import BUDGET\n"})


def test_an_import_from_above_the_subpackage_raises():
    with pytest.raises(inh.InheritedNumber, match="above the Bone subpackage"):
        inh.source_audit({"bad.py": "from ...other_line import rates\n"})
    assert inh.source_audit({"ok.py": "from .sites import Site\n"})["modules"] == 1


def test_reading_a_data_file_raises():
    for call in ("open('rates.csv')", "pathlib.Path('x').read_text()",
                 "json.loads(s)", "pd.read_csv('x')"):
        with pytest.raises(inh.InheritedNumber, match="reading a file"):
            inh.source_audit({"bad.py": f"x = {call}\n"})


def test_only_this_module_may_read_a_file():
    src = "x = pathlib.Path('y').read_text()\n"
    assert inh.source_audit({"inheritance.py": src})["modules"] == 1
    with pytest.raises(inh.InheritedNumber):
        inh.source_audit({"sites.py": src})


def test_a_plain_standard_library_import_is_allowed():
    out = inh.source_audit({"ok.py": "import re\nimport dataclasses\n"})
    assert out["imports_seen"] == ("dataclasses", "re")


def test_findings_runs_both_halves():
    f = inh.findings()
    assert set(f) == {"branched_from", "numbers_from_other_lines", "machinery", "files_removed",
                      "source_audit"}


def test_what_was_removed_from_the_branch_is_recorded_with_a_reason():
    assert inh.findings()["files_removed"] == sum(int(n) for _, n, _ in inh.REMOVED) > 100
    for what, count, why in inh.REMOVED:
        assert what and why, what
        assert count.isdigit(), (what, count)
        # a row that removed nothing must say so in its own text, not in the count alone
        if count == "0":
            assert "EDITED, NOT REMOVED" in what, what


def test_the_arguable_calls_are_stated_rather_than_left_to_a_reader():
    assert len(inh.KEPT_ON_PURPOSE) >= 5
    for what, why in inh.KEPT_ON_PURPOSE:
        assert what and why, what
