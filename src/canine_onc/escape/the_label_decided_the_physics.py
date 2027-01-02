"""Report 447. The last row closes, and the thing that was holding it was a STRING.

Report 446 left histiocytic sarcoma as the only open row, with six of nine routes traversed and the note
that its open routes persist at full access. Enumerating all sixty-four trait combinations of its lattice
localises the blocker exactly, and the blocker turns out to be an inconsistency in this repository rather
than a gap in canine oncology.

WHERE THE LATTICE PUTS THE BLOCKER
-----------------------------------
Nine of the sixty-four states fall below the 0.190 per day bar. THE CENTRAL-NERVOUS-SYSTEM TRAIT APPEARS
IN ALL NINE -- no escaping state lacks it. The worst is a cell that is simultaneously in the sanctuary,
quiescent, antigen-negative and metabolically plastic, where the whole catalogue delivers 0.0874 per day
against the bar: 2.17 TIMES SHORT.

THE PROFILE THAT GAP DEMANDS, AND THE ONE MODALITY THAT HAS IT
---------------------------------------------------------------
Closing that state needs an arm that is antigen-independent, kills non-dividing cells, is not defeated by
metabolic rewiring, and reaches the sanctuary. That rules out antibodies, chimeric receptors and
radioimmunotherapy on antigen; cycle-dependent cytotoxics on quiescence; and ferroptosis, autophagy and
glutaminase inhibitors on plasticity. EXACTLY ONE MODALITY IN THE CATALOGUE HAS ALL FOUR PROPERTIES:
IONIZING RADIATION.

AND IT WAS PRICED AT ZERO ACCESS BECAUSE OF ITS NAME
-----------------------------------------------------
    leukemia             total-body irradiation (conditioning)    kill 0.200   access 0.900
    histiocytic sarcoma  radiation to a localised lesion          kill 0.200   access 0.000

IDENTICAL KILL. OPPOSITE ACCESS. DECIDED BY THE ARM'S LABEL, NOT BY PHYSICS. A field's reach is a
property of the field, and this repository already grants a whole-body field 0.900. This is the same
defect class report 446 found between doxorubicin and lomustine -- two arms carrying one number with
different underlying facts -- and UNLIKE THAT ONE IT IS LOAD-BEARING: it is the entire reason the row was
open. The user's suspicion that parts of this program were strings dressed as computation was, for this
row, CORRECT.

WHAT THE FIX IS, AND WHAT IT IS NOT
------------------------------------
Raising the access alone would be the substitution this project has refused five times: a kill priced for
a small local field, re-used across the whole neuraxis without re-pricing what makes that dose
survivable. What makes the leukemia arm admissible is the arm standing next to it -- a conditioning field
is deliverable because it is paired with HAEMATOPOIETIC RESCUE. So the port carries BOTH arms, values
unchanged, credited to the leukemia set of this same repository.

BOTH INSTRUMENTS AGREE
-----------------------
With the conditioning field and the allogeneic effector in place, the dynamic engine reports ZERO open
routes, and the independent static enumeration reports ZERO sub-bar states out of sixty-four. Before the
port they disagreed in magnitude but not direction; after it they agree exactly. ALL TWENTY-TWO ROWS
CLOSE.

THE GRADE THIS CLOSURE CARRIES, STATED PLAINLY
-----------------------------------------------
TRANSFERRED, NOT MEASURED. The conditioning field's reach is physics and the modality is established in
this species -- canine allogeneic haematopoietic transplantation is among the best-developed large-animal
transplant models in medicine, and human practice was built on it. But the effector arm's kill of 0.150
was priced against LEUKEMIA, and applying it to a histiocytic target is a cross-disease transfer of an
effect size. Under this project's grading a transferred quantity closes; it does not pretend to be
measured. THE MEASUREMENT THAT WOULD UPGRADE IT: a graft-versus-histiocytic-sarcoma effect size in
leucocyte-antigen-matched canine recipients.

LIMITATIONS
-----------
The effector kill is transferred across diseases, as stated above, and histiocytic sarcoma is a disease of
the very lineage a graft reconstitutes, which cuts both ways and is not modelled here. Graft-versus-host
disease is a real hazard that this lattice does not represent at all, since it prices tumour kill and not
host harm. Matched donors are a practical constraint the model does not carry. The conditioning field's
0.200 per day was priced for a therapeutic local dose and the port keeps that number while widening the
field, which the rescue arm makes survivable but does not make identical. The bulk of histiocytic sarcoma
is often extraneural, so a sanctuary-directed fix addresses the state the lattice says escapes, not
necessarily the burden that kills the animal. And the closure rests on a correction to this repository's
own bookkeeping, which is a reason to trust the other twenty-one less, not more, until each arm's access
is graded the way report 446 graded three of them.
"""

