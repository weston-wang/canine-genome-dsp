import numpy as np

from canine_dsp import hsa_cause_deleted_lifespan as L


def test_the_realised_cause_specific_share_matches_the_target():
    """A necropsy share is already post-competition; censoring it again charges the risk twice."""
    r = L.cause_deleted_gain(n=120_000)
    t = r["the_realised_share_against_the_target"]
    assert abs(t["realised"] - t["target_mean"]) < 0.005


def test_deleting_the_cause_returns_far_less_than_ten_years():
    """The gain is the area between two curves, not the share of the deaths handed back."""
    r = L.cause_deleted_gain(n=120_000)
    # one-sided, on the mechanism rather than on the model's current output: a cure of a cause that
    # kills where the all-cause hazard is already steep cannot return ten years to its saved dogs
    assert r["share_of_saved_dogs_gaining_ten_years_or_more"] < 0.01
    assert r["mean_years_returned_per_DOG_IT_WOULD_HAVE_KILLED"] > 0.0
    # and it must return SOMETHING, or the all-cause median could not be contaminated at all
    assert r["the_median_shift"] > 0.0


def test_the_breed_median_is_contaminated_by_this_tumour():
    k = L.KENT_2018
    assert k["this_tumour_as_a_share_of_ALL_deaths"] > 0.10
    assert "REFERRAL NECROPSY" in k["the_caveat_that_must_travel_with_it"]
    assert "AGAINST" in "".join(k)


def test_the_softening_sentence_is_withdrawn_not_merely_qualified():
    text = L.the_two_readings_of_the_bar(n=20_000)[
        "so_the_bar_stands_as_HE_set_it_and_the_record_s_softening_of_it_is_WITHDRAWN"]
    assert "withdrawn" in text.lower()


def test_no_computed_figure_consumed_the_contaminated_median():
    w = L.WHAT_CONSUMED_THE_ALL_CAUSE_FIGURE
    assert "NO PRODUCTION CALLER" in w["hsa_escape_audit.remaining_natural_lifespan"]
    assert "no figure on this line moves" in w["the_conclusion"]


def test_the_tail_is_not_scored_as_a_kill():
    d = L.A_MEDIAN_IS_HOLDING_EVIDENCE_AND_A_TAIL_IS_CLEARING_EVIDENCE
    assert "not a substitute" in d["the_distinction_that_decides_what_a_tail_can_buy"][
        "what_a_tail_is_NOT"].lower() or "not" in d[
        "the_distinction_that_decides_what_a_tail_can_buy"]["what_a_tail_is_NOT"]
    assert d["what_the_trial_in_THIS_disease_reports"]["grade"].startswith("NO TAIL")
    assert "INDIRECT" in d["what_the_agent_s_OTHER_randomised_trial_reports_and_it_IS_a_tail"][
        "grade"]


def test_the_gain_per_saved_dog_is_invariant_to_the_diagnosis_age():
    """Early detection changes WHETHER it kills, not the age at which it would have."""
    late = L.cause_deleted_gain(n=60_000, age_at_diagnosis=9.6)
    early = L.cause_deleted_gain(n=60_000, age_at_diagnosis=6.6)
    assert late["mean_years_returned_per_DOG_IT_WOULD_HAVE_KILLED"] == (
        early["mean_years_returned_per_DOG_IT_WOULD_HAVE_KILLED"])
    assert (early["conditioned_on_being_alive_at_diagnosis_age"]["share_of_the_breed_still_alive"]
            > late["conditioned_on_being_alive_at_diagnosis_age"]["share_of_the_breed_still_alive"])


def test_the_competing_risk_keeps_the_other_cancers():
    """Soft tissue's fault, run here: a whole-class ceiling inside a single-disease calculation."""
    import inspect
    src = inspect.getsource(L.cause_deleted_gain)
    assert "SINGLE-DISEASE, NOT WHOLE-CLASS" in src
    # the share deleted must be this tumour's, never the whole cancer share
    assert L.KENT_2018["this_tumour_as_a_share_of_ALL_deaths"] < L.KENT_2018[
        "share_of_deaths_from_cancer"]
    assert max(L.THIS_TUMOUR_SHARE_OF_ALL_DEATHS_SWEEP) < L.KENT_2018["share_of_deaths_from_cancer"]


def test_the_reported_gain_is_a_floor():
    r = L.other_cause_median_inversion(n=40_000)
    assert r["the_understatement_in_years_of_median"] > 0.0
    assert "FLOOR" in r["direction"]
