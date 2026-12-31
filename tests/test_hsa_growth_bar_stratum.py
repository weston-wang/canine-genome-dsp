"""A growth bar borrowed from the most advanced stratum, and the compounding fault again."""
from canine_dsp import hsa_growth_bar_stratum as S
from canine_dsp import hsa_toxicity as T


def test_a_faster_tumour_clears_more_often_which_is_the_whole_finding():
    t = S.clearance_by_growth(n=4000)
    assert t["fastest third"]["cleared"] > t["middle third"]["cleared"] > t["slowest third"]["cleared"]
    assert t["slowest third"]["median_g_per_day"] < t["fastest third"]["median_g_per_day"]
    assert S.audit()["clearance_rises_with_growth"] is True


def test_the_direction_is_recorded_as_against_the_programme():
    d = S.THE_SHARED_BAR_IS_NOT_THE_CONSERVATIVE_CHOICE
    assert "against the programme" in d["the_size_of_it"]
    assert "EARLY DETECTION" in d["the_stratum_mismatch"]
    assert "It is at the bottom" in d["why_no_sweep_caught_it"]


def test_it_does_not_open_a_route_because_the_conjunction_is_scale_free():
    d = S.THE_SHARED_BAR_IS_NOT_THE_CONSERVATIVE_CHOICE
    assert "does not open a route" in d["what_it_does_NOT_do"]
    assert "invariant to g" in d["what_it_does_NOT_do"]


def test_the_fix_is_named_and_deliberately_not_wired_in():
    d = S.THE_SHARED_BAR_IS_NOT_THE_CONSERVATIVE_CHOICE
    assert "NOT silently rewired" in d["what_would_fix_it_properly"]


def test_no_course_load_exposure_is_measured_in_dog_days():
    """The architectural reason the compounding fault cannot arise: the units follow the flag."""
    for l in T.LOADS:
        if l.chronic:
            assert l.exposure == 0 or l.exposure > 60, l   # dog-days
        else:
            assert l.exposure == 0 or l.exposure <= 1000, l  # dogs
    assert S.audit()["compounding_fault_present"] is False


def test_a_finite_course_load_is_never_multiplied_by_a_cycle_count():
    import inspect
    src = inspect.getsource(T.phase_load)
    beta = [ln for ln in src.splitlines() if "rng.beta" in ln][0]
    assert "days" not in beta and "synergy" not in beta


def test_the_stratum_is_an_axis_and_the_single_figure_is_retired():
    from canine_dsp import hsa_horizon as H
    a = S.GROWTH_STRATUM_IS_AN_AXIS_OF_THE_VERDICT
    assert "retired as superseded" in a["the_decision"]
    assert "NOT replaced by another single number" in a["the_decision"]
    rec = H.STORED["recommended"]
    assert "quote_this_instead_of_the_single_figure" in rec
    assert rec["by_growth_tercile"]["fastest"] > rec["by_growth_tercile"]["slowest"]


def test_the_direction_was_already_on_the_record_and_that_is_said_so():
    from canine_dsp import hsa_horizon as H
    half = H.STORED["recommended"]["by_growth_half_swept"]
    assert half["faster"] > half["slower"]          # it was there all along
    a = S.GROWTH_STRATUM_IS_AN_AXIS_OF_THE_VERDICT
    assert "I_DID_NOT_DISCOVER_THE_DIRECTION" in a
    assert "0.582" in a["I_DID_NOT_DISCOVER_THE_DIRECTION"]


def test_the_derivation_was_attempted_and_the_series_disagree():
    d = S.CAN_AN_EARLY_STAGE_GROWTH_RATE_BE_DERIVED
    assert d["answer"].startswith("NO")
    assert "26225611" in d["the_cohort_the_bar_comes_from"]
    assert "9459832" in d["the_one_explicitly_staged_series"]
    assert "32562436" in d["a_third_axis_that_is_larger_than_stage"]
    assert "German" in d["searched"]


def test_the_stored_terciles_are_REGENERATED_not_read():
    """Added 2026-12-31. The guard on these numbers read them instead of recomputing them, so it
    passed over the change that moved all three when immune competence entered the patient model.
    A stored record graded against itself is this project's named recurring fault; this test
    re-runs the simulation and fails if the stored values drift from it."""
    import numpy as np
    from canine_dsp import hsa_horizon as H

    n = 60_000
    p = H.draw(n, 41)
    out = H.simulate(H.RECOMMENDED, n=n, seed=41, params=p)
    cleared, g = out["_cleared"], p["g"]
    lo, hi = np.percentile(g, [33.333, 66.667])
    fresh = {
        "slowest": float(cleared[g <= lo].mean()),
        "middle": float(cleared[(g > lo) & (g <= hi)].mean()),
        "fastest": float(cleared[g > hi].mean()),
    }
    stored = H.STORED["recommended"]["by_growth_tercile"]
    for key, value in fresh.items():
        assert abs(value - stored[key]) < 0.02, (
            f"stored {key} tercile is {stored[key]} and the model now gives {value:.3f}: "
            "refresh the stored record rather than letting the guard read it")
