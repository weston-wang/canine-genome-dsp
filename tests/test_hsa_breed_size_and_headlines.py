"""Body size as an axis, and reading what sits beside every headline number."""
from canine_dsp import hsa_breed_size_and_headlines as B


def test_the_body_size_split_is_not_transferred_and_the_paper_says_why():
    assert B.BODY_SIZE["transferred_into_the_growth_bar"] is False
    assert B.BODY_SIZE["median_survival_days"]["p"] == 0.09
    assert B.BODY_SIZE["disease_free_interval_days"]["p"] == 0.02
    assert "denominator" in B.BODY_SIZE["why_not"]
    assert B.audit()["body_size_is_an_axis_not_a_transfer"] is True


def test_my_own_comparison_is_withdrawn_with_the_reason():
    assert "Withdrawn" in B.BODY_SIZE["the_withdrawn_comparison"]
    assert "mixed-arm" in B.BODY_SIZE["the_withdrawn_comparison"]


def test_the_large_stratum_is_the_one_that_applies():
    assert B.BODY_SIZE["which_stratum_applies_here"].startswith("LARGE")
    assert "31.5 kg" in B.BODY_SIZE["which_stratum_applies_here"]


def test_a_staged_series_with_no_difference_bounds_the_effect():
    assert "BOUNDS the stage effect" in B.THE_THREE_SERIES_DISAGREEING_IS_THE_ANSWER
    assert "9459832" in B.THE_THREE_SERIES_DISAGREEING_IS_THE_ANSWER


def test_the_widest_record_is_the_persistence_assumption_not_the_growth_stratum():
    rows = B.what_sits_beside_each_headline()
    assert rows[0]["record"] == "recommended.tumour_died_out"
    assert rows[0]["spread"] > 0.6
    growth = [r for r in rows if r["record"] == "recommended.by_growth_tercile"][0]
    assert rows[0]["spread"] > 3 * growth["spread"] - 0.01


def test_the_check_compares_like_with_like():
    """Its first version ranked '240 schedules, 52 passing' above every probability."""
    for r in B.what_sits_beside_each_headline():
        assert all(0.0 <= v <= 1.0 for v in r["figures"].values()), r["record"]


def test_the_ten_year_result_is_reported_as_a_function_of_three_assumptions():
    f = B.THE_TEN_YEAR_FIGURE_IS_A_FUNCTION_NOT_A_NUMBER
    assert len(f) == 4
    lo, hi = f["the_whole_space"]
    assert lo < 0.2 and hi > 0.85
    assert "does not touch the conjunction" in \
        " ".join(B.THE_SECOND_INSTANCE_THIS_CHECK_FOUND).replace("_", " ")
