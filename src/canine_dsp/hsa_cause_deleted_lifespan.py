"""An all-cause lifespan figure cannot bound what curing one cause is worth.

Wes, 2026-12-31, verbatim: "no all of those hold, i believe these diseases are part of the reason
why dogs dont live longer, so 10 years is an important hold". That is a claim with an arithmetic
consequence for this line, because ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE bounds the value of a cure with
BREED_MEDIAN_LIFESPAN_YEARS -- an ALL-CAUSE median that CONTAINS THIS TUMOUR'S OWN DEATHS. Using it
as the ceiling subtracts the benefit from the benchmark, and it flatters doing nothing, which is the
same direction as the comparator error corrected an hour earlier.

The counter-mechanism, from the oral line, is equally important and runs the other way: REMOVING A
CAUSE OF DEATH DOES NOT HAND BACK ITS SHARE OF THE DEATHS AS EXTRA YEARS, because the dogs saved
then die of something else. THE GAIN IS THE AREA BETWEEN THE TWO SURVIVAL CURVES, and this tumour
kills where the all-cause hazard is already steep.

So this module does the competing-risk arithmetic rather than arguing about it, per the standing
rule that a bounded unknown gets a prior and a sweep.

THE ONE USE OF THESE NUMBERS THAT IS BARRED (Wes, 2026-12-31: "dont look at age as part of this, im
saying that shouldnt be a factor in our search from the getgo"). Everything computed here answers a
question Wes asked directly and STANDS AS AN ANSWER TO IT. It may NOT feed back into the search as a
ceiling on the value of a cure, a weight on the prize, or a reason one stratum is worth less work.
Measuring what a cure RETURNS and bounding what a cure is WORTH are two uses of one number, and only
the second is barred. See hsa_age_is_not_a_factor.
"""

from __future__ import annotations

import numpy as np

# -------------------------------------------------------------------------------------------------
# 1. the anchors, all from one breed-and-tumour cohort so the shares are internally consistent
# -------------------------------------------------------------------------------------------------

KENT_2018 = {
    "pmid": "29408871",
    "doi": "10.1371/journal.pone.0192578",
    "what_it_is": "655 Golden Retriever necropsies at one academic centre, 1989-2016; age known "
                  "for 652.",
    "median_age_at_death_years": 9.15,
    "share_of_deaths_from_cancer": 0.650,
    "this_tumour_as_a_share_of_cancer_deaths": 0.2264,
    "this_tumour_as_a_share_of_ALL_deaths": 0.650 * 0.2264,          # 0.1472
    "median_age_dying_of_cancer_years": 9.83,
    "median_age_dying_of_anything_else_years": 6.93,
    "why_this_is_the_right_anchor": "it is the one source that gives the cause-specific SHARE and "
                                    "the AGES of the two groups in the same cohort, in a breed this "
                                    "line's dog belongs to, with this tumour named as the single "
                                    "most common histology among cancer deaths.",
    "the_caveat_that_must_travel_with_it": "a REFERRAL NECROPSY population, so 65% cancer is not a "
                                           "population figure -- dogs dying of trauma or old age at "
                                           "home are under-represented and dogs referred for a "
                                           "tumour are over-represented. The share is therefore "
                                           "swept, not taken at face value.",
    "the_half_that_cuts_AGAINST_the_claim_and_is_reported_anyway": (
        "cancer deaths in this cohort are LATER than non-cancer deaths, 9.83 against 6.93 years "
        "(p<0.0001). The dogs dying of this tumour were already the longer-lived ones, which is "
        "exactly the configuration in which deleting a cause returns the least life."),
}

# Waters 2009 (PMID 19732047), already on this line's record: large-breed usual age at death
# 8.0-10.8 years. Used as the sweep range for the all-cause median rather than a single breed value.
ALL_CAUSE_MEDIAN_SWEEP_YEARS = (8.0, 10.8)

# Kent's 0.1472 is one referral cohort. Swept wide enough to contain a population value either side.
THIS_TUMOUR_SHARE_OF_ALL_DEATHS_SWEEP = (0.05, 0.25)

