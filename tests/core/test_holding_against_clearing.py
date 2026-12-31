"""Holding and clearing come apart. From the lymph node line, the night's largest finding."""

from canine_dsp.core import holding_against_clearing as hc


def test_the_two_thresholds_are_far_apart_and_the_marks_say_which_they_are():
    r = hc.side_by_side()
    assert r["holds"] > r["clears"], "if these were ever equal the distinction would be idle"
    # CHANGED 2026-12-31: the clearing column is now gated on the ENDPOINT as well as the
    # arithmetic, so the default is ZERO until a cytotoxic figure exists, and the arithmetic result
    # is reported beside it. Holding is unaffected.
    assert r["holds"] == 22
    # WAS 0 while the proteasome inhibitor's figure was read as a viability IC50. Reading the source
    # showed the same study measures apoptosis directly, below the credited concentration, with a
    # pan-caspase rescue, so the endpoint gate now admits it and the conditional count is the default.
    assert r["clears"] == 6, "one credited kill now rests on a cytotoxic endpoint"
    # WAS 8 BEFORE THE POST-RELAPSE TAIL CORRECTION WENT INTO THE LIVE BAR, and this assertion is
    # kept numeric on purpose: it is the one that would have hidden the correction if the corrected
    # bars had been left in a parallel function, which is exactly the spleen line's fault.
    assert r["clears_if_the_endpoint_is_cytotoxic"] == 6
    assert r["clearing_threshold_per_day"] > 0.05, (
        "clearing needs almost the whole brain growth bar as margin, where holding needs any "
        "positive number at all")
    assert "HOLDING" in r["what_this_line_s_marks_mean"]
    assert "not a rate" in r["what_this_line_s_marks_mean"], (
        "the marrow mark is outside both tests and must be named as such")


def test_every_row_that_clears_also_holds():
    """Clearing is strictly stronger, which is the one thing the two verdicts do share."""
    for row in hc.side_by_side()["detail"].values():
        if row["CLEARS_IF_THE_ENDPOINT_IS_CYTOTOXIC"]:
            assert row["HOLDS"]
        assert row["margin_needed_to_clear"] > row["margin_needed_to_hold"]


def test_a_second_mechanism_buys_robustness_rather_than_margin():
    """How robust a programme is to an uncertain input depends on how its dose is distributed, and
    an optimiser maximising margin cannot see it."""
    r = hc.does_a_flatter_distribution_make_the_last_two_rows_robust(n=3000)
    rows = r["rows"]
    for site in ("perfused", "uveal"):
        alone = next(v for k, v in rows.items() if site in k and "alone" in k)
        shared = next(v for k, v in rows.items() if site in k and "half the shortfall" in k)
        assert shared["share_of_the_arrest_prior_that_closes"] > \
            alone["share_of_the_arrest_prior_that_closes"], (
            "spreading the requirement must raise the SHARE of the prior that closes")
        assert shared["arrest_fraction_still_needed"] < alone["arrest_fraction_still_needed"]
    assert "STRONGER peripherally" in r["what_a_second_mechanism_would_be_here"]
    assert "ASSUMED" in r["what_a_second_mechanism_would_be_here"], (
        "the candidate's rate is assumed and must not be credited")


def test_the_holding_count_is_decomposed_and_none_of_it_rests_on_a_lowered_bar():
    """From the bladder line, where 365 of 438 closed cells closed only because the arrest lowered
    the bar. Here the arrest term is outside the table entirely."""
    d = hc.decompose_the_holding_count()
    assert d["hold_on_a_KILL"] == 22
    assert d["hold_only_because_the_BAR_FELL"] == 0
    assert d["do_not_hold_without_the_arrest_term"] == 2
    assert all("20.0" in str(k) and "does_not_respond" in str(k) for k in d["which_ones"]), (
        "the two rows carried by the arrest term are the high-resistance non-responder rows")
    assert "never reaches zero" in d["what_a_reader_should_take_from_it"]
