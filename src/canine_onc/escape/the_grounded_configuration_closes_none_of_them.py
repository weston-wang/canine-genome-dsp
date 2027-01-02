"""Report 431. The measured intraparenchymal delivered kill this project said it did not have now
exists, and it closes none of the thirteen open rows. When every arm is priced by a canine
measurement wherever one exists, ALL THIRTEEN SHOW SEVEN OPEN ROUTES. That is the terminal answer.

The report also records an invalid comparison that was computed on the way here and caught before
publication, because it would have claimed four rows met their requirement.

THE MEASUREMENT REPORT 402 SAID DID NOT EXIST
----------------------------------------------
Report 402 recorded that no agent in the package has a MEASURED intraparenchymal kill. One can now be
derived, in the right compartment and in the right species. The canine mesenchymal-stem-cell platform
carrying an oncolytic adenovirus, given systemically once a week for eight weeks, produced partial
responses of seventy-six and eighty-six per cent tumour-size reduction in canine high-grade glioma
(PMID 36600663). Over fifty-six days, against the canine central-nervous-system growth bar of 0.030
per day:

    76 per cent reduction -> net rate -0.02548/day -> DELIVERED KILL 0.05548/day
    86 per cent reduction -> net rate -0.03511/day -> DELIVERED KILL 0.06511/day

That is a measured per-day kill delivered inside a dog's brain tumour by a systemically administered
agent. It is the quantity reports 402, 418 and 428 each said was missing.

THE INVALID COMPARISON, RECORDED BECAUSE IT WAS NEARLY PUBLISHED
-----------------------------------------------------------------
Dividing that delivered kill by a cell arm's nominal kill of 0.100 per day gives an implied access of
0.555 to 0.651, which exceeds four of the six delivery thresholds -- soft tissue sarcoma, mast cell
tumour, hemangiosarcoma and histiocytic sarcoma. A table saying so was computed and is wrong.

The thresholds in report 428 are a UNIFORM access imposed on EVERY systemic arm. The measurement
prices ONE arm. Meeting a uniform-access requirement with a single-arm figure compares two different
quantities, and it is the same category error as giving a local radiation field distant-compartment
delivery (report 427) and as putting a response proportion into a per-day term (report 429). Three
instances of one error shape in one day is itself the finding: THIS PROJECT'S CHARACTERISTIC FAILURE
IS SUBSTITUTING A QUANTITY FOR A DIFFERENT QUANTITY THAT CARRIES THE SAME NAME.

THE VALID TEST, AND ITS RESULT
-------------------------------
Price every arm by a canine measurement wherever one exists and leave the rest as shipped:

    small molecules        0.021     measured canine parenchymal
    checkpoint blockade    0.1830    measured arrival times the function derived in report 430
    cell and effector arms delivered 0.05548 to 0.06511 per day, MEASURED in canine brain
    a local field          unchanged, because a local field is not a systemic arm

Run against the thirteen open rows at both response figures: NONE CLOSE. Every row shows seven open
routes at both. The grounded configuration is the most favourable one this project can construct from
canine measurements alone, and it closes nothing.

WHY EVERY ROW SHOWS THE SAME COUNT, WHICH IS NOT THE OLD DEFECT
----------------------------------------------------------------
Seven is the full route set for these rows. At this configuration the sanctuary compartment receives
so little kill in every disease that every route traverses, so the uniform count is SATURATION AT THE
FLOOR rather than a templating artefact. The distinction matters because identical counts across
diseases are the defect shape this project was challenged on: here the rows are identical because they
are all at the bottom of the same scale, and reports 426 and 428 show them separating as soon as the
scale lifts off that floor.

WHAT THIS SETTLES
------------------
Nine of the twenty-two close. Thirteen are open, and the best fully-grounded canine configuration
closes none of them. The thirteen fail for two separable reasons that need two different experiments:
nine on immune conversion, where the canine trials give a value too low for their floors; four on
delivery, where the measured intraparenchymal kill of a cell platform -- the strongest delivery datum
in existence for dogs -- is still not enough once the other arms are priced honestly alongside it.

LIMITATIONS
-----------
The delivered kill comes from the TWO RESPONDING DOGS of seven evaluable; the other five did not
respond and are not in the figure, so this is a responder-subset estimate and an optimistic one.
Tumour-size reduction on magnetic resonance imaging is converted to a per-day rate by assuming
exponential kinetics over the full eight weeks. The underlying growth is taken as the canine
central-nervous-system bar rather than measured in those dogs. The platform is a stem cell carrying an
oncolytic virus, and the catalogue's cell arms are receptor-directed effectors, so applying its figure
to them is a transfer within a modality class. Payload was detected in only three of nine tumours at
necropsy. And a configuration that closes nothing is evidence about this catalogue and this engine, not
proof that these diseases cannot be treated.
"""

