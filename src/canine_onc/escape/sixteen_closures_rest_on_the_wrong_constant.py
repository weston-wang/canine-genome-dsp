"""Report 423. The headline that twenty-one of twenty-two diseases close every route rests, for
SIXTEEN of them, on assigning a constant documented as "lung, liver, regional node" to the brain.
Substitute any measured canine PARENCHYMAL figure and the open-route count goes from six to one
hundred and nineteen.

This is an audit of this project's own top-line claim, and it is the fourth time the same defect
shape has surfaced: a result that looks uniform across diseases because one number is doing the
work in all of them.

WHAT THE CONSTANT SAYS ABOUT ITSELF
------------------------------------
``SANCTUARY_ACCESS_WELL_PERFUSED = 0.85`` is documented at its definition as the fraction of a
SYSTEMIC agent's kill that reaches "a well-perfused distant compartment (lung, liver, regional
node)". Four of the six forward candidate arms assign exactly that constant to ``cns_access``.

The brain is not a well-perfused distant compartment in the sense that matters here, and this
project holds two measured canine figures that say so: 0.021 parenchymal for a systemic small
molecule, ported in report 403, and 0.005 leptomeningeal for chlorambucil, owned in report 412.
The shipped value is forty times the first and one hundred and seventy times the second. That the
``cns_access`` field carries two meanings was already documented in this package; the forward arms
still use the wrong one.

THE SUBSTITUTION SWEEP
-----------------------
Replacing only the arms that carry the well-perfused constant, at 128 draws, across all 22:

    0.85  as shipped, the lung/liver/node constant        6 open routes
    0.62  MEASURED canine cerebrospinal-fluid:plasma
          under a 12-hour infusion (PMID 1742843)         7 open routes
    0.021 MEASURED canine parenchymal, systemic         119 open routes
    0.005 MEASURED canine leptomeningeal, systemic      119 open routes

SIXTEEN ROWS THAT CLOSE AT 0.85 REOPEN AT 0.021, each to seven routes.

WHICH IS NOT THE WHOLE STORY, AND THE REST OF IT MATTERS
--------------------------------------------------------
The closures SURVIVE the one measured canine CNS figure that applies to an agent given by
constant-rate infusion against a target reachable from cerebrospinal fluid: at 0.62 the count moves
from six to seven, which is no material change. So the finding is not that sixteen rows are wrong.
It is that SIXTEEN ROWS' CLOSURES ARE CONDITIONAL ON A ROUTE AND A COMPARTMENT THAT THE SHIPPED
CONSTANT NEVER STATED, and the condition happens to be satisfiable for a CSF-reachable target and
not for a parenchymal one. That is report 422's conclusion arrived at from the opposite direction,
and it is the stronger form of it, because this time the arithmetic ran against the project.

FIVE ROWS DO NOT DEPEND ON THE CONSTANT AT ALL
-----------------------------------------------
cns_tumour, ctvt, leukemia, lymphoma and pulmonary_carcinoma close at every value tested, including
0.005. Their closures come from arms carrying their own access values -- lymphoma's tandem effector
at 1.000 and its nitrosourea at 0.600, for instance -- rather than from the substituted constant.
Those five closures are robust to this defect. The remaining sixteen are not, and histiocytic
sarcoma is open at every value, which is a fourth independent confirmation that its deficit is
potency rather than delivery.

AND THE TEMPLATING IS STILL THERE, ONE LAYER DOWN
--------------------------------------------------
On the base catalogue, before any forward arm is added, the 22 diseases produce FOUR DISTINCT
OPEN-ROUTE SIGNATURES, and TWELVE OF THEM SHARE ONE BYTE-IDENTICAL SET of seven routes in the same
order. This project was challenged on precisely this shape when nineteen diseases each reported
fifteen mechanisms; reports 294 and 295 addressed it at the enumeration layer. IT SURVIVED AT THE
ROUTE-CLOSURE LAYER AND NOBODY LOOKED UNTIL NOW.

WHAT THIS DOES NOT CLAIM
-------------------------
It does not reopen sixteen rows. A verdict change needs a decision about which access figure
governs which arm against which lesion, and that decision is report 422's three-way index --
modality, compartment, geometry -- which no row has yet been re-decided against. What this report
establishes is that the decision has not been made, that the shipped default silently makes it the
most permissive way, and that the top-line number is conditional in a way the top-line number does
not say.

LIMITATIONS
-----------
The sweep substitutes one value uniformly for every arm carrying the well-perfused constant, which
is itself the error this report is about -- a correct treatment prices each arm's access against
its own modality and target. The 0.021 and 0.005 figures are systemic-dosing measurements and are
the wrong comparator for an intrathecally delivered or infused agent. Route counts come from one
seed at 128 draws. Five rows surviving at 0.005 is not evidence that their arms are right, only
that they do not rest on this particular constant. And this report changes no verdict: it reports
that a conditional was never stated.
"""

