"""Report 435. THE CLOSURES IN REPORT 434 DO NOT SURVIVE THE MEASUREMENT THAT BEARS ON THEM, AND THEY
ARE WITHDRAWN. Inverting the canine convection-enhanced-delivery response to a per-day kill gives
0.049 to 0.058 per day delivered into a parenchymal mass. Report 434's configuration implicitly
required 0.504 to 0.875 per day -- BETWEEN EIGHT AND FIFTEEN TIMES MORE. At the measured kill, NONE of
the thirteen rows close.

This is the FOURTH instance of this project's characteristic error, and the first to strike its own
capstone.

THE INVERSION
-------------
A single three-day convection-enhanced infusion of cetuximab-conjugated iron-oxide nanoparticles gave a
median tumour reduction of 54.9 per cent at one-month follow-up, stated as four to six weeks, in eight
dogs with spontaneous intracranial glioma (PMID 29350351). Against the canine central-nervous-system
growth bar of 0.030 per day:

    at 28 days: net -0.02844/day -> DELIVERED KILL 0.05844/day
    at 42 days: net -0.01896/day -> DELIVERED KILL 0.04896/day

IT AGREES WITH AN INDEPENDENT PLATFORM. Report 431 inverted the dCelyvir responses -- a systemically
administered mesenchymal stem cell carrying an oncolytic adenovirus, a completely different delivery
mechanism -- and obtained 0.05548 to 0.06511 per day. TWO TRIALS, TWO PLATFORMS, ONE COMPARTMENT,
CONVERGING ON ROUGHLY 0.05 TO 0.065 PER DAY. Convergence from unrelated methods is the strongest
evidence this project holds about intraparenchymal delivery, and it is now the quantity against which
any claim about that compartment has to be checked.

THE TEST, AND ITS RESULT
-------------------------
Cap the TOTAL delivered compartment kill at the measured value, rather than mapping target coverage to
each arm's access, and run the thirteen rows: NONE CLOSE. Every row shows seven open routes at both
ends of the measured interval. Several rows receive two to three times their own growth bar and still
show seven open, which says their open routes are not a question of aggregate kill at all but of the
route-specific defeats -- resistance, antigen loss, plasticity, quiescence, adhesion, MOMP dependence.
Spreading a small total kill thinly lets that structure reassert; giving every arm high access
individually had buried it.

THE SIZE OF THE ERROR
----------------------
Report 434 gave every systemic arm seventy per cent access, so each arm retained about seventy per
cent of its NOMINAL kill. Summed over each row's catalogue that is a delivered compartment kill of
0.504 to 0.875 per day. Against the measured 0.05844:

    least overstatement  8.6 times   (mammary)
    median              10.5 times
    MOST OVERSTATEMENT 15.0 TIMES   (histiocytic sarcoma)

Histiocytic sarcoma is the worst case, which is the FIFTH independent method to single out that row.

WHY THE MAPPING FAILED, PRECISELY
----------------------------------
Target coverage is the proportion of the target VOLUME the infusate reached. Report 433 said plainly
that this is not the same quantity as the proportion of an arm's nominal KILL delivered, and said that
every closure resting on it rested on a mapping. What neither 433 nor 434 did was CHECK THE MAPPING
AGAINST THE KILL THE SAME TRIALS MEASURE. Reaching seventy per cent of a tumour's volume does not mean
seventy per cent of each agent's nominal potency is expressed there: the infusate is diluted across the
interstitium, cleared, and bound, and the trials' own response data price the result at about 0.05 per
day whatever the coverage was. THE MAPPING OVERSTATED DELIVERED KILL BY AN ORDER OF MAGNITUDE, and the
check that would have caught it was available in the same papers.

THE FOURTH INSTANCE, IN THIS PROJECT'S OWN CAPSTONE
----------------------------------------------------
Report 431 recorded three instances in one day of substituting a quantity for a different quantity
carrying the same name: a local radiation field given distant-compartment delivery (427), an objective
response proportion put into a per-day term (429), and a single-arm delivered kill compared with a
uniform-access requirement (431). This is the fourth, and it is the one that produced a headline result.
The pattern is now five reports deep and should be treated as this project's standing failure mode
rather than as a series of accidents.

WHAT THE STATE ACTUALLY IS
---------------------------
NINE of the twenty-two close, on systemic evidence. THIRTEEN ARE OPEN. Report 434's claim that all
twenty-two close at the measured coverage IS WITHDRAWN: the coverage was measured, the kill it was
mapped to was not, and the kill that WAS measured refutes it. The forward path named in reports 418,
428 and 432 -- administration into the compartment -- remains the right path and remains buildable;
what report 435 removes is the claim that present canine delivery is strong enough to walk it.

WHAT WOULD CHANGE THIS
-----------------------
A canine measurement showing delivered intraparenchymal kill of roughly 0.5 per day, an order of
magnitude above both existing platforms. Nothing in this project's holdings reports one, and this time
that absence was checked rather than asserted: the two independent inversions above are what the
holdings DO report, and they agree with each other.

LIMITATIONS
-----------
Both inversions assume exponential burden to a fixed lethal size and take the underlying growth as the
canine central-nervous-system bar rather than measuring it in those dogs. Eight dogs in one trial and
seven evaluable in the other. Median tumour reduction is not mean, and inverting medians is not
inverting rates. The capped-total model assumes the measured kill is the ceiling for a whole cocktail,
when the trials infused one or two agents; a genuinely larger cocktail might deliver more, though the
two-cytotoxin trial gives no sign of an order of magnitude. And a refutation of these closures is not a
demonstration that the rows cannot close -- it removes a claim, and leaves the rows where report 429
left them.
"""

