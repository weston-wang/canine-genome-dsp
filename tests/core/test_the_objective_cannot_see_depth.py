"""The optimiser maximises a margin; the bar is depth against a window."""

from canine_dsp.core import the_objective_cannot_see_depth as o


def test_the_objective_reads_no_window_and_no_burden():
    r = o.what_the_objective_reads()
    assert r["reads_a_margin"] and not r["reads_a_window_or_a_burden"]
    assert r["which_of_them_buy_depth_or_time"] == ()


def test_a_depth_agent_takes_a_zero_dose_under_the_margin_objective():
    """The lymph node line's defect, reproduced here. If this ever fails the objective has been
    given a depth term and the selection must be re-run, not assumed unchanged."""
    r = o.offer_a_depth_agent()
    assert r["margin_objective_is_flat_in_the_agent"]
    assert r["dose_the_margin_objective_takes"] == 0.0
    assert r["dose_the_clearing_objective_takes_of_a_DEPTH_agent"] == 1.0
    assert r["day_of_zero_without_and_with_it"][1] < r["day_of_zero_without_and_with_it"][0]


def test_the_two_objectives_pick_the_same_doses_because_the_menu_has_no_depth_agent():
    r = o.what_the_programme_becomes_under_the_clearing_objective()
    assert r["same_point_as_the_margin_objective"] and r["a_neighbour_reaches_zero_sooner"] == []


def test_term_by_term_only_one_agent_enters_a_depth_sum():
    """Mebendazole's potency is a viability reading, the class refused for the other agent until its
    apoptosis data were read. The per-term rule was applied to one agent of two."""
    s = o.the_strict_reading_term_by_term()
    assert s["rows_reaching_zero"] == 0
    assert s["best_row_per_day"] < 0.25 * s["threshold_per_day"]
    assert s["the_figure_this_replaces"] == "3.4%"
    for row in s["rows"].values():
        assert row["term_by_term"] <= row["as_reported"] + 1e-9 or row["as_reported"] < 0.01
    assert "NOT" in s["what_would_restore_mebendazole"]


def test_the_forward_construct_is_resolved_on_the_larger_shortfall():
    f = o.what_a_forward_construct_must_now_supply()
    assert all(0.0 <= v["share_of_the_grid_at_or_above"] <= 1.0 for v in f.values())
    assert min(v["potency_needed_per_day"] for v in f.values()) > 0.04