MEAN_AGE_AT_DIAGNOSIS_YEARS = 9.6                 # as ROUTE_11 has it
EARLY_DETECTION_DIAGNOSIS_YEARS = (5.6, 7.6)      # ROUTE_11's own 2-4 year lead applied


# -------------------------------------------------------------------------------------------------
# 2. the competing-risk Monte Carlo
# -------------------------------------------------------------------------------------------------

def _gompertz_age_at_death(rng: np.random.Generator, n: int, median: np.ndarray,
                           shape: np.ndarray) -> np.ndarray:
    """Gompertz age at death with the given median and rate of hazard increase.

    Gompertz is the standard mortality law for a species past maturity: hazard h(t) = a*exp(b*t),
    so the share of remaining life lost to any cause falls as the animal ages. That property is the
    whole point here -- it is what makes a cure late in life worth less than the same cure early.
    """
    u = rng.random((n,))
    # S(t) = exp(-(a/b)(e^{bt}-1)); invert for t, with a set so that S(median)=0.5
    b = shape
    a = b * np.log(2.0) / (np.exp(b * median) - 1.0)
    return np.log(1.0 - b * np.log(u) / a) / b


def cause_deleted_gain(n: int = 200_000, seed: int = 11,
                       age_at_diagnosis: float = MEAN_AGE_AT_DIAGNOSIS_YEARS) -> dict:
    """Years of life a cure of THIS tumour returns, as the area between the two survival curves.

    Sampled, not assumed: each dog gets an other-cause age at death and, if this tumour is its fate,
    an age at death from this tumour. Lifespan with the disease is the earlier of the two; lifespan
    with the disease deleted is the other-cause age alone. The gain is the difference, and it is
    ZERO for every dog that was never going to die of this tumour.
    """
    rng = np.random.default_rng(seed)
    # THE COMPETING RISK IS SINGLE-DISEASE, NOT WHOLE-CLASS, and that is deliberate: curing THIS
    # tumour does not prevent the breed's other cancers, which were 65% of deaths in Kent's cohort
    # against this tumour's 15%, so the other cancers MUST stay in the competing risk. Deleting the
    # whole class would be a different and much larger claim. The soft tissue line found the
    # opposite error -- a whole-class ceiling inside a single-disease calculation -- and it runs the
    # other way, making its corrected figure LOWER. Checked here and absent.
    median = rng.uniform(*ALL_CAUSE_MEDIAN_SWEEP_YEARS, n)
    shape = rng.uniform(0.25, 0.65, n)             # Gompertz b for large dogs, swept
    share = rng.uniform(*THIS_TUMOUR_SHARE_OF_ALL_DEATHS_SWEEP, n)

    # AND A CALIBRATION THE FIRST VERSION GOT CONSERVATIVE, now stated rather than left implicit.
    # `median` is the ALL-CAUSE median, which still contains THIS tumour's own deaths, and it is
    # being used as the OTHER-cause median. So the other-cause hazard carries a share of deaths it
    # should not, the saved dog is given too little remaining life, and THE GAIN REPORTED HERE IS A
    # FLOOR. The inversion is reported by other_cause_median_inversion() rather than applied,
    # because applying it would move a figure in the FAVOURABLE direction on an assumed hazard
    # shape, which is the move this line does not make.
    other_cause = _gompertz_age_at_death(rng, n, median, shape)

    # This tumour's own age at death. Kent puts cancer deaths LATER than other deaths, so it is
    # drawn around the measured cancer median rather than around the all-cause median.
    tumour_age = rng.normal(KENT_2018["median_age_dying_of_cancer_years"], 1.8, n)
    tumour_age = np.clip(tumour_age, 2.0, 18.0)

    # CALIBRATION, and the first version of this got it wrong in the direction of understating the
    # gain. Kent's 0.147 is a share of ACTUAL deaths, i.e. it is ALREADY post-competition. Drawing a
    # dog as tumour-fated at that rate and THEN censoring it against the other-cause age charges the
    # competing risk twice and realised only 0.064. So susceptibility is solved for: a dog dies of
    # this tumour iff its tumour age comes first AND it is susceptible, with susceptibility set so
    # that the REALISED cause-specific share equals the swept target.
    tumour_comes_first = tumour_age < other_cause
    p_first = float(tumour_comes_first.mean())
    susceptible = rng.random(n) < np.clip(share / p_first, 0.0, 1.0)
    dies_of_this_tumour = tumour_comes_first & susceptible
    with_disease = np.where(dies_of_this_tumour, tumour_age, other_cause)
    deleted = other_cause

    gain = deleted - with_disease
    saved = dies_of_this_tumour

    at_dx = with_disease > age_at_diagnosis
    return {
        "share_of_dogs_this_tumour_actually_kills": float(saved.mean()),
        "mean_years_returned_per_DOG_in_the_breed": float(gain.mean()),
        "mean_years_returned_per_DOG_IT_WOULD_HAVE_KILLED": float(gain[saved].mean()),
        "median_years_returned_per_dog_it_would_have_killed": float(np.median(gain[saved])),
        "the_90th_percentile_of_the_gain_in_those_dogs": float(np.percentile(gain[saved], 90)),
        "share_of_saved_dogs_gaining_ten_years_or_more": float((gain[saved] >= 10.0).mean()),
        "all_cause_median_with_the_disease": float(np.median(with_disease)),
        "all_cause_median_with_it_deleted": float(np.median(deleted)),
        "the_median_shift": float(np.median(deleted) - np.median(with_disease)),
        "the_realised_share_against_the_target": {
            "target_mean": float(share.mean()),
            "realised": float(saved.mean()),
            "why_they_must_match": "a cause-specific share measured at necropsy is already "
                                   "post-competition; censoring it again charges the competing "
                                   "risk twice.",
        },
        "conditioned_on_being_alive_at_diagnosis_age": {
            "age": age_at_diagnosis,
            "share_of_the_breed_still_alive": float(at_dx.mean()),
            "why_the_gain_itself_does_not_depend_on_this_age": (
                "EARLY DETECTION DOES NOT CHANGE THE AGE AT WHICH THIS TUMOUR WOULD HAVE KILLED THE "
                "DOG; it changes whether it kills. So the years a cure returns per saved dog are "
                "the same at either diagnosis age, and only the share of the breed still alive to "
                "be diagnosed moves. The two blocks differing in one field is the correct answer, "
                "not a dropped argument."),
        },
    }


