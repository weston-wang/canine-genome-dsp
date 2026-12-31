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
        if "CLOSED" in r["verdict"]:
            assert all(v > 0 for v in r["margins"].values())


def test_the_three_marks_are_kept_distinct():
    """Closed, not applicable, and not shown to be occupied are three different claims.

    Collapsing any of them into "closed" would credit the programme with work it did not do: in one
    case the patient model did it, in the other nothing did because the compartment was never shown
    to be a site of this disease.
    """
    rows = {r["site"]: r for r in sites.verdicts()}
    assert rows[sites.TESTICULAR]["verdict"] == "NOT APPLICABLE (not closed)"
    assert "fixed" in rows[sites.TESTICULAR]["not_applicable"]
    assert rows[sites.RETINAL_VITREAL]["verdict"] == "NOT SHOWN TO BE OCCUPIED (not closed)"
    assert "17445080" in rows[sites.RETINAL_VITREAL]["not_shown_to_be_occupied"]
    # And both still carry a computed margin, so nothing is hidden by the mark.
    for key in (sites.TESTICULAR, sites.RETINAL_VITREAL):
        assert rows[key]["margins"]
    # Until 2026-12-31 every other site read CLOSED here, against the BRAIN's 0.055/day bar. On the
    # measured proteasome recovery half-life (PMID 38619391) they read OPEN beyond the first
    # resistance fold, and what the three marks are for is unchanged: a mark must never be read as
    # a closure. The arithmetic sites are now reported by state -- against their own derived bars
    # in `derived_bar_verdicts`, and with or without a response to low-dose lomustine in
    # `with_the_standard_drug_at_a_reduced_dose` -- rather than as one verdict each.
    marked = {sites.TESTICULAR, sites.RETINAL_VITREAL}
    assert all(k in marked or "OPEN" in r["verdict"] or "CLOSED" in r["verdict"]
               for k, r in rows.items())
    assert rows[sites.MARROW_SITE]["verdict"].startswith("OPEN")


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
    assert "mebendazole" not in " ".join(fixed["agents_kept"])
    # `fixed > coupled` was asserted here until 2026-12-31. Both are now zero, because these are
    # BOTH-GATES shares and the efficacy gate no longer passes at this site at all: dropping the
    # marrow-loading agent still buys tolerance, and there is no longer a kill for the tolerance to
    # be spent on. The tolerance half is checked by the marrow totals in the coupling test above.
    assert fixed["both_gates_in_the_same_draw"] == coupled["both_in_the_same_draw"] == 0.0
    # `margin_on_marizomib_alone > 0` was asserted here until 2026-12-31 and is now its negation:
    # that margin was +0.0269/day on a recovery half-life swept from 0.5 to 3 days with no source,
    # and the measurement (PMID 38619391) takes it below the bar. Dropping the marrow-loading agent
    # still buys TOLERANCE, which is what this test is for; it no longer buys a closure.
    assert fixed["margin_on_marizomib_alone"] < 0


def test_every_site_with_a_cohort_gets_its_own_bar_and_the_rest_are_swept():
    d = sites.derived_bar_verdicts()
    # Was `== []` until 2026-12-31. Three sites open against their own bars once the proteasome
    # recovery half-life is the measured one, and two of the three close again on low-dose
    # lomustine in a dog that responds to it; see `with_the_standard_drug_at_a_reduced_dose`.
    assert set(d["sites_that_open_against_their_own_bar"]) == {
        sites.PERFUSED_SOFT_TISSUE, sites.MARROW_SITE, sites.UVEAL}
    # Peripheral presentations take LONGER to kill, so their bars come out BELOW the brain's.
    assert d["derived"][sites.PERFUSED_SOFT_TISSUE]["relative_to_the_brain_bar"] < 1.0
    assert d["derived"][sites.SYNOVIAL]["relative_to_the_brain_bar"] < 0.2
    s = sites.swept_bar_verdicts()
    assert set(s["swept"]) == set(k for k in sites.BARLESS_SITES if k in sites.SITES_BY_KEY)
    # And the honest result: the barless sites do NOT all survive the whole sweep.
    assert s["sites_that_survive_the_whole_sweep"] != list(s["swept"])


