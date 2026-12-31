"""No gate on a test, and every harm filed to the organ it injured."""

from canine_dsp import hsa_no_gates as g
from canine_dsp import hsa_optimize as opt


def test_the_gate_is_replaced_by_the_measured_distribution_not_removed_silently():
    r = g.gate_replaced_by_a_sweep()
    # the sweep reproduces the analytic share, so the prior really is the measured one
    assert abs(r["share_of_dogs_the_gate_would_let_through"] - r["analytic_check"]) < 0.01
    # verdict reported BOTH ways, which is what the standing rule asks for
    assert set(r["verdict_both_ways"]) >= {"ungated", "gated"}
    assert r["verdict_both_ways"]["ungated"] == 1.0
    assert r["verdict_both_ways"]["gated"] == 1.0
    assert r["dominant_unknown"]


def test_the_gate_would_have_been_the_wrong_policy_even_if_it_mattered():
    r = g.gate_replaced_by_a_sweep()
    gated = r["vaccine_effect_retained_under_the_gate"]
    ungated = r["vaccine_effect_retained_if_everyone_is_dosed_after_the_block"]
    assert ungated["mean"] > gated * 5          # dosing everyone keeps far more effect
    assert ungated["10th_percentile"] > 0.8     # even at the bad tail
    assert gated < 0.2                          # the gate admits very few dogs


def test_only_mechanism_named_axes_were_misfiled():
    misfiled = [a for a in g.AXIS_AUDIT if not a["is_that_an_organ"]]
    ok = [a for a in g.AXIS_AUDIT if a["is_that_an_organ"]]
    assert len(misfiled) == 3 and len(ok) == 2
    for a in misfiled:
        assert "MISFILED" in a["finding"] or "CATEGORY ERROR" in a["finding"]
    for a in ok:
        assert "CORRECTLY FILED" in a["finding"]


def test_neither_refiling_prior_is_swept_flat_and_each_states_a_direction():
    for k in ("checkpoint_share_that_is_a_marrow_event",
              "activator_share_that_is_a_marrow_event"):
        p = g.REFILING_PRIORS[k]
        assert p["prior"].startswith("Beta")
        assert p["anchor"] and p["direction"]
    assert "SKEWED LOW" in g.REFILING_PRIORS["activator_share_that_is_a_marrow_event"]["prior"]
    assert "flat" in g.REFILING_PRIORS["activator_share_that_is_a_marrow_event"]["direction"]


def test_refiling_conserves_load_rather_than_inventing_it():
    r = g.refile_by_injured_organ()
    # the axes of cause must LOSE what marrow gains
    assert r["immune_axis_after"]["median"] < 0.283
    assert r["inflammation_axis_after"]["median"] < 0.228
    assert r["marrow_axis_after"]["median"] > 0.33
    assert "CONSERVES LOAD" in g.REFILING_PRIORS["conservation"]


def test_refiling_breaks_the_recorded_table_and_the_programme_pays_in_dose():
    r = g.refile_by_injured_organ()
    assert r["share_of_the_prior_where_marrow_still_fits_the_budget"] == 0.0
    a = r["how_the_programme_absorbs_it"]
    assert a["marrow_budget_left_for_the_drugs"] < opt.BUDGET
    assert a["closing_agent_dose"] < 0.43
    assert a["margin"] > 0                     # survivable, and still shrinking
    # and it must say it replaces rather than stacks with the earlier correction
    assert "REPLACES" in r["supersedes_not_stacks"]


def test_the_trend_across_the_three_corrections_is_recorded():
    t = g.refile_by_injured_organ()["the_trend_that_is_the_real_finding"]
    for v in ("0.330", "0.218", "0.183"):
        assert v in t


def test_the_search_for_other_gates_is_recorded_as_searched():
    assert "Searched this line" in g.NO_OTHER_GATES
    assert "only decision gate" in g.NO_OTHER_GATES