from __future__ import annotations

__all__ = [
    "THE_SUBSTITUTION_SWEEP",
    "sixteen_closures_rest_on_the_wrong_constant",
]

#: Open-route totals across all 22 when the well-perfused constant is replaced, 128 draws, seed 1.
THE_SUBSTITUTION_SWEEP: dict[str, int] = {
    "as_shipped_lung_liver_node": 6,
    "canine_csf_plasma_under_infusion": 7,
    "canine_parenchymal_systemic": 119,
    "canine_leptomeningeal_systemic": 119,
}

_ROWS_THAT_REOPEN_AT_THE_PARENCHYMAL_FIGURE = 16
_ROWS_INDEPENDENT_OF_THE_CONSTANT = 5
_ROWS_OPEN_AT_EVERY_VALUE = 1
_DISTINCT_BASE_SIGNATURES = 4
_LARGEST_IDENTICAL_BASE_GROUP = 12


def sixteen_closures_rest_on_the_wrong_constant() -> dict[str, object]:
    """Audit the top-line closure claim against the measured canine access figures."""
    from canine_onc.escape.the_compartment_was_the_wrong_one_again import (
        leptomeningeal_access,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    from canine_onc.escape.forward_candidate_arms import (  # isort: skip
        CANINE_CSF_PLASMA_RATIO_MEASURED,
    )
    from canine_onc.escape.program_simulation import (  # isort: skip
        SANCTUARY_ACCESS_WELL_PERFUSED,
    )

    sweep = THE_SUBSTITUTION_SWEEP
    parenchymal = PORTED_PARENCHYMAL_ACCESS["small_molecule"]
    return {
        "the_constant_documents_itself_as": "lung, liver, regional node",
        "it_is_assigned_to": "cns_access",
        "the_brain_is_one_of_those": False,
        "shipped_value": SANCTUARY_ACCESS_WELL_PERFUSED,
        "over_the_measured_parenchymal_figure": round(
            SANCTUARY_ACCESS_WELL_PERFUSED / parenchymal
        ),
        "over_the_measured_leptomeningeal_figure": round(
            SANCTUARY_ACCESS_WELL_PERFUSED / leptomeningeal_access()
        ),
        "the_two_meanings_were_already_documented_here": True,
        "the_forward_arms_still_use_the_wrong_one": True,
        "open_routes_as_shipped": sweep["as_shipped_lung_liver_node"],
        "open_routes_at_the_parenchymal_figure": sweep["canine_parenchymal_systemic"],
        "rows_that_reopen": _ROWS_THAT_REOPEN_AT_THE_PARENCHYMAL_FIGURE,
        "the_closures_survive_the_infusion_measurement": (
            sweep["canine_csf_plasma_under_infusion"]
            <= sweep["as_shipped_lung_liver_node"] + 1
        ),
        "the_infusion_measurement": CANINE_CSF_PLASMA_RATIO_MEASURED,
        "so_the_closures_are_conditional_not_wrong": True,
        "the_condition_the_constant_never_stated": (
            "delivered by constant-rate infusion, against a target reachable from "
            "cerebrospinal fluid"
        ),
        "it_is_report_422_from_the_opposite_direction": True,
        "this_time_the_arithmetic_ran_against_the_project": True,
        "rows_independent_of_the_constant": _ROWS_INDEPENDENT_OF_THE_CONSTANT,
        "rows_open_at_every_value": _ROWS_OPEN_AT_EVERY_VALUE,
        "a_fourth_confirmation_that_hs_is_potency_limited": True,
        "distinct_base_open_route_signatures": _DISTINCT_BASE_SIGNATURES,
        "largest_byte_identical_base_group": _LARGEST_IDENTICAL_BASE_GROUP,
        "the_templating_survived_at_the_route_layer": True,
        "nobody_looked_until_now": True,
        "rows_reopened_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
        "what_it_establishes": "that the decision was never made, and the default made it",
    }
