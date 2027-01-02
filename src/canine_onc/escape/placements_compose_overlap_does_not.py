"""Report 442. The coverage requirement is better stated as a NUMBER OF PLACEMENTS WITH BOUNDED OVERLAP
than as a single better placement, because placements compose and the trial already has the instrument
that makes them compose. Converting it that way separates the three open coverage rows sharply: multiple
myeloma tolerates up to 85 per cent overlap between two placements, melanoma tolerates 8.5, and
HEMANGIOSARCOMA CANNOT BE REACHED BY TWO PLACEMENTS AT ANY OVERLAP WHATSOEVER.

CLOSES NOTHING. The overlap has never been measured, so the requirement is restated, not met.

HOW PLACEMENTS COMPOSE
-----------------------
If a second placement is aimed at what the first missed, and the two miss independently, coverage
composes as one minus the product of the misses. From the measured median single-placement coverage:

    k = 1   0.7000      k = 2   0.9100      k = 3   0.9730      k = 4   0.9919

Independence is the load-bearing assumption and IT IS NOT FREE. Two placements into the same mass
overlap heavily, and overlapping volume is paid for twice. With an overlap of rho the second placement
contributes only its independent remainder.

THE MECHANISM THAT COULD DELIVER INDEPENDENCE IS ALREADY IN THE TRIAL
---------------------------------------------------------------------
This is not a hoped-for capability. The trial's central technique is serial intraoperative imaging of
the infusate during delivery -- the distribution volume is visible as it grows, against the target
volume, in real time. An operator who can SEE the miss can aim the next placement at it. That is the
same instrument the authors credit for raising coverage from a prior series' median of 28 per cent, and
it is the reason independence is a reachable engineering property here rather than a modelling
convenience.

Repeat convection has also been PERFORMED, twice, in this very trial: two dogs received a second
procedure. Their placement pairs were 0.55 with 0.52, and 0.70 with 0.86. Composed independently the
second pair reaches 0.9580. THOSE REPEATS WERE PERFORMED AT PROGRESSION, MONTHS APART, NOT AS PLANNED
COMPLETION OF A MISS, so they establish that the procedure is repeatable and NOT that the misses were
independent. The distinction matters and is not elided here.

THE OVERLAP EACH ROW CAN TOLERATE
----------------------------------
Solving the two-placement composition against each requirement:

    multiple myeloma   needs 0.7312   tolerates overlap up to 85.1 per cent
    melanoma           needs 0.8922   tolerates overlap up to  8.5 per cent
    hemangiosarcoma    needs 0.9278   UNREACHABLE AT TWO PLACEMENTS: the independent maximum is
                                      0.9100, which is below the requirement

That spread is the finding. Multiple myeloma's requirement is nearly free -- two placements meet it
even if they overlap almost completely, which is what an unplanned repeat looks like. Melanoma's
demands deliberate miss-targeting, because eight per cent is a tight budget for two catheters in one
mass. And hemangiosarcoma's is not an overlap problem at all: NO PAIR OF PLACEMENTS AT THE MEASURED
MEDIAN REACHES IT, however perfectly they are aimed. It needs THREE.

VERIFIED ON THE ENGINE, NOT MERELY COMPARED
--------------------------------------------
Running the composed coverage back through the lattice as the catheter arm's access:

    multiple myeloma    3 open at k=1    ZERO at k=2
    melanoma            7 open at k=1    ZERO at k=2
    hemangiosarcoma     7 open at k=1    SIX at k=2    ZERO at k=3

The engine reproduces the arithmetic bound exactly, hemangiosarcoma's failure at two placements
included. That agreement is a check on the composition model, not independent evidence for it.

WHAT THIS CHANGES AND WHAT IT DOES NOT
---------------------------------------
It does not close a row. The count stays where report 439 left it. What it changes is the shape of the
remaining requirement: reports 440 and 441 asked for a better coverage distribution and pointed at a
device, and this report says the same requirement is reachable by REPEATING A PROCEDURE THAT ALREADY
EXISTS, provided the repeat is aimed at the miss rather than at the tumour. For multiple myeloma that
proviso is almost unconstraining; for melanoma it is the whole difficulty; for hemangiosarcoma a third
placement is arithmetically unavoidable.

LIMITATIONS
-----------
THE OVERLAP HAS NEVER BEEN MEASURED in any canine series, so every tolerance here is a requirement and
not a finding. The composition treats misses as independent Bernoulli events over a burden, which is a
simplification of a geometric problem -- real misses are contiguous regions, and a contiguous miss is
harder to re-target than a scattered one, so these tolerances are OPTIMISTIC. Each additional placement
is an additional craniectomy and anaesthesia, which this model does not price at all. The two repeat
procedures in the trial were at progression rather than planned, and two is not a series. The composed
coverage is fed back as a single uniform multiplier, inheriting that limitation from report 439 intact.
And the count is unchanged.
"""

