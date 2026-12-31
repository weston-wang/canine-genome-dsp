"""Two from the oral line: conditioning the mortality, and credit taken past a trial's own course.

The first is Wes's own decomposition instruction arriving as a worked example. The second is this
line's "a path must clear and STOP" reached from the efficacy side instead of the toxicity side.

Both bite here. Neither opens a route; both change a number that is quoted.
"""
from __future__ import annotations

import dataclasses

import numpy as np

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_net_survival as N


# =============================================================================================
# 1. The mortality was conditioned on the STRATUM for the splenectomy and averaged for the
#    heart operation. One of the two is half the job.
# =============================================================================================

PERICARDIAL_SHARE = 0.087      # concurrent right atrial mass at presentation, PMID 21852509

THE_HEART_OPERATION_WAS_CHARGED_TO_EVERY_DOG = {
    "what_was_already_conditioned": "the splenectomy. Its 42 deaths in 542 are not carried as a "
                                    "cohort average; _rate_draws conditions on the transfused "
                                    "share, so the dog is charged its own stratum's risk.",
    "what_was_not": "the pericardectomy. Its row carries one episode unconditionally, so "
                    "treatment_mortality() charges a heart operation to EVERY dog, including the "
                    "91.3% who have no cardiac involvement to operate on. The conditioning was "
                    "done on one procedure and not the other, in the same table.",
    "why_it_hid": "it runs AGAINST the programme -- charging an operation nobody needs makes the "
                  "net-survival gate harder, and the gate passed anyway. This line's own monotone "
                  "rule, in the direction nobody argues with.",
    "the_share": "8.7% of dogs with splenic disease have a concurrent right atrial mass at "
                 "presentation (PMID 21852509), which is the figure this line already uses to mark "
                 "the myocardium occupied. The stratum was always defined; the mortality was not "
                 "split on it.",
    "and_it_sharpens_the_early_curve_finding_rather_than_softening_it": "the pericardial stratum "
                                                                       "still pays its operation on "
                                                                       "day zero and still fails the "
                                                                       "early curve until the "
                                                                       "resection is deferred. What "
                                                                       "changes is that the other "
                                                                       "nine dogs in ten were being "
                                                                       "charged for it too.",
}


def mortality_by_stratum(n: int = 200_000) -> dict:
    """Treatment mortality for the dog who needs the heart operation and the dog who does not."""
    live = [r["agent"] for r in N.DEATH_RISKS if r["episodes"] > 0]
    without = tuple(a for a in live if "pericardectomy" not in a)
    heart = N.treatment_mortality(programme=tuple(live), n=n)
    none = N.treatment_mortality(programme=without, n=n)
    mix = none["median"] + PERICARDIAL_SHARE * (heart["median"] - none["median"])
    return {
        "no_cardiac_involvement_91_3_percent": {"median": none["median"],
                                                "10th_90th": none["10th_90th"]},
        "cardiac_involvement_8_7_percent": {"median": heart["median"],
                                            "10th_90th": heart["10th_90th"]},
        "as_reported_cohort_average": heart["median"],
        "population_mixture": round(float(mix), 4),
        "the_error": round(float(heart["median"] - mix), 4),
        "reading": "the figure on the record is the LATE stratum's, applied to every dog. The "
                   "typical dog's treatment mortality is about 12 points lower, and the mixture "
                   "that represents the population is about 11 points lower. Quote the stratum, "
                   "not the average.",
    }


# =============================================================================================
# 2. Credit taken past the longest course any trial of the agent has run, in any species.
# =============================================================================================

