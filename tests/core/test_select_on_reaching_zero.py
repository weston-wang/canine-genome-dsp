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
    # it leans on the field, which covers the burden AT THE CENTRE and not at the bottom of the
    # prior, so the point it returns is exactly the one the robustness test rejects
    assert central["one_time_agents"]["field"] > 0.9
    assert central["one_time_agents"]["resection"] == 0.0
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


def test_the_margin_optimal_point_does_not_even_reach_zero_once_the_departed_route_is_off_the_menu():
    """This REPLACES the guard that asserted the two objectives agree. They do not."""
    r = sz.does_the_chosen_point_move(restarts=4)
    a = sz.the_margin_pick_is_arbitrary_about_clearing()
    assert a["the_margin_answer_depends_on_the_seed"], (
        "the defect is that the margin pick's clearing status is undetermined, not that it is bad")
    assert a["the_clearing_objective_is_at_least_as_reliable"]
    assert r["verdict"].startswith("THE ANSWER CHANGED")


def test_the_route_the_programme_no_longer_gives_cannot_be_bought_by_the_solver():
    from canine_dsp.core import optimise as opt

    b = sz.bounds()
    for k, v in sz.ROUTE_IS_NO_LONGER_GIVEN.items():
        assert b[k] == (v, v), f"{k} must be pinned: optimise._kill still grants its gain"
    free = {k: sum(v) / 2 for k, v in opt.BOUNDS.items()}
    with_route = {**free, "delivery_gain": 5.9, "sessions": 6.0}
    without = {**free, **sz.ROUTE_IS_NO_LONGER_GIVEN}
    assert opt.worst_margin(with_route) > 3 * opt.worst_margin(without), (
        "if this ratio collapses the inflation has been fixed at source and the pin can go")


def test_the_kill_function_may_only_spend_dose_on_agents_the_programme_gives():
    # the same invariant the toxicity ledger already holds, on the other side of the calculation
    r = sz.the_kill_function_reads_the_programmes_agents()
    assert r["clean"], (
        "a variable belonging to an agent the programme no longer gives is still free in the kill "
        f"function: {r['variables_of_a_departed_agent_still_free']}")
    # and the departed route's own variables are pinned rather than merely absent from a search
    assert r["variables_pinned_because_their_agent_departed"] == ["delivery_gain", "sessions"]


def test_the_two_objectives_do_not_agree_once_both_read_the_same_programme():
    # reported because the earlier 'the doses do not move' rested on the inflated comparison
    d = sz.does_the_chosen_point_move(restarts=8)
    assert not d["the_five_dose_variables_are_unchanged"]
    assert "adjuncts" in d["dose_variables_that_moved_under_the_adopted_objective"]
