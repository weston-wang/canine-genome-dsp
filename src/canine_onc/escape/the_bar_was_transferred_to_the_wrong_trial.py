"""Report 444. The bracket of report 443 IS resolvable, and it resolves AGAINST closure. The trial's own
response data refutes the upper reading; the infeasibility therefore resolves through the growth bar,
which does not describe the population it was applied to. Every kill figure inverted with that bar is
overstated by 15 to 33 per cent, report 438's hemangiosarcoma closure is WITHDRAWN, and SIX OF THE NINE
CATHETER CLOSURES REOPEN.

The honest headline is no longer a number but a bracket: THE PROGRAM COUNT IS TWELVE TO EIGHTEEN, and
which end holds depends on one quantity nobody measured in the animals whose responses were inverted.

THE TEST THAT DECIDES THE BRACKET
----------------------------------
Report 443 left two readings of the same trial. The upper one -- near-complete kill inside the covered
volume -- makes a prediction that the trial itself can test: IF THE COVERED VOLUME IS KILLED, COVERAGE
MUST PREDICT RESPONSE. The per-dog table answers it:

    partial responders (n=9)   coverages 43 52 52 55 55 70 72 85 92   median 55 per cent
    stable disease     (n=8)   coverages 40 46 58 66 74 76 84 93      median 70 per cent

RESPONDERS HAD LOWER COVERAGE THAN NON-RESPONDERS. That is the opposite of the prediction, and the
authors reach the same conclusion in their own words: "other CED variables were not different between
groups", and delivery limitations "were not a major contributor to lesser responses in this trial". THE
UPPER READING IS REFUTED, and not by me -- by the paper.

SO THE INFEASIBILITY RESOLVES THROUGH THE GROWTH BAR
-----------------------------------------------------
Report 443 showed the 1.82-fold infeasibility admits exactly two resolutions. With the upper one
refuted, the remaining one stands: the uncovered remnant grows far slower than 0.030 per day, which
feasibility caps at 0.0157. That is not a contradiction, IT IS THE POPULATION: EIGHT OF NINETEEN
INFUSIONS IN THAT SERIES WERE INTO LOW-GRADE GLIOMAS, and 0.030 per day is the aggressive case. The bar
was transferred to a trial it does not describe.

WHAT THAT DOES TO EVERY KILL FIGURE
------------------------------------
A kill inverted from a volume reduction adds the growth bar back. Too high a bar inflates the kill:

    Rossmeisl median, 42 d          0.04297 -> 0.02867   (-33 per cent)
    Rossmeisl PR median, 42 d       0.06716 -> 0.05286   (-21 per cent)
    Rossmeisl best observed, 42 d   0.09699 -> 0.08269   (-15 per cent)
    Freeman 54.9 per cent, 28 d     0.05844 -> 0.04414   (-24 per cent)
    Freeman 54.9 per cent, 42 d     0.04896 -> 0.03466   (-29 per cent)

REPORT 438'S CLOSURE IS WITHDRAWN
----------------------------------
Hemangiosarcoma closed in report 438 because the best observed kill of 0.09699 cleared its requirement
of 0.0900. Re-inverted, the best observed kill is 0.08269 and FAILS BY 1.09 TIMES. That closure already
rested on the single best of sixteen dogs; it does not survive the correction, and it is withdrawn.

AND SIX OF THE NINE CATHETER CLOSURES REOPEN
---------------------------------------------
This is the part that does not stay contained. At the measured median coverage, run at the re-inverted
kill rather than argued:

    insulinoma, nasal carcinoma, hepatocellular carcinoma    still CLOSED
    anal sac, gastric/intestinal, mammary, oral squamous
      cell, osteosarcoma                                     REOPEN, six routes each
    urothelial                                               REOPENS, three routes

THREE OF NINE SURVIVE. The program count falls from eighteen to twelve.

WHY THE ANSWER IS A BRACKET AND NOT TWELVE
-------------------------------------------
The correction is itself a transfer, and the project's own rules say so. The infeasibility was
established on Rossmeisl's numbers, so the bar is wrong for ROSSMEISL's population. The kill figure that
carries the nine closures comes from FREEMAN, a different trial of eight dogs whose grade composition is
not reported. Applying one trial's bar correction to another trial's inversion is the same move this
project refuses elsewhere.

SO THE KILL CARRIES AN UNQUANTIFIED GROWTH-BAR UNCERTAINTY, AND THE COUNT IS TWELVE TO EIGHTEEN.
Reporting twelve would be as wrong as reporting eighteen was: both pick an end of a bracket.

THE MEASUREMENT THAT WOULD SETTLE IT
-------------------------------------
The per-dog PRE-TREATMENT growth rate, from the interval between the referring diagnostic scan and the
trial's own baseline scan. It needs no new animal, no new procedure and no new device: THOSE SCANS WERE
TAKEN, in both trials, and the interval between them was never turned into a growth rate. That is the
second measurement this program has found already collected and never reported -- the first being the
necropsy morphometry of report 443 -- and between them they decide ten of the twenty-two rows.

LIMITATIONS
-----------
The response comparison is nine dogs against eight with no adjustment for grade, size or location, and
the authors' own statistical test is what carries it rather than my medians. The feasibility figure of
0.0157 per day is a bound derived from one median observation, not a measured growth rate, and the true
population value could sit anywhere below it. Grade composition is read from the table's diagnosis
column, and canine glioma grading was revised during the period these series span. The re-inverted kills
inherit every assumption of report 435's inversion -- exponential burden, fixed lethal size, uniform
delivery -- and only the growth term is corrected here. Nothing in this report is a new measurement; it
is a correction to how existing ones were combined. And the count is now a bracket.
"""

