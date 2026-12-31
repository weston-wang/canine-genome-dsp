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
