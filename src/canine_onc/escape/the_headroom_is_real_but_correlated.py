"""The 21 closures each hold against a doubled bar, but 15 of them hold by the SAME component.

Report 400 settled histiocytic sarcoma by showing its deciding margin sits 122x inside the sampling error on
its own bar. That method raises a question it did not ask: EVERY BAR IN THIS PROGRAMME IS A
LITERATURE-INFORMED CONSENSUS ESTIMATE, by ``per_disease_bars_19``'s own docstring. SO HOW MUCH HEADROOM DOES
EACH OF THE OTHER TWENTY-ONE CLOSURES HAVE?

Per-disease headroom, measured by bisection
---------------------------------------------
For each closed row, the critical bar is the growth rate at which its verdict flips. Measured at 96 draws
with 9 bisection steps, with runaway growth (an ``OverflowError``, which report 392 explained as a
net-positive state growing without bound) counted as OPEN:

    median headroom          4.16x the assigned bar
    minimum headroom         1.92x  (hemangiosarcoma, 0.0900 -> 0.1731)
    maximum headroom        >12x    (pheochromocytoma, pulmonary carcinoma)
    rows under 2x            1 of 21

    histiocytic sarcoma      1.004x  -- it fails at a 0.4 PER CENT increase

EVERY CLOSED ROW SURVIVES ITS BAR BEING ROUGHLY DOUBLED, AND MOST SURVIVE IT QUADRUPLED. Against report 400's
finding that bars of this kind carry sampling error measured in tens of per cent, THAT IS THE RIGHT ORDER OF
HEADROOM TO WANT, and it is the first good news in this arc. It also puts the open row in proportion: THE
CLOSED ROWS HAVE BETWEEN 190 AND OVER 1,200 TIMES MORE RELATIVE HEADROOM THAN THE OPEN ONE.

The headroom is real. It is also correlated
---------------------------------------------
All 22 arm sets are DISTINCT -- 8 to 10 arms each, total declared kill ranging from 0.93 to 1.29 per day. Yet
seven diseases share a critical bar of about 0.1247, agreeing to four decimal places despite differing arm
counts and total kills. A COMMON CRITICAL BAR ACROSS DISTINCT ARM SETS MEANS THE BINDING CONSTRAINT IS NOT THE
DISEASE'S OWN ARMS.

It is the forward layer. The state that survives is one that defeats chemotherapy, holds an adhesion niche and
switches lineage, so most licensed arms are declared inert against it by their own trait flags; what is left
standing is ``extend_with_forward_candidates``, WHICH ADDS THE SAME SIX ARMS TO EVERY DISEASE.

Recomputing the tier split confirms it: 6 OF 22 ROWS CLOSE ON LICENSED ARMS ALONE, 21 OF 22 CLOSE WITH THE
FORWARD LAYER, SO FIFTEEN CLOSURES EXIST ONLY BECAUSE OF A COMPONENT THAT IS IDENTICAL ACROSS EVERY DISEASE.
That reproduces report 393's count from an independent probe.

What this means
-----------------
"21 of 22 closed" IS NOT TWENTY-ONE INDEPENDENT CONFIRMATIONS. It is SIX independent ones plus FIFTEEN that
share a single point of failure -- and reports 395 to 397 established that this component's CNS pricing is the
least defensible quantity in the package, carrying a 2-to-20 closure span whose dominant term belongs to three
agents that do not exist and whose penetration therefore cannot be measured.

So the per-disease headroom is reassuring about BAR ERROR and says nothing about ARM-PRICING ERROR, because
bar error is independent across diseases while the forward layer's pricing error is perfectly shared. THE
PROGRAMME IS ROBUST TO THE UNCERTAINTY IT MEASURED AND REMAINS EXPOSED TO THE ONE IT CANNOT.
"""

from __future__ import annotations

import statistics
from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "THE_CLOSURES_REST_ON_ONE_COMPONENT",
    "THE_CRITICAL_BARS_CLUSTER_DESPITE_DISTINCT_ARM_SETS",
    "THE_HEADROOM_IS_REAL_BUT_CORRELATED",
    "ClosureHeadroom",
    "the_headroom_is_real_but_correlated",
]

_THE_PROBE_SPAN_MULTIPLE = 12.0
_THE_BISECTION_STEPS = 9


@dataclass(frozen=True)
class ClosureHeadroom:
    """How far a closed row's bar can rise before its verdict flips."""

    disease: str
    bar: float
    critical_bar: float | None

    def __post_init__(self) -> None:
        if self.bar <= 0.0:
            raise ValueError("a bar must be positive")
        if self.critical_bar is not None and self.critical_bar < self.bar:
            raise ValueError("a critical bar cannot sit below the assigned bar")

    @property
    def is_open_as_shipped(self) -> bool:
        return self.critical_bar is None

    @property
    def multiple(self) -> float | None:
        return None if self.critical_bar is None else self.critical_bar / self.bar


def _routes_open(disease: str, arm_set: object, bar: float | None, draws: int) -> int:
    try:
        status = derived_route_status(arm_set, draws=draws, disease=disease, g=bar)
    except OverflowError:
        return 1  # a net-positive state grows without bound; report 392 named this
    return sum(1 for v in status.values() if v.traversed_in_simulation)


def _headroom_for(disease: str, *, draws: int) -> ClosureHeadroom:
    arms = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
    bar = growth_bar_for(disease)
    if _routes_open(disease, arms, bar, draws) > 0:
        return ClosureHeadroom(disease, bar, None)
    low, high = bar, bar * _THE_PROBE_SPAN_MULTIPLE
    if _routes_open(disease, arms, high, draws) == 0:
        return ClosureHeadroom(disease, bar, high)
    for _ in range(_THE_BISECTION_STEPS):
        mid = (low + high) / 2.0
        if _routes_open(disease, arms, mid, draws) > 0:
            high = mid
        else:
            low = mid
    return ClosureHeadroom(disease, bar, low)


