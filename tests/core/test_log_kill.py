"""Closing a route is not clearing the tumour. Relayed from the bladder line."""

import math

from canine_dsp.core import log_kill as lk


def test_the_word_remission_hides_eight_logs():
    assert lk.LOGS_TO_ONE_CELL == 9.0
    assert lk.LOGS_TO_UNDETECTABLE == 1.0
    assert lk.LOGS_BETWEEN_UNDETECTABLE_AND_GONE == 8.0, (
        "the gap between 'too small to find' and 'gone' is what a remission rate cannot see")


def test_most_closed_rows_are_remissions_and_not_clearances():
    """The finding itself: a positive margin is not a cleared tumour."""
    v = lk.verdict()
    assert v["remission_only"], "if this empties, the arithmetic stopped being consulted"
    assert len(v["remission_only"]) > len(v["clearances"]), (
        "most closed rows leave cells behind when the window ends")
    assert not v["every_row_clears"]


def test_what_does_clear_is_the_responder_at_no_resistance():
    rows = lk.against_the_programme()
    clears = [k for k, r in rows.items() if r["clears_inside_the_longest_documented_window"]]
    assert clears, "the arithmetic is not uniformly negative here, unlike the bladder line's"
    assert all(fold == 1.0 and state == "responds" for _, fold, state in clears), (
        "only a dog that responds to the standard drug, at no resistance, clears inside the "
        "longest window this disease has documented")


def test_neither_brain_compartment_clears_and_the_two_fail_for_different_reasons():
    """Until the brain-row audit (commit 1161dd8) both cleared at no resistance. That rested on a
    route gain applied as a constant to an oral daily drug. The two now fail differently, and the
    difference is the finding: the edge is not held at all, the fluid is pushed back but too slowly."""
    b = lk.the_brain_compartments()
    for fold in (1.0, 20.0):
        assert not b[("invading edge", fold)]["clears_inside_the_longest_documented_window"]
        assert not b[("leptomeninges and fluid", fold)]["clears_inside_the_longest_documented_window"]
    assert b[("invading edge", 1.0)]["margin_per_day"] < 0          # growth is not matched
    assert b[("leptomeninges and fluid", 1.0)]["margin_per_day"] > 0   # shrinking, not to zero


def test_the_window_is_a_real_documented_duration_and_is_named_as_one_dog():
    assert lk.LONGEST_DOCUMENTED_DOSING_DAYS == 278.0
    assert "39761568" in lk.__doc__ and "ONE DOG" in lk.__doc__.upper()


def test_a_negative_margin_never_clears_however_long_the_window():
    assert math.isinf(lk.days_to_clear(-0.01))
    assert lk.logs_removed(-0.01, 365.0) < 0


def test_the_marrow_site_is_not_scored_at_a_margin_it_does_not_have():
    """It closes by clearing and replacing the compartment, which is not a log kill."""
    rows = lk.against_the_programme()
    assert not any("marrow" in site for site, _, _ in rows)


def test_no_site_borrows_another_sites_growth_bar():
    """From the mammary line, and the direction is the counterintuitive part.

    Growth sits in the DENOMINATOR of the clearance requirement, so borrowing the FASTEST stratum's
    rate makes the requirement look easier everywhere, not harder. A single bar across strata is
    therefore not the conservative choice it looks like. This line derives a bar per site from that
    site's own cohort, and the log-kill arithmetic reads the per-site margins rather than the brain
    ones, so nothing borrows. The test pins that, because the whole of `log_kill` rests on it.
    """
    from canine_dsp.core import sites

    bars = {k: row["bar_per_day"] for k, row in sites.derived_bar_verdicts()["derived"].items()
            if "bar_per_day" in row}
    assert len(set(round(b, 5) for b in bars.values())) > 1, (
        "every site reading the same bar would mean one cohort is speaking for all of them")
    brain_bar = 0.055
    assert not all(abs(b - brain_bar) < 1e-9 for b in bars.values())
    # And the arithmetic reads those margins, not a brain-derived one.
    import inspect
    src = inspect.getsource(sites.with_the_standard_drug_at_a_reduced_dose)
    assert "derived_bar_verdicts" in src


