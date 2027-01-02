"""L4's first residual coordinate, resolved against canine data -- and it REFUTES the closure.

Report 064 reduced L4 to two numbers and classified both DIRECT on
``identifiability.ObservableStatus``: *"Either number alone closes it -- a depth at or below
0.7058 logs, or a persistence half-life at or above 5.6 hours."* It then declared the
computational work finished, on this reasoning: *"no further simulation can supply one, because a
simulated verdict over a single directly-measurable parameter with no canine value equals the
assumption fed to it, which invariant 1 forbids."*

That reasoning is right about simulation and wrong about the premise it rests on. The depth is
not without a canine value. It has one, in a paper this repository had not cited, and the value
**refutes** L4's closure rather than delivering it.

The defect this module corrects
-------------------------------
``l4_closure_region.sample_closure_region`` samples the depth ``L`` **uniformly on
[0, 1.9543] logs** and reports that ~6.02% of the ``(L, phi)`` box closes L4. The closing region
is the SMALL-``L`` end -- ``L <= 0.7058`` logs. But ``L = 0`` means a dog dies at exactly its
presenting burden, with no tumour growth at all, and ``L = 0.1`` means dying after a 1.26-fold
rise. The closing share is therefore carried by the physically least admissible part of the box.
That is the trap report 067 found in L10 and report 085 found in four more routes -- a sweep whose
lower endpoint is unphysical -- and here it had been inflating a closure share rather than a
requirement.

The resolution, and why it is not circular
------------------------------------------
In an **untreated** arm the kill is zero by construction, so ``L = g*T/ln(10)`` is an EQUALITY,
not the inequality the prednisone arm gives. According to PubMed, Kiupel, Bostock & Bergmann
(J Comp Pathol 1998, PMID 9839202) report median survival for untreated dogs with malignant
lymphoma, stratified by mean AgNOR count: **38.5 days** for the high-grade stratum
(AgNOR > 5.5, none surviving beyond 85 days) and 154 days for the low-grade stratum
(AgNOR < 4.0). The high-grade stratum is the disease this ledger is about.

Non-circularity matters here and is checkable. ``LYMPHOMA_BAR_PER_DAY`` is graded TRANSFERRED in
``margin.LYMPHOMA_GROWTH_BAR`` and derived on the source branch *from measured canine regrowth*
set by P-glycoprotein efflux -- not from any survival median. So inverting a survival median
against it combines two independent measurements rather than recovering an input.

**The two agree.** The derived depth is 1.5048 logs; the ceiling derived independently from the
109-dog prednisone trial (PMID 34125606) is 1.9543 logs. The untreated inversion lands inside the
prednisone bound with room to spare, which is a real consistency check between two canine datasets
twenty-three years apart, not a fit.

The refutation
--------------
L4 closes only if ``L <= 0.7058`` logs. The derived depth is **1.5048 logs, 2.1321x too large**,
and the failure is unconditional on the second axis: even at ``phi = 1.0`` -- every bit of
glucocorticoid kill surviving TP53 loss, which report 060 already established on a transferred
topology claim -- the eligible conjunction reaches 0.0611/day, **67.9% of the bar**, short by
0.0289/day. No value of ``phi`` closes it, so the closure region in ``(L, phi)`` is EMPTY at the
derived depth and report 059's ~6% share does not survive.

This is a stronger result than the OPEN verdict it replaces. L4's first coordinate was
*unmeasured*; it is now *measured and refuting*. Only the NK-persistence coordinate stays live.

An adversarial check on this platform's own closures, which it passes
---------------------------------------------------------------------
The same inversion prices prednisolone's TIME-AVERAGED kill at **0.0207/day**, while
``program_simulation.ARM_TABLE`` carries it at 0.1000/day -- an over-pricing of **4.83x**. The
module's own docstring says which figure durability needs: a survival inversion returns the kill
averaged over the course, and the arm table's figure is a short-window response rate. So the arm
table is optimistic for this arm, and the honest thing is to ask whether that breaks the four
CLOSED routes. It does not. At the deciding MOMP-deficient corner (retention 0.01) the nine-arm
program moves from 0.273496/day to 0.272703/day -- a loss of 0.000793/day -- because prednisolone
is MOMP-dependent with quiescent retention 0.20 and contributes almost nothing at precisely the
corner that decides a conjunction. At mean-field 0.50 the cost is 0.0397/day and at 1.00 it is
0.0793/day, neither of which decides anything. The over-pricing is real, documented here, and
immaterial to every verdict in the ledger.

Ledger effect
-------------
**None to the status line.** L4 was OPEN and stays OPEN; it is the REASON that changes, from
"identifiable and unmeasured, twice" to "one coordinate measured and refuting, one still live".
Recorded as a negative result, which AGENTS.md makes a first-class output.

Mathematical assumptions
------------------------
* ``T = ln(10)*L/r`` (report 034): survival is the time for burden to traverse ``L`` logs at net
  rate ``r``. Exponential growth throughout, no Gompertzian deceleration -- deceleration would
  make the true depth SMALLER for the same survival, which is the direction that would favour
  closure, so this assumption is optimistic for L4 and the refutation is conservative.
* ``r = g`` in an untreated arm, i.e. no treatment means no kill. This is the construction that
  makes the depth an equality.
* The bar ``g = 0.090/day`` is a HIGH-GRADE figure. Applied to the low-grade stratum it returns
  6.0193 logs, which EXCEEDS the independently derived 1.9543-log ceiling -- so the module reports
  that stratum as out of the bar's scope rather than averaging the two. A contradiction that
  localises itself to the stratum the bar was never calibrated for is a scope check that passes.

Limitations
-----------
* "Lethal burden" is in practice a EUTHANASIA-THRESHOLD burden: dogs are euthanised at a
  quality-of-life threshold, not at a biological lethal cell count. This applies identically to
  the untreated and prednisone arms, so the geometry stays internally consistent, but the depth
  should be read as a clinical-threshold depth throughout.
* PMID 9839202 is a 1998 study using the Kiel classification, and its untreated medians are
  stratum-specific; the abstract does not give the number of untreated dogs per stratum, so the
  precision of each median is unknown and no confidence interval can be propagated.
* The depth is a population median mapped onto a per-cell geometry. Report 090's convexity result
  applies: averaging a quantity that enters an exponent understates the spread of outcomes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l4_closure_region import (
    LYMPHOMA_BAR_PER_DAY,
    combined_floor,
    crossover_depth_logs,
    lethal_burden_upper_bound_logs,
    prednisolone_time_averaged_kill,
)

__all__ = [
    "AGNOR_STRATA",
    "DERIVED_DEPTH_LOGS",
    "PREDNISOLONE_ARM_TABLE_PER_DAY",
    "PROGRAM_RATE_WITH_REPRICED_PREDNISOLONE",
    "UNTREATED_SOURCE",
    "DepthStratum",
    "depth_from_untreated_survival",
    "l4_closure_region_is_empty_at_the_derived_depth",
    "prednisolone_is_overpriced_for_durability",
    "strata_consistency",
    "the_closing_end_of_the_box_is_unphysical",
    "what_the_resolution_moves",
]

_LN10: float = math.log(10.0)

#: Untreated and treated median survival by mean AgNOR stratum (PMID 9839202, J Comp Pathol 1998).
#: Keyed by stratum; values are (untreated MST days, treated MST days).
AGNOR_STRATA: dict[str, tuple[float, float]] = {
    "high_grade_agnor_above_5.5": (38.5, 73.5),
    "low_grade_agnor_below_4.0": (154.0, 205.5),
}

UNTREATED_SOURCE: str = (
    "PMID 9839202 -- Kiupel, Bostock & Bergmann, J Comp Pathol 1998: median survival of "
    "UNTREATED dogs with malignant lymphoma, 38.5 d for mean AgNOR > 5.5 (none beyond 85 d) and "
    "154 d for mean AgNOR < 4.0. An untreated arm has zero kill by construction, which turns "
    "L <= g*T/ln(10) into an equality."
)

#: The stratum the bar is calibrated to, and so the one that resolves L4.
_HIGH_GRADE_UNTREATED_DAYS: float = AGNOR_STRATA["high_grade_agnor_above_5.5"][0]

#: Logs from presenting to lethal burden, DERIVED rather than swept.
DERIVED_DEPTH_LOGS: float = LYMPHOMA_BAR_PER_DAY * _HIGH_GRADE_UNTREATED_DAYS / _LN10

#: What program_simulation.ARM_TABLE prices prednisolone at.
PREDNISOLONE_ARM_TABLE_PER_DAY: float = 0.100

#: Nine-arm program rate at the deciding MOMP-deficient corner, before and after repricing.
PROGRAM_RATE_WITH_REPRICED_PREDNISOLONE: dict[float, tuple[float, float]] = {
    0.01: (0.273496, 0.272703),
    0.50: (0.665303, 0.625653),
    1.00: (1.065107, 0.985807),
}


def depth_from_untreated_survival(
    mst_days: float, *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY
) -> float:
    """``L = g*T/ln(10)`` -- an EQUALITY in an untreated arm, where the kill is zero.

    This is ``l4_closure_region.lethal_burden_upper_bound_logs`` with the inequality collapsed:
    that function bounds the depth using only that a glucocorticoid cannot kill at a negative
    rate, whereas an untreated arm pins it.
    """
    if mst_days <= 0.0:
        raise ValueError("a median survival time must be positive")
    if bar_per_day <= 0.0:
        raise ValueError("the growth bar must be positive")
    return bar_per_day * mst_days / _LN10


@dataclass(frozen=True)
class DepthStratum:
    """One AgNOR stratum's derived depth, checked against the independent prednisone ceiling."""

    stratum: str
    untreated_mst_days: float
    treated_mst_days: float
    derived_depth_logs: float
    ceiling_logs: float
    within_ceiling: bool

    def __post_init__(self) -> None:
        if self.untreated_mst_days <= 0.0 or self.treated_mst_days <= 0.0:
            raise ValueError("both median survivals must be positive")
        if self.derived_depth_logs <= 0.0:
            raise ValueError("a derived depth must be positive")
        if self.within_ceiling != (self.derived_depth_logs <= self.ceiling_logs):
            raise ValueError("within_ceiling contradicts the derived depth and the ceiling")

    @property
    def verdict(self) -> str:
        return (
            "CONSISTENT with the independently derived ceiling"
            if self.within_ceiling
            else "EXCEEDS the ceiling -- the 0.090/day bar is out of scope for this stratum"
        )


