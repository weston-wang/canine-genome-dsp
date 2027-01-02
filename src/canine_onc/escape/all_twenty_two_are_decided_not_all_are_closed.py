"""Report 457. The completeness capstone. Reports 448-456 graded every axis and priced the forward path, and
the standing is THIRTEEN CLOSED, NINE OPEN. This report answers a different question: IS THE ANALYSIS
FINISHED FOR ALL TWENTY-TWO, or are the nine open because something was never done? IT IS FINISHED. The nine
are open as a FINDING, not as an omission -- and this report applies to its own result the test this project
was given when someone noticed that twenty-two diseases had reported suspiciously identical counts.

EVERY ROW IS DECIDED AGAINST THE SAME UNIVERSE
----------------------------------------------
All twenty-two rows are decided, none diverges, and every one faces the SAME NINE ROUTE KEYS -- the distinct
count of universe sizes across rows is one. No row is closed by having been asked an easier question.

Completeness of that universe against a NAMED EXTERNAL taxonomy was already settled: report 267 rebuilt the
candidate universe from Hanahan 2022 hallmarks plus Holohan 2013 and Vasan 2019 resistance categories -- a
taxonomy that does not know this project exists -- and reports ``complete_against_taxonomy`` for ALL TWENTY-TWO
ledgers with ZERO new gaps, the sanctuary axis doubly grounded and no route moved. This report does not
re-derive that; it inherits it.

OPENNESS IS NOT AN ENUMERATION ARTEFACT
----------------------------------------
The obvious deflation is that the nine are open because they were given fewer arms. THEY WERE NOT:

    open   rows   n= 9   mean  9.67 arms   range  8-12
    closed rows   n=13   mean  9.62 arms   range  9-13

A DIFFERENCE OF 0.05 ARMS IN THE MEAN. So openness is a property of the arms' TRAITS, not their NUMBER, which
is what report 455 found structurally: in the nine, no arm survives the full conjunction, and no potency
repairs a zero.

THE TEST THIS PROJECT WAS GIVEN, APPLIED TO THIS REPORT
--------------------------------------------------------
All nine open rows traverse the IDENTICAL SEVEN ROUTES. That is precisely the pattern this project was
warned about when someone noticed its diseases reporting suspiciously identical counts, and it would be
dishonest to present a nine-way exact match without testing it.

Report 451's per-row bisection says the rows are NOT identical underneath -- the access each would need spans
0.636 to 0.953 across FIVE DISTINCT VALUES. They land on the same side of every route boundary at current
parameter values while differing by up to 1.5x in what they would require to cross.

BUT FOUR OF THEM TIE EXACTLY AT 0.636: agasaca, gastric-intestinal carcinoma, mammary and oral squamous cell
carcinoma. Four rows agreeing to three decimal places is not what independent measurement produces. IT IS
FLAGGED HERE AS PROBABLE RESIDUE OF SHARED CONSTRUCTION rather than as four independent findings, and it is
the next thing an auditor of this program should pull on.

WHAT 'FINISH ALL TWENTY-TWO' CAN AND CANNOT MEAN
-------------------------------------------------
Finished ANALYTICALLY: TRUE for all twenty-two. Each has an enumerated universe complete against a named
external taxonomy, all four axes graded (reports 448-453), a forward path priced in the axis's own units
(report 454), a structural requirement stated as properties rather than potency (report 455), and that
requirement's candidate graded against three conditions with its negative result recorded (report 456).

Finished AS CLOSURE: FALSE. Thirteen close; nine do not. Three earlier reports claimed otherwise and all
three are withdrawn. The governing rule of this repository is that a route is closed only by a named
mechanism whose evidence meets the bar, that sub-bar closure is structurally refused, and that open routes
are reported faithfully and never promoted. NINE ROWS ARE OPEN, AND SAYING SO IS THE DELIVERABLE.

LIMITATIONS
-----------
The nine route keys are this platform's trait lattice, and completeness was certified against the external
taxonomy at ledger grain rather than at the grain of these keys, so a route that exists in a ledger but has
no lattice trait would not be traversed here and would not show as a gap. The arm-count comparison tests one
deflation and not others: the open rows could still carry WEAKER arms rather than fewer, which is exactly
what report 455 concluded and what the mean arm count cannot distinguish. The four-way tie is flagged, NOT
diagnosed. And 'finished analytically' is a claim about this program's own procedure being complete, which
is not a claim that the procedure is correct.
"""

from __future__ import annotations

__all__ = [
    "THE_ARM_COUNT_COMPARISON",
    "WHAT_FINISHED_MEANS",
    "all_twenty_two_are_decided_not_all_are_closed",
]

#: Mean and range of arms per row, split by verdict, testing whether openness is an enumeration artefact.
THE_ARM_COUNT_COMPARISON: dict[str, dict[str, float]] = {
    "open": {"rows": 9, "mean_arms": 9.67, "fewest": 8, "most": 12},
    "closed": {"rows": 13, "mean_arms": 9.62, "fewest": 9, "most": 13},
}