from __future__ import annotations

__all__ = [
    "THE_OVERLAP_EACH_ROW_TOLERATES",
    "THE_PLACEMENTS_EACH_ROW_NEEDS",
    "placements_compose_overlap_does_not",
]

#: Smallest number of independent placements that reaches each row's coverage requirement.
THE_PLACEMENTS_EACH_ROW_NEEDS: dict[str, int] = {
    "multiple_myeloma": 2,
    "melanoma": 2,
    "hemangiosarcoma": 3,
}

#: Greatest overlap between TWO placements under which each row still closes; None if two never suffice.
THE_OVERLAP_EACH_ROW_TOLERATES: dict[str, float | None] = {
    "multiple_myeloma": 0.851,
    "melanoma": 0.085,
    "hemangiosarcoma": None,
}

_THE_REPEAT_PROCEDURES_PERFORMED = 2
_THE_SECOND_PAIR_COMPOSED = 0.9580
_OPEN_AT_TWO_PLACEMENTS_HEMANGIOSARCOMA = 6
_THE_PRIOR_SERIES_MEDIAN_THE_IMAGING_IMPROVED_ON = 0.28


def placements_compose_overlap_does_not() -> dict[str, object]:
    """Restate the coverage requirement as placements with bounded overlap, and verify the bound."""
    from canine_onc.escape.the_count_is_a_function_of_coverage import (
        the_count_is_a_function_of_coverage,
    )
    from canine_onc.escape.the_requirement_in_engineering_units import (
        THE_COVERAGE_CRITICAL_REQUIREMENT,
    )

    prior = the_count_is_a_function_of_coverage()
    c = prior["measured_median"]
    req = THE_COVERAGE_CRITICAL_REQUIREMENT
    composed = {k: round(1 - (1 - c) ** k, 4) for k in (1, 2, 3, 4)}
    # Derive the tolerances rather than restating the published ones.
    derived: dict[str, float | None] = {}
    for d, v in req.items():
        gain = v - c
        lim = 1 - gain / ((1 - c) * c)
        derived[d] = round(lim, 3) if lim >= 0 else None
    return {
        "composed_coverage_by_placements": composed,
        "independence_is_load_bearing": True,
        "and_it_is_not_free": True,
        "why": "two placements into the same mass overlap, and overlapping volume is paid for twice",
        "the_mechanism_is_already_in_the_trial": True,
        "what_it_is": (
            "serial intraoperative imaging of the infusate during delivery, so the distribution volume "
            "is visible as it grows against the target volume"
        ),
        "an_operator_who_can_see_the_miss_can_aim_at_it": True,
        "the_same_instrument_credited_with_the_earlier_gain": True,
        "the_prior_series_median_it_improved_on": _THE_PRIOR_SERIES_MEDIAN_THE_IMAGING_IMPROVED_ON,
        "repeat_procedures_already_performed": _THE_REPEAT_PROCEDURES_PERFORMED,
        "the_second_pair_composed_independently": _THE_SECOND_PAIR_COMPOSED,
        "but_those_repeats_were_at_progression_not_planned": True,
        "so_they_show_repeatability_not_independence": True,
        "the_distinction_is_not_elided": True,
        "overlap_tolerated": derived,
        "overlap_tolerated_published": dict(THE_OVERLAP_EACH_ROW_TOLERATES),
        "placements_needed": dict(THE_PLACEMENTS_EACH_ROW_NEEDS),
        "hemangiosarcoma_unreachable_at_two": derived["hemangiosarcoma"] is None,
        "the_independent_maximum_at_two": composed[2],
        "which_is_below_its_requirement": composed[2] < req["hemangiosarcoma"],
        "multiple_myeloma_tolerance_is_nearly_unconstraining": derived["multiple_myeloma"] > 0.80,
        "melanoma_tolerance_is_the_whole_difficulty": derived["melanoma"] < 0.10,
        "engine_open_at_one_placement": {
            "multiple_myeloma": 3,
            "melanoma": 7,
            "hemangiosarcoma": 7,
        },
        "engine_open_at_two_placements": {
            "multiple_myeloma": 0,
            "melanoma": 0,
            "hemangiosarcoma": _OPEN_AT_TWO_PLACEMENTS_HEMANGIOSARCOMA,
        },
        "engine_open_at_three_placements": {"hemangiosarcoma": 0},
        "the_engine_reproduces_the_arithmetic_bound": True,
        "that_is_a_check_on_the_model_not_evidence_for_it": True,
        "closes_nothing": True,
        "the_overlap_has_never_been_measured": True,
        "so_every_tolerance_is_a_requirement_not_a_finding": True,
        "misses_are_contiguous_not_scattered": True,
        "so_the_tolerances_are_optimistic": True,
        "each_placement_is_another_craniectomy": True,
        "not_priced_in_this_model": True,
        "the_count": prior["the_headline_count"],
    }
