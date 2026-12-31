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