def the_two_readings_of_the_bar(n: int = 200_000, seed: int = 11) -> dict:
    """Ten years from diagnosis, read literally, against ten years read as cure."""
    late = cause_deleted_gain(n=n, seed=seed, age_at_diagnosis=MEAN_AGE_AT_DIAGNOSIS_YEARS)
    early = cause_deleted_gain(n=n, seed=seed,
                               age_at_diagnosis=float(np.mean(EARLY_DETECTION_DIAGNOSIS_YEARS)))
    return {
        "diagnosed_at_9_6": late,
        "diagnosed_at_6_6_under_early_detection": early,
        "what_this_settles": (
            "Wes is RIGHT that an all-cause median cannot bound the value of a cure -- this tumour "
            "is inside that median, at roughly 15% of all deaths in the breed (Kent 2018). He is "
            "also right that it is part of why these dogs do not live longer. But the cure does NOT "
            "return ten years to the dog it saves, because the saved dog meets the other-cause "
            "hazard of a nine-to-ten-year-old large breed within a year or two."),
        "so_the_bar_stands_as_HE_set_it_and_the_record_s_softening_of_it_is_WITHDRAWN": (
            "ROUTE_11 said the practical target is 'EASIER than the one being modelled' because the "
            "dog's remaining life is shorter than ten years. That sentence used an all-cause median "
            "as a ceiling and so flattered doing nothing. It is withdrawn. The ten-year horizon is "
            "not a conservative proxy to be relaxed; it is the hold Wes asked for, and this line "
            "already tests it."),
        "and_the_honest_cost_of_the_claim": (
            "the arithmetic of ROUTE_11 is NOT overturned. A dog diagnosed at 9.6 and cured still "
            "faces a steep other-cause hazard, so ten more years of LIFE remains out of reach for "
            "reasons that have nothing to do with this tumour. What changes is which statement the "
            "line leads with: the horizon is a test for cure, and the years a cure returns are "
            "computed here rather than bounded by a contaminated median."),
    }


