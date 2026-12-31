"""Conditioning the mortality, and credit taken past a trial's own course length."""
from canine_dsp import hsa_course_length as C
from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_net_survival as N


def test_the_two_strata_differ_and_the_reported_figure_is_the_late_one():
    m = C.mortality_by_stratum(n=50_000)
    low = m["no_cardiac_involvement_91_3_percent"]["median"]
    high = m["cardiac_involvement_8_7_percent"]["median"]
    assert low < high
    assert m["as_reported_cohort_average"] == high
    assert low < m["population_mixture"] < high
    assert m["the_error"] > 0.10


def test_the_stratum_share_matches_the_occupancy_figure_the_line_already_uses():
    from canine_dsp import hsa_deterministic_closure as D
    occupied, basis = D.SITE_OCCUPANCY[D.Site.MYOCARDIUM]
    assert occupied
    assert "8.7%" in basis
    assert C.PERICARDIAL_SHARE == 0.087


def test_the_splenectomy_was_conditioned_and_the_heart_operation_was_not():
    rows = {r["agent"]: r for r in N.DEATH_RISKS}
    assert "stratum_prior" in rows["splenectomy for a ruptured splenic mass"]
    assert rows["pericardectomy with right-auricular resection"]["episodes"] == 1


def test_the_recommended_course_is_longer_than_any_trial_of_the_agent():
    s = C.course_sensitivity(n=4_000)
    assert s["recommended"] > s["longest_trial_of_this_agent_anywhere"] > s["calibrated_on"]
    assert s["extrapolation_factor_against_the_calibration"] >= 9.0


def test_clearance_rises_with_the_course_and_more_than_half_rests_on_the_extrapolation():
    s = C.course_sensitivity(n=4_000)
    assert s["8_weeks"] < s["24_weeks"] < s["36_weeks"] < s["72_weeks"]
    assert s["share_of_the_headline_that_rests_on_it"] > 0.4


def test_the_harm_is_charged_over_the_same_course_so_there_is_no_asymmetry():
    """Benefit extended and cost not is the failure shape; both must move with the schedule."""
    import dataclasses
    short = H.cumulative_toxicity(dataclasses.replace(H.RECOMMENDED, activator_weeks=8), n=4_000)
    long = H.cumulative_toxicity(H.RECOMMENDED, n=4_000)
    axis = "inflammation"
    assert long["axes"][axis]["expected"] > short["axes"][axis]["expected"]


def test_the_duration_sensitivity_was_already_on_the_record():
    """Rule 4: the sensitivity is not news. The BOUND is."""
    assert "already on the record" in \
        C.THE_COURSE_IS_LONGER_THAN_ANY_TRIAL_OF_IT["was_it_already_on_the_record"].lower() or \
        "was -- hsa_horizon" in C.THE_COURSE_IS_LONGER_THAN_ANY_TRIAL_OF_IT[
            "was_it_already_on_the_record"]
    assert "72 weeks" in C.THE_COURSE_IS_LONGER_THAN_ANY_TRIAL_OF_IT["was_it_already_on_the_record"]