THE_COURSE_IS_LONGER_THAN_ANY_TRIAL_OF_IT = {
    "the_relay": "an agent cannot be credited with a kill for longer than it is given; converting a "
                 "progression delay into a continuous kill overstated that line's vaccine elevenfold "
                 "on a ten-year horizon.",
    "where_this_line_is_already_safe": "every agent's effect is charged over its own window and "
                                       "switched off at the end of it, which is what 'the path must "
                                       "clear and STOP' means in the simulation. The activator's "
                                       "post-dosing persistence is swept from ONE DAY upward, so the "
                                       "no-effect end is inside the prior.",
    "what_is_not_safe_and_is_the_finding": "the activator is GIVEN for 72 weeks in the recommended "
                                           "schedule, and 72 weeks is longer than any course of this "
                                           "agent in any species. The per-day kill is calibrated by "
                                           "solving for the rate that reproduces the trial's survival "
                                           "gain over the trial's own 56-DAY dosing window, and it is "
                                           "then collected for 504 days.",
    "the_two_trial_durations": "8 weeks in dogs (none of 14 with a related grade 3-5 event, MacEwen "
                               "1989, PMID 2733037, which is the course the kill is calibrated on) "
                               "and a 36-WEEK course in people, which is the denominator the "
                               "TOXICITY side of this same module already uses (Anderson 2014, "
                               "PMID 23997016). So the recommendation is twice the longer of the "
                               "two and nine times the one the kill came from.",
    "is_it_load_bearing": "yes, and it is more than half the headline. See course_sensitivity(): "
                          "the tumour is cleared in 0.653 of the space at 72 weeks, 0.571 at the "
                          "human 36-week course and 0.285 at the canine 8-week course.",
    "was_it_already_on_the_record": "the DURATION SENSITIVITY was -- hsa_horizon's variant table "
                                    "lists 8, 36, 72 and 104 weeks. What was NOT on the record is "
                                    "that 72 weeks exceeds every trial of this agent in every "
                                    "species, so the recommendation sits outside the evidence "
                                    "rather than inside it. Under rule 4 the sensitivity is not "
                                    "news; the bound is.",
    "the_recommendation": "report 36 weeks, the longest course any trial of this agent has run, as "
                          "the DEFENSIBLE course, and keep 72 weeks as a labelled extrapolation "
                          "rather than as the headline. That is not tuning: this line already holds "
                          "that every bound an optimiser is given must be an EVIDENCE bound "
                          "(hsa_optimize, after the optimiser ran the activator to 101 weeks because "
                          "inflammation had room). The same rule applied to the schedule gives 36.",
    "what_it_does_not_change": "no route, no cell and no condition. The matrix is scored on reach "
                               "and the conditions on effect size, neither of which depends on the "
                               "course length. It changes the ten-year clearance figure and the "
                               "margin, which are the numbers people quote.",
    "the_honest_asymmetry_check_that_came_out_clean": "the harm is charged over the same 504 days, "
                                                      "not over 36 weeks, so benefit and cost are "
                                                      "extrapolated together. The failure the oral "
                                                      "line found -- benefit extended, cost not -- "
                                                      "is not present.",
}

TRIAL_COURSE_WEEKS = {"dogs (the kill calibration)": 8, "people (the harm denominator)": 36}


def course_sensitivity(n: int = 20_000, seed: int = 41) -> dict:
    """Ten-year clearance at each trial's own course length and at the recommended one."""
    p = H.draw(n, seed)
    out = {}
    for weeks in (8, 24, 36, 72):
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=weeks)
        out[f"{weeks}_weeks"] = H.simulate(
            s, params={k: v.copy() for k, v in p.items()})["tumour_died_out"]
    out["calibrated_on"] = TRIAL_COURSE_WEEKS["dogs (the kill calibration)"]
    out["longest_trial_of_this_agent_anywhere"] = TRIAL_COURSE_WEEKS["people (the harm denominator)"]
    out["recommended"] = H.RECOMMENDED.activator_weeks
    out["extrapolation_factor_against_the_calibration"] = round(
        H.RECOMMENDED.activator_weeks / TRIAL_COURSE_WEEKS["dogs (the kill calibration)"], 1)
    out["share_of_the_headline_that_rests_on_it"] = round(
        (out["72_weeks"] - out["8_weeks"]) / out["72_weeks"], 3)
    return out


def audit() -> dict:
    s = course_sensitivity()
    return {
        "mortality_conditioned_on_the_stratum": mortality_by_stratum(n=50_000)["the_error"],
        "course_longer_than_any_trial_by": s["extrapolation_factor_against_the_calibration"],
        "clearance_at_the_longest_real_course": s["36_weeks"],
        "clearance_as_recommended": s["72_weeks"],
        "routes_cells_or_conditions_moved": 0,
    }