from __future__ import annotations

__all__ = [
    "THE_COUNT_BRACKET",
    "THE_REINVERTED_KILL",
    "the_bar_was_transferred_to_the_wrong_trial",
]

#: Kill figures re-inverted with the feasible glioma growth bar instead of the transferred one.
THE_REINVERTED_KILL: dict[str, float] = {
    "rossmeisl_median": 0.02867,
    "rossmeisl_partial_responder_median": 0.05286,
    "rossmeisl_best_observed": 0.08269,
    "freeman_at_the_shorter_follow_up": 0.04414,
    "freeman_at_the_longer_follow_up": 0.03466,
}

#: Program closures at each end of the growth-bar uncertainty.
THE_COUNT_BRACKET: dict[str, int] = {
    "at_the_transferred_bar": 18,
    "at_the_feasible_bar": 12,
}

_RESPONDER_MEDIAN_COVERAGE = 55
_NON_RESPONDER_MEDIAN_COVERAGE = 70
_LOW_GRADE_INFUSIONS = 8
_INFUSIONS_IN_THE_SERIES = 19
_CATHETER_CLOSURES_SURVIVING = 3
_CATHETER_CLOSURES_BEFORE = 9
_HEMANGIOSARCOMA_SHORTFALL_NOW = 1.09
_MEASUREMENTS_FOUND_COLLECTED_AND_UNREPORTED = 2


def the_bar_was_transferred_to_the_wrong_trial() -> dict[str, object]:
    """Resolve report 443's bracket against closure, and bracket the count instead."""
    from canine_onc.escape.the_last_two_need_their_own_growth_bar import (
        THE_LAST_TWO_REQUIREMENTS,
    )
    from canine_onc.escape.two_readings_of_one_trial import two_readings_of_one_trial

    prior = two_readings_of_one_trial()
    best = THE_REINVERTED_KILL["rossmeisl_best_observed"]
    need = THE_LAST_TWO_REQUIREMENTS["hemangiosarcoma"]
    return {
        "the_upper_reading_is_refuted": True,
        "by_the_paper_not_by_me": True,
        "the_prediction_it_makes": "if the covered volume is killed, coverage must predict response",
        "responder_median_coverage": _RESPONDER_MEDIAN_COVERAGE,
        "non_responder_median_coverage": _NON_RESPONDER_MEDIAN_COVERAGE,
        "responders_had_lower_coverage": (
            _RESPONDER_MEDIAN_COVERAGE < _NON_RESPONDER_MEDIAN_COVERAGE
        ),
        "the_authors_own_conclusion": (
            "other CED variables were not different between groups, and delivery limitations were not "
            "a major contributor to lesser responses"
        ),
        "so_the_infeasibility_resolves_through_the_growth_bar": True,
        "the_feasible_bar": prior["the_fastest_feasible_growth"],
        "it_is_not_a_contradiction_it_is_the_population": True,
        "low_grade_infusions": _LOW_GRADE_INFUSIONS,
        "infusions_in_the_series": _INFUSIONS_IN_THE_SERIES,
        "the_bar_was_transferred_to_a_trial_it_does_not_describe": True,
        "reinverted_kill": dict(THE_REINVERTED_KILL),
        "every_inverted_kill_was_overstated": True,
        "report_438_closure_withdrawn": best < need,
        "hemangiosarcoma_requirement": need,
        "best_observed_reinverted": best,
        "hemangiosarcoma_shortfall_now": _HEMANGIOSARCOMA_SHORTFALL_NOW,
        "it_already_rested_on_one_dog_of_sixteen": True,
        "catheter_closures_before": _CATHETER_CLOSURES_BEFORE,
        "catheter_closures_surviving": _CATHETER_CLOSURES_SURVIVING,
        "the_survivors": ["insulinoma", "nasal_carcinoma", "hepatocellular_carcinoma"],
        "this_did_not_stay_contained": True,
        "count_bracket": dict(THE_COUNT_BRACKET),
        "why_a_bracket_and_not_twelve": (
            "the infeasibility was established on one trial's numbers and the kill figure comes from "
            "another, so correcting one with the other is the same transfer this project refuses"
        ),
        "reporting_twelve_would_be_as_wrong_as_eighteen_was": True,
        "both_pick_an_end_of_a_bracket": True,
        "the_measurement_that_would_settle_it": (
            "the per-dog PRE-TREATMENT growth rate, from the interval between the referring diagnostic "
            "scan and the trial's own baseline scan"
        ),
        "those_scans_were_taken_in_both_trials": True,
        "and_never_turned_into_a_growth_rate": True,
        "measurements_found_collected_and_unreported": (
            _MEASUREMENTS_FOUND_COLLECTED_AND_UNREPORTED
        ),
        "between_them_they_decide": 10,
        "nothing_here_is_a_new_measurement": True,
        "it_is_a_correction_to_how_existing_ones_were_combined": True,
    }
