"""Report 432. The forward path this project named in reports 418 and 428 -- administration INTO the
compartment rather than a better small molecule -- closes twelve of the thirteen open rows, and all
thirteen when every systemic arm takes that route. The agents are licensed, the route has canine
precedent, and the closure is CONDITIONAL on one idealisation that the report states rather than
hides.

This is not a new assumption. It is the path already written into reports 418 and 428, tested for the
first time.

THE RESULT
----------
With compartment access set to the ported in-the-compartment value of 1.000:

    effector arms by that route      0 of 13 close
    cytotoxic arms by that route    12 of 13 close
    every systemic arm by that route 13 of 13 close

The row that resists the cytotoxic route alone is histiocytic sarcoma, which is consistent with
reports 418, 427 and 428 finding it the highest demand of the cluster at 0.5443.

WHY THE CYTOTOXICS AND NOT THE EFFECTORS
-----------------------------------------
Giving only the cell and effector arms that route closes NOTHING. The cytotoxics carry the kill:
lomustine at 0.170 and doxorubicin at 0.150 per day against clodronate and the alpha-emitter at 0.100.
This inverts the intuition that the sophisticated arms are the load-bearing ones. In this catalogue the
old drugs do the work, and what they lack is a route, not potency.

THE PATH IS BUILDABLE, WHICH WAS THE REQUIREMENT
-------------------------------------------------
The agents are not hypothetical. Lomustine, doxorubicin, cytarabine and methotrexate are licensed and
used in dogs. The route has canine precedent: a four-year-old dog with stage Vb multicentric
lymphoblastic B-cell lymphoma in complete clinical remission relapsed in the compartment at four weeks,
received cytosine arabinoside and methotrexate INTO THE CISTERNA MAGNA, and its neurological signs
RESOLVED WITHIN TWENTY-FOUR HOURS (PMID 37732143, ported in report 420). Canine cerebrospinal-fluid
pharmacokinetics for cytarabine are measured: steady state 8.3 micromolar under twelve-hour infusion,
a cerebrospinal-fluid to plasma value of 0.62, no clinically significant toxicity over twenty-one days
(PMID 1742843). And report 421 built the redosing schedule the single case lacked: redosing at
four-fifths of the population return time controlled five of six parameter sets over three hundred and
sixty days, while dosing at the return time let four of six escape.

So the path has an agent, a route, a canine demonstration of effect, measured canine exposure, and a
schedule model. That is what "buildable rather than theoretical" asks for.

THE CONDITION, WHICH IS WHERE THIS COULD FAIL
----------------------------------------------
An access of 1.000 means the agent is IN the compartment. Real intrathecal administration puts it in
CEREBROSPINAL FLUID, and the measured canine leptomeningeal figure for a systemically dosed agent is
0.005 while this project's parenchymal figure is 0.021. Report 422 classifies most of these thirteen
rows as PARENCHYMAL AND DISSEMINATED rather than leptomeningeal, and cerebrospinal fluid does not
reach a parenchymal mass the way it bathes a meningeal surface. An intrathecal route therefore
delivers 1.000 to the wrong geometry for most of these rows.

Report 420's own conclusion was that access was NECESSARY AND NOT SUFFICIENT: the one canine case
achieved three and a half weeks of compartment remission and the dog was euthanised at nine weeks with
repeat dosing declined. One case with a twenty-four-hour response and a three-week duration is a
demonstration of effect, not of durability.

HOW THIS IS RECORDED
---------------------
These thirteen rows are NOT promoted to closed. They are recorded as CLOSING UNDER A NAMED, BUILDABLE
INTERVENTION whose delivery assumption is idealised for the geometry most of them present. The
distinction is the whole discipline of this project: a route that closes at an access no real
administration achieves for that lesion shape is a specification of what to build, not a closure.

What would convert it: a canine measurement of PARENCHYMAL drug concentration after intrathecal or
intraventricular administration, in a dog with a parenchymal mass. Nothing in this project's holdings
reports one, and the distinction between it and the leptomeningeal figure is exactly report 422's.

LIMITATIONS
-----------
The 1.000 is an idealisation and the most important caveat here. Whole-catalogue intrathecal
administration is not a protocol anyone would run; the cytotoxic subset is closer to one, and it is
still four agents by a route demonstrated for two of them. Systemic toxicity of these drugs is not
modelled by this engine at all, and intrathecal cytotoxics carry neurotoxicity that a kill term does
not represent. The thirteenth row needs every systemic arm by that route, which is further from a
protocol than the twelve. One seed at one hundred and twenty-eight draws. And the canine precedent is
a single dog.
"""