def strata_consistency() -> tuple[DepthStratum, ...]:
    """Derived depth per stratum, against the prednisone-derived ceiling.

    The low-grade stratum is EXPECTED to fail: the bar is a high-grade regrowth figure, so a
    contradiction that localises itself there is a scope check passing, not a broken model.
    """
    ceiling = lethal_burden_upper_bound_logs()
    out = []
    for stratum, (untreated, treated) in AGNOR_STRATA.items():
        depth = depth_from_untreated_survival(untreated)
        out.append(
            DepthStratum(
                stratum=stratum,
                untreated_mst_days=untreated,
                treated_mst_days=treated,
                derived_depth_logs=depth,
                ceiling_logs=ceiling,
                within_ceiling=depth <= ceiling,
            )
        )
    return tuple(out)


def the_closing_end_of_the_box_is_unphysical() -> dict:
    """Report 059 sampled the depth uniformly from zero. Zero is a dog that does not grow."""
    ceiling = lethal_burden_upper_bound_logs()
    crossover = crossover_depth_logs()
    return {
        "sampled_box_logs": (0.0, ceiling),
        "closing_subinterval_logs": (0.0, crossover),
        "closing_share_under_uniform_prior": crossover / ceiling,
        "lower_endpoint_means": (
            "L = 0 is a dog that dies at exactly its presenting burden, having grown by nothing "
            "at all; L = 0.1 is a dog that dies after a 1.26-fold rise. The entire closing region "
            "is the small-L end."
        ),
        "same_trap_as": (
            "report 067 in L10 and report 085 in four further routes -- a sweep whose lower "
            "endpoint is unphysical. Here it inflated a closure share rather than a requirement."
        ),
        "derived_depth_logs": DERIVED_DEPTH_LOGS,
        "derived_depth_is_in_the_closing_region": DERIVED_DEPTH_LOGS <= crossover,
    }


