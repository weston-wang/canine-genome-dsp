"""Report 422. The one route with positive canine evidence is matched to exactly ONE of the three
delivery-limited rows, and the match is decided by WHERE THE LESIONS ARE, not by how much kill the
agent carries. That makes report 418's single access number per disease the wrong shape, and it
makes part of report 418's headline finding an artefact of my engine having only one compartment.

THE ROUTE LANDS IN A COMPARTMENT, AND THE COMPARTMENTS ARE MEASURED SEPARATELY
------------------------------------------------------------------------------
This project holds two measured canine-relevant access figures, ported in reports 403 and 412, and
they are four-fold apart:

    parenchymal, small molecule, systemic   0.021
    leptomeningeal, chlorambucil, systemic  0.005   (0.1 ng/mL in cerebrospinal fluid against
                                                     20.0 ng/mL in serum)

Report 420's intrathecal dose inverts the direction. A drug injected into the cisterna magna
STARTS in cerebrospinal fluid, so its leptomeningeal access is essentially complete and its
parenchymal access is whatever diffusion from a fluid surface into solid tissue gives -- which
falls away over millimetres, not centimetres.

SO THE QUESTION IS WHAT THE LESIONS ARE
----------------------------------------
From the canine series this project already holds:

    lymphoma         report 420's dog: MENINGEAL AND SPINAL CORD INFILTRATION -- a sheet on the
                     fluid surface, which is exactly where a cisternal dose lands. ROUTE MATCHED.
    hemangiosarcoma  the Snyder postmortem series, 51 of 177 secondary intracranial tumours:
                     METASTATIC MASSES IN PARENCHYMA. ROUTE MISMATCHED.
    melanoma         the necropsy series grounding its membership: METASTATIC MASSES IN
                     PARENCHYMA. ROUTE MISMATCHED.

A cisternal dose cannot deliver to a parenchymal mass what it delivers to a meningeal sheet. That
is anatomy, and it does not depend on any assumption this project makes about potency, growth bars
or quiescence.

WHAT THIS CORRECTS IN REPORT 418
---------------------------------
First, ACCESS IS NOT ONE NUMBER PER DISEASE. Report 418 computed a single critical access per open
row and compared it against a single access per modality. The real quantity is indexed by three
things -- modality, compartment, and lesion geometry -- and collapsing them loses exactly the
distinction that separates lymphoma from the other two. A row whose lesions are parenchymal masses
cannot use the route that works for a row whose lesions are meningeal sheets, at any value of
"access".

Second, and more awkwardly, REPORT 418'S HEADLINE AGREEMENT IS PARTLY AN ARTEFACT. That report
found the three thresholds agreeing within fourteen per cent across different bars and different
catalogues, and read the agreement as evidence that the requirement is a property of the
compartment rather than of the disease. The reading is half right and half circular: my engine has
ONE central nervous system compartment, a single scalar per arm, where the sibling branch carries
three. Thresholds computed against one compartment will agree because they are computed against
one compartment. The agreement is weaker evidence than report 418 claimed.

WHAT IT MEANS FOR EACH ROW
---------------------------
Lymphoma's forward path is genuinely further along than the other two, and now for a stated
reason rather than because it happened to be searched first: the route exists, has been performed
in a dog, produced a response in twenty-four hours, and lands in the compartment its lesions
occupy. What it lacks is the second dose.

Hemangiosarcoma and melanoma need a route that reaches PARENCHYMA, which intrathecal
administration does not. The candidates are convection-enhanced delivery, blood-brain barrier
opening by focused ultrasound, and a cell product that traffics into tissue -- and NONE OF THE
THREE HAS CANINE DELIVERED-KILL EVIDENCE in this project's holdings. Report 419 looked for the
cell one and found the opposite. So those two rows are not merely open: they are open for a reason
one step more specific than "delivery", namely that the only delivered route anyone has shown in a
dog is the wrong one for their lesions.

SEVENTH CORRECTION, FOURTH AGAINST CLOSURE
-------------------------------------------
Three toward closure, four against. The ratio has now tipped against, and all four against came
from testing this project's own claims rather than from seeking more support for them.

LIMITATIONS
-----------
The lesion geometry is read from series this project already holds, and "metastatic mass in
parenchyma" is the ordinary description in those series rather than a measured depth from a fluid
surface; a superficial cortical metastasis abutting a sulcus is closer to cerebrospinal fluid than
this report's binary allows. The diffusion-falls-away-over-millimetres claim is standard
pharmacology and is NOT measured here for any canine agent. Nothing says a lymphoma dog cannot also
carry parenchymal disease, and the one case had spinal cord involvement that may itself be partly
parenchymal. This report closes nothing, changes no verdict, and leaves all four rows open.
"""