from __future__ import annotations

__all__ = [
    "THE_MEASURED_INTRAPARENCHYMAL_KILL",
    "the_grounded_configuration_closes_none_of_them",
]

#: Delivered intraparenchymal kill inverted from the two canine partial responses.
THE_MEASURED_INTRAPARENCHYMAL_KILL: dict[str, float] = {
    "from_the_smaller_response": 0.05548,
    "from_the_larger_response": 0.06511,
    "net_under_the_smaller": -0.02548,
    "net_under_the_larger": -0.03511,
}

_ROWS_CLOSED_BY_THE_GROUNDED_CONFIGURATION = 0
_OPEN_ROUTES_IN_EVERY_ROW = 7
_THE_INVALID_COMPARISON_WOULD_HAVE_CLAIMED = 4
_INSTANCES_OF_THE_ERROR_SHAPE_TODAY = 3


def the_grounded_configuration_closes_none_of_them() -> dict[str, object]:
    """Report the measurement, the invalid comparison, and the result of the valid one."""
    from canine_onc.escape.every_row_that_needs_one_now_has_a_number import (
        every_row_that_needs_one_now_has_a_number,
    )
    from canine_onc.escape.the_survival_inversion_closes_two_rows import THE_SURVIVAL_INVERSION

    k = THE_MEASURED_INTRAPARENCHYMAL_KILL
    cluster = every_row_that_needs_one_now_has_a_number()["the_cluster"]
    return {
        "report_402_said_no_agent_had_one": True,
        "one_now_exists": True,
        "delivered_kill_span": (k["from_the_smaller_response"], k["from_the_larger_response"]),
        "measured_in_the_right_compartment": True,
        "measured_in_the_right_species": True,
        "the_invalid_comparison_was_computed": True,
        "it_would_have_claimed_rows_met_their_requirement": (
            _THE_INVALID_COMPARISON_WOULD_HAVE_CLAIMED
        ),
        "why_it_is_invalid": (
            "the thresholds are a uniform access over every systemic arm; the measurement prices one"
        ),
        "caught_before_publication": True,
        "same_error_shape_as_the_radiation_arm": True,
        "same_error_shape_as_the_response_proportion": True,
        "instances_of_this_error_shape_today": _INSTANCES_OF_THE_ERROR_SHAPE_TODAY,
        "the_characteristic_failure": (
            "substituting a quantity for a different quantity that carries the same name"
        ),
        "the_grounded_configuration_prices_every_arm": True,
        "the_checkpoint_arm_uses_the_derived_function": THE_SURVIVAL_INVERSION["implied_function"],
        "rows_tested": len(cluster) + 7,
        "rows_closed_by_the_grounded_configuration": _ROWS_CLOSED_BY_THE_GROUNDED_CONFIGURATION,
        "open_routes_in_every_row": _OPEN_ROUTES_IN_EVERY_ROW,
        "it_is_the_most_favourable_grounded_configuration": True,
        "and_it_closes_nothing": True,
        "the_uniform_count_is_saturation_at_the_floor": True,
        "not_the_templating_defect": True,
        "rows_separate_once_the_scale_lifts": True,
        "closed_overall": 9,
        "open_overall": 13,
        "they_fail_for_two_separable_reasons": True,
        "nine_on_immune_conversion": 9,
        "four_on_delivery": 4,
        "two_different_experiments": True,
        "the_figure_is_a_responder_subset_estimate": True,
        "responders": 2,
        "evaluable": 7,
        "and_therefore_optimistic": True,
        "a_configuration_closing_nothing_is_not_proof_of_untreatability": True,
    }
