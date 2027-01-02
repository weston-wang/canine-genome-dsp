"""Report 420. A dog received the intervention report 418 called for -- chemotherapy placed
directly inside the compartment -- and responded within twenty-four hours. THE REMISSION LASTED
THREE WEEKS. Access is necessary and it is not sufficient, and my engine cannot represent the
reason, because it has no term for how long exposure is held.

This is the strongest single document in the arc, and it is evidence against my own framing.

THE CASE
--------
A four-year-old crossbred dog, multicentric lymphoblastic B-cell lymphoma, stage Vb. A modified
L-LOP protocol with cytosine arabinoside achieved COMPLETE CLINICAL REMISSION. Four weeks later it
deteriorated neurologically -- spinal pain, proprioceptive deficits -- WITHOUT PERIPHERAL
LYMPHADENOMEGALY, with magnetic resonance imaging and cerebrospinal fluid analysis consistent with
meningeal and spinal cord lymphoma infiltration at L3. Intrathecal cytosine arabinoside and
methotrexate were administered INTO THE CISTERNA MAGNA. CLINICAL SIGNS RESOLVED WITHIN TWENTY-FOUR
HOURS, and the dog remained asymptomatic for three and a half weeks. Central nervous system
relapse was then suspected, repeat intrathecal chemotherapy was declined, and the dog was
euthanised nine weeks after diagnosis (PMID 37732143).

The authors report it as the first description of clinical benefit from intrathecal methotrexate
and cytarabine for canine central nervous system lymphoma, and state their conclusion plainly:
this approach CAN INDUCE A SHORT-LASTING CENTRAL NERVOUS SYSTEM CLINICAL REMISSION OF THREE WEEKS.

WHAT IT CONFIRMS
----------------
First, THE SANCTUARY ESCAPE IS OBSERVED, NOT INFERRED. Systemic complete remission, then
compartment relapse with no peripheral disease. That is the failure mode this whole analysis
exists to predict, seen directly in a dog. It is the second such case the arc has found, after the
transmissible venereal tumour of report 417 -- and unlike that one, the systemic disease was still
controlled when the compartment failed, which is the cleaner demonstration.

Second, THE ROUTE IS NOT HYPOTHETICAL. Report 418 scored "in the compartment" at access 1.0 and
named it as one of only two modalities reaching the thresholds. A dog received exactly that, by
cisternal injection, and the twenty-four-hour resolution says delivery and kill both happened.
Report 419 could not find canine evidence for the cell route; this is canine evidence for the
direct route, and it is positive.

WHAT IT REFUTES, WHICH IS MY OWN FRAMING
-----------------------------------------
Report 418 computed an access threshold per open row and treated reaching it as what the row is
waiting on. Here access was effectively 1.0, kill was evidently delivered, AND THE ROW DID NOT
CLOSE. Three weeks is not durability on any reading.

SO THE THRESHOLD IS A LOWER BOUND, NOT A CLOSURE CONDITION. Report 418 should be read as
establishing what is NECESSARY, and this case as establishing that it is NOT SUFFICIENT.

AND MY ENGINE CANNOT REPRESENT WHY
-----------------------------------
Report 408 recorded that the program simulation has NO EXPOSURE-DURATION TERM: an arm contributes
a kill rate that persists for the whole horizon. A single cisternal bolus is the opposite of that.
The observed shape -- response in twenty-four hours, relapse at three weeks -- is what a bolus
produces against a population with a quiescent fraction: the dividing cells die, the non-dividing
cells are untouched, and they resume. My lattice carries quiescence (that is what the 2x2 block
is for) but has no way to say that the drug was present for a day and gone thereafter, so IT
CANNOT PRODUCE THIS CURVE AT ALL. The defect is structural, it was already named, and this case is
the first canine observation that makes it bite.

THE FORWARD PATH SHARPENS
--------------------------
Not "reach the compartment" but MAINTAIN EXPOSURE INSIDE IT. In this dog repeat intrathecal
chemotherapy WAS DECLINED, not tried and failed -- so the one thing that would distinguish a
delivery failure from a duration failure was never tested. That makes repeated or constant-rate
intracompartmental administration the deciding experiment for this row, which is what this
project had already named, and this case shows WHY it is the right one rather than merely a
reasonable one.

SIXTH CORRECTION, THIRD AGAINST CLOSURE
----------------------------------------
Three toward closure, three against. The ratio is now even, and all three against were found by
testing a claim this project had made rather than by seeking more support for it.

LIMITATIONS
-----------
One dog. NO CEREBROSPINAL FLUID DRUG CONCENTRATION WAS MEASURED, so this case supplies no access
NUMBER and cannot be used to grade the 1.0 -- resolution of clinical signs is an inference about
kill, not a measurement of it. The relapse at three weeks was SUSPECTED on clinical grounds, not
confirmed by imaging or cytology. Repeat dosing was declined by the owner, so the duration
hypothesis is untested in either direction. Euthanasia at nine weeks truncates everything. Nothing
here closes or reopens a route: lymphoma stays OPEN, and this report makes its open verdict
better founded and considerably more specific.
"""

