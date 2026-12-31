"""The measured outcomes are tests the model must pass, not background."""

from __future__ import annotations

import pytest

from canine_dsp.bone import calibration as cb
from canine_dsp.bone import gates as g


def test_every_anchor_has_a_cohort_and_a_source():
    assert len(cb.ANCHORS) >= 10
    for a in cb.ANCHORS:
        assert a.dogs > 0
        assert "PMID" in a.source
        assert a.median_days > 0
        assert a.readout in (cb.ALIVE, cb.FREE_OF_DISEASE)


def test_an_interval_narrows_with_the_cohort():
    wide = cb.wilson(0.2, 13)
    narrow = cb.wilson(0.2, 162)
    assert wide[1] - wide[0] > 3 * (narrow[1] - narrow[0])


def test_a_measured_zero_is_not_a_zero_share():
    zero = next(a for a in cb.ANCHORS if a.share == 0.0)
    lo, hi = cb.interval_for(zero)
    assert lo == 0.0 and hi > 0.10


def test_a_point_at_the_median_cannot_identify_a_shape():
    assert cb.shape_implied_by(300, 300, 0.5) is None
    assert cb.shape_implied_by(730, 300, 0.1) is not None


def test_the_two_year_points_agree_on_a_constant_hazard():
    out = cb.shape_each_anchor_implies()
    assert out["shapes_from_the_two_year_points"]
    lo, hi = out["they_agree_on"]
    assert 0.7 <= lo and hi <= 1.2


def test_no_one_shape_fits_every_arm_any_more_and_the_old_ones_are_superseded():
    j = cb.shapes_consistent_with_every_anchor()
    assert j["nothing_fits"]
    assert j["shapes_no_cohort_rules_out"] is None
    m = cb.the_shape_in_the_gates_matches_the_anchors()
    assert m["agrees"]
    assert m["superseded"] == (1.0, 2.0)
    assert m["also_superseded"] == (0.96, 1.10)
    assert m["and_now_also_superseded"] == (0.93, 1.15)
    assert m["identified_by_the_anchors"] != m["and_now_also_superseded"]

def test_the_gates_hold_the_calibrated_shape_and_are_checked_against_it():
    m = cb.the_shape_in_the_gates_matches_the_anchors()
    assert m["agrees"]
    assert m["grade_in_the_gates"] == g.MEASURED_IN_THIS_DISEASE
    assert m["superseded"] == (1.0, 2.0)
    assert m["what_the_superseded_range_claimed_at_two_years"] < 0.05


def test_the_correction_runs_against_the_programme():
    """A thinner comparator tail is easier to beat, so the superseded sweep flattered us."""
    c = cb.comparator_at_every_point()
    assert c["rows"][730]["calibrated"][0] > 6 * c["rows"][730]["superseded"][0]
    # The per-arm comparator moved this too: at 90 days the demanding end now shifts by 7.8
    # points rather than under 2, because a falling hazard is flatter early as well as late.
    assert abs(c["rows"][90]["the_change_at_the_demanding_end"]) < 0.10


def test_a_step_is_refuted_by_two_numbers_from_one_cohort():
    r = cb.a_step_cannot_fit_two_points()
    assert r["refuted"]
    assert "PMID" in r["source"]


def test_the_model_as_it_stands_predicts_a_step():
    step = cb.the_step_the_model_predicts(0.0852, 0.0447, 6.0, 11.5)
    assert step["relapses"]
    assert "before day" in step["share_free_of_disease"]
    nokill = cb.the_step_the_model_predicts(0.0852, 0.12, 6.0, 11.5)
    assert nokill["relapses"] is False


def test_the_spread_required_is_orders_of_magnitude_of_residual_disease():
    req = cb.what_the_anchors_require_of_the_model(0.0852, 0.0447)
    f2 = req["fault_2_one_burden_and_one_rate"]
    assert f2["refutation"]
    assert f2["orders_of_magnitude_of_residual_burden_that_implies"] > 3.0
    lo, hi = f2["middle_half_relapse_between"]
    assert lo < 200 < hi


