"""No verdict is a share of dogs: each stratum reads closed or open for every dog in it."""
import pytest

from canine_dsp import hsa_strata as S


@pytest.fixture(scope="module")
def r():
    return S.strata(n=3000, seed=2718)          # NOT the seed the boundaries were found on


def test_the_fast_stratum_is_closed_in_every_dog_and_the_slow_in_none(r):
    for course in r.values():
        assert course["FAST_stratum"]["cleared"] == 1.0
        if course["SLOW_stratum"]["cleared"] is not None:
            assert course["SLOW_stratum"]["cleared"] == 0.0


def test_the_three_strata_cover_every_dog_exactly_once(r):
    for course in r.values():
        total = sum(course[k]["share_of_dogs_in_it"]
                    for k in ("FAST_stratum", "BAND_between", "SLOW_stratum"))
        assert abs(total - 1.0) < 0.002


def test_the_unresolved_band_is_reported_as_unresolved_and_never_averaged_in(r):
    for course in r.values():
        band = course["BAND_between"]
        assert band["verdict"].startswith("NOT RESOLVED")
        assert 0.0 < band["cleared"] < 1.0
        assert band["cleared_in_the_lower_burden_half"] > band["cleared_in_the_higher_burden_half"]


def test_the_longer_course_passes_the_toxicity_gate_and_narrows_the_open_strata(r):
    a, b = r["activator_72_weeks"], r["activator_96_weeks"]
    assert a["toxicity_gate_passes"] and b["toxicity_gate_passes"]
    assert b["FAST_stratum"]["share_of_dogs_in_it"] > a["FAST_stratum"]["share_of_dogs_in_it"]


def test_the_fixed_patient_says_what_each_assumption_removes():
    for name, row in S.THE_FIXED_PATIENT.items():
        assert "removes" in row, name
    assert S.THE_FIXED_PATIENT["growth_rate"]["removes"] == "nothing"


def test_agent_and_dog_inputs_partition_the_draw():
    from canine_dsp import hsa_horizon as H
    keys = set(H.draw(10))
    assert set(S.AGENT_INPUTS) | set(S.DOG_AND_TUMOUR_INPUTS) == keys
    assert not set(S.AGENT_INPUTS) & set(S.DOG_AND_TUMOUR_INPUTS)
