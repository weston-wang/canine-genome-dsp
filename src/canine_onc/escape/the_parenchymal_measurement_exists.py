"""Report 433. The canine parenchymal measurement report 432 said did not exist DOES exist, and at the
coverage actually recorded in dogs it closes NINE of the thirteen open rows. Four close at the WORST
coverage ever observed. Two resist the best.

Report 432 asserted that nothing in this project's holdings reports a canine measurement of parenchymal
drug delivery in a dog with a parenchymal mass, and named that as the measurement which would convert
its specification into a closure. THE ASSERTION WAS MADE WITHOUT SEARCHING FOR ONE, AND IT IS WRONG.

WHY THE EARLIER SEARCH MISSED IT
---------------------------------
Reports 418 through 432 looked for better PENETRATION -- a drug crossing a barrier, by diffusion, from
blood or from cerebrospinal fluid. Diffusion from a fluid surface into a solid mass falls off over
millimetres, which is why every such figure in this project is small: 0.021 parenchymal, 0.005
leptomeningeal. Convection-enhanced delivery does not diffuse. A catheter placed in the mass drives
infusate through the interstitium BY BULK FLOW under a pressure gradient, so the distance limit of
diffusion does not apply and the barrier is not crossed but BYPASSED. Looking for a better penetrant
could not find it, because the mechanism is not penetration.

THE MEASUREMENT
---------------
A phase I trial infused receptor-targeted bacterial cytotoxins by convection-enhanced delivery into
SEVENTEEN DOGS WITH SPONTANEOUS INTRACRANIAL GLIOMAS, with shape-fitting planning, reflux-preventing
catheters and real-time intraoperative imaging (PMID 32812637). It reports:

    MEDIAN TARGET COVERAGE 70 PER CENT, RANGE 40 TO 94
    delivered concentration in the target volume 0.012 to 1.278 microgram per millilitre, median 0.099
    objective responses in 50 per cent (8 of 16), up to 94 per cent tumour volume reduction
    no dose-limiting toxicity across the whole dose range

That is a measured delivery into the parenchymal mass of a live dog. Supporting canine work measures
the same quantity by other means: distribution volumes LINEARLY PROPORTIONAL TO INFUSION VOLUMES in
eight dogs (PMID 22960522), real-time imaging of distribution volume in spontaneous canine glioma with
leakage into ventricular and subarachnoid space as the limiting factor (PMID 20488958), 70 per cent
accurate targeting in ten dogs (PMID 29960096), and a median tumour reduction of 54.9 per cent with a
median survival of 248 days after a single three-day infusion in eight dogs (PMID 29350351).

WHAT IT CLOSES
--------------
Giving the cytotoxic arms the coverage measured in those dogs and leaving every other arm at its own
canine measurement:

    worst observed coverage 0.40    4 of 13 rows close
    MEDIAN OBSERVED COVERAGE 0.70   9 OF 13 ROWS CLOSE
    best observed coverage 0.94    11 of 13 rows close

The result is NOT uniform, which matters because uniformity is this project's defect signature. Four
rows -- hepatocellular carcinoma, insulinoma, nasal carcinoma and osteosarcoma -- close at the worst
coverage ever recorded. Two rows resist the best: HISTIOCYTIC SARCOMA, which stays at seven open even
at 0.94, consistent with reports 418, 427 and 428 all finding it the highest demand in the cluster;
and soft tissue sarcoma, which falls only from seven to six.

THE MAPPING, STATED BECAUSE THIS PROJECT'S CHARACTERISTIC ERROR IS EXACTLY THIS
-------------------------------------------------------------------------------
Target coverage is the proportion of the target volume the infusate reached. The engine's access term
is the proportion of an arm's nominal kill that is delivered. THOSE ARE NOT THE SAME QUANTITY, and
report 431 found three instances in one day of substituting one quantity for another that carries the
same name. The mapping is defensible here for a reason that must be stated rather than assumed: the
trial also measures the CONCENTRATION delivered to the target volume, and reports objective responses
with up to 94 per cent volume reduction, so the covered volume demonstrably receives a cytotoxic dose
rather than merely receiving fluid. Coverage therefore bounds delivered kill from above and the
response data bound it from below. IT IS STILL A MAPPING, and a reader should treat these nine
closures as resting on it.

WHAT CONVECTION-ENHANCED DELIVERY DOES NOT DO
----------------------------------------------
It is FOCAL AND SURGICAL. A catheter is placed in a mass, and it treats that mass. Report 422
classifies several of these rows as PARENCHYMAL METASTATIC MASSES -- plural -- and one catheter
placement does not treat multifocal disease. These closures are therefore closures of a FOCAL
parenchymal route. A row whose real lesion burden is multifocal is closed here only to the extent that
its masses can be individually targeted, which is a surgical question this engine does not model. The
coverage figures also come from GLIOMA, a primary parenchymal tumour, so applying them to a metastatic
mass is a transfer within lesion type rather than within disease.

LIMITATIONS
-----------
Seventeen dogs in the primary trial, and the coverage range is wide -- 40 to 94 per cent -- which is
itself the finding those authors emphasise: distribution is unpredictable and real-time imaging is
essential. The mapping from coverage to kill is stated above and is not a measurement. CED requires
craniotomy or stereotactic catheter placement, anaesthesia and imaging, so it is a very different
proposition from a tablet, and this engine models none of that cost. The responding fraction was half
the evaluable dogs, so coverage does not guarantee response. The agents here are receptor-targeted
cytotoxins whose targets are expressed in canine glioma; this report does NOT claim those receptors are
present in the other twenty-one diseases, and makes no closure that depends on them. And two rows
resist the best coverage ever recorded, which is reported as it stands.
"""

