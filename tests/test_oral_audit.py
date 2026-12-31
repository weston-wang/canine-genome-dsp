"""Rule 11 in code: run both halves before answering any 'what is open' question."""

from __future__ import annotations

import pytest

from canine_dsp import oral_audit as au


def test_both_halves_run_and_the_answer_lists_exactly_what_failing_returns():
    a = au.the_answer_to_is_the_goal_met()
    assert set(a["genuinely_open"]) == set(au.failing())
    assert set(a["graded_and_not_to_be_re_raised"]) == set(au.wrongly_reported_as_gaps())


def test_nothing_open_is_merely_unmeasured_in_the_dog():
    # The bar is real data OR a rigorous model. "No canine measurement" is not a gap under it.
    for item in au.failing():
        low = item.lower()
        assert "no canine" not in low and "unmeasured" not in low and "not been measured" not in low


def test_every_open_item_is_one_of_the_two_genuinely_open_kinds():
    # No basis at all, or a basis that is circular, tuned or contradicted.
    for item, why in au.failing().items():
        assert ("NO BASIS AT ALL" in why or "no basis at all" in why
                or "CANNOT BE SEPARATED" in why or "no agent here can" in why
                or "no NK-only agent" in why or "unscreened" in why), item


def test_a_graded_item_carries_its_grade_and_its_reason():
    for key, (grade, why) in au.wrongly_reported_as_gaps().items():
        assert grade in ("DERIVED", "TRANSFERRED", "MEASURED", "SETTLED, NOT OPEN"), key
        assert len(why) >= 150, key


def test_a_label_without_a_reason_raises():
    real = dict(au.WRONGLY_REPORTED_AS_GAPS)
    try:
        au.WRONGLY_REPORTED_AS_GAPS["a planted item"] = ("DERIVED", "because.")
        with pytest.raises(au.AuditError, match="needs its reason"):
            au.wrongly_reported_as_gaps()
    finally:
        au.WRONGLY_REPORTED_AS_GAPS.clear()
        au.WRONGLY_REPORTED_AS_GAPS.update(real)


def test_the_verdict_is_never_a_probability():
    a = au.the_answer_to_is_the_goal_met()
    assert "No probability" in a["the_verdict_is_not_a_probability"]
    assert "conjunction" in a["the_verdict_is_not_a_probability"]


def test_the_horizon_is_stated_as_a_test_for_cure():
    a = au.the_answer_to_is_the_goal_met()
    goal = a["the_goal_in_the_reachable_form"]
    assert "CONSERVATIVE TEST FOR CURE" in goal
    assert "NO RECURRENCE FOR THE REST OF THE DOG'S LIFE" in goal.upper()


def test_the_deciding_quantity_is_named():
    a = au.the_answer_to_is_the_goal_met()
    assert "continuous kill" in a["the_quantity_that_decides_it"]