# -------------------------------------------------------------------------------------------------
# 3. what in this line consumed the contaminated figure
# -------------------------------------------------------------------------------------------------

WHAT_CONSUMED_THE_ALL_CAUSE_FIGURE = {
    "the_search": "every use of a lifespan or age-at-death figure on this line.",
    "hsa_escape_audit.remaining_natural_lifespan": (
        "HAS NO PRODUCTION CALLER, recorded as such on this line hours ago. So the contaminated "
        "figure reaches no computed number -- the defect is in the PROSE that quotes it, not in the "
        "arithmetic of the model. Under rule 11 that makes it a wrong STATEMENT rather than an open "
        "gap, and the repair is to withdraw the statement, which is done above."),
    "hsa_horizon_and_guards": "quotes the same figures to argue the horizon costs nothing. The "
                              "cost-nothing half stands on its own evidence (five years and ten "
                              "give the same answer to 0.001 because everything that fails has "
                              "failed by year three) and does not depend on any lifespan figure.",
    "hsa_horizon.simulate": "carries NO competing all-cause mortality at all, so it never applied "
                            "the contaminated figure either. Its ten-year output is a statement "
                            "about the TUMOUR, which is the quantity Wes is asking to hold.",
    "the_conclusion": "no figure on this line moves. One sentence is withdrawn, and the years a "
                      "cure returns are now computed instead of being bounded by a median that "
                      "contains this tumour's own deaths.",
}


# -------------------------------------------------------------------------------------------------
# 4. the tail as clearing evidence -- the bone line's addition, applied to this line's own agent
# -------------------------------------------------------------------------------------------------

A_MEDIAN_IS_HOLDING_EVIDENCE_AND_A_TAIL_IS_CLEARING_EVIDENCE = {
    "the_addition": "a share of dogs still free of disease many course-lengths after the last dose "
                    "cannot be an arrest, because an arrested tumour resumes when the drug stops. A "
                    "relapse hazard that falls with time says the same thing from the curve's shape.",
    "why_it_matters_here": "this line's one unobtainable number is a permitted-readout kill for the "
                           "macrophage activator -- the assay was run in dogs and no rate was "
                           "reported. A tail would answer the question without new data.",

    "what_the_trial_in_THIS_disease_reports": {
        "source": "Vail 1995, 32 dogs, randomised, this tumour and this agent (PMID 9815908).",
        "what_is_in_it": "medians and p-values only -- significantly prolonged disease-free survival "
                         "(p=0.037) and overall survival (p=0.029), stage I outliving stage II "
                         "(p=0.026 disease-free, p=0.017 overall). NO SHARE AT ANY TIMEPOINT.",
        "full_text": "not in PubMed Central; no PMC identifier returned for this record, so the "
                     "abstract is the limit of what is retrievable here.",
        "searched_and_empty": "a search for a long-term-survivor report of this agent in this "
                              "tumour returns nothing. Recorded as searched, not as unsearched.",
        "grade": "NO TAIL AVAILABLE IN THIS DISEASE.",
    },

    "what_the_agent_s_OTHER_randomised_trial_reports_and_it_IS_a_tail": {
        "source": "MacEwen 1999, 50 dogs, randomised, double-blind, oral melanoma (PMID 10632367).",
        "the_tail": "within stage I, 80% of the dogs treated with this agent were STILL ALIVE AT "
                    "MORE THAN TWO YEARS. The course in this agent's canine programmes is 8 weeks, "
                    "so two years is roughly THIRTEEN COURSE-LENGTHS past the last dose.",
        "the_shape_of_the_result_matters_as_much_as_the_number": (
            "no difference in disease-free or overall survival with all stages combined, and none "
            "within stage II or stage III. The entire effect is a TAIL IN STAGE I -- which is "
            "exactly the dog this line models, because the standing assumption is early detection."),
        "why_it_is_INDIRECT_and_said_so_under_rule_10": "another tumour and another species of "
                                                        "presentation. It is evidence about THE "
                                                        "AGENT, not about this disease.",
        "and_the_part_that_limits_it": "the endpoint is ALIVE, not disease-free, and the abstract "
                                       "gives no two-year share for the control arm, so the tail "
                                       "cannot be read as a difference. The trial's own conclusion "
                                       "is a prolongation of survival time in early-stage disease.",
        "grade": "TAIL PRESENT, INDIRECT, STAGE-I-CONFINED.",
    },

    "the_distinction_that_decides_what_a_tail_can_buy": {
        "what_a_tail_is_NOT": "a depth of kill. A share of dogs alive or disease-free gives no logs "
                              "removed, so it cannot be converted into the kappa the clearing "
                              "arithmetic consumes. It is not a substitute for the unreported assay.",
        "what_a_tail_IS_and_it_is_better_than_the_assay_for_one_purpose": (
            "a DIRECT OUTCOME CALIBRATION OF THE QUANTITY THE TEN-YEAR FIGURE REPORTS. This line's "
            "headline is a SHARE OF DOGS THAT CLEAR. A tail is a measured share of dogs that "
            "cleared. So it answers the question AT THE OUTPUT rather than at the input, bypassing "
            "the kill rate entirely -- and an outcome-calibrated figure pays no patient-model "
            "penalty, because the trial's dogs had whatever competence they had."),
        "the_consequence_for_this_line": "the right use of the tail is as a CEILING OR FLOOR ON THE "
                                         "CLEARED SHARE for an early-stage dog, not as a kill rate "
                                         "fed into the simulation. Scoring it as a kill would be the "
                                         "cross-compound transfer error in another costume: taking "
                                         "a number measured as an outcome and consuming it as a "
                                         "mechanism.",
        "what_would_settle_it_in_THIS_disease": "the 32-dog trial's own disease-free share at 12 or "
                                                "24 months, which exists in the paper's figures and "
                                                "is not retrievable from the abstract.",
    },

    "honest_statement_of_where_this_leaves_the_open_question": (
        "the permitted-readout kill is STILL UNOBTAINED, and the tail does not obtain it. What the "
        "tail does is make the clearing claim testable at the level this line actually reports: an "
        "80% two-year share in early-stage disease on this agent, in another tumour, is the same "
        "order as this line's 0.54-0.73 cleared share, which is a coincidence worth stating and not "
        "a validation."),
}


