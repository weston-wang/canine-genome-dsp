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


def test_the_correction_costs_rows_and_the_kills_are_untouched():
    r = ttr.what_it_does_to_the_holding_count(n=1200)
    assert r["the_kills_are_untouched"] is True
    assert r["hold_against_the_corrected_bars"] < r["hold_against_the_survival_scaled_bars"], (
        "the fault flatters the margin, so correcting it must cost rows or it was not applied")
    assert len(r["rows_that_stop_holding"]) == 2


def test_the_one_clinical_clearing_endpoint_is_a_procedure_and_stays_outside_the_count():
    r = ttr.is_there_a_clinical_clearing_ENDPOINT_on_this_line()
    assert r["THE_MARROW_RESCUE_ARM"]["verdict"].startswith("QUALIFIES")
    assert "DOES NOT QUALIFY" in r["THE_STANDARD_DRUG_COHORT"]["verdict"]
    assert "DEFAULT ZERO STANDS" in r["consequence_for_the_clearing_count"]
    assert "attaches to the COURSE" in r["the_limit_the_bone_line_states_and_it_applies_here"]
