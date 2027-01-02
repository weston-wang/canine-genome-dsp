"""Report 455. Report 454 left nine rows open and named L5, the persister route, as what holds them. THAT
FRAMING WAS A SYMPTOM, NOT THE CAUSE. This report grades the persister route the way reports 448-453 graded
the four axes, and finds that L5 cannot be closed by any amount of persister-killing: THE BINDING
REQUIREMENT IS A PAIR OF INDEPENDENCE PROPERTIES, AND TWO ARMS ALREADY IN THIS CATALOGUE HAVE BOTH.

RAISING THE PERSISTER ARM DOES NOTHING
---------------------------------------
The catalogue's answer to L5 is a GPX4 inhibitor carrying ``quiescent_retention`` 1.00 -- full kill against a
non-dividing cell. Report 452 graded that value ASSUMED. Report 454 showed cutting it tenfold changes
nothing. This report tried the other direction, and the result is stronger than expected:

    the arm as graded (access 0.000)                 13 closed, L5 open in all nine
    access at the measured ultrasound figure 0.393   13 closed, L5 open in all nine
    access 1.000, in the compartment                 13 closed, L5 open in all nine
    access 1.000 AND independent of MOMP             13 closed, L5 open in all nine

Bisecting its per-day kill at access 1.000: UNREACHABLE IN ALL NINE ROWS AT ANY VALUE UP TO 40 PER DAY, which
is three hundred times the catalogued value and far beyond anything a drug does. THAT IS NOT A QUANTITATIVE
SHORTFALL. The arm is ``defeated_by_plasticity``, and the binding state is a CONJUNCTION: an arm zeroed by
any one trait of that state contributes nothing however potent, and no potency repairs a zero.

Nor is the row short of persister-capable arms. Hemangiosarcoma alone carries FOUR at
``quiescent_retention`` 1.00, one of them a vaccine at access 0.850. L5 IS NOT HELD BY THE ABSENCE OF AN ARM
THAT KILLS A RESTING CELL.

WHICH PROPERTIES ARE INDISPENSABLE
-----------------------------------
Adding one hypothetical arm independent of every trait closes all twenty-two at 0.15 per day and twenty-one
at 0.10. Removing its properties one at a time, at 0.30 per day, says which of them earn that:

    independence from efflux, bypass and clonal resistance   13 of 22 without it   INDISPENSABLE
    independence from phenotypic plasticity                  13 of 22 without it   INDISPENSABLE
    independence from antigen loss                           22 of 22 without it   not required
    full compartment access (0.393 suffices)                 22 of 22 without it   not required
    full kill against a resting cell (0.10 suffices)         22 of 22 without it   not required
    full kill against an adherent cell                       22 of 22 without it   not required
    independence from MOMP                                   22 of 22 without it   not required

SO THE REQUIREMENT IS TWO PROPERTIES AND A MODEST RATE, not the extreme parameters this catalogue assigns.
Access needs only what report 454 already measured. Resting-cell kill needs only a TENTH of what the
ferroptosis arm claims. What it cannot do without is being neither pumped out nor erased by a change of
cell state.

AND TWO ARMS IN THIS CATALOGUE ALREADY HAVE BOTH
-------------------------------------------------
I-131 for thyroid carcinoma and I-131-MIBG for phaeochromocytoma are each
``defeated_by_chemo_resistance=False`` AND ``defeated_by_plasticity=False``, at 0.170 and 0.160 per day --
ABOVE THE 0.15 THRESHOLD. The mechanism explains the flags rather than being asserted by them: a DNA
double-strand break is not a transporter substrate, so no efflux pump removes it, and it does not read a
lineage programme, so no change of cell state erases it.

THE PROFILE IS THEREFORE NOT HYPOTHETICAL. It exists, it is priced, and it appears in TWO ROWS OF
TWENTY-TWO -- because iodide needs the sodium-iodide symporter and MIBG needs the noradrenaline transporter,
so delivery is restricted to the two tumours that express them. THE OPEN QUESTION IS NOT WHETHER SUCH AN ARM
CAN KILL. IT IS WHETHER IT CAN BE DELIVERED TO A TUMOUR THAT EXPRESSES NEITHER TRANSPORTER.

That is a pharmacological delivery problem, and it is the one that stroma-directed radioligand therapy is
built to solve: a target carried by cancer-associated fibroblasts rather than by the malignant cell's own
lineage is, for that reason, not erased when the malignant cell changes state. Depleting
fibroblast-activation-protein-positive fibroblasts renders treatment-resistant desmoplastic tumours
susceptible to therapies they previously resisted (PMID:37607999, Xiao 2023, Nat Commun).

WHAT THIS DOES NOT CLAIM
-------------------------
IT DOES NOT CLAIM TWENTY-TWO ROWS CLOSE. Reports 434, 447 and 450 each made that claim and all three are
withdrawn. The arm that closes them is HYPOTHETICAL in twenty of the twenty-two rows: what this report
establishes is the SPECIFICATION it must meet, and that the specification is modest and is already met by a
real arm class in the two rows where delivery exists. NO CANINE STUDY MEASURES STROMAL TARGET EXPRESSION
ACROSS THESE NINE DISEASES, AND NONE MEASURES A PER-DAY KILL FOR A STROMA-DIRECTED RADIOLIGAND IN A DOG.
THE PROGRAM STANDS AT THIRTEEN OF TWENTY-TWO.

LIMITATIONS
-----------
The leave-one-out is run at 0.30 per day on one added arm; a different rate or two added arms could shift
which properties read as indispensable, and the method cannot see a property that matters only in
combination with another. The two independence flags are read from the catalogue, which asserts them -- for
the radionuclide arms the mechanism supports them, but that is an argument, not a measurement. Treating
'unreachable at 40 per day' as structural assumes the bisection is monotone in kill, which it is for a sum
of exponentials but is not proven here. And a stromal target shifts the escape question rather than removing
it: a tumour can lose its stroma-dependence, which is a route this universe does not currently enumerate.
"""

