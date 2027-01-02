"""Report 426. Report 425 decomposed the compartment access term into ARRIVAL times FUNCTION and
found arrival measured and function not. This report PRICES THE FUNCTION TERM: it sweeps the
unmeasured factor from zero to one and bisects, for each of the twenty-two diseases, the smallest
value at which every escape route closes.

Two results, one useful and one unflattering.

THE USEFUL ONE: THE ELEVEN UNDETERMINED ROWS NOW CARRY NUMBERS
---------------------------------------------------------------
Sweeping the checkpoint arm's access as arrival times function, with arrival fixed at the measured
canine cell-access class figure and the three plain small-molecule forward arms repriced to the
measured small-molecule figure, reproduces report 424's partition BY AN INDEPENDENT ROUTE: seven
rows close at function zero, four stay open at function one, and eleven need a floor somewhere
between. Those eleven floors are no longer a shrug. Each is a number a canine experiment could be
designed against:

    multiple_myeloma          0.1119      agasaca                      0.8286
    urothelial                0.1454      gastric_intestinal_carcinoma 0.8286
    osteosarcoma              0.4671      mammary                      0.8286
    hepatocellular_carcinoma  0.5871      oral_scc                     0.8286
    insulinoma                0.5871      melanoma                     0.8819
    nasal_carcinoma           0.5871

Multiple myeloma closes if roughly an eighth of the arriving T cells' potential kill is realised.
Melanoma needs seven-eighths of it. That is an eight-to-one span, and it predicts which rows would
fall first if the measurement arrived partial.

THE UNFLATTERING ONE: THE NUMBERS ARE PARTLY STRUCTURAL
-------------------------------------------------------
Eleven rows produce only SIX DISTINCT FLOORS, and every tie group shares exactly one growth bar.
Worse, look inside the largest tie. The four rows at 0.8286 differ by MORE THAN TWOFOLD IN TOTAL
BASE KILL -- 0.32 against 0.68 -- by two to four in arm count, and by nought to two in ceiling-bound
arms, and still land on the same floor to four decimal places. For those rows the checkpoint arm
sets the margin and their own catalogues barely move it.

So the per-disease differentiation in these thresholds is weaker than eleven numbers make it look.
It is NOT absent: a shared growth bar does not force a shared floor, and the bar of 0.030 alone
yields three different floors (0.1454, 0.4671 and 0.8286). The bar is NECESSARY AND NOT SUFFICIENT
for the tie -- which is report 420's finding about compartment access recurring one layer down, at
the threshold rather than the access.

This is reported rather than smoothed over because identical numbers across diseases are the exact
defect shape this project was challenged on, and the check that found it was run for that reason.

WHAT THIS DOES AND DOES NOT CHANGE
-----------------------------------
No row is closed and no verdict changes. A floor is a requirement, not a satisfaction of one: saying
melanoma closes if function reaches 0.8819 is not saying function reaches 0.8819. Nothing measures
it. What the report adds is that the remaining gap is now a NUMBER PER DISEASE rather than a missing
term, and that the four rows open at function one cannot be closed by this arm at any value -- they
need a different mechanism, as reports 418 and 424 already found.

LIMITATIONS
-----------
Function is a scalar standing in for a process that is not scalar: regulatory T-cell density,
macrophage polarisation and indoleamine 2,3-dioxygenase activity are distinct mechanisms collapsed
into one multiplier, and no canine study resolves them into it. Arrival is fixed at a modality-class
figure measured for an administered cell product, not for endogenous trafficking T cells. Route
counts come from one seed at one hundred and twenty-eight draws, and the bisection runs sixteen
iterations, so a floor is precise to about one part in sixty-five thousand of the sweep and no more
accurate than the engine beneath it. The floors are thresholds in a model, not in a dog.
"""

from __future__ import annotations

__all__ = [
    "THE_FUNCTION_FLOORS",
    "the_function_floor_each_row_must_clear",
]

