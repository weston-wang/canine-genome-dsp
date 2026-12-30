"""Toxicity is a hard gate: no programme is reported as closing without passing it."""
from canine_dsp import hsa_toxicity as t

R = t.closing_programmes()
A, B, C, D = (R[p.name] for p in t.PROGRAMMES)


def test_a_year_of_the_kinase_pair_fails_the_budget_on_what_is_actually_documented():
    assert A["toxicity"]["passes"] is False and B["toxicity"]["passes"] is False
    year = A["toxicity"]["phases"]["induction year"]
    assert year["marrow"]["expected"] > 0.8 and year["kidney and blood pressure"]["expected"] > 0.8


def test_a_programme_that_fails_toxicity_is_never_reported_as_closing():
    for r in (A, B):
        assert r["closes"] is False


def test_the_forward_path_passes_toxicity_in_every_phase():
    for r in (C, D):
        assert r["toxicity"]["passes"] is True
        for row in r["toxicity"]["phases"].values():
            for axis in row.values():
                assert axis["expected"] <= t.BUDGET


def test_the_forward_path_shrinks_the_visible_clone_across_the_space_and_growth_cancels():
    assert C["margin"]["share_visible_clone_shrinks"] > 0.98
    assert D["margin"]["share_visible_clone_shrinks"] > 0.999
    assert D["margin"]["share_invisible_clone_shrinks"] > 0.7
    assert A["margin"]["share_invisible_clone_shrinks"] == 0.0


def test_the_worst_corner_is_named_not_hidden():
    assert D["margin"]["worst_corner_closes"] is False
    assert D["closes"] is False
    w = t.what_closes_the_worst_corner()
    assert len(w["closes_if_any_one_of"]) == 4


def test_unbacked_loads_are_named():
    assert "macrophage activator (L-MTP-PE), 8 weeks" in D["toxicity"]["agents_on_an_unbacked_load"]
    assert "doxorubicin alternating lomustine" in A["toxicity"]["agents_on_an_unbacked_load"]
