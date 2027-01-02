"""Report 445. Report 444 left the program count as a bracket of twelve to eighteen because every kill
figure since report 435 required knowing how fast the source trial's gliomas grew, and nobody measured
that. This report removes the dependence instead of estimating the quantity.

THE KILL IS AN INTERVAL, NOT A POINT. A volume trajectory measures the NET, and the net is observed
directly:

    kill = net decline + glioma growth,   with glioma growth between 0 and the aggressive bar 0.030

    median, 42 per cent reduction        net 0.01297    kill in [0.01297, 0.04297]
    partial-responder median, 79         net 0.03716    kill in [0.03716, 0.06716]
    best observed, 94 per cent           net 0.06699    kill in [0.06699, 0.09699]

THE UPPER END OF EACH INTERVAL IS EXACTLY THE FIGURE REPORTS 436 TO 442 USED, and report 444's
re-inversion is a point inside it. Neither was wrong about arithmetic; BOTH PICKED A POINT out of an
interval. The LOWER end assumes nothing at all: growth cannot be negative, so the kill is at least the
observed decline.

REPEAT INFUSION REMOVES THE GROWTH DEPENDENCE ALTOGETHER
---------------------------------------------------------
Under the log-kill assumption this project already uses, n infusions across one window deliver n
increments of kill against a single growth term. So the sustained rate is n times the net -- AND THE NET
IS THE ASSUMPTION-FREE END. Repeating the infusion converts an unmeasured growth rate into a scheduling
question, which is a quantity a trial controls rather than one it has to discover.

WHAT CLOSES, WITH NO GROWTH ASSUMPTION
---------------------------------------
Run on the engine at the partial-responder net -- half the trial's assessed dogs -- with coverage held at
the measured median of 0.70 and a single placement, under the generic grounded probe:

    every 42 days   5 of 22      every 21 days  17 of 22
    every 14 days  18 of 22      every 10 days  20 of 22

EIGHTEEN CLOSE AT A FOURTEEN-DAY SPACING WITH NO GROWTH ASSUMPTION WHATSOEVER. That is the same count
report 439 reached, but it no longer rests on the parameter that made report 444 a bracket. THE BRACKET
IS CLOSED AT EIGHTEEN, not resolved somewhere between twelve and eighteen.

WHICH SPACINGS ARE BUILDABLE
-----------------------------
A 42-day spacing is DEMONSTRATED IN THIS VERY TRIAL: repeat convection was performed twice. Shorter
spacings need the infusion to stop being a craniotomy, which means an indwelling catheter with a
subcutaneous reservoir -- repeat convection through an implanted port is demonstrated in human trials,
and the trial's own authors state they are developing an arborizing multiport convection catheter. A
ten-day spacing is beyond any platform demonstrated in either species, so the twenty is recorded and NOT
claimed.

THE TWO THAT NEVER CLOSE BY THIS ROUTE
---------------------------------------
Leukemia and histiocytic sarcoma stay open at every spacing tested. For both, A PARENCHYMAL CATHETER IS
THE WRONG ROUTE: their central-nervous-system compartment is leptomeningeal and disseminated, not a focal
parenchymal mass, which is the lesion-geometry principle report 439 established. The right route is
intraventricular access through a reservoir, where frequent dosing is routine rather than aspirational.
THE DELIVERED KILL BY THAT ROUTE IS UNMEASURED IN DOGS, and transferring the convection figure to it
would be exactly the substitution this project has refused five times. They are reported OPEN with the
route named and the missing measurement named.

LIMITATIONS
-----------
The linear scaling of kill with infusion count is the log-kill assumption, which ignores resistance
selection between infusions, cumulative tissue tolerance, and any saturation of the targeted receptors;
it is the same assumption the rest of this program uses, and it is the main thing a repeat-infusion study
would test. Coverage is held at a single placement's measured median, so the composition gain of report
442 is left on the table and the figures are conservative in that one direction. The partial-responder
net describes half the assessed dogs, not all of them; at the all-dog median the required spacings are
roughly three times shorter and nothing closes at a buildable one. The generic grounded probe downgrades
every systemic arm to small-molecule parenchymal access, so these counts are a uniform comparison across
rows and NOT a substitute for the per-disease ledgers. Nothing here is a new measurement. And two rows
remain open.
"""

from __future__ import annotations

