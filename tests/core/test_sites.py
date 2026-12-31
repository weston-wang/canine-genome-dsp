"""Every anatomical site, not only the two brain compartments."""

from canine_dsp.core import catalogue as cat
from canine_dsp.core import sites


def test_the_model_used_to_hold_only_brain_compartments():
    """THE REGRESSION GUARD. An absent site reads as closed and is not."""
    assert cat.COMPARTMENTS == (cat.PARENCHYMA, cat.LEPTOMENINGEAL)
    assert len(sites.SITES) >= 7
    for s in sites.SITES:
        assert s.key in cat.SMALL_MOLECULE_ACCESS, f"{s.key} cannot be computed at all"
        assert s.key in cat.ANTIBODY_ACCESS and s.key in cat.CELL_ACCESS
        assert len(s.basis) > 80 and s.share_bmd and s.share_fcr


def test_the_line_is_built_on_the_rarest_site():
    """Stated in the module docstring because it reframes every verdict this line has reported."""
    d = sites.__doc__
    assert "0.8%" in d and "1.7%" in d
    assert "36136714" in d, "the 654-dog site distribution must be cited"


def test_every_site_is_decided_by_arithmetic_and_not_by_a_table():
    rows = sites.verdicts()
    assert len(rows) == len(sites.SITES) + 2
    for r in rows:
        assert r["margins"] and all(isinstance(v, float) for v in r["margins"].values())
        assert ("CLOSED" in r["verdict"]) == all(v > 0 for v in r["margins"].values())


def test_the_delivery_procedure_does_not_leave_the_skull():
    """A peripheral site gets no ultrasound gain, so its kill must be built without one."""
    assert "NO delivery" in sites.site_kill.__doc__ or "no delivery gain" in sites.site_kill.__doc__
    # And the perfused site must still beat the leptomeningeal compartment on exposure, because
    # unbound plasma is larger than spinal fluid. That is the fact the whole argument turns on.
    assert sites._mebendazole_unbound_nM(100) > 8.0
    assert "free fraction" in sites.THE_FREE_FRACTION_CHECK
    assert "37701529" in sites.THE_FREE_FRACTION_CHECK


def test_what_the_non_brain_verdicts_rest_on_is_stated_not_hidden():
    r = sites.what_carries_the_non_brain_sites()
    # Only the two best-access sites survive losing the one non-tubulin agent, and only at fold 1.
    assert set(r["sites_that_still_close_at_any_fold"]) == {
        sites.PERFUSED_SOFT_TISSUE, sites.MARROW_SITE}
    assert "rests on marizomib" in r["verdict"]


def test_the_growth_bar_is_flagged_as_brain_derived():
    r = sites.the_growth_bar_is_brain_derived()
    assert r["bar_per_day"] > cat.GROWTH_PER_DAY
    # Three sanctuary-or-diffusion-limited sites plus the uvea open if the bar is wrong.
    assert sites.BONE in r["sites_that_open"]
    assert sites.RETINAL_VITREAL in r["sites_that_open"]


def test_every_thin_site_has_a_closure_on_the_delivery_axis_and_its_cost_named():
    for key, d in sites.THIN_SITES_AND_HOW_THEY_CLOSE.items():
        assert key in sites.SITES_BY_KEY
        assert len(d["closure_on_the_delivery_axis"]) > 80
        assert "NOT yet wired" in d["what_it_costs"], (
            "a procedure must be charged as a drug on this line; an unwired closure says so")


def test_the_marrow_site_is_not_claimed_as_closed_in_the_same_sense():
    d = sites.THE_MARROW_SITE_IS_A_DIFFERENT_KIND_OF_PROBLEM
    assert "BINDING TOXICITY ORGAN" in d["finding"]
    assert d["status"].startswith("NOT a closed route")
    assert "correlation" in d["why_the_margin_still_closes"].lower()
