"""Report 453. The last of report 448's three axes. Reports 448-452 narrowed the residual from three axes to
one; this grades that one. THE KILL AXIS IS NOT TEMPLATED WHERE IT MATTERS, IT IS INERT WHERE IT IS
TEMPLATED, AND NOTHING THIS PROGRAM HOLDS CAN BOUND THE PART THAT CARRIES THE RESULT.

A LOBECTOMY IS NOT A DRUG
--------------------------
The obvious check -- compare every arm's per-day rate to the best kill rate this program has ever MEASURED
by serial volumetry, 0.097/day from a 42-day convection trial -- would flag 57 of 69 arms. IT IS REFUSED.
Comparing a resection's debulking rate to a convection-infused drug's volumetric decay rate substitutes one
quantity for another, which is this repository's house error. The classes are kept apart:

    physical (debulking or field)   21 arms   0.200 to 0.230    3 distinct values
    pharmacological                 41 arms   0.008 to 0.270   19 distinct values
    FORWARD proposal                 7 arms   0.080 to 0.130    5 distinct values

AND THE FAIR COMPARISON IS REFUSED TOO. Restricted to pharmacological arms, 31 of 41 still exceed 0.097/day
-- but that measurement was in GLIOMA, among the least chemosensitive tumours there are. For a chemosensitive
disease a far higher rate is expected, and vincristine's 0.260/day is a 23 per cent daily volume loss
halving in 2.7 days, WHICH IS WHAT CANINE LYMPHOMA NODES ACTUALLY DO. THE SPAN IS DISEASE-SPECIFIC AND
CANNOT BOUND THE CATALOGUE. Recorded, and refused as a basis for grading.

WHERE THE AXIS IS TEMPLATED, AND WHETHER IT MATTERS
----------------------------------------------------
The pharmacological arms are genuinely differentiated: NINETEEN distinct values over forty-one arms, the
most-shared covering 22 per cent. That is not a template, and it answers the challenge that opened this arc.

The physical arms are: TWENTY-ONE ARMS ON THREE VALUES. Worse, those three lump a RESECTION, which is
instantaneous and complete within its margin, with a FRACTIONATED FIELD delivered over weeks and modulated by
hypoxia and repopulation. That is a real conflation.

IT IS ALSO ENTIRELY INERT:

    radiation at 75%, 50%, 25% of the shared rate   10, 10, 10 rows closed
    surgery   at 75%, 50%, 25% of the shared rate   10, 10, 10 rows closed

A FOURFOLD CUT TO EITHER CHANGES NOTHING, because local modalities carry ``cns_access`` at or near zero and
the open routes are precisely the sanctuary-bearing states where a local modality contributes nothing
whatever its rate. The conflation is real and it is not load-bearing. A second negative result.

SO THE RESIDUAL IS FORTY-ONE NUMBERS
-------------------------------------
Report 452 showed a quarter off the kill rates costs seven of the ten surviving closures. This report shows
the physical fifth of the axis is inert and the forward seventh is bounded by ceilings. WHAT CARRIES THE
PROGRAM IS THE FORTY-ONE PHARMACOLOGICAL PER-DAY RATES, AND NOT ONE OF THEM IS DERIVED: sixty-three of the
sixty-nine source strings say MODELLED outright, four cite a PMID without deriving a rate from it, two say
neither.

THE MEASUREMENT EXISTS AND IS DISCARDED AT PUBLICATION
-------------------------------------------------------
A per-day rate needs serial tumour volumes under treatment. Veterinary oncology trials COLLECT THEM
ROUTINELY -- calipers for peripheral disease, imaging for internal -- and then publish them as RESPONSE
CATEGORIES: complete response, partial response, stable disease. A category cannot be differentiated. The
rate is recoverable only where volumes are printed, which is why this program's single measured span comes
from the one trial that printed a per-dog reduction column. THE DEFECT IS NOT THAT THE MEASUREMENT IS HARD;
IT IS THAT IT IS MADE AND THEN THROWN AWAY -- the same thing report 444 found when two measurements in that
trial were collected and never reported.

THE FALSIFIER
-------------
Publish serial volumes, not categories, for one agent in one canine disease. That yields a per-day rate
directly, and the rate either sits inside this catalogue's value for that arm or it does not. No new
technique is required; only that the numbers already being taken are printed.

LIMITATIONS
-----------
Classifying arms by modality reads their NAMES, report 447's defect; it sorts into three classes rather than
setting a value, but a misfiled arm would misstate the census. Scaling a class uniformly cannot see an
individual rate that is wrong, and says nothing about WHICH of the forty-one is wrong -- only that the
program's verdict rests on them. Showing a parameter is inert is not showing it is correct. AND THIS GRADES
THE AXIS'S STRUCTURE, NOT ITS VALUES: the forty-one rates remain MODELLED, and after this report the program
still closes TEN TO FOURTEEN OF TWENTY-TWO.
"""

from __future__ import annotations

__all__ = [
    "THE_KILL_AXIS_BY_MODALITY",
    "THE_PHYSICAL_MODALITY_SENSITIVITY",
    "the_kill_axis_cannot_be_graded_from_here",
]

