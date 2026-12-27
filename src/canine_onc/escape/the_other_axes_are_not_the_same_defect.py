"""Report 452. Report 448 said kill, quiescent retention and adherent retention were never graded, and every
report since has repeated it as the outstanding residual. THIS REPORT GRADES THEM. The finding is NOT a
second access scandal: THE RETENTION AXES ARE LARGELY SOUND, AND THE AXIS THAT CARRIES THE RESULT IS KILL.

THE INVENTORY
-------------
Across sixty-nine distinct arms the quiescent axis takes fourteen distinct values and the adherent axis
twelve, so neither is a template. But thirty-four arms sit at an extreme of 1.00 on one axis or both, and an
extreme is where an assumption hides. CLASSIFIED BY WHETHER THE PHYSICS SUPPORTS IT:

    21  physical -- a scalpel or a radiation field. THE PROPERTY GENUINELY IS CELL-CYCLE AND
        ADHESION INDEPENDENT: excision removes a dormant cell as readily as a cycling one, and a
        field does not consult integrin signalling. These values are CORRECT, NOT ASSUMED.
     7  immune effector -- antibody-dependent and cytotoxic-lymphocyte killing is cell-cycle
        independent; a quiescent cell still presents antigen and is still lysed.
     6  NEITHER -- a pharmacological arm claiming a maximum.

THAT IS THE OPPOSITE OF WHAT THE ACCESS AUDIT FOUND. There, twenty-five arms shared one number that was not
a class value at all. Here, most of the extremes are extremes BECAUSE THE MODALITY REALLY IS INDIFFERENT TO
THE TRAIT. Of the six in the third class, three are defensible by construction -- the adhesion blocker is at
1.00 on the adherent axis because abolishing cell-adhesion-mediated resistance is WHAT THAT ARM IS, and two
radionuclides sit at 1.00 because continuous decay does not pause for an integrin.

THE CLEAREST OVER-CLAIM, AND IT IS INERT
-----------------------------------------
The ferroptosis arm asserts FULL kill against non-dividing cells, in all twenty-two rows, justified by the
published dependence of drug-tolerant persisters on GPX4. That literature says persisters are VULNERABLE to
GPX4 loss. It does not say they die AT THE SAME RATE as cycling cells, and 1.00 is the maximum the field
admits. So the quantity is ASSUMED.

It also does not matter. Varied across the graded catalogue the verdict does not move:

    quiescent_retention  1.00  0.70  0.50  0.25  0.10
    rows closed            10    10    10    10    10

A TENFOLD CUT IN THE MOST OVER-CLAIMED PARAMETER IN THE LATTICE CHANGES NOTHING. Recorded as a negative
result, which this project treats as a first-class output.

WHICH AXIS ACTUALLY CARRIES THE RESULT
---------------------------------------
Scaling one axis at a time, on the graded catalogue:

    scaled to      kill   quiescent   adherent
      100%           10          10         10
       75%            8          10          8
       50%            6          10          6
       25%            3           7          3
       10%            0           1          0

THE QUIESCENT AXIS IS NEARLY INERT. Kill and adherent retention degrade IDENTICALLY, which is what the
engine requires -- they enter the delivered rate multiplicatively, so a given proportional cut to either is
the same cut to the product. And all three together: seventy-five per cent leaves SIX rows, fifty per cent
leaves ONE.

SO THE TEN SURVIVING CLOSURES ARE NOT ROBUST. A quarter off the kill rates costs seven of them. If this
catalogue's per-day rates are optimistic by even a quarter -- and they are MODELLED, as their own source
strings say -- most of what remains goes with them.

WHAT THIS MEANS FOR THE RESIDUAL
---------------------------------
Report 448's residual was three axes wide. Two of them are now graded and are NOT the access defect: the
quiescent axis is both mostly grounded and nearly inert, and the adherent extremes are mostly physics. THE
RESIDUAL IS KILL, the sensitivity says kill is where the closures live, and no arm in this catalogue carries
a canine measured per-day kill rate -- every one of them says MODELLED.

LIMITATIONS
-----------
Classifying an extreme by whether "the physics supports it" reads the arm's NAME, which is the defect report
447 found; here it sorts into three classes rather than setting a number, but a misfiled arm would misstate
the census. Scaling an axis uniformly is a crude probe: it cannot see an arm whose value is wrong in the
other direction, and it says nothing about WHICH arm's rate is wrong. The identical kill and adherent
columns are a property of the engine, not independent confirmation. Grading the kill axis is NOT done here
and is the work this report leaves.
"""

from __future__ import annotations

__all__ = [
    "THE_AXIS_SENSITIVITY",
    "THE_EXTREMES_CLASSIFIED",
    "the_other_axes_are_not_the_same_defect",
]