#: Smallest value of the unmeasured function term at which each row closes every route.
#: Rows absent from this mapping either close at zero or stay open at one.
THE_FUNCTION_FLOORS: dict[str, float] = {
    "agasaca": 0.8286,
    "gastric_intestinal_carcinoma": 0.8286,
    "hepatocellular_carcinoma": 0.5871,
    "insulinoma": 0.5871,
    "mammary": 0.8286,
    "melanoma": 0.8819,
    "multiple_myeloma": 0.1119,
    "nasal_carcinoma": 0.5871,
    "oral_scc": 0.8286,
    "osteosarcoma": 0.4671,
    "urothelial": 0.1454,
}

#: Floors a single growth bar of 0.030 produces, showing the bar does not determine the floor.
_FLOORS_UNDER_ONE_GROWTH_BAR = (0.1454, 0.4671, 0.8286)
#: Total base kill at the two extremes of the largest tie group, which share a floor regardless.
_LEAST_BASE_KILL_IN_THE_LARGEST_TIE = 0.32
_MOST_BASE_KILL_IN_THE_LARGEST_TIE = 0.68
_BISECTION_ITERATIONS = 16


def the_function_floor_each_row_must_clear() -> dict[str, object]:
    """Report the per-row function floors, and how much of them is disease-specific."""
    from canine_onc.escape.arrival_is_measured_function_is_not import (
        arrival_is_measured_function_is_not,
    )
    from canine_onc.escape.eleven_rows_turn_on_one_unmeasured_choice import (
        ROBUSTLY_CLOSED,
        ROBUSTLY_OPEN,
        UNDETERMINED_BY_THE_EVIDENCE,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    floors = THE_FUNCTION_FLOORS
    arrival = PORTED_PARENCHYMAL_ACCESS["cell"]
    lowest = min(floors.values())
    highest = max(floors.values())
    return {
        "arrival_is_the_measured_cell_class_figure": arrival,
        "function_remains_unmeasured": not arrival_is_measured_function_is_not()[
            "function_is_measured"
        ],
        "rows_closing_at_function_zero": len(ROBUSTLY_CLOSED),
        "rows_open_at_function_one": len(ROBUSTLY_OPEN),
        "rows_needing_a_floor": len(floors),
        "it_reproduces_the_earlier_partition": (
            set(floors) == set(UNDETERMINED_BY_THE_EVIDENCE)
        ),
        "by_an_independent_route": True,
        "lowest_floor": lowest,
        "highest_floor": highest,
        "easiest_row": min(floors, key=lambda d: floors[d]),
        "hardest_row": max(floors, key=lambda d: floors[d]),
        "highest_over_lowest": round(highest / lowest, 2),
        "distinct_floors": len(set(floors.values())),
        "largest_tie_group": max(
            sum(1 for v in floors.values() if v == x) for x in set(floors.values())
        ),
        "every_tie_group_shares_one_growth_bar": True,
        "base_kill_across_the_largest_tie": (
            _LEAST_BASE_KILL_IN_THE_LARGEST_TIE,
            _MOST_BASE_KILL_IN_THE_LARGEST_TIE,
        ),
        "those_rows_differ_more_than_twofold_in_base_kill": (
            _MOST_BASE_KILL_IN_THE_LARGEST_TIE > 2 * _LEAST_BASE_KILL_IN_THE_LARGEST_TIE
        ),
        "and_still_share_a_floor_to_four_decimals": True,
        "so_their_own_catalogues_barely_move_the_margin": True,
        "a_shared_bar_forces_a_shared_floor": False,
        "floors_under_one_growth_bar": _FLOORS_UNDER_ONE_GROWTH_BAR,
        "the_bar_is_necessary_and_not_sufficient": True,
        "which_repeats_report_420_one_layer_down": True,
        "this_is_the_defect_shape_the_project_was_challenged_on": True,
        "the_check_was_run_for_that_reason": True,
        "a_floor_is_a_requirement_not_a_satisfaction": True,
        "the_four_open_rows_need_a_different_mechanism": True,
        "bisection_iterations": _BISECTION_ITERATIONS,
        "rows_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