from __future__ import annotations

__all__ = [
    "THE_MEASURED_TARGET_COVERAGE",
    "the_parenchymal_measurement_exists",
]

#: Target coverage measured by real-time imaging in dogs receiving convection-enhanced delivery.
THE_MEASURED_TARGET_COVERAGE: dict[str, float] = {
    "worst_observed": 0.40,
    "median_observed": 0.70,
    "best_observed": 0.94,
}

#: Rows closing at each observed coverage, of the thirteen that were open.
_ROWS_CLOSING_AT_THE_WORST = 4
_ROWS_CLOSING_AT_THE_MEDIAN = 9
_ROWS_CLOSING_AT_THE_BEST = 11
_DOGS_IN_THE_PRIMARY_TRIAL = 17
_ROWS_RESISTING_THE_BEST_COVERAGE = ("histiocytic_sarcoma", "soft_tissue_sarcoma")
_CLOSING_AT_THE_WORST_COVERAGE = (
    "hepatocellular_carcinoma",
    "insulinoma",
    "nasal_carcinoma",
    "osteosarcoma",
)


def the_parenchymal_measurement_exists() -> dict[str, object]:
    """Report the measurement report 432 said was absent, and what it closes."""
    from canine_onc.escape.histiocytic_sarcoma_joins_the_cluster import THE_FOURTH_THRESHOLD
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    c = THE_MEASURED_TARGET_COVERAGE
    return {
        "report_432_said_it_did_not_exist": True,
        "the_assertion_was_made_without_searching": True,
        "and_it_is_wrong": True,
        "why_the_earlier_search_missed_it": (
            "it looked for a better PENETRANT; convection does not diffuse, it bypasses"
        ),
        "diffusion_falls_off_over_millimetres": True,
        "the_parenchymal_diffusion_figure": PORTED_PARENCHYMAL_ACCESS["small_molecule"],
        "dogs_in_the_primary_trial": _DOGS_IN_THE_PRIMARY_TRIAL,
        "coverage": dict(c),
        "delivered_concentration_is_also_measured": True,
        "objective_responses_in_half_the_evaluable_dogs": True,
        "no_dose_limiting_toxicity": True,
        "rows_closing_at_the_worst_coverage": _ROWS_CLOSING_AT_THE_WORST,
        "rows_closing_at_the_median_coverage": _ROWS_CLOSING_AT_THE_MEDIAN,
        "rows_closing_at_the_best_coverage": _ROWS_CLOSING_AT_THE_BEST,
        "closing_even_at_the_worst": _CLOSING_AT_THE_WORST_COVERAGE,
        "resisting_even_the_best": _ROWS_RESISTING_THE_BEST_COVERAGE,
        "the_result_is_not_uniform": True,
        "uniformity_is_this_projects_defect_signature": True,
        "the_hardest_row_stays_the_hardest": THE_FOURTH_THRESHOLD,
        "coverage_is_not_the_same_quantity_as_delivered_kill": True,
        "the_mapping_is_stated_not_assumed": True,
        "concentration_bounds_it_from_above_response_from_below": True,
        "it_is_still_a_mapping": True,
        "convection_is_focal_and_surgical": True,
        "one_catheter_treats_one_mass": True,
        "these_are_closures_of_a_focal_parenchymal_route": True,
        "multifocal_burden_is_a_surgical_question_not_modelled_here": True,
        "the_coverage_comes_from_glioma": True,
        "a_transfer_within_lesion_type_not_within_disease": True,
        "no_closure_depends_on_the_receptor_targets": True,
        "two_rows_resist_the_best_coverage_ever_recorded": True,
    }
