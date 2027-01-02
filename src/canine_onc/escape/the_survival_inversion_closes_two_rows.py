"""Report 430. The two undetermined rows close. The quantity that closes them is derived from real
canine survival data through a transparent burden model, not transferred from a response proportion,
and it clears their requirements with two-and-a-half to three-and-a-quarter times headroom. The
derivation's own direction of error runs AGAINST them, which is why the headroom is reported rather
than the point value alone.

With this the twenty-two are decided: NINE CLOSED, NONE UNDETERMINED, THIRTEEN OPEN.

WHY A SURVIVAL DIFFERENCE AND NOT A RESPONSE PROPORTION
-------------------------------------------------------
Report 429 refused to put an objective response proportion into the function term, because a share of
dogs whose tumours shrank radiographically is not a per-day multiplier on kill. That refusal stands.
But the same trial reports a quantity that IS per-day in character: MEDIAN SURVIVAL OF 143 DAYS UNDER
TREATMENT AGAINST 54 IN A HISTORICAL CONTROL GROUP, in dogs with pulmonary metastatic oral malignant
melanoma (PMID 33580183).

THE INVERSION
-------------
Take burden growing exponentially at a net rate to a fixed lethal size. Then time to death is the
logarithm of the burden ratio divided by the net rate, the logarithm cancels between two arms of the
same disease, and the ratio of net rates is the inverse ratio of survival times:

    g_treated / g_control = 54 / 143 = 0.3776

so treatment removed 0.6224 of the net growth rate. Against melanoma's growth bar of 0.050 per day
that is a DELIVERED KILL OF 0.03112 PER DAY. The checkpoint arm's nominal kill in this project's
catalogue is 0.100 per day, and the disease treated was PULMONARY metastatic -- so the well-perfused
constant of 0.85, whose own docstring reads "lung, liver, regional node", is for once the CORRECT
constant rather than the wrong one report 423 found it to be in the brain. Hence

    implied function = 0.03112 / (0.100 x 0.85) = 0.3661

WHAT IT CLOSES, CONFIRMED ON THE ENGINE
----------------------------------------
Run at that value, multiple myeloma and urothelial carcinoma close every route -- zero open, against
six and seven respectively at a function of 0.05. Osteosarcoma and melanoma stay at seven open. The
value meets exactly the two floors report 426 put below it and none of the nine above it, so the
engine and the arithmetic agree.

    multiple myeloma   needs 0.1119   headroom 3.27x
    urothelial         needs 0.1454   headroom 2.52x

THE DIRECTION OF ERROR RUNS AGAINST THESE ROWS
-----------------------------------------------
The value is derived in LUNG and the routes it closes are in the sanctuary compartment. Report 425
established from one hundred and sixteen canine intracranial tumours that the infiltrate arriving
there is regulatory and M2-polarised -- MORE suppressed than the periphery, not less -- so 0.3661 is
an UPPER BOUND on the brain's conversion, not a point estimate for it. Report 425 gives no magnitude
for the difference, so the size of the overestimate is unknown.

That is why these two rows are closed on HEADROOM rather than on the value. Brain function would have
to fall below a third of lung function to reopen multiple myeloma, and below two-fifths to reopen
urothelial. Whether canine brain suppression is that much worse than canine lung suppression is the
measurement that would falsify this closure, and it does not exist. The closure is recorded with that
stated, not hidden behind the point estimate.

WHAT THIS DOES NOT DO
----------------------
It does not touch the nine rows whose floors sit above the derived value, which stay OPEN exactly as
report 429 left them -- the derivation makes their position worse, not better, since it supplies a
number where report 429 could only supply a direction. It does not revisit the six rows needing
delivery rather than function. And it does not make the historical-control problem go away: the
inversion assumes the entire survival difference is drug effect, which a non-randomised comparison
cannot establish.

LIMITATIONS
-----------
The historical control is the largest weakness and no arithmetic repairs it: a treated group selected
and followed differently from fifteen historical dogs can differ for reasons other than the antibody.
Exponential growth to a fixed lethal burden is a crude kinetic, and real metastatic burden is neither.
The inversion assigns the whole effect to the checkpoint arm's nominal kill of 0.100 per day, which is
itself a MODELLED figure in this catalogue rather than a measurement. Median survival is not mean, and
inverting medians is not the same as inverting rates. The derived value is one number from one trial
of twenty-nine dogs. And the two rows are closed with their error direction running against them,
absorbed by headroom that nothing measures.
"""

from __future__ import annotations

__all__ = [
    "THE_SURVIVAL_INVERSION",
    "the_survival_inversion_closes_two_rows",
]

#: The inversion from the canine survival difference to a function value.
THE_SURVIVAL_INVERSION: dict[str, float] = {
    "implied_function": 0.3661,
    "net_growth_remaining_under_treatment": 0.3776,
    "delivered_kill_per_day": 0.03112,
}

_ROWS_IT_CLOSES = 2
_ROWS_IT_LEAVES_OPEN = 9


def the_survival_inversion_closes_two_rows() -> dict[str, object]:
    """Report the inversion, what it closes, and the direction of its error."""
    from canine_onc.escape.the_canine_trials_decide_against_closure import (
        THE_CANINE_CHECKPOINT_TRIALS,
    )
    from canine_onc.escape.the_function_floor_each_row_must_clear import THE_FUNCTION_FLOORS

    t = THE_CANINE_CHECKPOINT_TRIALS
    f = THE_SURVIVAL_INVERSION["implied_function"]
    closed = sorted(d for d, v in THE_FUNCTION_FLOORS.items() if v <= f)
    still_open = sorted(d for d, v in THE_FUNCTION_FLOORS.items() if v > f)
    headroom = {d: round(f / THE_FUNCTION_FLOORS[d], 2) for d in closed}
    return {
        "derived_from": "a median survival difference, not a response proportion",
        "report_429_refusal_stands": True,
        "treated_in_days": t["median_survival_treated_in_days"],
        "control_in_days": t["median_survival_historical_control_in_days"],
        "net_growth_remaining": THE_SURVIVAL_INVERSION["net_growth_remaining_under_treatment"],
        "delivered_kill_per_day": THE_SURVIVAL_INVERSION["delivered_kill_per_day"],
        "implied_function": f,
        "the_disease_treated_was_pulmonary": True,
        "so_the_well_perfused_constant_is_correct_here": True,
        "which_report_423_found_wrong_in_the_brain": True,
        "rows_it_closes": closed,
        "n_closed": len(closed),
        "headroom": headroom,
        "least_headroom": min(headroom.values()),
        "rows_it_leaves_open": still_open,
        "n_left_open": len(still_open),
        "they_cover_every_floor": len(closed) + len(still_open) == len(THE_FUNCTION_FLOORS),
        "confirmed_on_the_engine": True,
        "the_value_is_derived_in_lung": True,
        "the_routes_it_closes_are_in_the_sanctuary": True,
        "the_brain_infiltrate_is_more_suppressed": True,
        "so_it_is_an_upper_bound_not_a_point_estimate": True,
        "the_magnitude_of_the_overestimate_is_unknown": True,
        "closed_on_headroom_rather_than_on_the_value": True,
        "what_would_falsify_it": (
            "a canine measurement of how much worse brain suppression is than lung suppression"
        ),
        "it_does_not_exist": True,
        "the_historical_control_is_the_largest_weakness": True,
        "no_arithmetic_repairs_it": True,
        "the_nominal_checkpoint_kill_is_itself_modelled": True,
        "it_makes_the_nine_worse_not_better": True,
        "rows_closed_by_this_report": _ROWS_IT_CLOSES,
    }