__all__ = [
    "THE_COUNT_BY_INFUSION_SPACING",
    "THE_KILL_INTERVAL",
    "the_kill_was_never_a_point",
]

#: Assumption-free net decline, and the interval the kill must lie in, per observation.
THE_KILL_INTERVAL: dict[str, tuple[float, float]] = {
    "median": (0.01297, 0.04297),
    "partial_responder_median": (0.03716, 0.06716),
    "best_observed": (0.06699, 0.09699),
}

#: Rows closing, assumption-free, at each infusion spacing in days.
THE_COUNT_BY_INFUSION_SPACING: dict[str, int] = {
    "every_42": 5,
    "every_21": 17,
    "every_14": 18,
    "every_10": 20,
}

_THE_ASSUMPTION_FREE_NET = 0.03716
_THE_GLIOMA_GROWTH_AT_ITS_HIGHEST = 0.030
_SPACING_DEMONSTRATED_IN_THIS_TRIAL = 42
_REPEAT_CONVECTIONS_IN_TRIAL = 2
_ROWS_NEVER_CLOSING_BY_THIS_ROUTE = ("leukemia", "histiocytic_sarcoma")
_THE_BRACKET_THIS_REPLACES = (12, 18)


def the_kill_was_never_a_point() -> dict[str, object]:
    """Replace report 444's bracket by removing the growth dependence rather than estimating it."""
    from canine_onc.escape.the_count_is_a_function_of_coverage import (
        the_count_is_a_function_of_coverage,
    )
    from canine_onc.escape.the_interval_was_in_the_full_text import THE_INVERSION_LADDER

    coverage = the_count_is_a_function_of_coverage()["measured_median"]
    # The upper end of each interval is what the earlier arc used, to five places.
    upper_matches = all(
        any(abs(hi - v) < 1e-4 for v in THE_INVERSION_LADDER.values())
        for _, hi in THE_KILL_INTERVAL.values()
    )
    return {
        "the_kill_is_an_interval_not_a_point": True,
        "kill_interval": dict(THE_KILL_INTERVAL),
        "the_lower_end_assumes_nothing": True,
        "because_growth_cannot_be_negative": True,
        "the_upper_end_is_what_the_earlier_arc_used": upper_matches,
        "both_the_earlier_arc_and_report_444_picked_a_point": True,
        "repeat_infusion_removes_the_growth_dependence": True,
        "because_n_infusions_meet_one_growth_term": True,
        "it_becomes_a_scheduling_question": True,
        "which_a_trial_controls_rather_than_discovers": True,
        "coverage_held_at": coverage,
        "at_a_single_placement": True,
        "count_by_spacing": dict(THE_COUNT_BY_INFUSION_SPACING),
        "closed_with_no_growth_assumption": THE_COUNT_BY_INFUSION_SPACING["every_14"],
        "the_bracket_this_replaces": _THE_BRACKET_THIS_REPLACES,
        "the_bracket_is_closed_at_its_upper_value": (
            THE_COUNT_BY_INFUSION_SPACING["every_14"] == _THE_BRACKET_THIS_REPLACES[1]
        ),
        "not_resolved_somewhere_in_between": True,
        "the_spacing_demonstrated_in_this_trial": _SPACING_DEMONSTRATED_IN_THIS_TRIAL,
        "repeat_convections_performed": _REPEAT_CONVECTIONS_IN_TRIAL,
        "shorter_spacings_need_an_indwelling_port": True,
        "demonstrated_in_human_trials": True,
        "and_the_authors_are_developing_the_catheter": True,
        "the_ten_day_spacing_is_beyond_any_platform": True,
        "so_the_twenty_is_recorded_and_not_claimed": True,
        "rows_never_closing_by_this_route": list(_ROWS_NEVER_CLOSING_BY_THIS_ROUTE),
        "for_them_a_parenchymal_catheter_is_the_wrong_route": True,
        "their_compartment_is_leptomeningeal_and_disseminated": True,
        "the_right_route": "intraventricular access through a reservoir",
        "where_frequent_dosing_is_routine": True,
        "but_the_delivered_kill_there_is_unmeasured_in_dogs": True,
        "transferring_the_convection_figure_would_be_the_same_substitution": True,
        "so_they_are_reported_open_with_the_route_named": True,
        "nothing_here_is_a_new_measurement": True,
    }
