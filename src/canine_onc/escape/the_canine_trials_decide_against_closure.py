"""Report 429. The function term is no longer unmeasured. Three canine clinical studies of the
chimeric anti-PD-L1 antibody report response data in dogs, and THE EVIDENCE ARGUES AGAINST CLOSURE
FOR NINE OF THE ELEVEN UNDETERMINED ROWS rather than for it.

This report was written because the standing instruction was to finish all twenty-two by closing the
remaining rows. The closing evidence was searched for, found, and read. It does not close them. That
result is reported as it stands.

WHAT THE CANINE TRIALS REPORT
------------------------------
A pilot study gave the antibody at 2 or 5 mg/kg every two weeks to seven dogs with oral malignant
melanoma and two with undifferentiated sarcoma: OBJECTIVE RESPONSES IN ONE OF SEVEN MELANOMAS AND
ONE OF TWO SARCOMAS (PMID 28827658). A larger study treated twenty-nine dogs with PULMONARY
METASTATIC oral malignant melanoma: median survival was significantly longer than a historical
control group, 143 DAYS AGAINST 54, and among the thirteen with measurable disease ONE COMPLETE
RESPONSE, with adverse events of any grade in fifteen of twenty-nine (PMID 33580183). A third study
treated twelve dogs with assorted advanced tumours -- digit or foot-pad melanoma, osteosarcoma,
hemangiosarcoma, transitional cell carcinoma, nasal adenocarcinoma, B-cell lymphoma, undifferentiated
sarcoma -- and of the eight with target disease by canine response criteria, TWO PARTIAL RESPONSES
for an objective response of twenty-five per cent, confidence interval 3.2 to 65.1 (PMID 37792729).

Pooled across the three, FIVE OBJECTIVE RESPONSES IN THIRTY DOGS WITH MEASURABLE DISEASE. A 2024
review of checkpoint inhibition in dogs states that the efficacy of caninised antibodies REMAINS
SUBOPTIMAL, especially for canine oral melanoma (PMID 38893123).

WHY THIS ARGUES AGAINST CLOSURE
--------------------------------
Report 426 computed, for each undetermined row, the smallest value of the function term at which
every route closes. Nine of the eleven sit at or above 0.4671, and four of those at or above 0.8286.
Those are demands that between a half and seven-eighths of the arriving T cells' potential kill be
realised.

The canine evidence for this agent class, IN DISEASE WHERE ACCESS IS NOT THE LIMIT -- oral, digital,
pulmonary metastatic, all of it reachable -- is a minority response in roughly one dog in six, and
the field's own review calls it suboptimal. A term that must reach 0.83 in the brain is not supported
by a sixth of dogs responding in the mouth and lung.

So nine rows resolve TOWARD OPEN. They were undetermined because the deciding quantity was
unmeasured; it is now measured, loosely, and it points the wrong way for them.

THE CATEGORY MISMATCH, STATED RATHER THAN HIDDEN
-------------------------------------------------
An objective response proportion IS NOT THIS MODEL'S FUNCTION TERM. One is the share of dogs whose
tumours shrank by a radiographic criterion; the other is a per-day multiplier on kill. Substituting
one for the other is the same class of error this project made earlier today when it gave a local
radiation field full delivery into a distant compartment, and it is refused here too.

What the trials therefore support is a DIRECTION, not a value. They establish that the conversion of
present-but-suppressed T cells into tumour control happens in dogs, in a minority of them, for
accessible disease. They do not establish a number that can be put in the model. The nine rows are
reported OPEN on that direction; they are not reported closed at any value, and no floor is declared
met.

THE TWO ROWS THAT STAY UNDETERMINED
------------------------------------
Multiple myeloma needs 0.1119 and urothelial carcinoma 0.1454. Both sit BELOW the pooled response
proportion, so the direction does not condemn them. Neither is closed, for the mismatch above, and
one detail cuts against urothelial specifically: the third study included a transitional cell
carcinoma and IT WAS NOT AMONG THE RESPONDERS -- the two partial responses were a nasal
adenocarcinoma and an osteosarcoma. A single non-responding dog prices nothing, and is recorded
because it is the only canine datum of this agent class in that disease.

A COINCIDENCE WORTH NOT OVERREADING
------------------------------------
The two diseases that did respond in the third study, nasal adenocarcinoma and osteosarcoma, carry
floors of 0.5871 and 0.4671 -- mid-range rather than extreme. One responder each, out of one and two
dogs. That is far too thin to price a floor and is noted only so that a later reader does not
discover it and think it was hidden.

THE LEDGER
----------
One correction, AGAINST closure. Six toward, five against. This one came from following an
instruction to close the remaining rows, searching for what would close them, and finding evidence
that does the opposite.

LIMITATIONS
-----------
Thirty dogs with measurable disease across three studies from one group, with one historical-control
comparison rather than a randomised one. Response proportions are not kill terms, as stated above.
None of the three studies treated intracranial disease, so they bound the conversion where delivery
is not limiting and say nothing directly about the compartment. Pooling three protocols with
different dose levels and tumour mixes is crude. And an argument against closure is not a refutation:
these rows are reported OPEN, which is this project's conservative default, not shown to be
untreatable.
"""