def test_screening_moves_the_numerator_and_still_does_not_rescue_the_resistant_rows():
    """The one axis on the starting burden, and the mechanism behind a measured 226 days."""
    from canine_dsp.core import sites

    key = "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"
    by_fold = sites.with_the_standard_drug_at_a_reduced_dose()["by_site"][key]
    rescued = lk.can_screening_rescue_a_row(by_fold[1.0]["responds"])
    assert rescued["screening_would_make_it_clear"], "the row that already clears, clears"
    for fold in (4.0, 20.0):
        for state in ("responds", "does_not_respond"):
            r = lk.can_screening_rescue_a_row(by_fold[fold][state])
            assert not r["screening_would_make_it_clear"], (
                "finding the tumour at the imaging floor is worth about two logs and these rows "
                "are short by more, so the lever is the margin and not the staging")
            assert r["logs_still_short"] > 1.0
    assert "22235831" in lk.__doc__ or "22235831" in open(
        lk.__file__).read(), "the screening evidence must be cited where it is used"


def test_the_two_routes_to_the_backbone_kill_overlap_and_the_clearances_rest_on_which_end():
    """From the bladder line: where did the backbone's own measured effect go?

    Here it went into placing the growth bar, deliberately and in writing. The same drug's kill is
    then credited on top, so the two are independent routes to one quantity and had never been
    compared. They overlap, which is a real calibration result, but the credited value sits at the
    TOP of the regrowth-implied band, and the clearance count turns on which end is right.
    """
    lo, hi = lk.LOMUSTINE_KILL_IMPLIED_BY_REGROWTH
    credited = lk.clearances_if_the_backbone_delivers(lo)["credited_kill_per_day"]
    assert lo < credited <= hi, (
        "the response-derived kill must lie inside the regrowth-implied band, or the two canine "
        "measurements on this line contradict each other")
    r = lk.how_much_the_clearance_result_rests_on_the_backbone()
    assert r["at_the_regrowth_implied_low_end"]["clearances"] == 0
    assert r["at_the_regrowth_implied_high_end"]["clearances"] > \
        r["at_the_regrowth_implied_low_end"]["clearances"]
    assert "residual burden after debulking" in r["the_parameter_it_turns_on"]


def test_ten_years_means_alive_at_ten_years_and_age_is_not_a_factor():
    """WAS an assertion that ten years is a conservative test for cure rather than ten more years of
    life, justified by the dog being old at presentation. Wes struck both halves on 2026-12-31: ten
    years means the dog is ALIVE at ten years, and age is not to be a factor in the search at all.

    This test previously DEFENDED the superseded wording, which is the fault the oral line found in
    one of its own tests the same evening: an assertion pinning a headline to a literal keeps the
    error alive through every later correction. The superseded text is kept in the module, and this
    test now asserts that it is NOT what the live record says."""
    assert "ALIVE AT TEN YEARS" in lk.HORIZON
    assert "age is not a factor" in lk.HORIZON
    assert "conservative test" not in lk.HORIZON
    assert "conservative test" in lk.HORIZON_AS_IT_READ_BEFORE_WES_RULED, (
        "the old wording is kept so the change is legible, not deleted")
    assert "patient-model" in lk.HORIZON.lower(), (
        "the immune-ageing term survives the ruling and that must be SAID, not inferred")


def test_the_residual_is_drawn_once_and_used_at_both_ends():
    """One unknown entering the arithmetic from both ends, swept jointly rather than twice."""
    r = lk.sweep_the_residual_burden(n=2000)
    assert "drawn ONCE" in r["the_correlation_stated"]
    assert "OPPOSE" in r["the_correlation_stated"], (
        "the direction of the correlation must be stated, not assumed: a larger residual implies a "
        "stronger drug AND a bigger job")
    lo, mid, hi = r["implied_kill_p05_p50_p95"]
    assert lo < mid < hi
    assert r["the_credited_value_sits_at_percentile"] > 90.0, (
        "the response-derived kill sits at the optimistic edge of the relapse-derived "
        "distribution, and that belongs on the face of the result")


