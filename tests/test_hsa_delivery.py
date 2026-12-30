"""Tests for the delivery axis against the open corner (Spleen line)."""

from canine_dsp import hsa_delivery as d


def test_procedural_hazard_is_taken_from_the_canine_trial_not_assumed():
    cap = d.session_cap()
    # Beta(4, 25) and Beta(3, 26) posterior means on 3/27 and 2/27.
    assert abs(cap["per_session_major_rate"] - 4 / 29) < 1e-3
    assert abs(cap["per_session_fatal_rate"] - 3 / 29) < 1e-3


def test_the_route_cannot_supply_the_exposure_the_corner_requires():
    r = d.exposure_the_route_can_supply(540.0)
    assert r["sessions_scored"] == 2
    assert r["exposure_days_supplied"] == 56.0
    assert r["fraction_of_requirement_met"] < 0.15
    assert r["verdict"] == "FAILS"


def test_the_verdict_does_not_rest_on_the_stated_mortality_cap():
    strict = d.exposure_the_route_can_supply(540.0)
    # Scoring is against the derived grade >=3 budget, so loosening the stated
    # mortality cap to anything at all cannot change the answer.
    assert strict["scored_against"].startswith("the 0.33 grade")
    loose = d.session_cap(mortality_cap=0.5)
    assert loose["sessions_inside_the_0.33_grade3_budget"] == 2


def test_local_delivery_gain_is_bounded_by_the_full_dose_run():
    assert d.corner_with_local_delivery(0.0)["corner_cleared"] == 0.78
    best = d.corner_with_local_delivery(1.0)
    assert best["corner_cleared"] == best["ceiling_at_h_equals_1"] == 0.962
    assert best["gain_over_systemic_only"] < 0.2


def test_the_already_tested_negatives_in_this_disease_are_recorded():
    joined = " ".join(b for _, b in d.ALREADY_IN_THE_RECORD)
    assert "18196746" in joined   # cavity delivery failed in this disease
    assert "22077409" in joined   # reformulation changed nothing, randomised


def test_five_languages_were_searched_and_two_routes_came_from_asian_sources():
    langs = d.NON_ENGLISH_SEARCH_THIS_PASS["languages"]
    for lang in ("English", "Japanese", "Chinese", "Korean", "German"):
        assert lang in langs
    assert "39906045" in " ".join(r["effect_in_this_tumour"] for r in d.ROUTES)