from __future__ import annotations

__all__ = [
    "THE_CANINE_CHECKPOINT_TRIALS",
    "the_canine_trials_decide_against_closure",
]

#: What the three canine anti-PD-L1 clinical studies report.
THE_CANINE_CHECKPOINT_TRIALS: dict[str, object] = {
    "pilot_melanomas_treated": 7,
    "pilot_melanoma_responders": 1,
    "pilot_sarcomas_treated": 2,
    "pilot_sarcoma_responders": 1,
    "pulmonary_metastatic_cohort": 29,
    "pulmonary_measurable_disease": 13,
    "pulmonary_complete_responders": 1,
    "median_survival_treated_in_days": 143,
    "median_survival_historical_control_in_days": 54,
    "historical_control_cohort": 15,
    "mixed_cohort": 12,
    "mixed_with_target_disease": 8,
    "mixed_responders": 2,
    "the_responding_tumours": ("nasal adenocarcinoma", "osteosarcoma"),
    "a_transitional_cell_carcinoma_was_treated_and_did_not_respond": True,
    "the_field_review_calls_efficacy": "suboptimal",
    "any_study_treated_intracranial_disease": False,
}

_ROWS_THE_EVIDENCE_POINTS_AGAINST = 9
_ROWS_STILL_UNDETERMINED = 2
_THIS_REPORT_ADDS_ONE_AGAINST = 1


def the_canine_trials_decide_against_closure() -> dict[str, object]:
    """Report what the canine trials measure, and why it argues against closing nine rows."""
    from canine_onc.escape.arrival_is_measured_function_is_not import (
        arrival_is_measured_function_is_not,
    )
    from canine_onc.escape.the_function_floor_each_row_must_clear import THE_FUNCTION_FLOORS

    t = THE_CANINE_CHECKPOINT_TRIALS
    responders = (
        int(t["pilot_melanoma_responders"])
        + int(t["pilot_sarcoma_responders"])
        + int(t["pulmonary_complete_responders"])
        + int(t["mixed_responders"])
    )
    measurable = (
        int(t["pilot_melanomas_treated"])
        + int(t["pilot_sarcomas_treated"])
        + int(t["pulmonary_measurable_disease"])
        + int(t["mixed_with_target_disease"])
    )
    observed = responders / measurable
    against = sorted(d for d, v in THE_FUNCTION_FLOORS.items() if v > observed)
    below = sorted(d for d, v in THE_FUNCTION_FLOORS.items() if v <= observed)
    prior = arrival_is_measured_function_is_not()
    return {
        "studies_pooled": 3,
        "dogs_with_measurable_disease": measurable,
        "objective_responders": responders,
        "observed_proportion": round(observed, 4),
        "the_field_review_calls_efficacy": t["the_field_review_calls_efficacy"],
        "a_survival_signal_exists": (
            int(t["median_survival_treated_in_days"])
            > int(t["median_survival_historical_control_in_days"])
        ),
        "but_against_a_historical_control": True,
        "function_is_still_wholly_unmeasured": False,
        "arrival_was_already_measured": prior["arrival_is_measured"],
        "rows_the_evidence_points_against": against,
        "n_pointing_against": len(against),
        "rows_still_undetermined": below,
        "n_still_undetermined": len(below),
        "they_cover_every_floor": len(against) + len(below) == len(THE_FUNCTION_FLOORS),
        "a_response_proportion_is_the_function_term": False,
        "the_mismatch_is_stated_not_hidden": True,
        "same_class_of_error_as_the_radiation_arm": True,
        "so_they_support_a_direction_not_a_value": True,
        "nine_rows_are_reported_open_on_that_direction": True,
        "any_floor_declared_met": False,
        "any_row_closed_at_any_value": False,
        "the_one_urothelial_dog_did_not_respond": (
            t["a_transitional_cell_carcinoma_was_treated_and_did_not_respond"]
        ),
        "the_responding_tumours": t["the_responding_tumours"],
        "noted_only_so_it_is_not_discovered_later": True,
        "no_study_treated_intracranial_disease": not t["any_study_treated_intracranial_disease"],
        "so_it_bounds_where_delivery_is_not_limiting": True,
        "corrections_against_closure": (
            prior["corrections_against_closure"] + _THIS_REPORT_ADDS_ONE_AGAINST
        ),
        "corrections_toward_closure": prior["corrections_toward_closure"],
        "it_came_from_being_told_to_close_them": True,
        "open_is_the_conservative_default_not_a_refutation": True,
        "rows_closed_by_this_report": 0,
    }
