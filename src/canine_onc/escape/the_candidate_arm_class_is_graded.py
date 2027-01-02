"""Report 456. Report 455 produced a SPECIFICATION -- two independence properties and 0.15 per day -- and
named an arm class that already meets it, restricted only by delivery. This report grades that candidate
against three conditions. ONE IS MEASURED, ONE IS ABSENT, AND ONE IS MEASURED AND NEGATIVE.

CONDITION ONE: DOES THE TARGET COMPARTMENT EXIST IN A DOG? MEASURED.
--------------------------------------------------------------------
Report 455's delivery proposal rests on a target carried by the tumour's stroma rather than by the malignant
cell's own lineage, which is why a change of cell state would not erase it. That compartment is MEASURED to
exist and to be distinct in a dog: RNA-sequencing of microdissected cancer-associated stroma against MATCHED
NORMAL STROMA from 16 non-metastatic and 15 metastatic canine mammary carcinomas found 1438 differentially
regulated genes, with 132 separating metastatic from non-metastatic stroma and COL6A5, F5, GALNT3, CIT and
MMP11 specifically raised in the metastatic case (PMID:37391533, Ettlin 2023, J Mammary Gland Biol Neoplasia).
The paper also reports some of the strongest changes CONSERVED ACROSS SPECIES in human fibroblasts activated
by transforming growth factor beta. THIS IS CANINE, MEASURED, AND MATCHED-CONTROLLED.

It is not, however, a binding-site density. A radioligand's delivered dose depends on target molecules per
gram of tumour, and a transcript count is not that quantity. CONSERVATION OF A PROGRAMME IS NOT CONSERVATION
OF A BINDING SITE.

CONDITION TWO: IS THERE A DELIVERY ROUTE THAT IS NOT TISSUE-SPECIFIC? ABSENT.
-----------------------------------------------------------------------------
Canine radionuclide therapy is established, but EVERY route in it is tissue-specific, which is exactly why
the profile appears in so few rows:

    iodide, via the sodium-iodide symporter        thyroid carcinoma
    MIBG, via the noradrenaline transporter        phaeochromocytoma
    EDTMP, via hydroxyapatite in mineralised bone  primary bone tumours

THREE ROUTES, THREE TISSUE SPECIFICITIES, NONE TUMOUR-AGNOSTIC. The nine rows report 455 leaves open are
soft-tissue and epithelial, so not one of the three reaches them. The gap is not that the isotope is
unavailable; it is that nothing carries it to a tumour that expresses neither transporter and is not bone.

CONDITION THREE: DOES THE DELIVERED ARM BEAT A BASELINE? MEASURED, AND NEGATIVE.
--------------------------------------------------------------------------------
This is the finding this report exists to record. In 35 dogs with primary bone tumours given samarium-153
lexidronam at 37 MBq/kg, median survival was 100 days against 134 days for a historical cohort of 162 dogs
treated by amputation alone -- NOT SIGNIFICANTLY DIFFERENT -- and the authors' own conclusion is PALLIATION OF
PAIN rather than tumour control, with 63 per cent showing improved lameness (PMID:17571994, Barnard 2007,
J Am Vet Med Assoc).

SO THE ARM CLASS WHOSE FLAG PROFILE SATISFIES REPORT 455'S SPECIFICATION HAS, IN THE ONE CANINE SETTING WITH
A SURVIVAL COMPARISON, FAILED TO BEAT THE CONVENTIONAL BASELINE. This repository retains a method only if it
beats a baseline, and records negative results as first-class outputs. This one is recorded.

WHAT THAT DOES AND DOES NOT INVALIDATE
---------------------------------------
It does NOT invalidate the flag profile. Samarium-153 lexidronam is a palliative bone-seeking beta emitter
whose dose is limited by marrow, delivered to a tumour that had usually already metastasised, and the
comparison is retrospective against a historical cohort rather than randomised. None of that is an argument
that a double-strand break is effluxed or lineage-read.

What it DOES do is move the burden. Report 455 could be read as saying the hard part is delivery and the
killing is solved. THE ONE MEASURED CANINE OUTCOME SAYS THE KILLING IS NOT SOLVED EITHER -- not because the
mechanism is wrong, but because the deliverable dose was not enough to change survival. The specification
must therefore carry a dose, and its falsifying experiment is sharper than report 455's: not whether a
radionuclide kills, but WHETHER A TUMOUR-AGNOSTIC ROUTE CAN SUSTAIN 0.15 PER DAY IN A SOFT-TISSUE CANINE
TUMOUR WITHOUT MARROW TOXICITY -- since marrow is what capped the one arm that was actually delivered.

THE STANDING
------------
ONE of three conditions is MEASURED, in ONE of the nine diseases. One is ABSENT. One is MEASURED AND
NEGATIVE. THE PROGRAM STANDS AT THIRTEEN OF TWENTY-TWO AND THIS REPORT CLOSES NOTHING.

LIMITATIONS
-----------
The stromal measurement is in mammary carcinoma alone; the other eight open rows have no equivalent, and
mammary stroma need not resemble sarcoma or mast cell tumour stroma. The three delivery routes are those this
search found with canine evidence, and absence of a fourth in this search is weaker than its absence in
fact. The samarium comparison is retrospective against a historical cohort, so its negative result is
suggestive rather than decisive, and a palliative bone agent is the weakest possible test of the class. The
0.15 per day in the sharpened falsifier is this program's own modelled threshold from report 455, resting on
a catalogue whose per-day rates report 453 found are all MODELLED.
"""

from __future__ import annotations

__all__ = [
    "THE_CANINE_DELIVERY_ROUTES",
    "THE_THREE_CONDITIONS",
    "the_candidate_arm_class_is_graded",
]

