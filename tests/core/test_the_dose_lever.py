"""The oral dose is the lever a barrier-opening route was standing in for."""

import pytest

from canine_dsp.core import the_dose_lever as d


def test_the_level_is_read_only_between_the_two_measured_doses():
    assert d.level_multiple(0.5) == 1.0
    assert d.level_multiple(1.0) > 2.0, "the measured level rises faster than the dose"
    for outside in (0.4, 1.1):
        with pytest.raises(ValueError):
            d.level_multiple(outside)


def test_more_dose_buys_margin_and_costs_survivability_and_the_two_never_meet():
    """Asserted as the trade, not as a count: the margin rises with dose, the share of the harm
    priors inside the budget falls with it, and no point on the measured segment reaches zero."""
    v = d.verdict(n=400)
    rows = v["rows"]
    best = [r["margin_per_day_by_cells_lost_reading"][1.0] for r in rows]
    assert best == sorted(best) and best[0] < 0 < best[-1]
    surv = [r["survivable"] for r in rows]
    assert surv[0] > surv[-1]
    assert not v["any_dose_reaches_zero"]
    assert all(r["margin_per_day_by_cells_lost_reading"][1.0] < r["needed_per_day"] for r in rows)
    # the two ends are measurements and the interior is labelled as interpolation
    assert [r["measured_dose"] for r in rows] == [True, False, False, False, True]
    assert "INTERPOLATION" in v["how_the_level_is_read"]
    assert "not deep enough" in v["why_open"]


def test_the_default_reading_is_not_the_flattering_end_and_moving_it_moves_figures():
    # the bracket's ends are a free-level cap and the measurement; the default is neither
    low, measured = d.level_multiple_bounds(0.75)
    mid = d.level_multiple(0.75)
    assert low < mid < measured
    assert d.WHERE_THE_DEFAULT_SITS == "middle"
    # and the default is read at call time: a default bound at definition time cannot be moved,
    # which is how this one sat at the measured end while reporting a bracket
    moved = d.what_the_default_moves()["by_where_the_bracket_is_read"]
    logs = [moved[w]["alpha_needed_per_gy"]["logs_the_tablets_remove"]
            for w in ("low", "middle", "measured")]
    assert logs[0] < logs[1] < logs[2], "moving the default changed nothing, so it is still bound early"
    # the figures reported at the measured end were the favourable ones
    assert (moved["measured"]["alpha_needed_per_gy"]["robustness_in_the_class_prior"]
            > moved["middle"]["alpha_needed_per_gy"]["robustness_in_the_class_prior"])