def test_the_disease_free_share_does_not_by_itself_prove_a_cure():
    s = cb.the_spread_the_data_require()
    assert "not required" in s["a_cured_share_is_not_required_by_these_two_points"] or \
        "spread alone fits them" in s["a_cured_share_is_not_required_by_these_two_points"]


def test_the_long_term_share_is_measured_and_not_set_to_zero():
    l = cb.the_long_term_survivor_share()
    assert 0.0 < l["measured_at_three_years"] < 0.2
    assert l["interval"][0] > 0.0
    assert l["the_companion_arm"]["share"] == 0.0
    assert l["the_companion_arm"]["interval"][1] > 0.10
    assert "zero" in l["what_this_line_may_not_do"]
    assert "no plateau" in l["what_it_may_not_claim_either"]


def test_a_prediction_must_be_compared_with_its_own_arm():
    ok = cb.check_arm_matched(0.35, "amputation and carboplatin, up to four doses", 365)
    assert ok["passes"]
    with pytest.raises(cb.AModelThatPredictsNoneOfThemIsWrong, match="own arm"):
        cb.check_arm_matched(0.35, "amputation alone", 1095)


def test_check_raises_outside_the_interval_and_names_the_source():
    a = next(x for x in cb.ANCHORS if x.dogs == 162 and x.day == 730)
    cb.check(0.02, a)
    with pytest.raises(cb.AModelThatPredictsNoneOfThemIsWrong, match="PMID"):
        cb.check(0.40, a)


def test_the_guards_bite():
    checks = cb.verify_the_anchors_bite()
    assert len(checks) >= 8
    assert all(checks.values()), [k for k, v in checks.items() if not v]


def test_the_reported_curve_is_fitted_and_its_misfit_is_reported():
    f = cb.the_reported_curve_fits_one_shape()
    assert 0.5 < f["best_shape"] < 2.0
    assert f["largest_gap_at_any_point"] > 0.0
    assert len(f["predicted"]) == 4


def test_the_largest_cohort_broke_the_single_shape_fit():
    out = cb.shapes_consistent_with_every_anchor()
    assert out["nothing_fits"], "a single shape fits again; the per-arm comparator may be stale"
    assert out["anchors_used"] >= 12


def test_the_two_big_cohorts_disagree_and_do_not_overlap():
    out = cb.shape_implied_by_each_arm()
    assert out["the_big_cohorts_disagree"]
    spans = out["their_shape_spans"]
    assert len(spans) == 2
    treated = spans["amputation and carboplatin, four doses"]
    untreated = spans["amputation alone"]
    assert treated[1] < untreated[0], (treated, untreated)
    assert treated[1] < 1.0 < untreated[0]      # falling against constant
    assert out["the_small_cohorts_span"][0] < 0.5 and out["the_small_cohorts_span"][1] > 3.0


def test_the_gate_uses_the_arm_every_programme_is_compared_against():
    from canine_dsp.bone import gates as g
    per_arm = cb.the_comparator_per_arm()["per_arm"]
    treated = per_arm["amputation and carboplatin, four doses"]
    assert (g.COMPARATOR_SHAPE.low, g.COMPARATOR_SHAPE.high) == (treated["low"], treated["high"])
    untreated = per_arm["amputation alone"]
    assert (g.COMPARATOR_SHAPE_UNTREATED.low, g.COMPARATOR_SHAPE_UNTREATED.high) == (
        untreated["low"], untreated["high"])


def test_the_new_comparator_is_the_harder_one_at_two_years():
    from canine_dsp.bone import gates as g
    hard_now = max(g.survival(730, 282.0, k)
                   for k in (g.COMPARATOR_SHAPE.low, g.COMPARATOR_SHAPE.high))
    hard_before = max(g.survival(730, 282.0, k) for k in (0.93, 1.15))
    assert hard_now > hard_before
