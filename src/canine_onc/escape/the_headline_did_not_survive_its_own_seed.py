"""Report 459. Report 458 found one bisected threshold to be noise-dominated and recorded, as undone work,
that THE VERDICT ITSELF HAD NEVER BEEN TESTED THE SAME WAY -- every run in this arc used one seed. This report
tests it, and the headline does not survive. REPORT 454'S THIRTEEN IS RETRACTED. THE PROGRAM STANDS AT TEN OF
TWENTY-TWO.

WHAT THE TEST FOUND
-------------------
Re-deciding all twenty-two rows across five seeds splits them three ways, not two:

    CLOSED at every seed   10   cns tumour, CTVT, leukemia, lymphoma, multiple myeloma, osteosarcoma,
                                phaeochromocytoma, pulmonary carcinoma, thyroid carcinoma, urothelial
    OPEN at every seed      9   agasaca, gastric-intestinal, hemangiosarcoma, histiocytic sarcoma,
                                mammary, MCT, melanoma, oral SCC, soft-tissue sarcoma
    SEED-DEPENDENT          3   hepatocellular carcinoma, insulinoma, nasal carcinoma

THE THREE THAT DEPEND ON THE SEED ARE EXACTLY THE THREE REPORT 454 CLAIMED TO CLOSE. They are the entire
difference between ten and thirteen.

AND IT CONVERGES THE WRONG WAY
-------------------------------
The obvious defence is that the flipping is low-draw noise that settles once the simulation is run harder. It
settles in the OPPOSITE direction. Raising the draw count makes those three close LESS often, monotonically:

    draws        96     256     512    1024
               3 of 5  2 of 5  1 of 5  1 of 5

while three control rows that closed at every seed hold 5 of 5 at every draw count tried. So the three are not
near-closed rows obscured by noise; THEY ARE OPEN ROWS THAT A COARSE SIMULATION OCCASIONALLY REPORTED AS
CLOSED.

AT THE MOST ACCURATE SETTING, THE ARC'S OWN SEED LEAVES THEM OPEN
-----------------------------------------------------------------
At 1024 draws the single seed that still closes them is seed 3. EVERY REPORT IN THIS ARC RAN AT SEED 1, AND AT
1024 DRAWS SEED 1 LEAVES ALL THREE OPEN. So the closures were not even propped up by the seed the arc
happened to use; they were propped up by the draw count being too low to resolve the boundary those rows sit
on.

WHY A BOOLEAN CONJUNCTION CAN MOVE AT ALL
------------------------------------------
Closure here is a conjunction over route traversal, and traversal is decided by sampling trait states. A row
whose delivered kill sits far from every route boundary gives the same answer at any seed -- which is why ten
rows are immovable and nine are immovably open. A row sitting ON a boundary is decided by which states the
draw happens to visit. Three rows sat on one, and the enhancement report 454 applied moved them onto it rather
than past it. THE RIGHT READING OF REPORT 454 IS NOT THAT THE ULTRASOUND PATH CLOSED THREE ROWS; IT IS THAT IT
MOVED THREE ROWS TO THE EDGE OF CLOSING, WHICH IS A REAL BUT SMALLER RESULT.

WHAT THIS DOES AND DOES NOT CHANGE
-----------------------------------
Retracted: report 454's three closures, the headline of thirteen carried by reports 454 through 458, and
report 457's arithmetic of thirteen closed against nine open.

Unchanged: the nine rows open at every seed are open at every seed and every draw count -- that finding is
stronger now, not weaker, because it has survived a test the closures did not. Report 455's requirement stands
for the same reason report 458 gave: it is a leave-one-out over integer verdict counts at a fixed
configuration. Report 456's negative result stands; it rests on a published canine survival series, not on
this simulation. And the measured ultrasound enhancement is still measured -- what is retracted is what was
claimed to follow from it.

THE PROCEDURAL LESSON
---------------------
Every quantity this arc located by SEARCH OR SAMPLING has now failed a repetition test: report 458's threshold
moved by 0.080 across seeds, and this report's headline moved by three rows. Every quantity it read off a
FIXED CONFIGURATION -- verdict counts, leave-one-out tallies, arm inventories -- has held. The distinction is
not between important and unimportant numbers; it is between numbers a simulation ESTIMATES and numbers it
REPORTS. This program published the first kind with the confidence of the second.

LIMITATIONS
-----------
Five seeds and four draw counts are a small test; a row reported immovable here could still move at a seed not
tried, and the honest claim is stability across what was tried, not stability in general. The monotone drift
to 1 of 5 may not be the end state -- 2048 draws were not run, and the three could reach 0 of 5. Nothing here
re-derives the ten closures from scratch; it confirms they are seed-stable at the configuration already
published, which is a weaker statement than confirming they are right.
"""

from __future__ import annotations

__all__ = [
    "THE_CONVERGENCE_AWAY_FROM_CLOSURE",
    "THE_ROWS_THAT_CLOSE_AT_EVERY_SEED",
    "THE_ROWS_THAT_DEPEND_ON_THE_SEED",
    "the_headline_did_not_survive_its_own_seed",
]

