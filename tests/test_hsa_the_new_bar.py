from canine_dsp import hsa_the_new_bar as B


def test_the_old_bar_figures_are_marked_as_such():
    k = B.WHICH_FIGURE_ANSWERS_WHICH_BAR
    assert "DO_NOT_QUOTE_AS_THE_VERDICT" in "".join(k)
    assert "CHANGES ROLE, NOT VALUE" in k[
        "answered_THE_OLD_BAR_ten_years_alive__DO_NOT_QUOTE_AS_THE_VERDICT"][
        "the 84%-injured result for a ten-year holding course"]


def test_the_whole_course_mortality_is_not_used_as_the_programme_s_own():
    m = B.mortality_attributable_to_this_programme(n=30_000)
    assert m["this_programme_s_OWN_added_mortality"] < m[
        "the_whole_course_figure_that_answers_a_different_question"]
    assert m["for_the_cardiac_stratum"] > m["this_programme_s_OWN_added_mortality"]
    assert "1 - prod(1 - p)" in m["the_combination_rule"]


def test_the_verdict_carries_an_extinction_day_beside_every_cleared_share():
    v = B.the_verdict(n=3_000)
    for row in v["by_growth_stratum"].values():
        assert row["median_extinction_day"] is not None
        assert row["median_extinction_day"] < v["last_dose_day"], (
            "an extinction day after the last dose is not evidence of removal")
        assert row["extinction_before_the_last_dose"] > 0.90
        assert row["removed_AND_survived_the_treatment"] < row["disease_removed"]


def test_the_weak_half_is_named_as_the_second_conjunct():
    v = B.the_verdict(n=3_000)
    assert "SECOND conjunct" in v["the_honest_weak_half"]
    assert "remaining years" in v["what_is_NOT_in_this_number"]
