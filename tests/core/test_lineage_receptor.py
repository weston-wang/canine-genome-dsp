"""CSF1R inhibition: the lead for the reopened marrow site, derived and refused on its own number."""

from canine_dsp.core import lineage_receptor as lr


def test_the_candidate_refuses_itself_on_a_measured_number():
    r = lr.against_the_marrow_requirement()
    assert not r["closes_the_marrow"]
    assert r["share_of_the_requirement_supplied"] < 0.2, (
        "if this ever rises the site may close and the verdict must be rewritten rather than "
        "inherited")
    assert "better answer than the assumed rate" in r["verdict"]


def test_the_diameter_to_volume_step_is_stated_not_implied():
    """Reading a RECIST diameter threshold as a volume is a transformation, and an unstated
    transformation is the fault this line already tests for."""
    assert abs(lr.RECIST_PR_VOLUME_RATIO - 0.343) < 1e-9
    assert lr.kill_implied_by_the_response() > 0


def test_a_shorter_window_would_license_a_deeper_kill():
    """The 25-week window belongs to an indolent tumour's trial design, which is most of why the
    figure is small."""
    assert lr.kill_implied_by_the_response(60.0) > lr.kill_implied_by_the_response(175.0)


def test_the_control_arm_is_read_and_is_what_makes_the_response_attributable():
    """Caught by the consumer guard: the placebo denominator was sitting unread, and an unread control
    arm turns a measurement back into an observation."""
    a = lr.why_the_response_is_attributable()
    assert a["placebo_responses"] == 0
    assert "attributable" in a["why_it_matters"]
    assert lr.against_the_marrow_requirement()["attribution"]["placebo_responses"] == 0


def test_the_refusal_survives_a_full_read_but_the_figure_does_not():
    r = lr.re_read_in_full()
    # the direction holds: still short of the marrow
    assert r["still_short_of_the_marrow"] is True
    # and the threshold reading understated the depth several-fold, because of the COMPLETE responses
    lo, hi = r["as_derived_from_the_complete_responses"]
    assert lo > 3 * r["as_derived_from_the_partial_response_threshold"]
    assert lr.COMPLETE_RESPONSE == (9, 61)
    # the rate stays out of the in-hand catalogue for a stated reason, not by omission
    assert "wrong clonality" in r["why_it_stays_out_of_the_catalogue"]
    # and a row it cannot reach is not claimed
    assert "reached-is-not-engaged" in r["the_fluid_row_is_NOT_claimed"]


def test_the_complete_response_depth_rests_on_a_declared_detection_floor():
    lo, hi = lr.kill_implied_by_the_complete_responses()
    assert lo < hi, "a detection floor that is not measured is a range, not a point"
    assert lr.MRI_DETECTS_RESIDUAL_MM[0] < lr.MINIMUM_ELIGIBLE_LESION_MM
