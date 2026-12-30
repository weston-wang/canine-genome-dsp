"""The invading-edge Monte Carlo: priors are stated, the run is reproducible, and it reduces to
the deterministic model at a point."""

from canine_dsp import pkpd
from canine_dsp.core import edge_monte_carlo as emc
from canine_dsp.core import microtubule_route as mr


def test_every_prior_states_bounds_and_basis():
    for p in emc.PRIORS:
        assert p.low < p.high
        assert p.shape in ("uniform", "log-uniform")
        assert p.grade in ("measured range", "mechanistic bound", "judgement")
        assert len(p.basis) > 40


def test_unknowns_without_a_range_are_named_not_drawn():
    drawn = {p.name for p in emc.PRIORS}
    assert "exposure in a dog relative to the mouse study" in emc.NOT_DRAWN
    assert not drawn & set(emc.NOT_DRAWN)


def test_point_draw_reproduces_the_deterministic_worst_margin():
    d = pkpd.PARAMS["rgn3067"]
    x = {"fu_plasma": d.fraction_unbound, "kp_uu": 1.0, "ic50_nM": d.ic50_nM,
         "assay_days": d.assay_days}
    k = emc._kill(x, 1.0)
    worst = min(emc._margins(emc.PARENCHYMA, k, 0.80, pkpd.GROWTH_PER_DAY, 1.0))
    assert abs(worst - mr.derived_worst_margin(emc.PARENCHYMA)) < 1e-9


def test_run_is_reproducible_and_a_probability():
    a, b = emc.run(n=1500), emc.run(n=1500)
    assert a == b
    assert 0.0 < a["invading_edge"]["p_every_route_closes"] < 1.0
    assert (a["spinal_fluid"]["p_every_route_closes"]
            >= a["invading_edge"]["p_every_route_closes"])


def test_potency_in_the_target_cells_dominates_the_variance():
    share = emc.run(n=4000)["variance_share_edge"]
    assert next(iter(share)) == "ic50_nM"
    assert share["ic50_nM"] > share["fu_plasma"]


def test_more_exposure_never_lowers_the_probability():
    lo = emc.run(n=1500, exposure_multiple=0.5)["invading_edge"]["p_every_route_closes"]
    hi = emc.run(n=1500, exposure_multiple=2.0)["invading_edge"]["p_every_route_closes"]
    assert hi > lo
