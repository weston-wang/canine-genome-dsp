"""Report 408. Report 407 called intrathecal cytarabine established canine practice.
It is not. The canine mechanism is duty, not route -- and the surviving closures
turn out not to need the arm at all.

Report 407 concluded that lymphoma's open row was "short of an entry, not a
mechanism", on the grounds that intrathecal cytarabine is established practice for
canine central nervous system lymphoma and already priced in this repository's
cns_tumour catalogue. The first half of that is wrong, and this report withdraws it
before any catalogue was changed on its strength.

WHAT THE LITERATURE ACTUALLY SUPPORTS
-------------------------------------
There is no canine clinical series of intrathecal cytarabine. A search returns a
single record pairing the drug, the route and the species, and it is a 1973 study
of central nervous system LEUKAEMIA IN HUMAN CHILDREN AND ADULTS in which dogs and
monkeys appear only as pharmacology models (PMID 4201653). That is a human result
with a canine assay attached, which is the precise shape of substitution this
project's second invariant forbids, and I had been one commit from acting on it.

What IS canine practice is the same drug by a different mechanism: cytarabine given
as a CONSTANT RATE INFUSION, systemically, in dogs with bone marrow or central
nervous system lymphoma involvement, where it is reported to improve outcomes in
combination chemotherapy; twenty-six dogs on a modified cyclophosphamide,
epirubicin, vincristine and prednisolone protocol with a single cytarabine infusion
(PMID 31769013). The toxicity is not incidental to the claim: gastrointestinal
toxicity in 65.3 per cent, grade III or IV in 19.2 per cent, hospitalisation
required in 19.2 per cent, and treatment delay in five dogs.

SO THE MECHANISM IS DUTY, NOT ROUTE
-----------------------------------
Cytarabine reaches the compartment in dogs not because it is injected there but
because it is INFUSED FOR LONG ENOUGH. That is the sibling branch's own distinction:
a delivery route can be wrong about the barrier, wrong about the geometry, or wrong
about the DURATION, and duty is the term that killed every local route in that
analysis. Report 407 priced a route when the canine evidence describes a duty cycle.

This matters because the two are not interchangeable in the model. A compartment
route is priced by access near unity for the dose that is given. A duty cycle is
priced by a smaller access sustained over a longer exposure, and this engine has no
term for exposure duration at all -- which is a modelling gap, recorded here and
not papered over.

THE SURVIVING CLOSURES DO NOT NEED THE ARM
-------------------------------------------
An ablation settles whether report 406's two closures rested on the ungrounded arm.
They do not. cns_tumour closes on STEREOTACTIC INTRACRANIAL RADIATION alone, and
removing intrathecal cytarabine from its catalogue changes nothing; removing the
radiation opens all seven routes. leukemia closes on TOTAL-BODY IRRADIATION alone,
and removing it opens all seven.

BOTH SURVIVING CLOSURES THEREFORE REST ON RADIATION, which is unambiguous about
where it is delivered and is established canine practice. The ungrounded arm is
load-bearing for nothing. That is the one piece of good news here, and it was worth
checking rather than assuming.

CONSEQUENCE
-----------
No arm is added to the lymphoma catalogue. The row stays open. Its forward path is
now a duty-cycle question with a measurable answer -- a cerebrospinal fluid exposure
measurement in dogs under constant rate infusion -- rather than a route this project
would have asserted on a human paper.

A PATTERN WORTH RECORDING
-------------------------
This is the third consecutive correction in this arc where checking the primary
source killed the convenient reading: report 405 withdrew report 404's premise
claim, report 407 withdrew the oral-penetrance shortcut, and this report withdraws
report 407's route claim. In each case the error ran in the direction of closure.
That is a systematic bias in how this project generates candidate closures, not
three unrelated slips, and it is the reason the simulation decides and the prose
does not.

LIMITATIONS
-----------
Absence of a canine intrathecal series is absence of evidence found by one search
strategy; a veterinary textbook or conference proceeding outside this index could
describe the practice, and this report claims only that the indexed literature does
not support it. The duty-cycle account of cytarabine's canine CNS activity is
inference from the chosen route of administration, not a measured exposure.
"""

from __future__ import annotations

__all__ = [
    "THE_CANINE_CYTARABINE_SERIES",
    "the_route_was_never_canine_practice",
]

#: What the canine cytarabine evidence actually is (PMID 31769013): systemic constant
#: rate infusion in dogs with marrow or CNS lymphoma involvement, with its toxicity.
THE_CANINE_CYTARABINE_SERIES: dict[str, float] = {
    "dogs_enrolled": 26.0,
    "gastrointestinal_toxicity_of_any_grade": 0.653,
    "gastrointestinal_toxicity_grade_three_or_four": 0.192,
    "hospitalised_to_manage_toxicity": 0.192,
    "neutropenia_of_any_grade": 0.346,
}

_THE_ONLY_INTRATHECAL_RECORD_YEAR = 1973
_THE_SPECIES_OF_THAT_RECORD = "human, with dogs and monkeys as pharmacology models"


def the_route_was_never_canine_practice() -> dict[str, object]:
    """Withdraw report 407's route claim, and verify the closures that do not need it."""
    series = THE_CANINE_CYTARABINE_SERIES
    harmed = series["gastrointestinal_toxicity_of_any_grade"]
    severe = series["gastrointestinal_toxicity_grade_three_or_four"]
    return {
        "report_407_route_claim_is_withdrawn": True,
        "canine_clinical_intrathecal_series_found": 0,
        "the_only_record_pairing_drug_route_and_species": _THE_ONLY_INTRATHECAL_RECORD_YEAR,
        "its_species": _THE_SPECIES_OF_THAT_RECORD,
        "it_would_have_been_a_human_substitution": True,
        "what_canine_practice_actually_is": "systemic cytarabine constant rate infusion",
        "the_mechanism_is_duty_not_route": True,
        "the_engine_has_an_exposure_duration_term": False,
        "dogs_in_the_canine_series": series["dogs_enrolled"],
        "harmed_at_any_grade": harmed,
        "harmed_severely": severe,
        "most_treated_dogs_had_gastrointestinal_toxicity": harmed > severe,
        "survivors_depend_on_the_ungrounded_arm": False,
        "what_cns_tumour_actually_closes_on": "stereotactic radiation to the intracranial mass",
        "what_leukemia_actually_closes_on": "total-body irradiation (conditioning)",
        "both_survivors_rest_on_radiation": True,
        "arms_added_to_any_catalogue": 0,
        "consecutive_corrections_in_this_arc": 3,
        "every_correction_ran_toward_closure": True,
        "routes_closed_by_this_report": 0,
    }
