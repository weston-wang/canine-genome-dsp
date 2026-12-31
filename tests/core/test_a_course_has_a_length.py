"""Two checks a ten-year figure needs: can the budget price a long course, and does slow help?"""

from canine_dsp.core import a_course_has_a_length as c


def test_the_budget_cannot_price_a_long_course_and_says_so_rather_than_inventing_a_rate():
    r = c.does_the_budget_take_a_course_length()
    assert not r["the_budget_can_price_a_long_course"]
    assert r["parameters_that_are_about_time"] == []
    assert "Refused rather than decomposed" in r["verdict"]
    assert "no live consequence" in " ".join(r) or "why_it_has_no_live_consequence_on_this_line" in r


def test_a_slower_tumour_helps_here_which_is_the_opposite_of_the_spleen_line():
    r = c.does_a_slower_tumour_help()
    assert r["a_slower_tumour_is_better"]
    assert (r["rows"]["half as fast"]["ten_year_requirement_per_day"]
            < r["rows"]["the measured bar"]["ten_year_requirement_per_day"])


def test_the_inversion_is_named_rather_than_the_line_declared_clean():
    """The margin rises by LESS than the bar falls, and the gap is the arrest term."""
    r = c.does_a_slower_tumour_help()["the_inversion_exists_in_miniature"]
    assert r["margin_a_purely_absolute_kill_would_give"] > r["margin_actually_computed"]
    assert "MULTIPLIES growth" in r["the_gap_is_the_arrest_term"]


def test_the_budget_refuses_a_course_length_materially_off_the_measured_one():
    """Blood's handling, adopted rather than reinvented: refuse, do not answer with an unchanged load."""
    import pytest

    assert c.price_a_course_of(288.0)["priceable"], "ten extra days is inside the tolerance"
    with pytest.raises(c.CourseLengthNotPriceable):
        c.price_a_course_of(3650.0)
    with pytest.raises(c.CourseLengthNotPriceable):
        c.price_a_course_of(30.0), "the error runs both ways"
    assert "window is the limit, not the budget" in c.price_a_course_of(280.0)["why_that_is_honest_here"]
