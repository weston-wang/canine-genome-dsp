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


def test_both_brain_compartments_clear_at_no_resistance_and_neither_does_at_twentyfold():
    b = lk.the_brain_compartments()
    assert b[("invading edge", 1.0)]["clears_inside_the_longest_documented_window"]
    assert b[("leptomeninges and fluid", 1.0)]["clears_inside_the_longest_documented_window"]
    assert not b[("invading edge", 20.0)]["clears_inside_the_longest_documented_window"]
    assert not b[("leptomeninges and fluid", 20.0)]["clears_inside_the_longest_documented_window"]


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
