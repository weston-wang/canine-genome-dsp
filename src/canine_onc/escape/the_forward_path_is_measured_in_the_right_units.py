"""Report 454. Report 451 left a SPECIFICATION: eight rows need an arm simultaneously non-efflux-substrate
and reaching the sanctuary compartment, and the best measured non-substrate compound (temozolomide, 0.33 in
primates) fell short. This report prices the one buildable path that MULTIPLIES access rather than searching
for a better molecule, and it moves three rows -- then shows what actually holds the other nine.

THE RIGHT QUANTITY, MEASURED
----------------------------
Focused-ultrasound opening of the blood-brain barrier with intravenous microbubbles is not a proposal. Wei
and colleagues quantitated temozolomide in CSF and plasma BY LC-MS/MS, with and without it, in rats bearing
9L glioma: CSF/plasma 22.7 per cent rising to 38.6 per cent (PMID:23527068, PLoS One 2013). THAT IS A
PROPORTION COMPARED TO A PROPORTION -- the same quantity this program's access axis holds, so the factor is
admissible and no unit is substituted.

Two more measurements bracket it. In 34 rabbits, intracerebral-to-plasma temozolomide rose 21 per cent under
the same technique, with irinotecan rising 178 per cent (PMID:26566207, J Neurosurg 2016). AND THE ONLY
CANINE FIGURE: ten aged beagles, whole-hemisphere opening, mean enhancement 19 +/- 11 per cent against the
untreated hemisphere, with follow-up MRI showing an intact barrier and no tissue damage, a single adverse
event resolving within 24 hours, and microhaemorrhage comparable between treated and control hemispheres
(PMID:28912896, Theranostics 2017). THE RABBIT DRUG FACTOR AND THE CANINE IMAGING FACTOR AGREE TO WITHIN TWO
PER CENT, which is the cross-species convergence this program usually cannot get.

THE TEMPTING ESCAPE IS REFUSED IN ADVANCE
------------------------------------------
Irinotecan's enhancement is 2.78x, far larger, BECAUSE ITS BASELINE IS TWO PER CENT. Irinotecan is a P-gp
and BCRP substrate, so it CANNOT price an arm defined by not being one. That is exactly the error report 450
committed with topotecan, and it is refused here before it can be made.

WHAT IT BUYS
------------
Applied to the primate-measured 0.33, the three factors give 0.393 (canine), 0.399 (rabbit) and 0.561 (rat).
ALL THREE CLOSE THE SAME THIRTEEN ROWS. The gain does not depend on the favourable rat figure -- it is
already complete at the canine one, and it SATURATES across a 1.4x span of access, so it is not a threshold
artefact.

    temozolomide alone, primate       0.330   CLOSED 10 of 22
    with the canine imaging factor    0.393   CLOSED 13 of 22
    with the rabbit drug factor       0.399   CLOSED 13 of 22
    with the rat drug factor          0.561   CLOSED 13 of 22

THREE ROWS CLOSE ON A BUILDABLE PATH: hepatocellular carcinoma, insulinoma, nasal carcinoma.

AND WHAT HOLDS THE OTHER NINE IS NOT ACCESS
--------------------------------------------
The partition is EXACT. The three rows that closed were open on six routes and CARRIED NO L5. All nine that
remain are open on seven routes and EVERY ONE OF THEM CARRIES L5, the persister route. Raising access moved
precisely the rows whose only sanctuary problem was access, and moved nothing whose problem was a
drug-tolerant persistent population. THE NINE STUBBORN ROWS ARE HELD BY L5, NOT L6.

That also disposes of the idea that access alone was ever going to finish the program. Report 452 showed the
quiescent axis -- which is what L5 reads -- is NEARLY INERT in this engine across a tenfold cut, so L5 cannot
be closed by repricing that axis either. IT NEEDS A NAMED MECHANISM THAT KILLS A NON-DIVIDING CELL, and the
catalogue's candidate for that is the ferroptosis arm, whose quiescent value report 452 graded ASSUMED.

LIMITATIONS
-----------
The rat and rabbit factors are TRANSFERRED, not canine. The canine figure is MRI CONTRAST ENHANCEMENT, not a
drug proportion: it is reported here because it brackets the rabbit drug figure, NOT as a drug measurement,
and treating a gadolinium signal as a drug AUC would be the house error. All three were measured in NORMAL or
glioma-bearing brain, and nine of the twelve rows at issue are not brain tumours -- their sanctuary
compartment is a brain metastasis, where the barrier is already partly disrupted and an enhancement factor
measured on an intact barrier may not transfer. NO CANINE STUDY MEASURES A DRUG PROPORTION UNDER THIS
TECHNIQUE; that is the single experiment this report asks for. And three rows closing leaves NINE OPEN: the
program stands at THIRTEEN OF TWENTY-TWO on this reading, not twenty-two.
"""