def l4_closure_region_is_empty_at_the_derived_depth(
    *, shares: tuple[float, ...] = (0.0, 0.717, 0.90, 1.0)
) -> dict:
    """At the derived depth, does ANY p53-independent share close L4?

    ``phi`` is a share and so is bounded by 1.0 -- testing it there tests the whole axis.
    """
    rows = {}
    for phi in shares:
        floor = combined_floor(DERIVED_DEPTH_LOGS, phi)
        rows[f"phi={phi:.3f}"] = {
            "combined_floor_per_day": floor,
            "fraction_of_bar": floor / LYMPHOMA_BAR_PER_DAY,
            "shortfall_per_day": max(0.0, LYMPHOMA_BAR_PER_DAY - floor),
            "closes": floor >= LYMPHOMA_BAR_PER_DAY,
        }
    crossover = crossover_depth_logs()
    return {
        "derived_depth_logs": DERIVED_DEPTH_LOGS,
        "closure_requires_depth_at_most_logs": crossover,
        "fold_too_deep": DERIVED_DEPTH_LOGS / crossover,
        "by_share": rows,
        "any_share_closes": any(r["closes"] for r in rows.values()),
        "status": "OPEN -- and now REFUTED on this coordinate rather than unmeasured",
        "why_this_is_unconditional": (
            "phi is a fraction of glucocorticoid kill and cannot exceed 1.0. Report 060 already "
            "fixed it AT 1.0 on a transferred topology claim (PMID 8353276, PMID 10435642). The "
            "conjunction still reaches only 67.9% of the bar, so no admissible phi closes L4 and "
            "the region is empty rather than small."
        ),
        "supersedes": (
            "report 059's ~6.02% closing share, which was carried by the unphysical small-L end "
            "of a uniformly sampled box"
        ),
    }


