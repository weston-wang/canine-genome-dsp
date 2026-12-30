from canine_dsp import hsa_buildable as b


def test_target_prevalence_needed_is_high():
    assert 0.85 < b.frontier()["target_prevalence_needed_even_with_a_perfect_construct"] < 0.9


def test_psma_radioligand_rate_is_derived_and_too_small():
    assert abs(b.time_ratio_to_k(8.7 / 3.4) - 0.609) < 0.002


def test_no_english_screen_candidate_closes_the_corner():
    assert all("FAILS" in c["verdict"] or "NOT DERIVABLE" in c["verdict"] for c in b.CANDIDATES)


def test_the_non_english_candidate_closes_it_and_says_what_is_weak():
    r = b.corner_with_kdm2b(540)
    assert r["corner_cleared"] > 0.9 and r["whole_space_cleared"] > 0.99
    assert "swept" in r["toxicity"]
    assert "Japanese and Chinese" in b.FINAL_VERDICT


def test_derived_load_is_stricter_than_the_flat_sweep():
    d = b.DERIVED_LOAD_RESULT
    assert d["corner_cleared"]["derived, 18 months"] < d["corner_cleared"]["flat sweep (withdrawn)"]
    assert d["whole_space_cleared"]["derived, 18 months"] < 0.95
    assert "class assumption" in b.DERIVED_LOAD_METHOD["anchor"]


def test_adding_the_anchored_radioligand_helps_and_is_within_budget():
    a = b.ADDING_THE_RADIOLIGAND
    assert a["marrow_whole_course_with_it"] < 0.33
    assert a["whole_space_cleared"] > b.DERIVED_LOAD_RESULT["whole_space_cleared"]["derived, 18 months"]
