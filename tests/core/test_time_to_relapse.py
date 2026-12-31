"""A survival time that includes the months after relapse is the wrong time. From the bone line."""

from canine_dsp.core import time_to_relapse as ttr


def test_the_tail_factor_is_measured_or_one_or_swept_and_never_assumed():
    for presentation, (lo, hi, why) in ttr.TAIL_FACTOR.items():
        assert 1.0 <= lo <= hi, presentation
        assert why.startswith(("MEASURED", "ONE", "SWEPT")), (
            f"{presentation} must say which of the three its factor is")
        if why.startswith("SWEPT"):
            assert lo < hi, "a swept factor must actually span a range"


def test_the_correction_does_not_cancel_in_the_ratio():
    """The first thing to check, since the brain anchor is a survival figure too. It does not cancel
    because the post-relapse tail grows with the survival."""
    bars = ttr.corrected_bars()
    moved = [k for k, v in bars.items()
             if v["bar_corrected_high"] > v["bar_as_scaled_from_survival"]]
    unmoved = [k for k, v in bars.items()
               if v["bar_corrected_high"] == v["bar_as_scaled_from_survival"]]
    assert moved and unmoved, (
        "if every bar moved by the same factor the correction would be a change of anchor and not a "
        "correction; if none moved it would be inert")


def test_the_correction_is_in_the_LIVE_bar_and_not_in_a_parallel_function():
    """The spleen line's fault, which I committed and then repaired within the hour: the corrected
    bars were first written as a SECOND function reported beside the live one, so every verdict still
    read the uncorrected bar and every test passed. Wiring it into `sites.growth_bar` broke seven
    tests pinned to the old outputs, which is what a correction of that size should do.

    Asserts the STRUCTURE, not a number: the live bar must differ from the uncorrected one wherever
    the factor is not one, and the report must read the live function rather than recompute it.
    """
    from canine_dsp.core import sites

    moved = False
    for key, v in ttr.corrected_bars().items():
        live = sites.growth_bar(key)
        raw = sites.growth_bar(key, correct_the_post_relapse_tail=False)
        assert v["bar_corrected_high"] == round(sites.growth_bar(key, tail_at="high"), 4), (
            f"{key}: the report must read the live function, or the two can drift apart again")
        if live != raw:
            moved = True
    assert moved, "if no live bar moved, the correction is sitting somewhere nothing reads"


def test_the_measured_half_of_the_correction_costs_conditional_clearing_rows():
    """The cost is real and is measured, not swept: the localized presentation's 2.34 is measured in
    the same dogs, and raising the two bars scaled from it removes two of the eight conditional
    clearing rows."""
    from canine_dsp.core import holding_against_clearing as hc

    assert hc.side_by_side()["clears_if_the_endpoint_is_cytotoxic"] == 6


def test_the_swept_half_is_bounded_by_the_models_own_calibration():
    """Taking the SWEPT presentation to its high end broke the test that the model reproduces the
    measured canine response - and that response was measured in those very dogs, so the data bounds
    the factor below its swept ceiling. The default is therefore the low end for that presentation
    and the high end is reported as a sensitivity."""
    from canine_dsp.core import sites

    perfused = next(k for k in ttr.corrected_bars() if k.startswith("perfused"))
    assert sites.growth_bar(perfused) < sites.growth_bar(perfused, tail_at="high"), (
        "the swept presentation must carry both ends, since neither is a measurement")
    bone = next(k for k in ttr.corrected_bars() if k.startswith("bone,"))
    assert sites.growth_bar(bone) == sites.growth_bar(bone, tail_at="high"), (
        "where the factor is MEASURED there is nothing to sweep and it applies in full")


def test_the_one_clinical_clearing_endpoint_is_a_procedure_and_stays_outside_the_count():
    r = ttr.is_there_a_clinical_clearing_ENDPOINT_on_this_line()
    assert r["THE_MARROW_RESCUE_ARM"]["verdict"].startswith("QUALIFIES")
    assert "DOES NOT QUALIFY" in r["THE_STANDARD_DRUG_COHORT"]["verdict"]
    assert "DEFAULT ZERO STANDS" in r["consequence_for_the_clearing_count"]
    assert "attaches to the COURSE" in r["the_limit_the_bone_line_states_and_it_applies_here"]


def test_the_factor_is_two_measured_fractions_and_not_an_assumed_common_one():
    """The algebra: removing a tail of fraction f multiplies an arm by (1-f), and in a RATIO the
    (1-f) cancels exactly unless the two fractions differ. So the factor must equal
    (1 - f_cns)/(1 - f_site) computed from the two measured fractions, or it is assuming what it
    should be measuring."""
    f_site = ttr.TAIL_FRACTION["localized, resected, adjuvant chemotherapy"]
    f_cns = ttr.TAIL_FRACTION["central nervous system"]
    assert abs((1 - f_cns) / (1 - f_site) - ttr.MEASURED_OS_OVER_DFI) < 1e-9
    assert f_site > f_cns, (
        "the tail grows with the survival; if these were ever equal the correction would cancel and "
        "the whole module would be inert")


def test_the_withdrawn_marrow_rescue_cannot_quietly_return_as_a_closure():
    """The graft is restored as a candidate (Wes: "I didn't bar marrow") and still may not read
    as a closure: the site is OPEN until it is shown to reach zero in this disease."""
    from canine_dsp.core import marrow_rescue as mr

    assert "didn't bar marrow" in mr.RESTORED["what_wes_said"]
    assert mr.THE_OPEN_REQUIREMENT["so_the_honest_mark"].startswith("OPEN")
    assert mr.THE_OPEN_REQUIREMENT["needed_at_20x_per_day"] > 0.05, (
        "if this ever falls to zero the site closed and the mark must be rewritten, not inherited")
    assert "readout, not the intervention" in mr.RESTORED["what_survives"], (
        "the barred thing is the operation; the kind of measurement it produced stays permitted")


def test_the_cohorts_shape_is_read_and_is_not_overclaimed():
    r = ttr.the_standard_drug_cohorts_SHAPE_rather_than_its_median()
    assert "does not close on suggestive" in r["why_it_still_does_not_QUALIFY"]
    assert "figures rather than an" in r["the_figure_that_would_settle_it"], (
        "what would settle it must be a figure already printed, not an experiment to commission")