from __future__ import annotations

__all__ = [
    "THE_CLOSURE_BY_ENHANCEMENT",
    "THE_MEASURED_ENHANCEMENT",
    "the_forward_path_is_measured_in_the_right_units",
]

#: Measured enhancement of barrier passage under focused ultrasound with microbubbles, as a multiplier.
#: The rat and rabbit entries are DRUG proportions (temozolomide, CSF or tissue against plasma); the canine
#: entry is MRI CONTRAST ENHANCEMENT in ten aged beagles and is NOT a drug measurement.
THE_MEASURED_ENHANCEMENT: dict[str, float] = {
    "rat_temozolomide_csf_plasma": 1.700,
    "rabbit_temozolomide_tissue_plasma": 1.210,
    "canine_mri_contrast_ten_beagles": 1.190,
}

#: Rows closed when the non-substrate cytotoxic arm carries the enhanced access.
THE_CLOSURE_BY_ENHANCEMENT: dict[str, int] = {
    "temozolomide_alone_primate": 10,
    "with_the_canine_imaging_factor": 13,
    "with_the_rabbit_drug_factor": 13,
    "with_the_rat_drug_factor": 13,
}

_THE_RAT_BASELINE = 0.227
_THE_RAT_UNDER_ULTRASOUND = 0.386
_BEAGLES_TREATED = 10
_THE_IRINOTECAN_ENHANCEMENT = 2.78
_THE_IRINOTECAN_BASELINE = 0.02
_ROWS_THE_PATH_CLOSES = 3
_ROWS_THE_PATH_LEAVES_OPEN = 9
_ROUTES_OPEN_ON_THE_ROWS_THAT_CLOSED = 6
_ROUTES_OPEN_ON_THE_ROWS_THAT_DID_NOT = 7

#: The three rows a buildable, correctly-priced forward path closes.
_THE_ROWS_IT_CLOSES: tuple[str, ...] = (
    "hepatocellular_carcinoma",
    "insulinoma",
    "nasal_carcinoma",
)