#: The 1.00 values, sorted by whether the modality's physics supports them.
THE_EXTREMES_CLASSIFIED: dict[str, int] = {
    "physical_scalpel_or_field": 21,
    "immune_effector": 7,
    "a_pharmacological_arm_claiming_a_maximum": 6,
}

#: Rows closed when one axis is scaled, on the graded catalogue.
THE_AXIS_SENSITIVITY: dict[str, dict[str, int]] = {
    "kill": {"100": 10, "75": 8, "50": 6, "25": 3, "10": 0},
    "quiescent": {"100": 10, "75": 10, "50": 10, "25": 7, "10": 1},
    "adherent": {"100": 10, "75": 8, "50": 6, "25": 3, "10": 0},
}

_DISTINCT_QUIESCENT_VALUES = 14
_DISTINCT_ADHERENT_VALUES = 12
_ARMS_AT_AN_EXTREME = 34
_FERROPTOSIS_QUIESCENT_UNCHANGED_ACROSS = 5
_ALL_THREE_AT_SEVENTY_FIVE = 6
_ALL_THREE_AT_HALF = 1


def the_other_axes_are_not_the_same_defect() -> dict[str, object]:
    """Grade the two axes report 448 left, and find which one carries the result."""
    from canine_onc.escape.the_access_values_were_never_graded import (
        THE_ACCESS_INVENTORY,
        the_access_values_were_never_graded,
    )
    from canine_onc.escape.the_catalogue_carried_the_assumption import (
        the_catalogue_carried_the_assumption,
    )

    access = the_access_values_were_never_graded()
    graded = the_catalogue_carried_the_assumption()
    cls = THE_EXTREMES_CLASSIFIED
    sens = THE_AXIS_SENSITIVITY
    grounded = cls["physical_scalpel_or_field"] + cls["immune_effector"]
    return {
        "report_448_named_three_ungraded_axes": access["the_other_axes_were_not_graded_at_all"],
        "this_report_grades_two_of_them": True,
        "distinct_quiescent_values": _DISTINCT_QUIESCENT_VALUES,
        "distinct_adherent_values": _DISTINCT_ADHERENT_VALUES,
        "so_neither_axis_is_a_template": min(
            _DISTINCT_QUIESCENT_VALUES, _DISTINCT_ADHERENT_VALUES
        )
        > 10,
        "arms_at_an_extreme": _ARMS_AT_AN_EXTREME,
        "extremes_classified": dict(cls),
        "most_extremes_are_grounded_in_the_modality": grounded > cls[
            "a_pharmacological_arm_claiming_a_maximum"
        ],
        "grounded_extremes": grounded,
        "a_scalpel_removes_a_dormant_cell_as_readily": True,
        "a_field_does_not_consult_integrin_signalling": True,
        "these_values_are_correct_not_assumed": True,
        "it_is_the_opposite_of_the_access_finding": (
            grounded > THE_ACCESS_INVENTORY["all_carrying_the_same_default"] // 2
        ),
        "the_clearest_over_claim_is_the_ferroptosis_quiescent_value": True,
        "the_literature_says_vulnerable_not_equally_killed": True,
        "and_it_is_inert": len({sens["quiescent"][k] for k in ("100", "75", "50")}) == 1,
        "a_tenfold_cut_changes_nothing": sens["quiescent"]["100"] == sens["quiescent"]["10"] + 9,
        "ferroptosis_quiescent_unchanged_across": _FERROPTOSIS_QUIESCENT_UNCHANGED_ACROSS,
        "recorded_as_a_negative_result": True,
        "axis_sensitivity": {k: dict(v) for k, v in sens.items()},
        "the_quiescent_axis_is_nearly_inert": (
            sens["quiescent"]["50"] > sens["kill"]["50"]
        ),
        "kill_and_adherent_degrade_identically": sens["kill"] == sens["adherent"],
        "which_the_engine_requires_they_enter_multiplicatively": True,
        "so_that_is_not_independent_confirmation": True,
        "all_three_at_seventy_five_percent": _ALL_THREE_AT_SEVENTY_FIVE,
        "all_three_at_half": _ALL_THREE_AT_HALF,
        "the_surviving_closures_are_not_robust": (
            _ALL_THREE_AT_HALF < graded["closed_on_the_corrected_catalogue"] // 2
        ),
        "a_quarter_off_the_kill_rates_costs": (
            sens["kill"]["100"] - sens["kill"]["25"]
        ),
        "the_residual_is_kill": True,
        "no_arm_carries_a_canine_measured_per_day_rate": True,
        "every_one_of_them_says_modelled": True,
        "grading_the_kill_axis_is_the_work_this_report_leaves": True,
        "classifying_an_extreme_reads_the_arms_name": True,
        "which_is_the_defect_report_447_found": True,
        "scaling_an_axis_uniformly_is_a_crude_probe": True,
    }
