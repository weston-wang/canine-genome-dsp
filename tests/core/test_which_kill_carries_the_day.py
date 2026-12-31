"""Which extinction days rest on a cells-lost endpoint, and which on a response rate."""

from canine_dsp.core import which_kill_carries_the_day as wk


def test_both_counts_stand_and_neither_may_be_quoted_alone():
    r = wk.both_readings()
    assert r["rows_clearing_INCLUDING_the_response_derived_kill"] == 6
    assert r["rows_clearing_ON_CELLS_LOST_EVIDENCE_ALONE"] == 0
    assert "ZERO" in r["the_correction"] and "Both counts stand" in r["the_correction"]


def test_the_strict_count_fails_by_the_narrowest_margin_on_this_line():
    r = wk.both_readings()
    assert r["how_far_short_the_best_row_is"] == "3.4%", (
        "if this moves, the headline moves with it and must be rewritten rather than inherited")
    assert r["best_cells_lost_margin_per_day"] < r["clearing_threshold_per_day"]


def test_the_gate_was_all_or_nothing_on_a_sum():
    """One qualifying agent permitted the whole margin, including two terms the gate refuses at the
    door. The right form is per-term."""
    assert "all-or-nothing gate on a quantity that is a SUM" in wk.both_readings()[
        "why_the_gate_let_it_through"]


def test_the_marrow_is_a_catalogue_problem_and_not_a_potency_one():
    c = wk.the_ceiling_at_each_site()
    assert c["marrow_as_a_tumour_site"]["agents_credited"] == ()
    assert "CEILING BELOW REQUIREMENT" in c["marrow_as_a_tumour_site"]["verdict"]
    assert "UNDERSTATES" in c["marrow_as_a_tumour_site"]["verdict"]
    assert "DELIVERED BELOW THE CEILING" in c["sites_other_than_marrow"]["verdict"]


def test_closed_now_means_zero_and_a_held_route_is_open():
    """Wes, 2026-12-31. One condition, one number; the coverage-versus-depth split was ours."""
    assert "reach zero inside a course the dog survives" in wk.CLOSED_MEANS_ZERO
    assert "a route that is held is OPEN" in wk.CLOSED_MEANS_ZERO


def test_the_two_reasons_a_route_is_open_call_for_opposite_work():
    w = wk.WHY_EACH_OPEN_ROUTE_IS_OPEN
    assert set(w) == {"NOT REACHABLE", "NOT DEEP ENOUGH"}
    assert "different MECHANISM" in w["NOT REACHABLE"]["means"]
    assert "persistence, schedule or window" in w["NOT DEEP ENOUGH"]["means"]
    assert "CATALOGUE problem" in w["NOT REACHABLE"]["on this line"]
    assert "3.4%" in w["NOT DEEP ENOUGH"]["on this line"]


def test_the_strict_gap_is_priced_three_ways_and_two_are_not_pharmacological():
    r = wk.what_closes_the_three_point_four_per_cent()
    assert r["a_longer_course"]["extra_days_over_the_documented_window"] < 11
    assert "CANNOT BE SCORED EITHER WAY" in r["a_longer_course"]["verdict"], (
        "the budget has no exposure dimension, so it can neither afford nor refuse ten more days")
    assert 1.5 < r["a_deeper_resection"]["fold_deeper_debulk_needed"] < 2.0
    assert r["more_kill"]["extra_per_day_needed"] == 0.002
    assert "residual" in r["which_to_pursue"]