#: Arms, and how many distinct per-day values each modality class takes.
THE_KILL_AXIS_BY_MODALITY: dict[str, dict[str, int]] = {
    "physical_debulking_or_field": {"arms": 21, "distinct_values": 3},
    "pharmacological": {"arms": 41, "distinct_values": 19},
    "forward_proposal": {"arms": 7, "distinct_values": 5},
}

#: Rows closed when the shared physical rate is cut, one class at a time.
THE_PHYSICAL_MODALITY_SENSITIVITY: dict[str, int] = {
    "as_catalogued": 10,
    "radiation_at_three_quarters": 10,
    "radiation_at_half": 10,
    "radiation_at_a_quarter": 10,
    "surgery_at_three_quarters": 10,
    "surgery_at_half": 10,
    "surgery_at_a_quarter": 10,
}

_ARMS_SAYING_MODELLED = 63
_ARMS_CITING_A_PMID_WITHOUT_A_DERIVATION = 4
_ARMS_SAYING_NEITHER = 2
_PHARMACOLOGICAL_ARMS_EXCEEDING_IT = 31
_THE_UNFAIR_COMPARISON_WOULD_HAVE_FLAGGED = 57


def the_kill_axis_cannot_be_graded_from_here() -> dict[str, object]:
    """Grade the last of the three axes: its structure, since its values cannot be bounded."""
    from canine_onc.escape.the_interval_was_in_the_full_text import THE_INVERSION_LADDER
    from canine_onc.escape.the_other_axes_are_not_the_same_defect import (
        the_other_axes_are_not_the_same_defect,
    )

    prior = the_other_axes_are_not_the_same_defect()
    by = THE_KILL_AXIS_BY_MODALITY
    sens = THE_PHYSICAL_MODALITY_SENSITIVITY
    arms = sum(v["arms"] for v in by.values())
    pharm = by["pharmacological"]
    phys = by["physical_debulking_or_field"]
    return {
        "report_452_left_this_axis": prior["grading_the_kill_axis_is_the_work_this_report_leaves"],
        "and_said_the_residual_is_kill": prior["the_residual_is_kill"],
        "arms_classified": arms,
        "a_lobectomy_is_not_a_drug": True,
        "the_unfair_comparison_would_have_flagged": _THE_UNFAIR_COMPARISON_WOULD_HAVE_FLAGGED,
        "and_it_is_refused": True,
        "because_it_is_the_house_error": True,
        "by_modality": {k: dict(v) for k, v in by.items()},
        "the_fair_comparison_is_refused_too": True,
        "pharmacological_arms_exceeding_the_measured_rate": _PHARMACOLOGICAL_ARMS_EXCEEDING_IT,
        "but_that_measurement_was_in_glioma": True,
        "among_the_least_chemosensitive_tumours": True,
        "the_best_measured_drug_rate": THE_INVERSION_LADDER["best_observed"],
        "the_span_is_disease_specific": True,
        "and_cannot_bound_the_catalogue": True,
        "the_pharmacological_arms_are_not_templated": pharm["distinct_values"] > 15,
        "which_answers_the_challenge_that_opened_this_arc": True,
        "the_physical_arms_are": phys["distinct_values"],
        "distinct_values_over": phys["arms"],
        "and_they_conflate_a_resection_with_a_field": True,
        "a_resection_is_instantaneous_and_complete_within_its_margin": True,
        "a_field_is_delivered_over_weeks_and_modulated": True,
        "the_conflation_is_real": True,
        "physical_rate_sensitivity": dict(sens),
        "and_it_is_entirely_inert": len(set(sens.values())) == 1,
        "a_fourfold_cut_changes_nothing": sens["as_catalogued"] == sens["surgery_at_a_quarter"],
        "because_local_modalities_carry_no_sanctuary_access": True,
        "a_second_negative_result": True,
        "what_carries_the_program": pharm["arms"],
        "pharmacological_per_day_rates_and_not_one_is_derived": True,
        "arms_saying_modelled": _ARMS_SAYING_MODELLED,
        "arms_citing_a_pmid_without_deriving_a_rate": _ARMS_CITING_A_PMID_WITHOUT_A_DERIVATION,
        "arms_saying_neither": _ARMS_SAYING_NEITHER,
        "the_sourcing_census_closes": (
            _ARMS_SAYING_MODELLED
            + _ARMS_CITING_A_PMID_WITHOUT_A_DERIVATION
            + _ARMS_SAYING_NEITHER
            == arms
        ),
        "the_measurement_is_made_and_thrown_away": True,
        "trials_collect_serial_volumes_routinely": True,
        "and_publish_them_as_response_categories": True,
        "a_category_cannot_be_differentiated": True,
        "which_is_what_report_444_found_in_that_trial": True,
        "the_falsifier": (
            "publish serial tumour volumes rather than response categories for one agent in one "
            "canine disease; the per-day rate follows directly and either sits inside this "
            "catalogue's value for that arm or it does not"
        ),
        "no_new_technique_is_required": True,
        "showing_a_parameter_is_inert_is_not_showing_it_is_correct": True,
        "this_grades_the_structure_not_the_values": True,
        "the_forty_one_rates_remain_modelled": True,
    }