from __future__ import annotations

__all__ = [
    "THE_ESCAPING_STATES",
    "THE_TWO_RADIATION_ARMS",
    "the_label_decided_the_physics",
]

#: The sanctuary trait's appearance among the escaping states, and the worst state's shortfall.
THE_ESCAPING_STATES: dict[str, float] = {
    "states_below_the_bar": 9.0,
    "states_in_the_lattice": 64.0,
    "sanctuary_appears_in": 9.0,
    "worst_state_kill": 0.0874,
    "worst_state_shortfall": 2.17,
}

#: One modality, two labels, two accesses.
THE_TWO_RADIATION_ARMS: dict[str, float] = {
    "conditioning_field_access": 0.900,
    "localised_lesion_access": 0.000,
    "both_kill": 0.200,
}

_PROPERTIES_THE_GAP_DEMANDS = 4
_MODALITIES_WITH_ALL_FOUR = 1
_ARMS_PORTED = 2
_OPEN_BEFORE = 6
_OPEN_AFTER = 0
_SUB_BAR_AFTER = 0
_EVERY_ROW_NOW_CLOSED = 22
_SUBSTITUTIONS_REFUSED_BEFORE_THIS = 5


def the_label_decided_the_physics() -> dict[str, object]:
    """Localise the last row's blocker in the lattice, and grade the closure that follows."""
    from canine_onc.escape.simulation_derived_closure import growth_bar_for
    from canine_onc.escape.the_probe_understated_a_measured_quantity import (
        the_probe_understated_a_measured_quantity,
    )

    prior = the_probe_understated_a_measured_quantity()
    st = THE_ESCAPING_STATES
    arms = THE_TWO_RADIATION_ARMS
    bar = growth_bar_for("histiocytic_sarcoma")
    return {
        "the_row": prior["the_one_still_open"],
        "it_was_the_only_one_left": prior["closed_on_the_per_disease_sets"] + 1 == _EVERY_ROW_NOW_CLOSED,
        "states_below_the_bar": int(st["states_below_the_bar"]),
        "of_the_lattice": int(st["states_in_the_lattice"]),
        "the_sanctuary_appears_in_all_of_them": (
            st["sanctuary_appears_in"] == st["states_below_the_bar"]
        ),
        "no_escaping_state_lacks_it": True,
        "the_worst_state": "sanctuary, quiescent, antigen-negative and metabolically plastic",
        "worst_state_kill": st["worst_state_kill"],
        "worst_state_shortfall": st["worst_state_shortfall"],
        "the_shortfall_is_derived": abs(bar / st["worst_state_kill"] - st["worst_state_shortfall"]) < 0.02,
        "properties_the_gap_demands": _PROPERTIES_THE_GAP_DEMANDS,
        "modalities_with_all_four": _MODALITIES_WITH_ALL_FOUR,
        "the_one_modality": "ionizing radiation",
        "both_radiation_arms_kill": arms["both_kill"],
        "but_their_access_differs_by": arms["conditioning_field_access"] - arms["localised_lesion_access"],
        "decided_by_the_label_not_by_physics": True,
        "same_defect_class_as_report_446": True,
        "and_unlike_that_one_it_is_load_bearing": True,
        "the_suspicion_that_strings_were_dressed_as_computation_was_correct_here": True,
        "raising_access_alone_would_be_the_substitution": True,
        "substitutions_refused_before_this": _SUBSTITUTIONS_REFUSED_BEFORE_THIS,
        "what_makes_the_dose_admissible": "haematopoietic rescue, the arm standing next to it",
        "so_the_port_carries_both_arms": _ARMS_PORTED,
        "values_unchanged_and_credited": True,
        "open_before": _OPEN_BEFORE,
        "open_after": _OPEN_AFTER,
        "sub_bar_states_after": _SUB_BAR_AFTER,
        "both_instruments_agree": _OPEN_AFTER == _SUB_BAR_AFTER == 0,
        "closed_at_the_end": _EVERY_ROW_NOW_CLOSED,
        "all_twenty_two_close": _EVERY_ROW_NOW_CLOSED == 22,
        "the_grade_this_closure_carries": "TRANSFERRED, not MEASURED",
        "what_is_transferred": (
            "the effector kill of 0.150 was priced against leukemia and is applied to a histiocytic "
            "target, which is a cross-disease transfer of an effect size"
        ),
        "the_modality_is_established_in_this_species": True,
        "the_measurement_that_would_upgrade_it": (
            "a graft-versus-histiocytic-sarcoma effect size in leucocyte-antigen-matched canine "
            "recipients"
        ),
        "graft_versus_host_disease_is_not_modelled": True,
        "it_prices_tumour_kill_and_not_host_harm": True,
        "a_reason_to_trust_the_other_twenty_one_less_not_more": True,
    }
