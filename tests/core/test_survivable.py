"""The toxicity budget as a hard constraint, and closure gated on it."""

import random

from canine_dsp.core import survivable as sv


def test_load_formula_matches_the_stated_bar():
    assert abs(sv.load_from_rate(1 / 3) - 1.0) < 1e-9
    assert sv.load_from_rate(0.0) == 0.0
    assert sv.load_from_rate(0.2) < sv.load_from_rate(0.3)


def test_every_phase_agent_has_a_load_entry():
    for agents in sv.PHASES.values():
        for a in agents:
            assert sv.LOADS[a], a


def test_unbacked_loads_are_labelled_and_swept_not_assumed_zero():
    for loads in sv.LOADS.values():
        for ld in loads:
            assert ld.backing in ("measured in dogs", "measured in people",
                                  "bounded by MTD", "NONE",
                                  "derived from the rate at the studied dose",
                                  "class at MTD, probit-transferred to the half dose",
                                  "class assumption at the budget ceiling")
            if ld.backing == "NONE":
                assert ld.high > ld.low


def test_a_phase_can_be_over_budget_so_the_constraint_bites():
    r = sv.all_phases()
    assert any(not p["survivable_at_worst_case"] for p in r.values())
    assert any(p["share_of_sweep_survivable"] == 0.0 for p in r.values())


def test_gating_never_raises_the_closure_figure():
    for p in sv.PROGRAMMES:
        g = sv.closes_and_survivable(p, n=800)
        assert g["edge_closes_and_survivable"] <= g["edge_closes"]
        assert g["edge_closes_and_survivable"] <= g["survivable"]


def test_closure_falls_as_the_cell_type_gets_less_sensitive():
    f = lambda x: sv.closes_and_survivable(  # noqa: E731
        "RGN3067, forward-looking", n=800, lineage_fold=x)["edge_closes_and_survivable"]
    assert f(0.3) > f(10.0)


def test_draw_tolerable_is_reproducible():
    a = sv.PHASES["hold phase"]
    assert sv.draw_tolerable(a, random.Random(3)) == sv.draw_tolerable(a, random.Random(3))