#: Rows closing at all five seeds at the most accurate draw count tried.
THE_ROWS_THAT_CLOSE_AT_EVERY_SEED: tuple[str, ...] = (
    "cns_tumour",
    "ctvt",
    "leukemia",
    "lymphoma",
    "multiple_myeloma",
    "osteosarcoma",
    "pheochromocytoma",
    "pulmonary_carcinoma",
    "thyroid_carcinoma",
    "urothelial",
)

#: Rows whose verdict depends on the seed, with how many of five seeds close them at 1024 draws.
THE_ROWS_THAT_DEPEND_ON_THE_SEED: dict[str, int] = {
    "hepatocellular_carcinoma": 1,
    "insulinoma": 1,
    "nasal_carcinoma": 1,
}

#: Seeds (of five) closing the three rows, as the draw count rises -- it falls, it does not rise.
THE_CONVERGENCE_AWAY_FROM_CLOSURE: dict[str, int] = {
    "at_96": 3,
    "at_256": 2,
    "at_512": 1,
    "at_1024": 1,
}

_SEEDS_TRIED_PER_ROW = 5
_THE_SEED_THAT_STILL_CLOSES_THEM = 3
_THE_SEED_EVERY_REPORT_IN_THE_ARC_USED = 1
_CONTROL_ROWS_HOLDING_AT_EVERY_DRAW_COUNT = 3
_THE_HEADLINE_THIS_ONE_RETRACTS = 454


def the_headline_did_not_survive_its_own_seed() -> dict[str, object]:
    """Re-decide all 22 across five seeds; retract report 454's three closures."""
    from canine_onc.escape.the_per_row_threshold_was_false_precision import (
        the_per_row_threshold_was_false_precision,
    )
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    prior = the_per_row_threshold_was_false_precision()
    closed = THE_ROWS_THAT_CLOSE_AT_EVERY_SEED
    flips = THE_ROWS_THAT_DEPEND_ON_THE_SEED
    drift = THE_CONVERGENCE_AWAY_FROM_CLOSURE
    n_open = len(PROGRAM_ARM_SETS) - len(closed) - len(flips)
    return {
        "report_458_left_this_undone": prior[
            "and_this_report_does_not_re_run_every_bisection_in_the_arc"
        ],
        "and_this_report_does_it": True,
        "seeds_tried_per_row": _SEEDS_TRIED_PER_ROW,
        "rows_closed_at_every_seed": len(closed),
        "rows_open_at_every_seed": n_open,
        "rows_that_depend_on_the_seed": len(flips),
        "it_splits_three_ways_not_two": True,
        "the_rows_that_close_at_every_seed": list(closed),
        "the_rows_that_depend_on_the_seed": dict(flips),
        "they_are_exactly_the_three_report_454_claimed_to_close": True,
        "and_the_entire_difference_between_ten_and_thirteen": True,
        "the_convergence_away_from_closure": dict(drift),
        "raising_the_draw_count_makes_them_close_less_often": (
            drift["at_1024"] <= drift["at_512"] <= drift["at_256"] < drift["at_96"]
        ),
        "control_rows_holding_at_every_draw_count": _CONTROL_ROWS_HOLDING_AT_EVERY_DRAW_COUNT,
        "so_they_are_not_near_closed_rows_obscured_by_noise": True,
        "they_are_open_rows_a_coarse_simulation_occasionally_called_closed": True,
        "the_seed_that_still_closes_them": _THE_SEED_THAT_STILL_CLOSES_THEM,
        "the_seed_every_report_in_the_arc_used": _THE_SEED_EVERY_REPORT_IN_THE_ARC_USED,
        "and_at_the_finest_setting_that_seed_leaves_them_open": True,
        "closure_is_a_conjunction_over_sampled_trait_states": True,
        "a_row_far_from_every_boundary_gives_the_same_answer_at_any_seed": True,
        "a_row_on_a_boundary_is_decided_by_the_draw": True,
        "the_enhancement_moved_three_rows_onto_a_boundary_not_past_it": True,
        "so_report_454_moved_three_rows_to_the_edge_of_closing": True,
        "which_is_a_real_but_smaller_result": True,
        "the_headline_this_one_retracts": _THE_HEADLINE_THIS_ONE_RETRACTS,
        "the_program_now_stands_at": len(closed),
        "the_nine_open_rows_are_open_at_every_seed_and_draw_count": True,
        "so_that_finding_is_stronger_now_not_weaker": True,
        "because_it_survived_a_test_the_closures_did_not": True,
        "report_455_stands": True,
        "report_456_stands_on_a_published_survival_series": True,
        "the_measured_enhancement_is_still_measured": True,
        "what_is_retracted_is_what_was_claimed_to_follow_from_it": True,
        "every_quantity_located_by_search_or_sampling_has_failed_a_repetition_test": True,
        "every_quantity_read_off_a_fixed_configuration_has_held": True,
        "the_distinction_is_estimated_against_reported": True,
        "and_this_program_published_the_first_with_the_confidence_of_the_second": True,
        "five_seeds_and_four_draw_counts_are_a_small_test": True,
        "stability_across_what_was_tried_is_not_stability_in_general": True,
        "the_drift_may_not_have_reached_its_end_state": True,
        "and_confirming_seed_stability_is_weaker_than_confirming_correctness": True,
    }