def test_nothing_is_removed_from_any_dog_and_both_withdrawals_keep_their_own_reason():
    """The two withdrawals are NOT the same kind of thing and must not be conflated.

    Enucleation went because it was measured and does not control the disease -- a fact about the
    operation. Castration went because the compartment is not present in the patient -- an assumption
    about the dog.
    """
    assert sites.COMPARTMENT_REMOVALS == ()
    withdrawn = {c.site: c for c in sites.WITHDRAWN_COMPARTMENT_REMOVALS}
    assert set(withdrawn) == {sites.RETINAL_VITREAL, sites.TESTICULAR}
    assert "WITHDRAWN ON EVIDENCE" in withdrawn[sites.RETINAL_VITREAL].plainly
    assert "17445080" in withdrawn[sites.RETINAL_VITREAL].source
    assert "WITHDRAWN ON THE PATIENT MODEL" in withdrawn[sites.TESTICULAR].plainly
    assert "a different reason" in withdrawn[sites.TESTICULAR].plainly

    w = sites.thin_sites_wired(n=3000)
    assert w["nothing_is_removed_from_any_dog_now"] is True
    assert w["bone"]["margin_against_its_own_bar"] > 0
    # The eye's margin at this fold went below zero on 2026-12-31 with the measured proteasome
    # recovery half-life (PMID 38619391) and comes back above it on low-dose lomustine, which is
    # admissible there; see the eye's own test. What this test is for -- that no compartment is
    # removed from any dog and that the two withdrawals keep their separate reasons -- is unchanged.
    assert w["the_eye"]["margin_against_its_own_bar"] > -sites.growth_bar(sites.UVEAL)
    assert "WITHDRAWN ON EVIDENCE" in w["the_eye"]["enucleation"]


def test_dropping_castration_is_reported_as_the_patient_model_and_not_as_an_improvement():
    """It moves both figures the programme's way, and that is exactly why it needs saying."""
    b = sites.thin_sites_wired(n=6000)["the_testis"]["what_dropping_it_bought"]
    assert b["whole_course_treatment_mortality_without_it"] < b[
        "whole_course_treatment_mortality_with_it"]
    assert b["standard_of_care_margin_without_it"] > b["standard_of_care_margin_with_it"]
    assert "NEITHER MOVEMENT IS AN IMPROVEMENT TO THE PROGRAMME" in b["and_the_honest_reading"]


def test_the_site_entry_that_was_bundling_two_organs_is_named():
    d = sites.WHAT_THAT_SITE_ENTRY_WAS_BUNDLING
    assert "CASTRATION DOES NOT REMOVE THE PROSTATE" in d["the_catch"]
    assert "perfused soft tissue" in d["where_the_prostate_actually_belongs"]
    # And the testis row must no longer carry the prostate share.
    testis = sites.SITES_BY_KEY[sites.TESTICULAR]
    assert "prostate" not in testis.share_bmd.lower()


def test_the_eye_now_has_a_derived_bar_because_its_presentation_is_systemic():
    d = sites.derived_bar_verdicts()
    assert sites.UVEAL in d["derived"], "the ocular series supplies the anchor the eye lacked"
    assert sites.UVEAL not in sites.BARLESS_SITES
    # The eye closes at the central estimate and at fourfold resistance, and at twentyfold it
    # needs low-dose lomustine, which is admissible there. Stated as the two states of the dog
    # rather than as one mixed figure.
    two = sites.with_the_standard_drug_at_a_reduced_dose(1_500)["by_site"][sites.UVEAL]
    assert two[20.0]["does_not_respond"] < 0 < two[20.0]["responds"]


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


def test_the_marrow_coupling_actually_binds_and_does_not_match_nothing():
    """THE CHECK THAT MATTERS, and it is not the margin.

    A constraint keyed to a name the model does not store matches nothing, changes nothing, and
    reports a clean result. Only the marrow TOTAL can tell you the charge arrived.
    """
    v = sites.verify_the_coupling_binds(n=1500)
    assert v["the_marrow_total_tracks_the_charge_exactly"]
    assert v["the_tolerated_share_falls_monotonically"]
    rows = v["by_starting_marrow_consumption"]
    assert rows[0.0]["tolerated_share"] > rows[0.8]["tolerated_share"]
    assert rows[0.8]["mean_marrow_total"] - rows[0.0]["mean_marrow_total"] == 0.8


