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
        assert "WIRED" in d["what_it_costs"], (
            "a procedure must be charged as a drug on this line, and these now are")


def test_the_marrow_site_is_not_claimed_as_closed_in_the_same_sense():
    d = sites.THE_MARROW_SITE_IS_A_DIFFERENT_KIND_OF_PROBLEM
    assert "BINDING TOXICITY ORGAN" in d["finding"]
    assert "correlation" in d["why_the_margin_still_closes"].lower()


def test_the_two_marrow_gates_are_one_constraint_and_coupling_costs_something():
    """Scoring them side by side credited a combination of kill and tolerance that cannot co-occur."""
    coupled = sites.marrow_site_coupled(n=4000)
    # The marrow bar is the only one of the seven above the brain's.
    assert coupled["bar_per_day"] > 0.055
    assert sites.derived_bar_verdicts()["the_only_bar_above_the_brain_bar"] == [sites.MARROW_SITE]
    # Coupling must COST share, not be a relabelling of the same number.
    assert coupled["both_in_the_same_draw"] < 0.60
    fixed = sites.marrow_site_closed_by_dropping_the_marrow_loading_agent(n=4000)
    assert fixed["both_gates_in_the_same_draw"] > coupled["both_in_the_same_draw"]
    assert fixed["margin_on_marizomib_alone"] > 0
    assert "mebendazole" not in " ".join(fixed["agents_kept"])


def test_every_site_with_a_cohort_gets_its_own_bar_and_the_rest_are_swept():
    d = sites.derived_bar_verdicts()
    assert d["sites_that_open_against_their_own_bar"] == []
    # Peripheral presentations take LONGER to kill, so their bars come out BELOW the brain's.
    assert d["derived"][sites.PERFUSED_SOFT_TISSUE]["relative_to_the_brain_bar"] < 1.0
    assert d["derived"][sites.SYNOVIAL]["relative_to_the_brain_bar"] < 0.2
    s = sites.swept_bar_verdicts()
    assert set(s["swept"]) == set(k for k in sites.BARLESS_SITES if k in sites.SITES_BY_KEY)
    # And the honest result: the barless sites do NOT all survive the whole sweep.
    assert s["sites_that_survive_the_whole_sweep"] != list(s["swept"])


def test_the_thin_sites_are_wired_and_the_eye_no_longer_closes_by_removal():
    w = sites.thin_sites_wired(n=3000)
    assert w["the_testis"]["cost_in_treatment_deaths"] > 0, "an operation must cost something"
    assert w["the_testis"]["still_passes_the_standard_of_care_gate"]
    assert w["bone"]["margin_against_its_own_bar"] > 0
    # The eye closes on the systemic programme, with no operation and no local route.
    assert w["the_eye"]["margin_against_its_own_bar"] > 0
    assert "WITHDRAWN" in w["the_eye"]["enucleation"]
    for c in sites.COMPARTMENT_REMOVALS:
        assert "removed" in c.plainly or "not treated" in c.plainly, "say it plainly"


def test_enucleation_is_withdrawn_but_kept_visible():
    """Wes ruled out eye removal, and the evidence agrees: it removed the compartment, not the disease."""
    assert all(c.site != sites.RETINAL_VITREAL for c in sites.COMPARTMENT_REMOVALS)
    withdrawn = sites.WITHDRAWN_COMPARTMENT_REMOVALS
    assert [c.site for c in withdrawn] == [sites.RETINAL_VITREAL]
    assert "17445080" in withdrawn[0].source
    assert "local control is not disease control" in withdrawn[0].plainly


def test_the_eye_now_has_a_derived_bar_because_its_presentation_is_systemic():
    d = sites.derived_bar_verdicts()
    assert sites.UVEAL in d["derived"], "the ocular series supplies the anchor the eye lacked"
    assert d["sites_that_open_against_their_own_bar"] == []
    assert sites.UVEAL not in sites.BARLESS_SITES


def test_a_second_mechanism_exists_outside_the_skull_and_the_unusable_one_is_named():
    d = sites.SECOND_MECHANISM_OUTSIDE_THE_SKULL
    assert len(d["passes"]) >= 2
    lom = d["passes"]["lomustine at a reduced dose"]
    assert "17338159" in lom["evidence"] and "21155191" in lom["evidence"]
    assert "marrow" in lom["where_it_is_admissible"]
    assert "COULD NOT FIND THE SOURCE" in d["a_candidate_i_cannot_use"]["ponatinib"]


def test_the_record_says_the_earlier_verdicts_were_brain_only():
    d = sites.WHAT_THE_EARLIER_VERDICTS_WERE_ABOUT
    assert "BRAIN-ONLY" in d["statement"]
    assert "full_ledger" in d["which_verdicts"]
    assert "enumeration" in d["why_it_reads_worse_than_a_wrong_number"]
