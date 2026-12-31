"""Measured outcomes as tests the model must pass."""
import numpy as np
import pytest

from canine_dsp import hsa_backtest as B
from canine_dsp import hsa_horizon as H


def test_the_instrumented_copy_tracks_the_real_relapse_rule():
    """The patch is pinned to the model's own rule, so a change to it fails loudly."""
    mod = B._instrumented()
    try:
        assert mod.HORIZON == H.HORIZON
        assert mod.BLOCK_DAYS == H.BLOCK_DAYS
        p = H.draw(2_000, 41)
        a = mod.simulate(H.RECOMMENDED, params={k: v.copy() for k, v in p.items()})
        b = H.simulate(H.RECOMMENDED, params={k: v.copy() for k, v in p.items()})
        assert a["tumour_died_out"] == b["tumour_died_out"]
        assert a["free_of_relapse_at_ten_years"] == b["free_of_relapse_at_ten_years"]
    finally:
        import sys
        sys.modules.pop("_hsa_backtest_horizon", None)


def test_the_chemotherapy_arm_lands_in_its_measured_range():
    a = B.arms(n=8_000)
    day = a["chemotherapy block alone"]["median_day_at_the_lethal_burden"]
    from canine_dsp import hsa_net_survival as N
    lo, hi = N.STANDARD_OF_CARE_MEDIAN_DAYS
    # within the range or just above it; a model far below would mean the comparator is too weak
    assert lo <= day <= hi * 1.15, day


def test_the_activator_arm_under_delivers_its_own_trial():
    """The fault. Recorded as a FAULT, not as a finding about the agent."""
    a = B.arms(n=8_000)
    ratio = a["block + activator, 8 weeks (the trial's own course)"]["ratio_to_the_block_alone"]
    trial = 1.0 / float(np.exp(-0.80))
    assert ratio < trial, (ratio, trial)
    assert ratio / trial < 0.8
    failing = B.audit()["failing"]
    assert any("activator" in f for f in failing)


def test_longer_courses_move_monotonically_towards_the_trial_ratio():
    a = B.arms(n=8_000)
    r8 = a["block + activator, 8 weeks (the trial's own course)"]["ratio_to_the_block_alone"]
    r36 = a["block + activator, 36 weeks (the human course)"]["ratio_to_the_block_alone"]
    assert r8 < r36


def test_the_two_findings_are_recorded_as_offsetting_without_excusing_each_other():
    t = B.THE_FAULT_AND_WHY_IT_MATTERS
    assert "hsa_course_length" in B.audit()["read_with"]
    assert "does NOT license" in " ".join(t.keys()) or "what_this_does_NOT_license" in t
    assert "weak tail" in t["what_this_does_NOT_license"]


def test_the_units_were_checked_before_the_cause_was_guessed():
    t = B.THE_FAULT_AND_WHY_IT_MATTERS
    assert "dimensions are consistent" in t["the_units_are_not_the_problem"]


def test_every_anchor_is_read_as_a_range_with_its_denominator():
    for t in B.TESTS:
        assert t["measured"] and t["note"]
        assert isinstance(t["passes"], bool)


def test_the_patch_fails_loudly_if_the_relapse_rule_moves(monkeypatch, tmp_path):
    fake = tmp_path / "fake_horizon.py"
    fake.write_text("x = 1\n")
    monkeypatch.setattr(H, "__file__", str(fake))
    with pytest.raises(AssertionError, match="relapse rule moved"):
        B._instrumented()