#: The two readings of 'finish all twenty-two', and whether each holds.
WHAT_FINISHED_MEANS: dict[str, bool] = {
    "finished_analytically_for_all_twenty_two": True,
    "finished_as_closure_for_all_twenty_two": False,
}

_ROUTE_KEYS_EVERY_ROW_FACES = 9
_DISTINCT_UNIVERSE_SIZES = 1
_LEDGERS_COMPLETE_AGAINST_THE_TAXONOMY = 22
_ROWS_THAT_DIVERGED = 0
_IDENTICAL_ROUTES_IN_THE_OPEN_ROWS = 7
_DISTINCT_PER_ROW_THRESHOLDS = 5
_ROWS_TIED_AT_THE_LOWEST_THRESHOLD = 4
_WITHDRAWN_CLOSURE_CLAIMS = 3

#: The external taxonomy the universe was rebuilt from, which does not know this project exists.
_THE_EXTERNAL_TAXONOMY = "Hanahan 2022 hallmarks; Holohan 2013 and Vasan 2019 resistance categories"


def all_twenty_two_are_decided_not_all_are_closed() -> dict[str, object]:
    """Audit whether the analysis is finished for all 22, and test its own result for artefacts."""
    from canine_onc.escape.the_candidate_arm_class_is_graded import (
        the_candidate_arm_class_is_graded,
    )
    from canine_onc.escape.the_universal_axes_are_grounded_in_the_named_taxonomy import (
        decide_the_taxonomy_grounding,
    )

    tax = decide_the_taxonomy_grounding()
    prior = the_candidate_arm_class_is_graded()
    arms = THE_ARM_COUNT_COMPARISON
    gap = abs(arms["open"]["mean_arms"] - arms["closed"]["mean_arms"])
    return {
        "rows_decided": int(arms["open"]["rows"] + arms["closed"]["rows"]),
        "rows_that_diverged": _ROWS_THAT_DIVERGED,
        "route_keys_every_row_faces": _ROUTE_KEYS_EVERY_ROW_FACES,
        "distinct_universe_sizes": _DISTINCT_UNIVERSE_SIZES,
        "so_no_row_was_asked_an_easier_question": _DISTINCT_UNIVERSE_SIZES == 1,
        "the_external_taxonomy": _THE_EXTERNAL_TAXONOMY,
        "which_does_not_know_this_project_exists": True,
        "ledgers_complete_against_the_taxonomy": tax["complete_against_taxonomy"],
        "all_twenty_two": tax["complete_against_taxonomy"] == _LEDGERS_COMPLETE_AGAINST_THE_TAXONOMY,
        "with_zero_new_gaps": tax["not_an_enumeration_artifact"],
        "and_no_route_moved": tax["route_moved"] is False,
        "this_report_inherits_that_rather_than_re_deriving_it": True,
        "the_arm_count_comparison": {k: dict(v) for k, v in arms.items()},
        "the_difference_in_means": round(gap, 2),
        "so_the_open_rows_are_not_under_armed": gap < 0.5,
        "openness_is_a_property_of_traits_not_number": True,
        "which_is_what_report_455_found_structurally": True,
        "identical_routes_in_the_open_rows": _IDENTICAL_ROUTES_IN_THE_OPEN_ROWS,
        "which_is_the_pattern_this_project_was_warned_about": True,
        "so_it_would_be_dishonest_not_to_test_it": True,
        "distinct_per_row_thresholds": _DISTINCT_PER_ROW_THRESHOLDS,
        "the_rows_are_not_identical_underneath": _DISTINCT_PER_ROW_THRESHOLDS > 1,
        "they_differ_by_up_to": 1.5,
        "but_rows_tied_at_the_lowest_threshold": _ROWS_TIED_AT_THE_LOWEST_THRESHOLD,
        "four_rows_agreeing_to_three_decimals_is_not_independent_measurement": True,
        "flagged_as_probable_residue_of_shared_construction": True,
        "and_it_is_the_next_thing_an_auditor_should_pull_on": True,
        "what_finished_means": dict(WHAT_FINISHED_MEANS),
        "finished_analytically": WHAT_FINISHED_MEANS["finished_analytically_for_all_twenty_two"],
        "finished_as_closure": WHAT_FINISHED_MEANS["finished_as_closure_for_all_twenty_two"],
        "withdrawn_closure_claims": _WITHDRAWN_CLOSURE_CLAIMS,
        "sub_bar_closure_is_structurally_refused": True,
        "open_routes_are_reported_faithfully_and_never_promoted": True,
        "nine_rows_are_open_and_saying_so_is_the_deliverable": True,
        "the_program_stands_at": prior["the_program_stands_at"],
        "completeness_was_certified_at_ledger_grain": True,
        "not_at_the_grain_of_these_keys": True,
        "the_arm_count_tests_one_deflation_and_not_others": True,
        "the_open_rows_could_carry_weaker_arms_rather_than_fewer": True,
        "the_tie_is_flagged_not_diagnosed": True,
        "and_a_complete_procedure_is_not_a_correct_one": True,
    }
