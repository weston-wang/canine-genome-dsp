import numpy as np

from canine_dsp import hsa_brain_prophylaxis as B


def test_the_fit_passes_through_both_measured_points():
    lq = B.linear_quadratic()
    for d, sf in ((2.0, B.SF2), (5.0, B.SF5)):
        assert abs(np.exp(-(lq["alpha_per_Gy"] * d + lq["beta_per_Gy2"] * d * d)) - sf) < 1e-9


def test_the_human_preventive_course_is_nearly_useless_here():
    r = B.depth_by_scheme(n=20_000)
    assert r["25 Gy in 10 (the human preventive course)"]["logs_removed_central"] < 1.5


def test_no_scheme_inside_the_brain_ceiling_covers_the_occult_range():
    """One-sided on the definition: an occult deposit can hold a million cells (six logs)."""
    r = B.depth_by_scheme(n=20_000)
    inside = [v for v in r.values() if v["inside_the_brain_ceiling"]]
    assert inside
    assert max(v["logs_removed_5_95"][1] for v in inside) < 6.0
    assert "does not close" in B.THE_VERDICT["status"]


def test_a_scheme_extrapolated_past_the_measured_dose_says_so():
    r = B.depth_by_scheme(n=5_000)
    assert r["30 Gy in 5"]["extrapolated_beyond_the_measured_5_Gy"]
    assert not r["25 Gy in 5"]["extrapolated_beyond_the_measured_5_Gy"]