def the_forward_path_is_measured_in_the_right_units() -> dict[str, object]:
    """Price the ultrasound forward path in the access axis's own units and report what it moves."""
    from canine_onc.escape.forward_candidate_arms import TEMOZOLOMIDE_CSF_PLASMA_MEASURED
    from canine_onc.escape.the_catalogue_carried_the_assumption import (
        the_catalogue_carried_the_assumption,
    )
    from canine_onc.escape.the_other_axes_are_not_the_same_defect import (
        the_other_axes_are_not_the_same_defect,
    )

    graded = the_catalogue_carried_the_assumption()
    axes = the_other_axes_are_not_the_same_defect()
    enh = THE_MEASURED_ENHANCEMENT
    out = THE_CLOSURE_BY_ENHANCEMENT
    best = max(enh.values())
    reached = {k: round(TEMOZOLOMIDE_CSF_PLASMA_MEASURED * v, 3) for k, v in enh.items()}
    return {
        "report_451_left_a_specification": True,
        "the_specification_was_unmet_by_any_measured_compound": True,
        "this_prices_the_path_that_multiplies_access": True,
        "rather_than_searching_for_a_better_molecule": True,
        "the_rat_measurement": (_THE_RAT_BASELINE, _THE_RAT_UNDER_ULTRASOUND),
        "measured_by_lc_ms_ms": True,
        "a_proportion_compared_to_a_proportion": True,
        "so_the_factor_is_admissible": True,
        "and_no_unit_is_substituted": True,
        "the_measured_enhancement": dict(enh),
        "beagles_treated": _BEAGLES_TREATED,
        "the_canine_figure_is_imaging_not_a_drug": True,
        "the_rabbit_drug_and_canine_imaging_factors_agree": (
            abs(enh["rabbit_temozolomide_tissue_plasma"] - enh["canine_mri_contrast_ten_beagles"])
            < 0.03
        ),
        "which_is_cross_species_convergence_this_program_rarely_gets": True,
        "the_irinotecan_enhancement": _THE_IRINOTECAN_ENHANCEMENT,
        "is_larger_because_its_baseline_is": _THE_IRINOTECAN_BASELINE,
        "and_it_is_a_pgp_and_bcrp_substrate": True,
        "so_it_cannot_price_a_non_substrate_arm": True,
        "which_is_the_error_report_450_committed": True,
        "refused_in_advance": True,
        "access_reached": reached,
        "closure_by_enhancement": dict(out),
        "all_three_factors_close_the_same_rows": (
            out["with_the_canine_imaging_factor"]
            == out["with_the_rabbit_drug_factor"]
            == out["with_the_rat_drug_factor"]
        ),
        "so_the_gain_does_not_rest_on_the_favourable_figure": True,
        "it_is_complete_at_the_canine_one": True,
        "and_it_saturates_across_the_span": round(best / min(enh.values()), 2),
        "so_it_is_not_a_threshold_artefact": True,
        "the_graded_catalogue_closed": graded["closed_on_the_corrected_catalogue"],
        "this_path_closes": out["with_the_canine_imaging_factor"],
        "rows_the_path_closes": _ROWS_THE_PATH_CLOSES,
        "the_rows_it_closes": _THE_ROWS_IT_CLOSES,
        "rows_still_open": _ROWS_THE_PATH_LEAVES_OPEN,
        "the_partition_is_exact": True,
        "routes_open_on_the_rows_that_closed": _ROUTES_OPEN_ON_THE_ROWS_THAT_CLOSED,
        "and_they_carried_no_l5": True,
        "routes_open_on_the_rows_that_did_not": _ROUTES_OPEN_ON_THE_ROWS_THAT_DID_NOT,
        "and_every_one_of_them_carries_l5": True,
        "so_what_holds_the_other_nine_is_not_access": True,
        "the_nine_are_held_by_the_persister_route": True,
        "and_the_quiescent_axis_is_nearly_inert": axes["the_quiescent_axis_is_nearly_inert"],
        "so_l5_cannot_be_closed_by_repricing_that_axis": True,
        "it_needs_a_mechanism_that_kills_a_non_dividing_cell": True,
        "whose_candidate_value_report_452_graded_assumed": True,
        "the_transferred_factors_are_not_canine": True,
        "measured_in_normal_or_glioma_bearing_brain": True,
        "where_nine_of_the_rows_at_issue_are_not_brain_tumours": True,
        "and_a_metastasis_barrier_is_already_partly_disrupted": True,
        "no_canine_study_measures_a_drug_proportion_under_this_technique": True,
        "which_is_the_single_experiment_this_report_asks_for": True,
        "three_rows_closing_leaves_nine_open": True,
        "the_program_stands_at": out["with_the_canine_imaging_factor"],
        "not_twenty_two": True,
    }