def test_which_arm_the_dog_is_in_changes_the_burden_the_requirement_starts_from():
    """The arm mismatch, caught at the other end from where it was first found.

    Crediting a kill derived from a post-debulking cohort while charging the full presentation
    burden is the same fault as borrowing a cohort figure. Separated, the operated dog starts six to
    eight logs down rather than nine, and more rows clear.
    """
    operated = lk.sweep_the_residual_burden(n=2000, after_debulking=True)
    not_operated = lk.sweep_the_residual_burden(n=2000, after_debulking=False)
    assert operated["clearances_p05_p50_p95"][1] > not_operated["clearances_p05_p50_p95"][1]
    assert operated["share_of_the_prior_with_NO_clearance"] <= \
        not_operated["share_of_the_prior_with_NO_clearance"]


def test_each_end_of_the_sweep_is_attributed_to_the_assumption_that_produces_it():
    """Quoting the middle of a swept range reads as a result when it is a point in a space."""
    r = lk.sweep_the_residual_burden(n=2000)
    ends = r["what_produces_each_end"]
    assert "LARGE-residual" in ends["p05"] and "SMALL-residual" in ends["p95"]
    assert "Residual near" in ends["p05"] and "Residual near" in ends["p95"]
    assert "artefact" in ends["which_way_it_runs"], (
        "the direction must be named as what it is: deriving the drug's strength from the same "
        "cohort's relapse makes more residual disease read as a better outcome")


def test_no_credited_kill_on_this_line_is_capped_evidence():
    """A kill from a SURVIVAL TIME cannot exceed 100% of the growth rate; shrinkage and
    concentration-against-potency have no such cap. From the mammary line, where 88% of the
    catalogue was capped. Here none of the credited terms is."""
    assert set(lk.CAPPED_ESTIMATORS) == {"the regrowth-derived kill"}, (
        "if a credited kill becomes capped evidence it must be declared here")
    assert len(lk.UNCAPPED_ESTIMATORS) == 3
    assert "RESPONSE rate" in lk.UNCAPPED_ESTIMATORS["the standard drug's credited kill"]
    assert "Not a survival time" in lk.UNCAPPED_ESTIMATORS["the standard drug's credited kill"]


def test_the_perfused_bar_contradicts_its_own_cohort_and_the_contradiction_is_visible():
    """Found by applying the same-growth rule. Not resolved, and not papered over."""
    r = lk.the_perfused_bar_contradicts_its_own_cohort()
    assert r["the_contradiction"], (
        "if this ever reads False the bar and its cohort agree and the note should be retired")
    lo, hi = r["implied_net_regrowth_under_treatment"]
    assert hi > r["perfused_bar_per_day"] > lo, (
        "the cohort's implied net regrowth under treatment exceeds that site's whole untreated bar "
        "at the small-residual end, which cannot both be true")
    assert 1e6 < r["residual_at_which_they_reconcile"] < 1e8
    assert "no source picks between them" in r["nothing_is_changed"]


def test_heterogeneity_between_dogs_is_modelled_and_not_confused_with_the_sweep():
    """From the bone line: one burden and one rate per dog predicts no dog is ever free of disease."""
    r = lk.share_of_dogs_that_clear(n=3000)
    assert 0.29 <= r["share_that_respond"] <= 0.46, "the per-dog response state must be drawn"
    shares = r["share_of_DOGS_clearing_by_site"]
    assert all(0.0 < v < 1.0 for v in shares.values()), (
        "a single-value model gives 0 or 1 everywhere; heterogeneity is what produces a share")
    assert "aleatory" in r["not_a_cure_rate"] and "epistemic" in r["not_a_cure_rate"], (
        "this line refused that conflation once already, in the control-share term")


def test_every_access_figure_that_closes_a_site_says_whether_engagement_was_measured():
    """REACHED IS NOT ENGAGED. A measured arrival with no measured effect is worse than absence."""
    a = lk.ARRIVAL_AGAINST_ENGAGEMENT
    assert "ENGAGEMENT MEASURED" in a["the proteasome inhibitor"], (
        "the load-bearing agent's access must be a pharmacodynamic readout, not a concentration")
    assert "ENGAGEMENT INFERRED" in a["mebendazole"], "and an inference must be named as one"
    assert len(a) == 3