def other_cause_median_inversion(n: int = 200_000, seed: int = 11) -> dict:
    """How much the gain is understated by using an all-cause median as the other-cause median.

    Solved rather than asserted: find the other-cause median which, once this tumour is put back as
    a competing cause, reproduces the observed all-cause median. The difference between the gain at
    that median and the gain as reported is the size of the conservatism.
    """
    rng = np.random.default_rng(seed)
    target = float(np.mean(ALL_CAUSE_MEDIAN_SWEEP_YEARS))
    share = float(np.mean(THIS_TUMOUR_SHARE_OF_ALL_DEATHS_SWEEP))
    shape = np.full(n, 0.45)
    lo, hi = target, target + 4.0
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        other = _gompertz_age_at_death(rng, n, np.full(n, mid), shape)
        tum = np.clip(rng.normal(KENT_2018["median_age_dying_of_cancer_years"], 1.8, n), 2.0, 18.0)
        first = tum < other
        susceptible = rng.random(n) < np.clip(share / float(first.mean()), 0.0, 1.0)
        observed = np.median(np.where(first & susceptible, tum, other))
        if observed < target:
            lo = mid
        else:
            hi = mid
    corrected_median = 0.5 * (lo + hi)
    return {
        "all_cause_median_observed": target,
        "other_cause_median_that_reproduces_it": round(corrected_median, 3),
        "the_understatement_in_years_of_median": round(corrected_median - target, 3),
        "direction": "the gain reported by cause_deleted_gain is a FLOOR; the true figure is larger "
                     "by roughly this much of remaining life per saved dog.",
        "why_it_is_reported_and_not_applied": "it moves a figure in the FAVOURABLE direction and "
                                              "rests on an assumed Gompertz shape rather than a "
                                              "measured other-cause life table. Reported, not wired.",
    }
