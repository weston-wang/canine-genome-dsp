"""Tests for the constrained-optimization recast and the separate mortality ledger."""

from canine_dsp import hsa_optimize as o


def test_the_optimum_is_interior_and_off_the_enumerated_grid():
    r = o.solve(shared_marrow=True)
    assert r["success"]
    # dose fractions the 240-schedule integer grid could not express
    assert 0.0 < r["dose_fraction_epigenetic"] < 1.0
    assert 0.0 < r["dose_fraction_radioligand"] < 1.0
    # every organ stays inside the budget
    for load in r["loads"].values():
        assert load <= o.BUDGET + 1e-6


def test_exactly_one_organ_constraint_binds_and_the_rest_price_at_zero():
    prices = o.shadow_prices(shared_marrow=True)["prices"]
    assert prices["marrow"]["binding"] is True
    assert prices["marrow"]["price_per_point_of_budget"] > 0.5
    for axis in ("inflammation", "immune", "bladder"):
        assert prices[axis]["binding"] is False
        assert prices[axis]["price_per_point_of_budget"] == 0.0


def test_an_agent_cannot_buy_its_whole_effect_from_one_day_of_dosing():
    import numpy as np
    long = np.array([0.5, 540.0, 0.0, 0.0, 72.0, 2.0])
    short = np.array([0.5, 1.0, 0.0, 0.0, 72.0, 2.0])
    assert o._worst_margin(long) > o._worst_margin(short)


def test_the_activator_duration_is_bounded_by_evidence_not_left_free():
    r = o.solve(shared_marrow=True)
    assert r["activator_weeks"] <= 72
    assert "101 weeks" in o.WHAT_THE_OPTIMIZER_FOUND["caution"]


def test_mortality_is_a_separate_ledger_and_excludes_what_is_not_in_the_programme():
    m = o.mortality()
    assert len(m["components_with_canine_exposure"]) == 2       # one eBAT cycle, the activator
    assert 0.05 < m["upper_bound_on_treatment_death"] < 0.15
    assert "UPPER BOUND" in m["reading"]
    assert "no canine exposure" in m["not_counted"]
    assert "cannot" in m["why_separate"]


def test_the_repo_name_collision_is_flagged():
    w = o.WHERE_A_RICHER_MODEL_WOULD_OVERBUILD
    assert "NOT a Lotka-Volterra" in w["a_name_collision_worth_flagging"]
    assert w["constrained_optimization"].startswith("WORTH DOING")
    assert w["markov_or_hidden_semi_markov_latent_states"].startswith("OVERBUILD")


def test_the_missing_trial_cuts_against_the_closing_agent():
    k = o.WHICH_WAY_THE_FLAT_PRIOR_CUT_FOR_THE_CLOSING_AGENT
    assert k["answer"].startswith("AGAINST IT")
    assert "ceiling" in k["what_was_not_done"]


def test_the_central_estimate_optimum_is_unsafe_and_the_chance_constrained_one_is_lower():
    cc = o.solve_chance_constrained(0.90)
    assert cc["success"]
    central = cc["central_estimate_optimum_for_comparison"]
    # the central optimum sits on the line, so it breaks the budget once uncertainty is carried
    assert central["its_marrow_at_the_90th_percentile"] > o.BUDGET
    # the prescribable dose is much lower than the central-estimate one
    assert cc["dose_fraction_epigenetic"] < central["dose_fraction_epigenetic"] / 2
    assert cc["marrow_at_the_90th_percentile"] <= o.BUDGET + 1e-6


def test_the_interaction_is_load_bearing_on_this_line_unlike_the_histiocyte_one():
    t = o.INTERACTION_TEST
    swing = (t["fully_independent"]["cleared_in_the_corner"]
             - t["fully_redundant"]["cleared_in_the_corner"])
    assert swing > 0.2
    assert "LOAD-BEARING" in t["verdict"]
    assert "45" in o.LOTKA_VOLTERRA_COEFFICIENT_COUNT["breakdown"]


def test_the_latent_state_argument_is_checked_rather_than_borrowed():
    t = o.LATENT_STATE_TEST
    assert "conserves cells" in t["the_analytic_argument"]
    # it holds outside the corner and fails inside it; both are stated
    assert "outside the corner" in t["where_it_holds"]
    assert "INSIDE the corner" in t["where_it_fails"]