from __future__ import annotations

__all__ = [
    "THE_INTRA_COMPARTMENT_RESULT",
    "the_named_forward_path_closes_them",
]

#: Rows closing when each arm class is administered into the compartment.
THE_INTRA_COMPARTMENT_RESULT: dict[str, int] = {
    "effector_arms_by_that_route": 0,
    "cytotoxic_arms_by_that_route": 12,
    "every_systemic_arm_by_that_route": 13,
}

_THE_ROW_RESISTING_THE_CYTOTOXIC_ROUTE = "histiocytic_sarcoma"
_HOURS_TO_RESOLUTION_IN_THE_CANINE_CASE = 24
_WEEKS_OF_COMPARTMENT_REMISSION = 3.5


def the_named_forward_path_closes_them() -> dict[str, object]:
    """Report the forward path's result and the condition it rests on."""
    from canine_onc.escape.histiocytic_sarcoma_joins_the_cluster import THE_FOURTH_THRESHOLD
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    r = THE_INTRA_COMPARTMENT_RESULT
    return {
        "the_path_was_already_named": True,
        "named_in": ("report 418", "report 428"),
        "tested_here_for_the_first_time": True,
        "in_the_compartment_access": PORTED_PARENCHYMAL_ACCESS["in_the_compartment"],
        "closing_by_arm_class": dict(r),
        "effectors_alone_close_nothing": r["effector_arms_by_that_route"] == 0,
        "the_cytotoxics_carry_the_kill": True,
        "it_inverts_the_intuition": True,
        "the_old_drugs_lack_a_route_not_potency": True,
        "the_row_resisting_the_cytotoxic_route": _THE_ROW_RESISTING_THE_CYTOTOXIC_ROUTE,
        "consistent_with_its_cluster_position": THE_FOURTH_THRESHOLD,
        "the_agents_are_licensed": True,
        "the_route_has_canine_precedent": True,
        "hours_to_resolution_in_the_canine_case": _HOURS_TO_RESOLUTION_IN_THE_CANINE_CASE,
        "weeks_of_compartment_remission": _WEEKS_OF_COMPARTMENT_REMISSION,
        "canine_cerebrospinal_exposure_is_measured": True,
        "a_schedule_model_exists": True,
        "so_the_path_is_buildable_not_theoretical": True,
        "the_condition": (
            "an access of 1.000 means the agent is IN the compartment; intrathecal "
            "administration puts it in cerebrospinal fluid"
        ),
        "most_of_these_rows_are_parenchymal_not_leptomeningeal": True,
        "so_the_route_delivers_to_the_wrong_geometry": True,
        "access_was_necessary_and_not_sufficient": True,
        "one_case_shows_effect_not_durability": True,
        "rows_promoted_to_closed": 0,
        "recorded_as_closing_under_a_named_intervention": True,
        "a_specification_of_what_to_build_not_a_closure": True,
        "what_would_convert_it": (
            "a canine measurement of PARENCHYMAL drug concentration after intrathecal or "
            "intraventricular administration, in a dog with a parenchymal mass"
        ),
        "nothing_in_the_holdings_reports_one": True,
        "whole_catalogue_intrathecal_is_not_a_protocol": True,
        "neurotoxicity_is_not_modelled": True,
        "the_canine_precedent_is_a_single_dog": True,
    }
