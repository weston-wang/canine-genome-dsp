"""Closing a route is not clearing the tumour: the log-kill arithmetic and its validation."""

from __future__ import annotations

import pytest

from canine_dsp.bone import clearance as cz
from canine_dsp.bone import gates as g


def test_the_starting_burden_is_derived_twice_and_the_two_agree():
    n = cz.the_log_kill_required()
    assert n["starting_burden_log10"] == (g.BURDEN_AT_START_UNDER_EARLY_DETECTION.low,
                                         g.BURDEN_AT_START_UNDER_EARLY_DETECTION.high)
    assert n["the_two_agree"]
    back = cz.burden_left_after_amputation()
    assert back.grade == "derived"
    assert 4.0 < back.low < back.high < 9.0


def test_holding_the_tumour_is_ruled_out_by_arithmetic_not_by_opinion():
    n = cz.the_log_kill_required()
    assert n["so_holding_is_not_an_option"]
    assert n["logs_the_tumour_would_regrow_in_the_horizon"] > 50
    assert "last cell" in n["why_extinction_and_not_control"]


def test_the_requirement_carries_the_margin_the_last_cell_needs():
    n = cz.the_log_kill_required()
    assert "mean" in n["the_margin_the_last_cell_needs"]


def test_a_burden_cannot_be_derived_from_a_zero_rate():
    with pytest.raises(cz.UnknownName):
        cz._derive_burden(100.0, 0.0, 11.5)


def test_in_logs_the_shortfall_is_quantitative_not_qualitative():
    d = cz.what_each_agent_delivers_in_logs()
    need = cz.the_log_kill_required()["log_kill_required_for_extinction"][1]
    strongest_credible = [r for r in d["rows"] if r["logs"] < 11.0]
    assert strongest_credible[0]["logs"] > 0.7 * need
    assert "hopeless" in d["what_this_changes"]
    assert "additivity" in d["the_catch"]


def test_the_arm_matched_prediction_lands_inside_the_measured_interval():
    """The one non-circular validation on this line."""
    m = cz.the_arm_matched_check()
    assert m["inside_the_interval"]
    lo, hi = m["interval_its_denominator_supports"]
    assert lo <= m["predicted_share_cleared"] <= hi
    assert 0.25 < m["measured_share_free_of_disease_at_one_year"] < 0.35
    assert "PMID" in m["sources"]


def test_the_prediction_uses_a_spread_derived_elsewhere_and_not_chosen_here():
    p = cz.the_share_of_dogs_this_predicts(5.5)
    assert p["spread_assumed_log10"] > 3.0
    assert "calibration" in p["where_the_spread_comes_from"]
    assert "not a share alive" in p["note"]


def test_the_three_kinds_of_effect_are_separated():
    e = cz.effect_kinds()
    assert "amputation of the limb" in e["all_or_nothing"]
    assert "carboplatin, six doses, after amputation" in e["a_rate"]
    assert len(e["conditioning"]) == 2
    assert e["what_may_not_be_credited_a_kill"] == e["conditioning"]


def test_only_an_all_or_nothing_effect_survives_the_horizon():
    amp = cz.a_rate_cannot_be_credited_past_its_course("amputation of the limb")
    carbo = cz.a_rate_cannot_be_credited_past_its_course(
        "carboplatin, six doses, after amputation")
    cond = cz.a_rate_cannot_be_credited_past_its_course("radiation before limb-sparing surgery")
    assert amp["credited_at_the_horizon"] == 1.0
    assert carbo["credited_at_the_horizon"] == 0.0
    assert carbo["share_of_the_horizon_it_is_given_for"] < 0.05
    assert cond["credited_at_the_horizon"] == 0.0


def test_an_agent_with_no_recorded_kind_is_refused():
    with pytest.raises(cz.UnknownName, match="no recorded kind"):
        cz.a_rate_cannot_be_credited_past_its_course("metformin")


def test_the_arithmetic_is_consulted():
    checks = cz.verify_the_arithmetic_is_consulted()
    assert len(checks) >= 6
    assert all(checks.values()), [k for k, v in checks.items() if not v]


def test_the_horizon_is_stated_with_the_dogs_expected_life_beside_it():
    h = cz.THE_HORIZON
    assert "ten" in h["asked_for"]
    assert "8.2 years" in h["the_dog_this_line_treats"]
    assert "does not have ten years" in h["why_it_matters"]
    assert "not_decided_here" in h and "user" in h["not_decided_here"]


def test_every_guard_that_can_be_reached_is_called_from_the_scoring_path():
    out = cz.the_guards_with_no_production_caller()
    assert len(out["called_from_the_scoring_path"]) >= 6
    for guard, where in out["called_from_the_scoring_path"].items():
        assert where, guard
    assert len(out["called_only_from_tests"]) <= 2


def test_the_backbones_own_effect_is_attributed_on_purpose():
    b = cz.THE_BACKBONE
    assert "amputation" in b["what_it_is"]
    assert "COHORT" in b["declared"]
    assert "no arm" in b["the_other_reading"]
    assert cz.EFFECT_KIND["amputation of the limb"] == cz.ALL_OR_NOTHING


def test_early_detection_is_worth_about_two_logs_and_is_already_counted():
    e = cz.THE_EARLY_DETECTION_ASSUMPTION
    assert 1.8 < e["logs"] < 3.0
    assert "not a closure" in e["the_limit"]
    assert "twice" in e["the_limit"]