def test_an_unrecognised_organ_raises_rather_than_being_ignored():
    """The silent-pass hazard, closed off."""
    import pytest
    with pytest.raises(ValueError):
        sites._charge_the_disease_to_the_marrow({}, {}, 0.5)
    # And a missing marrow organ in a populated table is created, not skipped.
    from canine_dsp.core.survivable import Organ
    loads, counts = {Organ.HEPATIC: 0.1}, {Organ.HEPATIC: 1}
    sites._charge_the_disease_to_the_marrow(loads, counts, 0.5)
    assert loads[Organ.MARROW] == 0.5


def test_the_marrow_answer_is_reported_across_the_range_and_not_at_one_state():
    r = sites.across_the_range_of_starting_marrow_consumption(n=1500)
    rows = r["both_gates_by_starting_marrow_consumption"]
    # This asserted that dropping the tubulin drug helps at four tenths consumed and does not
    # rescue eight tenths. On the measured recovery half-life (PMID 38619391) the efficacy gate at
    # this site fails at EVERY consumption, so both arms are zero everywhere and the comparison has
    # nothing left to compare. The reporting rule the test was written for -- report across the
    # state, never at one mixture -- is what exposed this, and it is asserted below.
    assert all(v["without_it"] == v["with_the_tubulin_drug"] == 0.0 for v in rows.values())
    assert len(rows) >= 5, "the state must still be reported across its range, not at a mixture"
    assert "structural rather than a difference in severity" in r["the_honest_comparison"]


def test_the_heavily_consumed_marrow_state_is_closed_and_the_earlier_figure_corrected():
    r = sites.the_heavily_consumed_marrow_state(n=1500)
    rows = r["by_starting_marrow_consumption"]
    # Asserted `both_gates > 0.9 everywhere` and `margin > 0` until 2026-12-31. Both are now their
    # negations, for one reason: every bit of that margin was the proteasome inhibitor's, computed
    # from a recovery half-life that had never been sourced (PMID 38619391 measures it at 1.9 to
    # 4.0 hours). The withdrawal is kept as an assertion so it cannot be quietly reversed.
    assert all(v["both_gates"] == 0.0 for v in rows.values()), rows
    assert r["margin"] < 0
    assert "dordaviprone" not in " ".join(r["agents_at_a_heavily_consumed_marrow_site"])
    assert "CORRECTION_TO_THE_EARLIER_REPORT" in r
    assert "hid a failure" in r["CORRECTION_TO_THE_EARLIER_REPORT"]


def test_the_tubulin_drug_is_not_claimed_as_the_only_marrow_load():
    """Correction to my own wording: three agents charge the marrow, not one."""
    from canine_dsp.core import independent_mechanism as im
    from canine_dsp.core import survivable as sv
    charging = [a for a in sv.PHASES["kill phase, today, lower mebendazole dose"]
                if any(ld.organ.name == "MARROW" for ld in sv.LOADS[a])]
    assert len(charging) >= 2, charging
    assert any(ld.organ.name == "MARROW" for ld in im.MARIZOMIB_LOADS)
    fixed = sites.marrow_site_closed_by_dropping_the_marrow_loading_agent(n=1000)
    assert "CORRECTION TO MY OWN EARLIER WORDING" in fixed["agent_dropped_at_this_site"]


def test_every_grouped_row_was_re_read_not_just_the_testis_one():
    d = sites.GROUPED_ROWS_RECHECKED
    one = d["the_one_grouped_row_left"]
    assert one["row"] == sites.PERFUSED_SOFT_TISSUE
    assert "NOT true of lung" in one["WHERE_IT_IS_NOT_THE_SAME"]
    assert "read by nothing" in one["does_it_change_anything"]
    # The correction is carried per organ rather than left as one figure.
    lip = sites.LIPOSOME_BY_ORGAN_WITHIN_THE_PERFUSED_ROW
    assert lip["spleen"] == lip["liver"] == 1.0
    assert all(v < 1.0 for k, v in lip.items() if k not in ("spleen", "liver"))
    assert "testis" in d["rows_checked_and_found_single"]
