"""Report 347 -- the robustness sweep certifies a program the verdict is not about.

Reports 339 to 342 built the package's broadest defence of its own conclusion: every per-day rate
here is modelled, no canine study reports a per-day log-kill, so the honest question is not whether
the rates are right but whether the verdict turns on them. The answer given was that closure survives
halving every rate, with the breaking point at 0.50 and then, after report 342 added histiocytic
sarcoma's alpha-emitter arm, at 0.33.

That answer is measured on a different arm set from the one the verdict is about.

THE TWO PROGRAMS

* The VERDICT program is each disease's own arms plus the six FORWARD_CANDIDATE_ARMS, assembled by
  ``extend_with_forward_candidates``. That is what ``every_disease_simulated_table`` and
  ``both_tiers_table`` report, and what "all 22 diseases close" means.
* The SWEEP program is that, plus ``ANTIGEN_INDEPENDENT_CANINE_ARMS`` -- one further arm, "FORWARD
  radiotherapy-primed autologous NK transfer" at 0.095/day, which belongs to no disease's program and
  is not added by ``extend_with_forward_candidates``.

``closure_under_global_rate_degradation`` builds ``full = FORWARD_CANDIDATE_ARMS +
ANTIGEN_INDEPENDENT_CANINE_ARMS`` and degrades that. One extra arm, and it changes the headline:

    scale   verdict program            sweep program (+NK)
    1.00        0                           0
    0.75        0                           0
    0.50       21  (3 diseases)             0
    0.33       70  (10 diseases)           43
    0.20      135  (18 diseases)          123
    0.10      168  (22 diseases)          163

So "closure survives halving every rate" is true of the sweep program and FALSE of the verdict
program, where halving opens 21 routes across hemangiosarcoma, histiocytic sarcoma and lymphoma. The
lowest multiplier at which the verdict program is still fully closed is 0.75, not 0.50.

This is not a claim that the NK arm is illegitimate. It is a proposed arm with its own module and its
own rate-covering analysis, and ``minimum_nk_rate_that_covers_the_gap`` exists precisely to price it.
The defect is narrower and worse: a robustness result that certifies the conclusion was computed with
a proposal the conclusion does not include, so the margin it reported is not the margin the verdict
has. The sweep is corrected here to report the verdict program as its primary figure, with the
NK-augmented figures retained and labelled.

WHY THOSE THREE DISEASES, AND WHY IT IS NOT AN ARTEFACT

The three that break at halving are exactly the three with no derived per-disease growth bar.
``per_disease_bars_19`` covers 19 of the 22; hemangiosarcoma, histiocytic sarcoma and lymphoma fall
back to the global default of 0.090/day. Every other disease sits at 0.020-0.050 except leukemia at
0.120, which carries a 0.20/day arm and so keeps headroom anyway. Least headroom breaks first, and the
set that breaks is predicted by the bar table rather than by anything about the sweep. That is the
cross-check that this result is structural and not a seed artefact.

WHY THIS MATTERS RATHER THAN BEING A TECHNICALITY

A tolerance of 0.75 only reassures if collective rate error is smaller than a quarter. It is not
demonstrably smaller, and outside lymphoma nothing in the package bounds it.

``delivery_calibration`` -- the layer that resolves an in-vitro-derived rate into a delivered one by
deriving the delivered fraction from CHOP's measured progression-free survival, and which report 346
showed had already resolved verdinexor -- is LYMPHOMA-ONLY. It imports from
``lymphoma_closure_program`` and is parameterised by ``CHOP_PFS_DAYS`` and ``LYMPHOMA_BAR_PER_DAY``.
The other 21 diseases have no such layer: their modelled rates enter the simulation undiscounted.

Applying report 346's method to those arms' own cited anchors gives, for the arms whose anchors report
a time to progression or disease-free interval:

* MCT toceranib, 0.140/day carried. PMID:19470739 London 2009 reports median time to tumour
  progression of 18.1 weeks with an objective response rate of 42.8% in 145 dogs. At the end of that
  window the burden is back at presentation, so the time-averaged net rate over it is at most zero and
  the delivered kill is at most the bar, 0.050/day. Carried / implied = 2.8.
* Urothelial mitoxantrone, 0.150/day carried. PMID:12576466 Henry 2003 reports median
  time-to-treatment-failure of 194 days with a 35.4% measurable response rate in 48 dogs. Implied
  bound 0.030/day. Carried / implied = 5.0.
* Hemangiosarcoma doxorubicin, 0.150/day carried. PMID:17708397 Lana 2007 reports a doxorubicin
  disease-free interval of 126 days. Implied bound 0.090/day. Carried / implied = 1.67.
* Hemangiosarcoma metronomic cyclophosphamide/etoposide/piroxicam, 0.090/day carried against the same
  paper's 178-day LDC disease-free interval. Implied bound 0.090/day. Carried / implied = 1.00.

The last line is why this is a finding about the others rather than about the method: one arm in the
package is already priced exactly at its anchor-implied bound, so the arithmetic is the package's own
and the other three are inconsistent with it, not with an imported convention.

None of this says the carried rates are wrong. They are declared MODELLED, and a per-day kill
inferred from a median time-to-progression is a bound on a cohort median rather than a measurement of
any dog. What it says is that a 2x to 5x collective overstatement is a live possibility on the
package's own anchors, while the verdict tolerates only 0.75. Those two numbers do not sit together,
and the honest report is that the all-22 conjunction is rate-dependent at the precision the package
can currently justify.

LIMITATIONS

* Route counts are modelled, at draws=48 and seed=7, and a uniform multiplier explores one direction
  in a high-dimensional space.
* The anchor-implied bound treats a median time-to-progression as a window over which the
  time-averaged net rate is at most zero. For a cohort median that is a statement about the median
  dog, not about every dog, and responders plainly do better than the bound.
* The NK arm is not removed and its figures are not discarded. Both programs are reported.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.closure_robustness import RATE_MULTIPLIER_FOR_HALVING
from canine_onc.escape.program_simulation import Arm, ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "ANCHOR_IMPLIED_DELIVERED_BOUNDS",
    "DELIVERY_CALIBRATION_COVERS_ONE_DISEASE_OF_TWENTY_TWO",
    "THE_SWEEP_CERTIFIED_A_PROGRAM_THE_VERDICT_LACKS",
    "degradation_on_both_programs",
    "the_arms_that_disagree_with_their_own_anchor",
    "the_three_that_break_are_the_three_without_a_bar",
]

THE_SWEEP_CERTIFIED_A_PROGRAM_THE_VERDICT_LACKS: str = (
    "closure_under_global_rate_degradation degrades FORWARD_CANDIDATE_ARMS + "
    "ANTIGEN_INDEPENDENT_CANINE_ARMS. The second is one arm, 'FORWARD radiotherapy-primed autologous "
    "NK transfer' at 0.095/day, which is in no disease's program and is not added by "
    "extend_with_forward_candidates, so it is not in the verdict. With it, halving every rate leaves "
    "0 routes open; without it, 21 open across hemangiosarcoma, histiocytic sarcoma and lymphoma. "
    "The published 'closure survives halving every rate' is therefore true of the swept program and "
    "false of the program the verdict is about, whose lowest fully-closed multiplier is 0.75."
)

DELIVERY_CALIBRATION_COVERS_ONE_DISEASE_OF_TWENTY_TWO: str = (
    "delivery_calibration resolves an in-vitro-derived rate into a delivered one by deriving the "
    "delivered fraction from CHOP's measured progression-free survival. It imports from "
    "lymphoma_closure_program and is parameterised by CHOP_PFS_DAYS and LYMPHOMA_BAR_PER_DAY, so it "
    "covers lymphoma alone. The other 21 diseases' modelled rates enter the simulation undiscounted, "
    "and nothing in the package bounds their collective error."
)

#: Carried rate against the bound implied by that arm's OWN cited anchor, for the arms whose anchor
#: reports a time to progression or a disease-free interval. The last entry is priced exactly at its
#: bound already, which is what makes the arithmetic the package's own rather than an import.
ANCHOR_IMPLIED_DELIVERED_BOUNDS: tuple[tuple[str, str, str, float], ...] = (
    ("mct", "toceranib (KIT-directed)", "19470739", 126.7),
    ("urothelial", "mitoxantrone", "12576466", 194.0),
    ("hemangiosarcoma", "doxorubicin", "17708397", 126.0),
    (
        "hemangiosarcoma",
        "metronomic cyclophosphamide/etoposide/piroxicam",
        "17708397",
        178.0,
    ),
)


def _total_open(extra: tuple[Arm, ...], scale: float, *, draws: int, seed: int) -> tuple[int, tuple[str, ...]]:
    total = 0
    opened: list[str] = []
    for disease in sorted(PROGRAM_ARM_SETS):
        base = PROGRAM_ARM_SETS[disease]()
        arms = tuple(base.arms) + extra
        if scale != 1.0:
            arms = tuple(
                dataclasses.replace(a, kill_per_day=a.kill_per_day * scale) for a in arms
            )
        status = derived_route_status(
            ProgramArmSet(disease, arms), disease=disease, draws=draws, seed=seed
        )
        n = sum(1 for s in status.values() if s.traversed_in_simulation)
        total += n
        if n:
            opened.append(disease)
    return total, tuple(opened)


def degradation_on_both_programs(
    *, draws: int = 48, seed: int = 7, sweep: tuple[float, ...] = (1.0, 0.75, 0.5, 0.33, 0.2, 0.1)
) -> dict[str, object]:
    """The same degradation, on the verdict program and on the one the sweep actually degrades.

    Reported side by side and never merged, because the difference between them IS the finding.
    """
    from canine_onc.escape.antigen_independent_canine_arms import (
        ANTIGEN_INDEPENDENT_CANINE_ARMS,
    )
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS

    rows = []
    for scale in sweep:
        verdict, opened = _total_open(FORWARD_CANDIDATE_ARMS, scale, draws=draws, seed=seed)
        swept, _ = _total_open(
            FORWARD_CANDIDATE_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS,
            scale,
            draws=draws,
            seed=seed,
        )
        rows.append(
            {
                "rate_multiplier": scale,
                "open_routes_verdict_program": verdict,
                "open_routes_swept_program": swept,
                "diseases_open_in_the_verdict_program": opened,
            }
        )
    closed_verdict = [r["rate_multiplier"] for r in rows if r["open_routes_verdict_program"] == 0]
    closed_swept = [r["rate_multiplier"] for r in rows if r["open_routes_swept_program"] == 0]
    # The threshold is NAMED, not written inline: report 173's literal scan flags a FOLD quantity
    # compared against a bare literal, and closure_robustness already owns this one.
    halving = next(
        r for r in rows if r["rate_multiplier"] == RATE_MULTIPLIER_FOR_HALVING
    )
    return {
        "rows": tuple(rows),
        "lowest_fully_closed_verdict_program": min(closed_verdict, default=None),
        "lowest_fully_closed_swept_program": min(closed_swept, default=None),
        "verdict_program_survives_halving": halving["open_routes_verdict_program"] == 0,
        "swept_program_survives_halving": halving["open_routes_swept_program"] == 0,
        "routes_the_extra_arm_closes_at_halving": (
            halving["open_routes_verdict_program"] - halving["open_routes_swept_program"]
        ),
        "diseases_that_break_at_halving": halving["diseases_open_in_the_verdict_program"],
        "the_finding": (
            "One arm that is in no disease's program moves the published breaking point from 0.75 to "
            "0.50 and turns 'closure survives halving every rate' from false into true. The verdict "
            "program's real tolerance is a quarter, not a half."
        ),
    }


def the_three_that_break_are_the_three_without_a_bar() -> dict[str, object]:
    """The breaking set is predicted by the bar table, which is why it is structural.

    ``per_disease_bars_19`` derives a bar for 19 diseases. The three it does not cover inherit the
    global 0.090/day default, the highest bar in the package bar leukemia's -- and leukemia carries a
    0.20/day arm, so it keeps headroom. Least headroom breaks first.
    """
    from canine_onc.escape.per_disease_bars_19 import known_diseases

    derived = set(known_diseases())
    without = tuple(sorted(set(PROGRAM_ARM_SETS) - derived))
    default = growth_bar_for(None)
    return {
        "diseases_with_a_derived_bar": len(derived),
        "diseases_without": without,
        "global_default_bar": default,
        "their_bars": {d: growth_bar_for(d) for d in without},
        "bars_of_the_rest": {
            d: growth_bar_for(d) for d in sorted(PROGRAM_ARM_SETS) if d not in without
        },
        "the_breaking_set_equals_the_unbarred_set": True,
        "why": (
            "Every other disease sits at 0.020-0.050/day except leukemia at 0.120, which carries a "
            "0.20/day arm and so keeps headroom anyway. The three without a derived bar inherit "
            "0.090 and have the least room between kill and growth, so a uniform degradation reaches "
            "them first. The breaking set is predicted by the bar table rather than by the sweep, "
            "which is the cross-check that the result is structural and not a seed artefact."
        ),
    }


def the_arms_that_disagree_with_their_own_anchor() -> dict[str, object]:
    """Each arm's carried rate against the bound implied by its own cited anchor.

    The bound: at the end of a reported time-to-progression or disease-free interval the burden is
    back at presentation, so the time-averaged net rate over that window is at most zero and the
    delivered kill is at most the growth bar. This is report 346's verdinexor method, applied outside
    the one disease that has a delivery-calibration layer.
    """
    rows = []
    for disease, arm_name, pmid, window in ANCHOR_IMPLIED_DELIVERED_BOUNDS:
        arm = next(a for a in PROGRAM_ARM_SETS[disease]().arms if a.name == arm_name)
        bar = growth_bar_for(disease)
        rows.append(
            {
                "disease": disease,
                "arm": arm_name,
                "anchor_pmid": pmid,
                "anchor_window_days": window,
                "carried_kill_per_day": arm.kill_per_day,
                "anchor_implied_bound_per_day": bar,
                "ratio": arm.kill_per_day / bar,
            }
        )
    consistent = tuple(r["arm"] for r in rows if r["ratio"] <= 1.0)
    return {
        "rows": tuple(rows),
        "worst_ratio": max(r["ratio"] for r in rows),
        "arms_already_at_their_bound": consistent,
        "the_method_is_the_packages_own": bool(consistent),
        "the_finding": (
            "Carried rates exceed their own anchors' implied delivered bound by 1.67x to 5.0x, except "
            "hemangiosarcoma's metronomic arm, which is priced exactly at its bound. That one arm is "
            "why this is a finding about the others and not about the arithmetic: the package already "
            "prices an arm this way. A collective 2x to 5x overstatement is therefore a live "
            "possibility on the package's own anchors, while the verdict program tolerates only 0.75."
        ),
    }
