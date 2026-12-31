"""A survival delay converted into a kill rate, and zeros standing in for missing estimates."""
from canine_dsp import hsa_delay_to_kill as DK


def test_the_spread_attribution_can_never_reach_growth():
    a = DK.two_attributions(n=50_000)
    assert a["the_theorem_holds"] is True
    assert a["spread_over_the_survival_span"]["share_at_or_above_growth"] == 0.0
    assert a["spread_over_the_survival_span"]["largest_value_anywhere_in_the_space"] < 1.0


def test_the_window_attribution_does_reach_growth_and_the_gap_is_the_corner():
    a = DK.two_attributions(n=50_000)
    w = a["attributed_to_the_dosing_window"]["share_at_or_above_growth"]
    assert 0.5 < w < 0.65
    # the complement is the share this line calls the corner
    assert 0.35 < 1.0 - w < 0.50
    assert "THE_REFRAMING" in DK.THE_CORNER_IS_THE_DISAGREEMENT


def test_the_reframing_is_stated_as_a_question_with_a_decidable_answer():
    t = DK.THE_CORNER_IS_THE_DISAGREEMENT
    assert "license a kill rate at all" in t["so_the_better_statement_of_C2"]
    assert "hsa_backtest" in t["which_attribution_is_right"]


def test_exactly_one_zero_stood_in_for_a_missing_estimate_and_it_is_fixed():
    stand_ins = DK.zeros(stand_ins_only=True)
    assert len(stand_ins) == 1
    assert "radiotherapy" in stand_ins[0]["why"]
    assert DK.audit()["already_fixed"] is True


def test_the_bone_residual_is_a_prior_not_a_zero():
    row = [z for z in DK.THE_ZEROS_ON_THIS_LINE if "bone cell" in z["zero"]][0]
    assert row["is_it_a_stand_in"] is False
    assert "SWEPT 0 to" in row["why"]
    assert "PARTIALLY CLOSED" in row["why"]


def test_every_zero_carries_a_reason():
    for z in DK.THE_ZEROS_ON_THIS_LINE:
        assert z["why"] and isinstance(z["is_it_a_stand_in"], bool)