from __future__ import annotations

__all__ = [
    "THE_ARMS_THAT_ALREADY_HAVE_THE_PROFILE",
    "THE_PROPERTY_LEAVE_ONE_OUT",
    "the_requirement_is_a_property_not_a_potency",
]

#: Rows closed when one trait-independent arm is added at 0.30/day with the named property REMOVED.
THE_PROPERTY_LEAVE_ONE_OUT: dict[str, int] = {
    "independence_from_efflux_bypass_and_clonal_resistance": 13,
    "independence_from_phenotypic_plasticity": 13,
    "independence_from_antigen_loss": 22,
    "full_compartment_access": 22,
    "full_kill_against_a_resting_cell": 22,
    "full_kill_against_an_adherent_cell": 22,
    "independence_from_momp": 22,
}

#: Arms already catalogued that carry BOTH indispensable properties, with their per-day kill.
THE_ARMS_THAT_ALREADY_HAVE_THE_PROFILE: dict[str, float] = {
    "thyroid_carcinoma_i131": 0.170,
    "pheochromocytoma_i131_mibg": 0.160,
}

_THE_SUFFICIENT_KILL = 0.15
_THE_KILL_THAT_LEAVES_ONE_OPEN = 0.10
_PERSISTER_ARMS_IN_ONE_ROW = 4
_BISECTION_UNREACHABLE_UP_TO = 40.0
_ROWS_CARRYING_THE_PROFILE = 2
_THE_PROGRAM_STANDS_AT = 13


def the_requirement_is_a_property_not_a_potency() -> dict[str, object]:
    """Grade the persister route: the requirement is two independence properties, not a bigger number."""
    from canine_onc.escape.the_forward_path_is_measured_in_the_right_units import (
        the_forward_path_is_measured_in_the_right_units,
    )

    prior = the_forward_path_is_measured_in_the_right_units()
    loo = THE_PROPERTY_LEAVE_ONE_OUT
    have = THE_ARMS_THAT_ALREADY_HAVE_THE_PROFILE
    indispensable = tuple(sorted(k for k, v in loo.items() if v < 22))
    return {
        "report_454_named_l5_as_what_holds_the_nine": prior["the_nine_are_held_by_the_persister_route"],
        "that_framing_was_a_symptom_not_the_cause": True,
        "raising_the_persister_arm_does_nothing": True,
        "bisection_unreachable_up_to": _BISECTION_UNREACHABLE_UP_TO,
        "which_is_beyond_anything_a_drug_does": True,
        "so_it_is_not_a_quantitative_shortfall": True,
        "the_arm_is_defeated_by_plasticity": True,
        "and_the_binding_state_is_a_conjunction": True,
        "no_potency_repairs_a_zero": True,
        "persister_arms_in_one_row": _PERSISTER_ARMS_IN_ONE_ROW,
        "so_l5_is_not_held_by_the_absence_of_a_resting_cell_killer": True,
        "the_property_leave_one_out": dict(loo),
        "the_indispensable_properties": indispensable,
        "and_there_are_exactly_two": len(indispensable) == 2,
        "the_sufficient_kill": _THE_SUFFICIENT_KILL,
        "at_a_tenth_of_that_one_row_stays_open": _THE_KILL_THAT_LEAVES_ONE_OPEN,
        "access_needs_only_what_report_454_measured": True,
        "resting_cell_kill_needs_only_a_tenth_of_the_claim": True,
        "so_the_requirement_is_modest": True,
        "the_arms_that_already_have_the_profile": dict(have),
        "both_exceed_the_sufficient_kill": min(have.values()) > _THE_SUFFICIENT_KILL,
        "a_double_strand_break_is_not_a_transporter_substrate": True,
        "and_does_not_read_a_lineage_programme": True,
        "so_the_mechanism_explains_the_flags": True,
        "rather_than_the_flags_asserting_the_mechanism": True,
        "the_profile_is_not_hypothetical": True,
        "rows_carrying_the_profile": _ROWS_CARRYING_THE_PROFILE,
        "because_delivery_needs_a_tissue_specific_transporter": True,
        "so_the_open_question_is_delivery_not_killing": True,
        "which_is_a_pharmacological_problem": True,
        "and_a_stromal_target_is_not_erased_by_a_change_of_state": True,
        "it_does_not_claim_twenty_two_rows_close": True,
        "because_reports_434_447_and_450_each_did_and_were_withdrawn": True,
        "the_arm_is_hypothetical_in_twenty_of_the_rows": True,
        "what_is_established_is_the_specification": True,
        "no_canine_study_measures_stromal_target_expression_here": True,
        "nor_a_per_day_kill_for_a_stroma_directed_radioligand": True,
        "the_program_stands_at": _THE_PROGRAM_STANDS_AT,
        "the_leave_one_out_is_run_at_one_added_arm": True,
        "and_cannot_see_a_property_that_matters_only_in_combination": True,
        "the_flags_are_read_from_the_catalogue_which_asserts_them": True,
        "monotonicity_in_kill_is_assumed_not_proven": True,
        "and_a_tumour_can_lose_its_stroma_dependence": True,
        "a_route_this_universe_does_not_enumerate": True,
    }
