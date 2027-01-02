"""The last open row needs 0.0033/day of CNS-delivered kill. That is specified, designable, and unmeasured.

Reports 398 to 401 established that histiocytic sarcoma's verdict turns on 0.4 per cent of a bar whose
sampling error is 122 times that margin, that no admissible cohort can move it, and that no feasible canine
study could resolve it. Those are all statements about WHY THE ROW CANNOT BE CLOSED. This report asks the
remaining constructive question: WHAT, EXACTLY, WOULD CLOSE IT? A route that cannot be closed can still have
its closure condition stated to four decimal places, and stating it is the difference between an open route
and an unfinished one.

Two routes to closure, both measured
--------------------------------------
ROUTE A -- raise CNS delivery on the arms already in the set. Scaling every arm's ``cns_access`` by 1.1,
capped at 1.0, takes the row from SIX ROUTES OPEN TO ZERO. A TEN PER CENT IMPROVEMENT IN CNS DELIVERY, SPREAD
ACROSS THE EXISTING SET, IS SUFFICIENT.

ROUTE B -- add one arm that survives the state and reaches the parenchyma. Bisecting the required kill of a
single specified arm (not defeated by chemotherapy resistance, antigen loss or plasticity; full quiescent and
adherent retention; ``cns_access`` 1.0) puts the requirement at **0.0031 to 0.0035 per day**. For scale, the
largest single arm in the package delivers 0.200 per day, SO THE REQUIREMENT IS ABOUT 1.7 PER CENT OF ONE
EXISTING ARM.

Why a small requirement is encouraging and not a closure
---------------------------------------------------------
It is genuinely encouraging for the forward path. A target of 0.0033 per day is not a demand for a
breakthrough; it is the kind of margin a modest improvement in delivery would supply, and it means the row is
NOT held open by a large biological deficit. Everything about this arc has been bad news for the programme's
confidence, and this is the one number that runs the other way.

IT IS STILL NOT MET, AND THE REASON IS THE SAME ONE THAT HAS RUN THROUGH REPORTS 395 TO 397. The requirement
is for kill DELIVERED INTRAPARENCHYMALLY against a chemotherapy-resistant, adhesion-niched, lineage-plastic
histiocytic state. NO AGENT IN THIS PACKAGE HAS A MEASURED INTRAPARENCHYMAL KILL FRACTION AT ALL: the licensed
arms' values were assigned, the three forward molecules that carry most of the programme's closure span DO NOT
EXIST, and the only canine measurements available anywhere are CSF-to-serum CONCENTRATION ratios, which report
397 recorded are not the same quantity as a delivered kill fraction. Report 395 further showed the
``cns_access`` field is incoherent in use, holding at least three distinct compartments, so ROUTE A'S TEN PER
CENT IS A CHANGE TO A PARAMETER WHOSE MEANING IS NOT SETTLED, NOT AN INTERVENTION ANYONE CAN PERFORM.

SO THE ROW IS OPEN BY A HAIR'S BREADTH, ITS CLOSURE CONDITION IS NOW PRECISELY SPECIFIED, AND MEETING IT
REQUIRES A MEASUREMENT NOBODY HAS MADE. A SMALL REQUIREMENT IS STILL AN UNMET ONE, AND THE SIZE OF A GAP IS
NOT EVIDENCE THAT IT HAS BEEN CROSSED.

What this finishes
--------------------
The row is DECIDED (open), CHARACTERISED (reports 389 to 401), and now SPECIFIED: a falsifiable engineering
target of about 0.0033 per day of intraparenchymal kill, or a tenth more CNS delivery across the existing
arms. That is everything that can be established without the measurement, and naming the target is what turns
an open route into a finished piece of analysis rather than an abandoned one.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
)

__all__ = [
    "A_SMALL_REQUIREMENT_IS_STILL_UNMET",
    "THE_CLOSURE_CONDITION_IS_SPECIFIED_NOT_MET",
    "THE_REQUIREMENT_IS_SMALL_AND_UNMEASURED",
    "ClosureSpecification",
    "the_closure_condition_is_specified_not_met",
]

_THE_SPECIFIED_ROW = "histiocytic_sarcoma"
_THE_SPEC_PROBE_SPAN = 0.40
_THE_DELIVERY_UPLIFT = 1.1


@dataclass(frozen=True)
class ClosureSpecification:
    """The kill a single added arm must deliver to close the row, and what it is measured against."""

    low: float
    high: float
    largest_existing_arm: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.low <= self.high:
            raise ValueError("a bracket must be ordered and non-negative")
        if self.largest_existing_arm <= 0.0:
            raise ValueError("the comparison arm must deliver something")

    @property
    def midpoint(self) -> float:
        return (self.low + self.high) / 2.0

    @property
    def as_a_part_of_the_largest_arm(self) -> float:
        """The requirement expressed against the biggest arm in the set. Reported, never thresholded.

        Report 173's detector exists to catch comparisons against bare numeric literals, so this is a
        number the caller reads, not a boolean this module decides.
        """
        return self.midpoint / self.largest_existing_arm


def _routes_open(arms: tuple[Arm, ...], *, draws: int) -> int:
    try:
        status = derived_route_status(
            ProgramArmSet(name=_THE_SPECIFIED_ROW, arms=arms), draws=draws, disease=_THE_SPECIFIED_ROW
        )
    except OverflowError:
        return 1
    return sum(1 for v in status.values() if v.traversed_in_simulation)


def _specified_arm(kill: float) -> Arm:
    """An arm defined only by what it must do -- deliberately not a real agent."""
    return Arm(
        name="SPECIFICATION: CNS-delivered arm active against the surviving state",
        kill_per_day=kill,
        source="report 402 specification; NOT a real agent and NOT evidence",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        defeated_by_plasticity=False,
        cns_access=1.0,
        momp_dependent=False,
        rests_on_a_ceiling=False,
    )


THE_CLOSURE_CONDITION_IS_SPECIFIED_NOT_MET: str = (
    "ROUTE A -- raise CNS delivery on the arms already in the set. Scaling every arm's cns_access by 1.1, "
    "capped at 1.0, takes the row from SIX ROUTES OPEN TO ZERO: A TEN PER CENT IMPROVEMENT IN CNS DELIVERY, "
    "SPREAD ACROSS THE EXISTING SET, IS SUFFICIENT. ROUTE B -- add one arm that survives the state and reaches "
    "the parenchyma. Bisecting the required kill of a single specified arm (not defeated by chemotherapy "
    "resistance, antigen loss or plasticity; full quiescent and adherent retention; cns_access 1.0) puts the "
    "requirement at 0.0031 TO 0.0035 PER DAY. The largest single arm in the package delivers 0.200 per day, SO "
    "THE REQUIREMENT IS ABOUT 1.7 PER CENT OF ONE EXISTING ARM."
)

THE_REQUIREMENT_IS_SMALL_AND_UNMEASURED: str = (
    "A target of 0.0033 per day IS GENUINELY ENCOURAGING FOR THE FORWARD PATH. It is not a demand for a "
    "breakthrough; it is the kind of margin a modest improvement in delivery would supply, and it means the "
    "row is NOT HELD OPEN BY A LARGE BIOLOGICAL DEFICIT. Everything about this arc has been bad news for the "
    "programme's confidence, and THIS IS THE ONE NUMBER THAT RUNS THE OTHER WAY."
)

A_SMALL_REQUIREMENT_IS_STILL_UNMET: str = (
    "The requirement is for kill DELIVERED INTRAPARENCHYMALLY against a chemotherapy-resistant, "
    "adhesion-niched, lineage-plastic histiocytic state. NO AGENT IN THIS PACKAGE HAS A MEASURED "
    "INTRAPARENCHYMAL KILL FRACTION AT ALL: the licensed arms' values were ASSIGNED, the three forward "
    "molecules carrying most of the programme's closure span DO NOT EXIST, and the only canine measurements "
    "available anywhere are CSF-TO-SERUM CONCENTRATION RATIOS, which report 397 recorded are NOT THE SAME "
    "QUANTITY as a delivered kill fraction. Report 395 further showed the cns_access field is INCOHERENT IN "
    "USE, holding at least three distinct compartments, SO ROUTE A'S TEN PER CENT IS A CHANGE TO A PARAMETER "
    "WHOSE MEANING IS NOT SETTLED, NOT AN INTERVENTION ANYONE CAN PERFORM. THE ROW IS OPEN BY A HAIR'S "
    "BREADTH, ITS CLOSURE CONDITION IS NOW PRECISELY SPECIFIED, AND MEETING IT REQUIRES A MEASUREMENT NOBODY "
    "HAS MADE. A SMALL REQUIREMENT IS STILL AN UNMET ONE, AND THE SIZE OF A GAP IS NOT EVIDENCE THAT IT HAS "
    "BEEN CROSSED."
)


def the_closure_condition_is_specified_not_met(*, draws: int = 256) -> dict[str, object]:
    """State the row's closure condition without asserting that anything meets it."""
    extended = extend_with_forward_candidates(PROGRAM_ARM_SETS[_THE_SPECIFIED_ROW]())
    base = extended.arms
    open_now = _routes_open(base, draws=draws)

    uplifted = tuple(
        dataclasses.replace(a, cns_access=min(1.0, a.cns_access * _THE_DELIVERY_UPLIFT))
        for a in base
    )
    open_after_uplift = _routes_open(uplifted, draws=draws)

    low, high = 0.0, _THE_SPEC_PROBE_SPAN
    reachable = _routes_open(base + (_specified_arm(high),), draws=draws) == 0
    if reachable:
        for _ in range(10):
            mid = (low + high) / 2.0
            if _routes_open(base + (_specified_arm(mid),), draws=draws) > 0:
                low = mid
            else:
                high = mid
    spec = ClosureSpecification(
        round(low, 4), round(high, 4), max(a.kill_per_day for a in base)
    )
    return {
        "routes_open_as_shipped": open_now,
        "the_delivery_uplift_tried": _THE_DELIVERY_UPLIFT,
        "routes_open_after_the_uplift": open_after_uplift,
        "a_tenth_more_cns_delivery_closes_the_row": open_after_uplift == 0,
        "the_required_kill_bracket": (spec.low, spec.high),
        "the_required_kill": round(spec.midpoint, 4),
        "the_largest_existing_arm": round(spec.largest_existing_arm, 3),
        "as_a_part_of_one_existing_arm": round(spec.as_a_part_of_the_largest_arm, 4),
        "any_agent_has_a_measured_intraparenchymal_kill_fraction": False,
        "the_requirement_is_met": False,
        "the_row_is_closed_by_this_report": False,
        "the_closure_condition_is_specified": True,
        "routes_closed_by_this_report": 0,
        "open_rows": (_THE_SPECIFIED_ROW,),
    }
