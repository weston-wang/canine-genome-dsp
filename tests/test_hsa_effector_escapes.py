"""The escape catalogue audited against the killing mechanisms rather than against its own papers."""
from canine_dsp import hsa_coverage_verification as cov
from canine_dsp import hsa_deterministic_closure as dc
from canine_dsp import hsa_effector_escapes as ee


def test_every_kill_mechanism_is_set_against_both_questions():
    a = ee.audit()
    assert a["kill_mechanisms"] == len(ee.KILL_MECHANISMS) == 8
    assert a["cells_opened"] == 0
    # the audit must name which mechanisms had no escape listed, not just count them
    assert len(a["mechanisms_with_no_escape_listed"]) == 2, a["mechanisms_with_no_escape_listed"]
    for m in ee.KILL_MECHANISMS:
        assert m["needs_beyond_recognition"], m["mechanism"]
        assert m["effect_size_is"], m["mechanism"]
        assert m["escape_in_the_catalogue"], m["mechanism"]


def test_the_deciding_distinction_is_calibration_not_coverage():
    """An escape on an outcome-calibrated mechanism is already inside the number."""
    a = ee.audit()
    assert a["mechanisms_with_no_calibrated_rate"] == [
        "NK missing-self killing, the backup the badge-loss routes lean on"]
    hole = ee.THE_THREE_HOLES["the_do_not_eat_me_signal"]
    assert hole["does_it_open_a_cell"].startswith("NO")
    assert "randomised trial" in hole["does_it_open_a_cell"]
    assert "bounds the headroom" in hole["what_it_DOES_change"]


def test_the_uncalibrated_backup_is_withdrawn_from_the_badge_loss_routes():
    """It was a sentence with no rate, and an escape against it is measured in this species."""
    route14 = next(r for r in dc.ROUTES if r.number == "14")
    assert "WITHDRAWN" in route14.note and "missing-self" in route14.note.lower()
    assert "does NOT open" in route14.note, (
        "withdrawing an argument is not the same as opening the cell; say which it is")


def test_the_reverse_audit_catches_a_molecule_filed_as_a_treatment():
    rev = ee.THE_REVERSE_AUDIT
    assert "ANSWERS THE WRONG QUESTION" in rev["what_is_wrong_with_that_in_two_ways"]
    assert "FACTUALLY WRONG" in rev["what_is_wrong_with_that_in_two_ways"]
    # the coverage check that filed it must now carry the correction
    entry = [c for c in cov.MODALITY_CHECKS if "CD47" in c.name]
    assert len(entry) == 1, entry
    assert "CORRECTED 2026-12-31" in entry[0].where_or_why
    assert "27856424" in entry[0].where_or_why, "the canine molecule's source must be recorded"


def test_the_agent_class_is_tiered_and_its_cost_is_named():
    c = ee.AGENT_CLASS_CHECK
    assert c["tier_under_rule_13"].startswith("NEAR-FUTURE")
    assert "binding axis" in c["what_is_missing_before_it_counts"], (
        "an agent that raises the kill while spending the one short budget is not free; say so")


def test_the_third_hole_names_a_defect_in_the_kill_description_not_absent_data():
    c = ee.THE_THREE_HOLES["complement_regulators"]
    assert "NEVER STATES ITS EFFECTOR MECHANISM" in c["why_it_cannot_be_scored_here_yet"]
    assert c["grade"].startswith("NOT ASSESSABLE")
    assert "searched" in c["search_result"]


def test_the_languages_searched_are_stated_with_the_tool_limit():
    a = ee.audit()
    assert "CJK" in a["languages_searched"] and "WITHOUT LANGUAGE RESTRICTION" in a["languages_searched"]