from __future__ import annotations

__all__ = [
    "THE_LESION_GEOMETRY_BY_ROW",
    "a_route_is_matched_to_a_lesion_not_to_a_disease",
]

#: Where each delivery-limited row's canine lesions sit, from the series this project holds.
THE_LESION_GEOMETRY_BY_ROW: dict[str, str] = {
    "hemangiosarcoma": "parenchymal metastatic masses",
    "lymphoma": "meningeal and spinal cord infiltration",
    "melanoma": "parenchymal metastatic masses",
}

_THE_ROUTE_WITH_CANINE_EVIDENCE = "intrathecal, into the cisterna magna"
_THE_COMPARTMENT_IT_LANDS_IN = "leptomeningeal"
_THE_ENGINE_HAS_THIS_MANY_CNS_COMPARTMENTS = 1
_THE_SIBLING_BRANCH_HAS_THIS_MANY = 3


def a_route_is_matched_to_a_lesion_not_to_a_disease() -> dict[str, object]:
    """Report which open rows the one canine-evidenced route can and cannot serve."""
    from canine_onc.escape.the_agent_exists_the_route_does_not import (
        _THE_CORRECTIONS_AGAINST_CLOSURE,
        _THE_CORRECTIONS_TOWARD_CLOSURE,
    )
    from canine_onc.escape.the_compartment_was_the_wrong_one_again import (
        leptomeningeal_access,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    geometry = THE_LESION_GEOMETRY_BY_ROW
    matched = tuple(sorted(r for r, g in geometry.items() if "meningeal" in g))
    mismatched = tuple(sorted(r for r, g in geometry.items() if "parenchymal" in g))
    # report 420 is one more correction against closure than 419 carried; this is another
    against = _THE_CORRECTIONS_AGAINST_CLOSURE + 2
    return {
        "the_route_with_canine_evidence": _THE_ROUTE_WITH_CANINE_EVIDENCE,
        "the_compartment_it_lands_in": _THE_COMPARTMENT_IT_LANDS_IN,
        "measured_parenchymal_access_systemic": PORTED_PARENCHYMAL_ACCESS["small_molecule"],
        "measured_leptomeningeal_access_systemic": leptomeningeal_access(),
        "the_two_compartments_are_measured_separately": True,
        "rows_the_route_is_matched_to": matched,
        "rows_the_route_is_mismatched_to": mismatched,
        "the_match_is_decided_by_lesion_geometry": True,
        "it_depends_on_no_potency_assumption": True,
        "access_is_one_number_per_disease": False,
        "it_is_indexed_by_modality_compartment_and_geometry": True,
        "report_418_collapsed_those": True,
        "engine_cns_compartments": _THE_ENGINE_HAS_THIS_MANY_CNS_COMPARTMENTS,
        "sibling_branch_cns_compartments": _THE_SIBLING_BRANCH_HAS_THIS_MANY,
        "report_418_agreement_is_partly_circular": True,
        "lymphoma_forward_path_is_further_along_for_a_stated_reason": True,
        "what_lymphoma_lacks": "the second dose",
        "what_the_other_two_need": "a route that reaches parenchyma",
        "candidate_parenchymal_routes": (
            "a cell product that traffics into tissue",
            "blood-brain barrier opening by focused ultrasound",
            "convection-enhanced delivery",
        ),
        "candidates_with_canine_delivered_kill_evidence": 0,
        "corrections_toward_closure": _THE_CORRECTIONS_TOWARD_CLOSURE,
        "corrections_against_closure": against,
        "the_ratio_has_tipped_against": against > _THE_CORRECTIONS_TOWARD_CLOSURE,
        "rows_still_open": 4,
        "routes_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
