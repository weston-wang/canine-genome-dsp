"""Killing subtracts from the growth rate; arresting multiplies it. From the bladder line."""

import pytest

from canine_dsp.core import arrest_not_kill as ar


def test_arrest_multiplies_and_cannot_go_below_zero():
    assert ar.bar_under_arrest(0.055, 0.0) == 0.055
    assert ar.bar_under_arrest(0.055, 1.0) == 0.0
    assert ar.bar_under_arrest(0.055, 0.5) == pytest.approx(0.0275)
    with pytest.raises(ValueError):
        ar.bar_under_arrest(0.055, 1.5)


def test_arrest_opens_the_only_two_site_rows_that_are_open_today():
    """A bar reduction helps everywhere at once, which a kill does not, and here it is decisive."""
    r = ar.share_of_the_prior_that_closes(n=1500)
    assert r["rows_arrest_cannot_open"] == []
    opened = r["rows_arrest_can_open"]
    assert len(opened) == 2
    assert all(fold == 20.0 and state == "does_not_respond" for _, fold, state in opened), (
        "the open rows are the non-responder at the resistance ceiling, and nothing else")
    for key in opened:
        d = r["detail"][str(key)]
        assert 0 < d["arrest_fraction_needed"] < 0.3, (
            "under a third of the growth rate removed is enough, which is why an agent credited "
            "with zero kill was carrying real value nobody counted")
        assert d["share_of_the_arrest_prior_that_closes"] > 0.5


def test_arrest_cannot_touch_the_clearance_question():
    r = ar.it_cannot_touch_the_clearance_question()
    assert r["bar_at_full_arrest"] == 0.0
    assert r["logs_removed_by_arrest_alone_over_the_window"] == 0.0
    assert "not a tumour removed" in r["why"]


def test_the_bar_derivation_is_named_as_absolute_rather_than_a_ratio():
    """The scope rule that decides who has to check the residual coupling at all."""
    r = ar.it_cannot_touch_the_clearance_question()
    note = r["and_the_bar_derivation_this_line_uses_is_NOT_immune"]
    assert "ABSOLUTE BURDEN" in note and "RATIO" in note
    assert "OPPOSE" in note, "the sign must be stated with the derivation, not just the correlation"


def test_quiescence_defeats_arrest_and_the_route_ledger_was_already_clean():
    """From the bladder line: an agent must not carry its effect at the routes that defeat it, and a
    cell that is not dividing cannot be arrested further."""
    import pathlib

    from canine_dsp.core import full_ledger as fl

    assert "drug-tolerant persister" in ar.ESCAPES_ARREST_CANNOT_TOUCH
    text = pathlib.Path(fl.__file__).read_text()
    i = text.index("drug-tolerant persister")
    assert "not division-gated" in text[i:i + 400], (
        "the persister row must close on the non-division-gated backbone, not on the arrest term; if "
        "that reasoning ever leaves the row, arrest is taking credit where it cannot work")


def test_the_multiplier_reaches_only_the_cycling_fraction():
    bar = ar.BRAIN_BAR_PER_DAY
    # With nothing quiescent this must reproduce the simpler function exactly.
    assert ar.bar_under_arrest_with_a_quiescent_fraction(bar, 0.5, 0.0) == ar.bar_under_arrest(bar, 0.5)
    # A fully quiescent burden is untouched however complete the arrest.
    assert ar.bar_under_arrest_with_a_quiescent_fraction(bar, 1.0, 1.0) == bar
    # And total arrest of a half-cycling burden leaves half the bar, never zero.
    assert ar.bar_under_arrest_with_a_quiescent_fraction(bar, 1.0, 0.5) == bar * 0.5


def test_the_three_arrest_dependent_rows_are_priced_against_a_swept_quiescent_share():
    r = ar.what_quiescence_costs_the_arrest_dependent_rows()
    hardest = r["arrest_fraction_needed_by_quiescent_share"][
        "uveal / choroidal, 20x, non-responder"]
    assert hardest["q=0"] < hardest["q=0.5"], "the requirement must rise as 1/(1-q)"
    assert all(v != "UNREACHABLE" for v in hardest.values()), (
        "if any swept value becomes unreachable the prose claiming all three survive to a half share "
        "is wrong and must be rewritten")
    assert "HOLDING MECHANISM AGAINST DIVIDING CELLS ONLY" in r["the_sharper_statement_this_licenses"]
    assert "SWEPT and reported, not" in r["what_is_NOT_changed_and_why"]