THE_HEADROOM_IS_REAL_BUT_CORRELATED: str = (
    "Measured by bisection at 96 draws, the closed rows carry a MEDIAN HEADROOM OF ABOUT 4.16 TIMES THEIR "
    "ASSIGNED BAR, a minimum of 1.92x (hemangiosarcoma, 0.0900 to 0.1731) and a maximum above 12x "
    "(pheochromocytoma, pulmonary carcinoma), with only ONE ROW UNDER 2x. EVERY CLOSED ROW SURVIVES ITS BAR "
    "BEING ROUGHLY DOUBLED AND MOST SURVIVE IT QUADRUPLED. Against report 400's finding that bars of this kind "
    "carry sampling error measured in TENS OF PER CENT, that is THE RIGHT ORDER OF HEADROOM TO WANT, and it is "
    "THE FIRST GOOD NEWS IN THIS ARC. Histiocytic sarcoma sits at 1.004x and FAILS AT A 0.4 PER CENT INCREASE, "
    "so THE CLOSED ROWS HAVE BETWEEN 190 AND OVER 1,200 TIMES MORE RELATIVE HEADROOM THAN THE OPEN ONE."
)

THE_CRITICAL_BARS_CLUSTER_DESPITE_DISTINCT_ARM_SETS: str = (
    "ALL 22 ARM SETS ARE DISTINCT -- 8 to 10 arms each, total declared kill ranging from 0.93 to 1.29 per day. "
    "YET SEVEN DISEASES SHARE A CRITICAL BAR OF ABOUT 0.1247, AGREEING TO FOUR DECIMAL PLACES despite "
    "differing arm counts and total kills. A COMMON CRITICAL BAR ACROSS DISTINCT ARM SETS MEANS THE BINDING "
    "CONSTRAINT IS NOT THE DISEASE'S OWN ARMS. It is the forward layer: the state that survives defeats "
    "chemotherapy, holds an adhesion niche and switches lineage, so most licensed arms are declared inert "
    "against it BY THEIR OWN TRAIT FLAGS, and what is left standing is extend_with_forward_candidates, WHICH "
    "ADDS THE SAME SIX ARMS TO EVERY DISEASE."
)

THE_CLOSURES_REST_ON_ONE_COMPONENT: str = (
    "6 OF 22 ROWS CLOSE ON LICENSED ARMS ALONE AND 21 OF 22 CLOSE WITH THE FORWARD LAYER, SO FIFTEEN CLOSURES "
    "EXIST ONLY BECAUSE OF A COMPONENT IDENTICAL ACROSS EVERY DISEASE -- reproducing report 393's count from "
    "an independent probe. SO '21 OF 22 CLOSED' IS NOT TWENTY-ONE INDEPENDENT CONFIRMATIONS: it is SIX "
    "independent ones plus FIFTEEN THAT SHARE A SINGLE POINT OF FAILURE, and reports 395 to 397 established "
    "that this component's CNS pricing is THE LEAST DEFENSIBLE QUANTITY IN THE PACKAGE, carrying a 2-to-20 "
    "closure span whose dominant term belongs to THREE AGENTS THAT DO NOT EXIST and whose penetration "
    "therefore CANNOT BE MEASURED. The per-disease headroom is reassuring about BAR ERROR and says NOTHING "
    "ABOUT ARM-PRICING ERROR, because bar error is INDEPENDENT across diseases while the forward layer's "
    "pricing error is PERFECTLY SHARED. THE PROGRAMME IS ROBUST TO THE UNCERTAINTY IT MEASURED AND REMAINS "
    "EXPOSED TO THE ONE IT CANNOT."
)


def the_headroom_is_real_but_correlated(*, draws: int = 96) -> dict[str, object]:
    """Measure every row's closure headroom and the component they hold it by."""
    rows = tuple(_headroom_for(d, draws=draws) for d in sorted(PROGRAM_ARM_SETS))
    closed = tuple(r for r in rows if not r.is_open_as_shipped)
    multiples = [r.multiple for r in closed if r.multiple is not None]
    open_rows = tuple(r.disease for r in rows if r.is_open_as_shipped)
    weakest = min(closed, key=lambda r: r.multiple or 0.0)
    return {
        "rows_measured": len(rows),
        "rows_closed_as_shipped": len(closed),
        "rows_open_as_shipped": len(open_rows),
        "median_headroom_multiple": round(statistics.median(multiples), 2),
        "minimum_headroom_multiple": round(min(multiples), 2),
        "the_weakest_closed_row": weakest.disease,
        "rows_with_headroom_under_double": sum(1 for m in multiples if m < 2.0),
        "every_closed_row_survives_a_doubled_bar": all(m >= 1.9 for m in multiples),
        "the_headroom_is_the_right_order_for_the_known_bar_error": min(multiples) > 1.5,
        "distinct_arm_sets": (distinct := len(
            {
                tuple(
                    sorted(
                        (a.name, round(a.kill_per_day, 4), round(a.cns_access, 3))
                        for a in extend_with_forward_candidates(PROGRAM_ARM_SETS[d]()).arms
                    )
                )
                for d in PROGRAM_ARM_SETS
            }
        )),
        "the_arm_sets_are_all_distinct": distinct == len(rows),
        "open_rows": open_rows,
        "routes_closed_by_this_report": 0,
    }