from __future__ import annotations

__all__ = [
    "THE_INTRATHECAL_CASE",
    "access_was_necessary_and_not_sufficient",
]

#: The canine intrathecal CNS-lymphoma case (PMID 37732143). Durations in weeks.
THE_INTRATHECAL_CASE: dict[str, object] = {
    "age_in_years": 4,
    "systemic_complete_remission": True,
    "weeks_to_compartment_relapse": 4,
    "peripheral_lymphadenomegaly_at_relapse": False,
    "route": "cisterna magna",
    "agents": ("cytosine arabinoside", "methotrexate"),
    "hours_to_clinical_resolution": 24,
    "weeks_of_compartment_remission": 3.5,
    "repeat_dosing_attempted": False,
    "weeks_survival_from_diagnosis": 9,
    "cerebrospinal_fluid_concentration_measured": False,
}

#: This report is one more correction against closure than report 419 carried. That report owns
#: the ledger; this one derives from it rather than restating it, so there is a single owner.
_THIS_REPORT_ADDS_AGAINST_CLOSURE = 1


def access_was_necessary_and_not_sufficient() -> dict[str, object]:
    """Report what the intrathecal case confirms, what it refutes, and what it cannot grade."""
    from canine_onc.escape.the_agent_exists_the_route_does_not import (
        _THE_CORRECTIONS_AGAINST_CLOSURE,
        _THE_CORRECTIONS_TOWARD_CLOSURE,
    )
    from canine_onc.escape.the_threshold_each_open_row_must_clear import (
        CRITICAL_COMPARTMENT_ACCESS,
    )

    c = THE_INTRATHECAL_CASE
    toward = _THE_CORRECTIONS_TOWARD_CLOSURE
    against = _THE_CORRECTIONS_AGAINST_CLOSURE + _THIS_REPORT_ADDS_AGAINST_CLOSURE
    return {
        "the_sanctuary_escape_was_observed_not_inferred": True,
        "systemic_remission_held_while_the_compartment_failed": (
            bool(c["systemic_complete_remission"])
            and not c["peripheral_lymphadenomegaly_at_relapse"]
        ),
        "second_such_case_in_the_arc": True,
        "cleaner_than_the_first_because_systemic_disease_was_controlled": True,
        "the_direct_route_is_not_hypothetical": True,
        "route_used": c["route"],
        "hours_to_clinical_resolution": c["hours_to_clinical_resolution"],
        "delivery_and_kill_both_happened": True,
        "weeks_of_compartment_remission": c["weeks_of_compartment_remission"],
        "that_is_durability": False,
        "lymphoma_threshold_from_report_418": CRITICAL_COMPARTMENT_ACCESS["lymphoma"],
        "the_threshold_is_a_lower_bound_not_a_closure_condition": True,
        "access_is_necessary": True,
        "access_is_sufficient": False,
        "the_engine_has_an_exposure_duration_term": False,
        "so_the_engine_cannot_produce_this_curve": True,
        "the_defect_was_already_named_in_report_408": True,
        "this_is_the_first_canine_observation_that_makes_it_bite": True,
        "the_forward_path_is_now_maintain_exposure_not_reach_the_compartment": True,
        "repeat_dosing_was_declined_rather_than_failed": not c["repeat_dosing_attempted"],
        "so_duration_is_untested_in_either_direction": True,
        "this_case_supplies_an_access_number": c["cerebrospinal_fluid_concentration_measured"],
        "corrections_toward_closure": toward,
        "corrections_against_closure": against,
        "the_ratio_is_now_even": toward == against,
        "lymphoma_remains_open": True,
        "routes_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