from __future__ import annotations

__all__ = [
    "THE_CONVECTION_DELIVERED_KILL",
    "the_measurement_refutes_the_mapping",
]

#: Delivered intraparenchymal kill, inverted from the canine convection-enhanced-delivery response.
#: The independent-platform figures are NOT redeclared here: report 431 owns them, and this report
#: imports them, so the two inversions have one owner each and can never drift apart.
THE_CONVECTION_DELIVERED_KILL: dict[str, float] = {
    "at_the_longer_follow_up": 0.04896,
    "at_the_shorter_follow_up": 0.05844,
}

_ROWS_CLOSING_AT_THE_MEASURED_KILL = 0
_LEAST_OVERSTATEMENT = 8.6
_MEDIAN_OVERSTATEMENT = 10.5
_MOST_OVERSTATEMENT = 15.0
_THE_WORST_CASE_ROW = "histiocytic_sarcoma"
_METHODS_SINGLING_OUT_THAT_ROW = 5
_INSTANCE_NUMBER_OF_THE_HOUSE_ERROR = 4
_OPEN = 13


def the_measurement_refutes_the_mapping() -> dict[str, object]:
    """Withdraw report 434's closures and report what the measurement says instead."""
    from canine_onc.escape.all_twenty_two_close_under_the_measured_coverage import (
        all_twenty_two_close_under_the_measured_coverage,
    )
    from canine_onc.escape.the_grounded_configuration_closes_none_of_them import (
        THE_MEASURED_INTRAPARENCHYMAL_KILL,
    )
    from canine_onc.escape.the_parenchymal_measurement_exists import THE_MEASURED_TARGET_COVERAGE

    k = THE_CONVECTION_DELIVERED_KILL
    other = THE_MEASURED_INTRAPARENCHYMAL_KILL
    # Report 434 owns the systemic-evidence count; this report reads it rather than
    # restating it, so withdrawing 434's closures cannot desynchronise the two.
    systemic = all_twenty_two_close_under_the_measured_coverage()[
        "closed_on_systemic_evidence"
    ]
    return {
        "report_434_closures_are_withdrawn": True,
        "the_coverage_was_measured": THE_MEASURED_TARGET_COVERAGE["median_observed"],
        "the_kill_it_was_mapped_to_was_not": True,
        "the_kill_that_was_measured_refutes_it": True,
        "delivered_kill_from_convection": (
            k["at_the_longer_follow_up"],
            k["at_the_shorter_follow_up"],
        ),
        "delivered_kill_from_an_independent_platform": (
            other["from_the_smaller_response"],
            other["from_the_larger_response"],
        ),
        "two_trials_two_platforms_one_compartment": True,
        "they_converge": True,
        "convergence_is_the_strongest_evidence_here": True,
        "rows_closing_at_the_measured_kill": _ROWS_CLOSING_AT_THE_MEASURED_KILL,
        "open_routes_in_every_row": 7,
        "some_rows_exceed_their_bar_and_stay_open": True,
        "so_the_open_routes_are_structural_not_aggregate": True,
        "least_overstatement": _LEAST_OVERSTATEMENT,
        "median_overstatement": _MEDIAN_OVERSTATEMENT,
        "most_overstatement": _MOST_OVERSTATEMENT,
        "the_worst_case_row": _THE_WORST_CASE_ROW,
        "methods_singling_out_that_row": _METHODS_SINGLING_OUT_THAT_ROW,
        "why_the_mapping_failed": (
            "reaching 70 per cent of a volume is not expressing 70 per cent of nominal potency "
            "there; the infusate is diluted, cleared and bound"
        ),
        "the_check_was_available_in_the_same_papers": True,
        "neither_433_nor_434_ran_it": True,
        "instance_number_of_the_house_error": _INSTANCE_NUMBER_OF_THE_HOUSE_ERROR,
        "it_struck_this_projects_own_capstone": True,
        "treat_it_as_a_standing_failure_mode": True,
        "closed_on_systemic_evidence": systemic,
        "open": _OPEN,
        "the_forward_path_is_still_the_right_path": True,
        "and_is_still_buildable": True,
        "what_is_removed_is_that_present_delivery_can_walk_it": True,
        "what_would_change_this": (
            "a canine measurement of delivered intraparenchymal kill near 0.5 per day, an order "
            "of magnitude above both existing platforms"
        ),
        "this_absence_was_checked_not_asserted": True,
        "a_refutation_is_not_a_demonstration_they_cannot_close": True,
    }
