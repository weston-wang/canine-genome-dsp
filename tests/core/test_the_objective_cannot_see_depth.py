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


def test_mebendazole_is_admitted_on_its_own_death_readout_and_its_share_is_swept():
    """Excluded for one commit on an abstract; restored on the full text by the rule that admitted
    the proteasome inhibitor. The share of its effect that is cells lost is a bounded unknown."""
    s = o.the_strict_reading_term_by_term()
    assert s["mebendazole_qualifies"] and s["rows_reaching_zero"] == 0
    by = s["by_share_of_mebendazole_kill_that_is_cells_lost"]
    assert all(v["rows_reaching_zero"] == 0 for v in by.values())
    assert by[0.58]["best_row_per_day"] < by[0.82]["best_row_per_day"] < by[1.0]["best_row_per_day"]
    assert s["floor_with_the_agent_excluded"]["best_row_per_day"] < by[0.58]["best_row_per_day"]
    assert "40568681" in o.MEBENDAZOLE_DEATH_READOUT["death_readout"]
    assert "canine" in o.MEBENDAZOLE_DEATH_READOUT["what_it_does_not_show"]


def test_the_optimiser_cannot_select_a_one_time_intervention():
    """The harm is not wrong doses. The objective has no argument through which a resection, a
    conditioning dose, a graft or a longer window could be offered, and the line is short in exactly
    their units. If a one-time intervention is ever added to the decision variables, the objective
    must gain a depth term in the same change: a margin objective would give it a zero dose."""
    r = o.can_the_optimiser_select_a_one_time_intervention()
    assert r["arguments_of_the_objective"] == ("x", "budgets")
    assert r["one_time_interventions_among_them"] == ()
    assert r["what_the_line_is_short_of"]["logs"] > 0
    assert o.offer_a_depth_agent()["dose_the_margin_objective_takes"] == 0.0
    assert not r["selectable"]


def test_the_forward_construct_is_solved_on_both_shortfalls():
    f = o.what_a_forward_construct_must_now_supply()
    g = o.what_a_forward_construct_must_now_supply(which="short_with_the_agent_excluded")
    for site in f:
        assert 0.0 <= g[site]["share_of_the_grid_at_or_above"] <= f[site]["share_of_the_grid_at_or_above"] <= 1.0
