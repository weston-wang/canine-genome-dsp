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