#: The three conditions report 455's candidate must meet, and how each grades.
THE_THREE_CONDITIONS: dict[str, str] = {
    "the_target_compartment_exists_in_a_dog": "measured",
    "a_delivery_route_that_is_not_tissue_specific": "absent",
    "the_delivered_arm_beats_a_baseline": "measured_and_negative",
}

#: Canine radionuclide delivery routes with published evidence, and what each is specific to.
THE_CANINE_DELIVERY_ROUTES: dict[str, str] = {
    "iodide_via_the_sodium_iodide_symporter": "thyroid_carcinoma",
    "mibg_via_the_noradrenaline_transporter": "pheochromocytoma",
    "edtmp_via_hydroxyapatite_in_mineralised_bone": "primary_bone_tumours",
}

_TUMOURS_IN_THE_STROMAL_STUDY = 31
_GENES_SEPARATING_STROMA_FROM_NORMAL = 1438
_GENES_SEPARATING_METASTATIC_STROMA = 132
_DOGS_IN_THE_SAMARIUM_SERIES = 35
_THE_SAMARIUM_MEDIAN_SURVIVAL = 100
_THE_AMPUTATION_COMPARATOR = 134
_DOGS_IN_THE_COMPARATOR_COHORT = 162
_LAMENESS_IMPROVED_IN_PERCENT = 63


def the_candidate_arm_class_is_graded() -> dict[str, object]:
    """Grade report 455's named candidate against three conditions; it closes nothing."""
    from canine_onc.escape.the_requirement_is_a_property_not_a_potency import (
        the_requirement_is_a_property_not_a_potency,
    )

    spec = the_requirement_is_a_property_not_a_potency()
    cond = THE_THREE_CONDITIONS
    routes = THE_CANINE_DELIVERY_ROUTES
    return {
        "report_455_left_a_specification": spec["what_is_established_is_the_specification"],
        "and_named_a_candidate_restricted_only_by_delivery": True,
        "this_grades_that_candidate": True,
        "the_three_conditions": dict(cond),
        "measured": sum(1 for v in cond.values() if v == "measured"),
        "absent": sum(1 for v in cond.values() if v == "absent"),
        "measured_and_negative": sum(1 for v in cond.values() if v == "measured_and_negative"),
        "tumours_in_the_stromal_study": _TUMOURS_IN_THE_STROMAL_STUDY,
        "genes_separating_stroma_from_normal": _GENES_SEPARATING_STROMA_FROM_NORMAL,
        "genes_separating_metastatic_stroma": _GENES_SEPARATING_METASTATIC_STROMA,
        "it_is_canine_measured_and_matched_controlled": True,
        "but_a_transcript_count_is_not_a_binding_site_density": True,
        "conservation_of_a_programme_is_not_conservation_of_a_binding_site": True,
        "the_canine_delivery_routes": dict(routes),
        "three_routes_three_tissue_specificities": len(routes) == 3,
        "none_tumour_agnostic": True,
        "and_the_nine_open_rows_are_soft_tissue_and_epithelial": True,
        "so_not_one_of_the_three_reaches_them": True,
        "dogs_in_the_samarium_series": _DOGS_IN_THE_SAMARIUM_SERIES,
        "the_samarium_median_survival": _THE_SAMARIUM_MEDIAN_SURVIVAL,
        "the_amputation_comparator": _THE_AMPUTATION_COMPARATOR,
        "dogs_in_the_comparator_cohort": _DOGS_IN_THE_COMPARATOR_COHORT,
        "not_significantly_different": True,
        "the_authors_conclusion_was_palliation_of_pain": True,
        "lameness_improved_in_percent": _LAMENESS_IMPROVED_IN_PERCENT,
        "so_the_delivered_arm_did_not_beat_the_baseline": (
            _THE_SAMARIUM_MEDIAN_SURVIVAL < _THE_AMPUTATION_COMPARATOR
        ),
        "and_this_repository_retains_a_method_only_if_it_beats_one": True,
        "recorded_as_a_negative_result": True,
        "it_does_not_invalidate_the_flag_profile": True,
        "because_the_agent_is_palliative_bone_seeking_and_marrow_capped": True,
        "and_the_comparison_is_retrospective_against_a_historical_cohort": True,
        "none_of_which_argues_a_break_is_effluxed_or_lineage_read": True,
        "but_it_moves_the_burden": True,
        "report_455_could_be_read_as_saying_the_killing_is_solved": True,
        "the_one_measured_canine_outcome_says_it_is_not": True,
        "not_because_the_mechanism_is_wrong": True,
        "but_because_the_deliverable_dose_did_not_change_survival": True,
        "so_the_specification_must_carry_a_dose": True,
        "the_sharpened_falsifier": (
            "not whether a radionuclide kills, but whether a tumour-agnostic route can sustain "
            "0.15 per day in a soft-tissue canine tumour WITHOUT MARROW TOXICITY -- since marrow "
            "is what capped the one arm that was actually delivered"
        ),
        "one_of_three_conditions_is_measured": True,
        "in_one_of_the_nine_diseases": True,
        # Report 455 owns this count; it is read from there rather than redeclared.
        "the_program_stands_at": spec["the_program_stands_at"],
        "and_this_report_closes_nothing": True,
        "the_stromal_measurement_is_in_mammary_alone": True,
        "the_other_eight_have_no_equivalent": True,
        "absence_of_a_fourth_route_in_this_search_is_weaker_than_in_fact": True,
        "a_palliative_bone_agent_is_the_weakest_test_of_the_class": True,
        "and_the_threshold_rests_on_modelled_rates": True,
    }
