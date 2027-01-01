import math

from canine_dsp.core import optimise as opt
from canine_dsp.core import select_on_reaching_zero as sz


def test_the_margin_objective_is_flat_in_every_agent_whose_value_is_not_a_rate():
    r = sz.the_test_every_line_runs(restarts=3)
    assert all(r["the_margin_objective_is_exactly_flat_in_each"].values()), (
        "the defect is flatness, not a low dose: if the margin objective can see these at all, the "
        "finding this module rests on has changed")


def test_the_corrected_objective_takes_an_agent_that_works_by_ending():
    """The test every line runs. The operation removes 2.5 logs once and supplies no rate."""
    r = sz.the_objective_as_it_should_read(restarts=4)
    robust = r["by_objective"]["soonest to zero across 90% of the radiosensitivity prior"]
    assert robust["one_time_agents"]["resection"] > 0.0
    assert robust["one_time_agents"]["field"] > 0.0
    # and it does not pay for them by abandoning the drugs
    assert robust["worst_margin_per_day"] > 0.0
    assert robust["holds_across_90_percent_of_the_prior"]


def test_selecting_at_the_central_estimate_is_what_goes_wrong_and_it_is_shown():
    r = sz.the_objective_as_it_should_read(restarts=4)
    central = r["by_objective"]["soonest to zero at the central radiosensitivity"]
    # the field alone covers the burden at the centre, so the drugs are dropped and the margin turns
    # negative -- correct there, worthless at the bottom of the prior, and the guard says which
    assert central["worst_margin_per_day"] < 0.0
    assert central["holds_across_90_percent_of_the_prior"] is False


def test_the_quantile_is_solved_rather_than_sampled():
    lo, hi = sz.rd.graft.ALPHA_PER_GY
    assert math.isclose(sz.alpha_at_the_quantile(1.0), lo)
    assert math.isclose(sz.alpha_at_the_quantile(0.0), hi)
    # monotone: asking for more of the prior asks for a lower radiosensitivity
    assert sz.alpha_at_the_quantile(0.9) < sz.alpha_at_the_quantile(0.5)


def test_a_field_is_not_instant():
    x = {**{k: sum(v) / 2 for k, v in opt.BOUNDS.items()}, "resection": 1.0, "field": 1.0,
         "window_fraction": 0.0}
    assert sz.day_of_zero(x) >= sz.rd.COURSE_DAYS, (
        "logs delivered by a course cannot be removed before the course ends")


def test_the_five_dose_variables_do_not_move_and_that_is_reported_as_a_result():
    r = sz.does_the_chosen_point_move(restarts=4)
    assert r["the_five_dose_variables_are_unchanged"] is True, r[
        "dose_variables_that_moved_under_the_adopted_objective"]
    # and the central reading, which is NOT adopted, does move them -- so the guard proves the
    # distinction rather than asserting it
    assert r["dose_variables_that_moved_under_the_central_reading"] != {}
    assert r["verdict"].startswith("THE DOSES DO NOT MOVE")