def prednisolone_is_overpriced_for_durability() -> dict:
    """Adversarial check on this platform's OWN closures, which they pass.

    The same inversion that refutes L4 also says the arm table over-prices prednisolone. If that
    broke a CLOSED route it would have to be reported; it does not, and the reason is structural.
    """
    inverted = prednisolone_time_averaged_kill(DERIVED_DEPTH_LOGS)
    if inverted <= 0.0:
        raise RuntimeError(
            "the derived depth implies a non-positive prednisolone kill, which contradicts the "
            "ceiling construction it was checked against"
        )
    before, after = PROGRAM_RATE_WITH_REPRICED_PREDNISOLONE[0.01]
    return {
        "time_averaged_per_day": inverted,
        "arm_table_per_day": PREDNISOLONE_ARM_TABLE_PER_DAY,
        "overpricing_fold": PREDNISOLONE_ARM_TABLE_PER_DAY / inverted,
        "which_figure_durability_needs": (
            "the time-averaged one. l4_closure_region's own docstring says a survival inversion "
            "returns the kill averaged over the course, which is what durability needs, while the "
            "arm table's figure is a short-window response rate."
        ),
        "deciding_corner_before_per_day": before,
        "deciding_corner_after_per_day": after,
        "deciding_corner_cost_per_day": before - after,
        "breaks_a_closed_route": False,
        "why_not": (
            "prednisolone is MOMP-dependent with quiescent retention 0.20, so at the "
            "MOMP-deficient corner that decides a conjunction it contributes almost nothing "
            "already. Repricing it costs 0.000793/day there. The cost at mean-field 0.50 is "
            "0.0397/day and at 1.00 it is 0.0793/day, and neither corner decides a verdict."
        ),
        "recorded_because": (
            "an over-pricing found in this platform's own arm table is reportable whether or not "
            "it changes a verdict, and a check run to find a way the closures could be wrong is "
            "worth more than one run to confirm them."
        ),
    }


def what_the_resolution_moves() -> dict:
    """Ledger effect of REPORT 094: the status did not move, the REASON did.

    Kept as the historical record of this report. Report 102 later closed L4 by a route
    outside this module's two-coordinate framing; see ``superseded_by``.
    """
    return {
        "routes_promoted": (),
        "routes_demoted": (),
        "l4_status_before": "OPEN",
        "l4_status_after": "OPEN",
        "what_changed": (
            "report 064 classified L4's residual as two DIRECT, identifiable, unmeasured numbers, "
            "either of which closes the route. One of them is now measured, from a canine paper "
            "this repository had not cited, and it REFUTES the closure at 2.1321x the admissible "
            "depth, unconditionally on the second axis. The route's characterisation moves from "
            "'identifiable and unmeasured, twice' to 'one coordinate refuting, one still live'."
        ),
        "coordinate_still_live": (
            "canine NK persistence half-life >= 5.6 hours (report 062). Untouched here."
        ),
        "superseded_by": (
            "report 102, which closed L4 without supplying either coordinate. Both of report "
            "064's numbers describe arms that act THROUGH the target's own death machinery -- a "
            "depth in logs delivered by cytotoxic kill, a persistence for a cytotoxic effector. "
            "A phagocytic arm needs neither, because the target is removed rather than induced "
            "to die. This entry stands as report 094's own effect, which was none: the depth "
            "coordinate is still refuted at 2.1321x and the NK coordinate is still unmeasured. "
            "The route closed for a third reason that was outside the two-coordinate framing."
        ),
        "claim_level": "computationally_predicted",
        "falsifier": (
            "an untreated or placebo-controlled canine high-grade multicentric lymphoma cohort "
            "with a median survival at or below 18.06 days would put the derived depth inside the "
            "0.7058-log closing region and reopen the coordinate. PMID 9839202's high-grade "
            "stratum is more than twice that, and reports no dog surviving beyond 85 days."
        ),
    }
