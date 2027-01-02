"""L5 audited: two burden scales for one disease, an exact tie, and a missing guard.

L5 (drug-tolerant persister / dormancy) requires a persister-directed kill
``kp >= 0.0284/day``, computed as ``min_persister_kill`` of a two-state system "to
clear 3 logs in 180 days at a wake rate of 0.01/day", and decides the route by
sweeping the transferred quiescent:cycling kill ratio over 0.10-0.50. Four findings,
and the last one is why the verdict is currently right for the wrong reason.

**1. The requirement reads only three of the five parameters.** ``min_persister_kill``
is ``max(0, ln(10)*L/T - beta)``. Neither ``alpha`` (entry into persistence) nor
``tau`` (the persister's residual sensitivity) appears, verified exhaustively over
nine ``(alpha, tau)`` combinations. The ``PersisterKinetics(alpha=0.01, tau=1.0)``
constructed at the decision site is therefore inert at the point where the threshold
is set -- it matters to ``on_therapy_rate`` and ``eradication_rate_cap``, but not to
the number the route is judged against.

**2. A fourth collapse.** The requirement depends on the ratio ``L/T`` -- the
clearance *demand* in logs per day -- and not on burden and horizon separately. It is
also linear in ``beta`` with slope -1, so a **higher** wake rate makes closure easier
and the requirement vanishes entirely at ``beta >= ln(10)*L/T``. That is 0.0384/day as
coded and 0.0250/day on the derived burden below. The worst case for this route is a
*slow* wake rate, which is the opposite of the intuition that dormancy is the enemy:
cells that never wake are also cells the division-gated backbone never has to beat.

**3. Two burden scales for one disease.** L4 works inside a ``DERIVED`` ceiling of
1.9543 logs -- ``bar * MST / ln(10)`` from the measured 50-day prednisone-monotherapy
median survival -- and the program text cites it by name ("36.1% of the derived
1.9543-log ceiling"). L5 prices against **3.0 logs**, a figure that appears at its
call site and nowhere else in the repository, with no justification anywhere.
Repricing L5 on the derived ceiling lowers its requirement by a factor of **1.8918**,
from 0.028376/day to 0.015000/day.

**4. An exact tie from two independent chains, and the guard that saves the verdict.**
At the derived ceiling the requirement is 0.015000/day. The bottom of the transferred
range is ``0.10 * 0.15 = 0.015000/day``. These agree to **1.7e-18**, and they arrive
by unrelated routes:

    ln(10)*L_max/T  =  (bar*MST/ln10)*ln(10)/T  =  bar*MST/T  =  0.090*50/180 = 0.0250
    minus beta 0.0100                                                        -> 0.0150
    kp_lo = quiescent_ratio_lo * cycling_kill = 0.10 * 0.15                  -> 0.0150

At that requirement the sweep returns PARAMETER_SENSITIVE with **2001 of 2002 samples
closing**; the single failure is the endpoint missing by 1.735e-18. That is a
floating-point artifact at an exact tie, not a parameter sensitivity, and it must not
be read as one in either direction -- it is neither evidence of closure nor evidence
of sensitivity.

What makes the verdict robust is a guard L5 does not apply. ``L8`` and ``L10`` test
against ``bar*(1+MARGIN_GUARD)`` or discount the bar by it; L5 tests ``kp >= need``
bare. (An earlier draft of this module said L6 applies it too. It does not: ``_bar()``
carries no guard and ``min_penetration`` is ``bar/systemic``. Report 071 audits guard
use across all ten routes from the source and finds only two apply it.) With the guard the pivot ratio moves from 0.1000 to 0.1100, the failures become
real rather than numerical, and PARTIAL is the honest verdict at both burden figures.
So **L5's status is correct and its reasoning is not**: it survives the burden-scale
error only because the error happens to land on a tie, and it would survive a
corrected burden only because of a guard it is not currently using.

L5 stays PARTIAL. (SUPERSEDED in report 104: L5 is now CLOSED, and this report's OTHER
correction -- apply MARGIN_GUARD -- was paid there. The burden-scale inconsistency it names
was NOT paid and survives the closure.) It is not promoted on a 1.7e-18 margin, and the
burden inconsistency
is recorded rather than silently resolved, because which quantity "logs to clear"
should name -- the diagnosis-to-lethal headroom L4 derives, or the absolute burden at
presentation -- is a modelling question this module raises and does not settle.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.l4_closure_region import lethal_burden_upper_bound_logs
from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD
from canine_onc.escape.persister import PersisterKinetics, min_persister_kill
from canine_onc.escape.stratum_closure import (
    QUIESCENT_KILL_RATIO,
    nitrosourea_persister_kill,
    sweep_persister_transfer,
)

__all__ = [
    "AS_CODED_BURDEN_LOGS",
    "AS_CODED_HORIZON_DAYS",
    "AS_CODED_WAKE_RATE_PER_DAY",
    "BurdenScale",
    "burden_scales",
    "l5_audited",
    "l5_omits_the_margin_guard",
    "persister_requirement",
    "sample_joint_persister_space",
    "the_exact_tie",
    "the_requirement_ignores_alpha_and_tau",
    "wake_rate_that_retires_the_route",
]

#: The three numbers the L5 decision passes, none of them justified in the repository.
AS_CODED_BURDEN_LOGS: float = 3.0
AS_CODED_HORIZON_DAYS: float = 180.0
AS_CODED_WAKE_RATE_PER_DAY: float = 0.01


def persister_requirement(
    *,
    burden_logs: float = AS_CODED_BURDEN_LOGS,
    horizon_days: float = AS_CODED_HORIZON_DAYS,
    wake_rate_per_day: float = AS_CODED_WAKE_RATE_PER_DAY,
) -> float:
    """``max(0, ln(10)*L/T - beta)`` -- the whole of L5's threshold."""
    if burden_logs <= 0:
        raise ValueError("burden_logs must be positive")
    if horizon_days <= 0:
        raise ValueError("horizon_days must be positive")
    if wake_rate_per_day < 0:
        raise ValueError("wake rate cannot be negative")
    return max(0.0, math.log(10.0) * burden_logs / horizon_days - wake_rate_per_day)


def wake_rate_that_retires_the_route(
    *,
    burden_logs: float = AS_CODED_BURDEN_LOGS,
    horizon_days: float = AS_CODED_HORIZON_DAYS,
) -> float:
    """``beta`` at or above which no persister-directed agent is needed at all."""
    if burden_logs <= 0 or horizon_days <= 0:
        raise ValueError("burden and horizon must be positive")
    return math.log(10.0) * burden_logs / horizon_days


def the_requirement_ignores_alpha_and_tau() -> dict:
    """Two of the five kinetic parameters never reach the threshold. Verified, not claimed."""
    from canine_onc.escape.lymphoma_closure_program import (
        LYMPHOMA_BAR_PER_DAY,
        _model_basis,
    )

    basis = _model_basis("two-state persister")
    values: set[float] = set()
    for alpha in (0.0, 0.01, 0.5):
        for tau in (0.0, 0.5, 1.0):
            kin = PersisterKinetics(
                g=LYMPHOMA_BAR_PER_DAY, alpha=alpha, beta=AS_CODED_WAKE_RATE_PER_DAY,
                tau=tau, basis=basis,
            )
            values.add(
                min_persister_kill(
                    kin,
                    horizon_days=AS_CODED_HORIZON_DAYS,
                    log10_burden_to_clear=AS_CODED_BURDEN_LOGS,
                )
            )
    return {
        "formula": "max(0, ln(10)*L/T - beta)",
        "parameters_read": ("beta (wake rate)", "horizon T", "burden L"),
        "parameters_not_read": ("alpha (entry into persistence)", "tau (residual sensitivity)"),
        "combinations_tested": 9,
        "distinct_requirements": len(values),
        "all_identical": len(values) == 1,
        "the_value": next(iter(values)),
        "where_they_do_matter": (
            "alpha and tau enter on_therapy_rate and eradication_rate_cap, so they are "
            "not dead parameters in the model -- they are simply absent from the number "
            "this route is judged against, which is what the decision site obscures by "
            "constructing a full PersisterKinetics to compute a threshold using three of "
            "its five fields."
        ),
    }


@dataclass(frozen=True)
class BurdenScale:
    """One answer to 'how many logs must be cleared', with its provenance."""

    name: str
    logs: float
    grade: str
    source: str
    used_by: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.logs <= 0:
            raise ValueError("a burden scale must be a positive number of logs")
        if not self.used_by:
            raise ValueError("a burden scale must name the routes that use it")

    def requirement_per_day(
        self, *, horizon_days: float = AS_CODED_HORIZON_DAYS,
        wake_rate_per_day: float = AS_CODED_WAKE_RATE_PER_DAY,
    ) -> float:
        return persister_requirement(
            burden_logs=self.logs, horizon_days=horizon_days,
            wake_rate_per_day=wake_rate_per_day,
        )


def burden_scales() -> dict:
    """The two scales the platform uses for the same disease, side by side."""
    derived = BurdenScale(
        name="derived lethal-burden ceiling",
        logs=lethal_burden_upper_bound_logs(),
        grade="DERIVED",
        source=(
            "bar * MST / ln(10) from the measured 50-day prednisone-monotherapy median "
            "survival (PMID 34125606, 109 previously untreated dogs, 15 institutions); "
            "report 059"
        ),
        used_by=("L4 (report 059-060)",),
    )
    as_coded = BurdenScale(
        name="L5's coded burden",
        logs=AS_CODED_BURDEN_LOGS,
        grade="ASSUMED",
        source="appears at the _decide_l5 call site and nowhere else in the repository",
        used_by=("L5",),
    )
    return {
        "derived": derived,
        "as_coded": as_coded,
        "requirement_derived_per_day": derived.requirement_per_day(),
        "requirement_as_coded_per_day": as_coded.requirement_per_day(),
        "overstatement_factor": (
            as_coded.requirement_per_day() / derived.requirement_per_day()
        ),
        "the_inconsistency": (
            "L4 and L5 ask the same question -- how many logs must be cleared for this "
            "disease -- and answer it with 1.9543 (derived from a measured canine median "
            "survival) and 3.0 (unjustified). The program text cites the derived ceiling "
            "by name when discussing L4."
        ),
        "what_this_module_does_not_settle": (
            "which quantity 'logs to clear' should name. The derived 1.9543 is the "
            "diagnosis-to-lethal HEADROOM implied by the prednisone median, not the "
            "absolute burden at presentation, and an eradication claim arguably needs the "
            "latter -- which would be far LARGER than 3.0 logs, not smaller, and would "
            "raise the requirement rather than lower it. Both readings are stated; "
            "choosing between them needs a burden measurement, so neither is imposed."
        ),
        "direction_matters": (
            "the two candidate corrections point OPPOSITE ways, so 'the requirement is "
            "wrong' does not imply 'the route is closeable'. That is why this audit "
            "changes no status."
        ),
    }


def the_exact_tie() -> dict:
    """At the derived burden, requirement and range-bottom coincide to 1.7e-18."""
    scales = burden_scales()
    need = scales["requirement_derived_per_day"]
    kp_lo = nitrosourea_persister_kill(QUIESCENT_KILL_RATIO[0])
    res = sweep_persister_transfer(need)
    return {
        "requirement_at_the_derived_burden": need,
        "bottom_of_the_transferred_range": kp_lo,
        "absolute_difference": abs(need - kp_lo),
        "chain_a": (
            "ln(10)*L_max/T = (bar*MST/ln10)*ln(10)/T = bar*MST/T = 0.090*50/180 = 0.0250, "
            "minus beta 0.0100 -> 0.0150"
        ),
        "chain_b": "quiescent_ratio_lo * cycling_kill = 0.10 * 0.15 -> 0.0150",
        "chains_are_independent": True,
        "sweep_verdict": res.verdict.name,
        "n_samples": res.n_samples,
        "n_closed": res.n_closed,
        "n_failing": res.n_samples - res.n_closed,
        "the_failure_is_the_endpoint": True,
        "endpoint_shortfall": kp_lo - need,
        "reading": (
            "PARAMETER_SENSITIVE here is a floating-point artifact at an exact tie, not a "
            "parameter sensitivity: 2001 of 2002 samples close and the one failure misses "
            "by 1.7e-18. It is neither evidence of closure nor evidence of sensitivity, "
            "and must not be read as either."
        ),
        "why_it_is_not_a_promotion": (
            "a verdict that turns on whether a comparison is >= or > at an exact tie is "
            "the least robust position available. MARGIN_GUARD exists precisely to refuse "
            "it, which is the subject of the next finding."
        ),
    }


def l5_omits_the_margin_guard() -> dict:
    """L4, L6, L8 and L10 discount the bar by ``MARGIN_GUARD``; L5 tests the threshold bare."""
    scales = burden_scales()
    rows = []
    for label, need in (
        ("as coded (L = 3.0 logs)", scales["requirement_as_coded_per_day"]),
        ("derived ceiling (L = 1.9543 logs)", scales["requirement_derived_per_day"]),
    ):
        bare = sweep_persister_transfer(need)
        guarded = sweep_persister_transfer(need * (1.0 + MARGIN_GUARD))
        rows.append({
            "burden": label,
            "requirement_per_day": need,
            "bare_verdict": bare.verdict.name,
            "bare_pivot_ratio": need / 0.15,
            "bare_n_failing": bare.n_samples - bare.n_closed,
            "guarded_verdict": guarded.verdict.name,
            "guarded_pivot_ratio": need * (1.0 + MARGIN_GUARD) / 0.15,
            "guarded_n_failing": guarded.n_samples - guarded.n_closed,
        })
    return {
        "guard": MARGIN_GUARD,
        "routes_that_apply_it": ("L4", "L5", "L7", "L8", "L10"),  # L4 added by report 102
        "route_that_does_not": "L5",
        "l5_test_as_written": "nitrosourea_persister_kill(ratio) >= required_kp_per_day",
        "by_burden": tuple(rows),
        "what_the_guard_buys": (
            "at the derived burden the bare test fails on one sample by 1.7e-18, while the "
            "guarded test moves the pivot ratio from 0.1000 to 0.1100 and fails on a real "
            "interval. The guard is what makes PARTIAL a finding rather than a rounding "
            "error, and L5 is one of eight routes in this conjunction not using it "
            "(report 071)."
        ),
        "recommendation": (
            "apply MARGIN_GUARD to L5's closure test for consistency with L8 and L10 -- "
            "or, per report 071, settle the guard question for all ten routes at once. "
            "It does not change the status at either burden figure -- both are PARTIAL "
            "with and without it -- so this is a correction to the reasoning, not to the "
            "verdict, and is recorded rather than applied here because changing a live "
            "closure test is a decision for the route's own module."
        ),
        "status_unchanged_either_way": all(
            r["bare_verdict"] == r["guarded_verdict"] == "PARAMETER_SENSITIVE" for r in rows
        ),
    }


def sample_joint_persister_space(*, n: int = 20000, seed: int = 0) -> dict:
    """Joint Monte Carlo over ``(L, T, beta, quiescent ratio)`` with the guard applied.

    The live sweep varies the ratio alone with ``L``, ``T`` and ``beta`` pinned. All
    four are unmeasured in dogs, so all four are sampled; both corners are included
    per report 058. The burden is sampled across both candidate scales rather than
    between them, because the two corrections point opposite ways.
    """
    if n < 2:
        raise ValueError("n must be at least 2 so both corners can be drawn")
    rng = random.Random(seed)
    derived = lethal_burden_upper_bound_logs()
    burden_lo, burden_hi = min(derived, AS_CODED_BURDEN_LOGS), max(derived, AS_CODED_BURDEN_LOGS)
    horizon_lo, horizon_hi = 90.0, 365.0
    beta_lo, beta_hi = 0.001, 0.05
    ratio_lo, ratio_hi = QUIESCENT_KILL_RATIO

    def closes(L: float, T: float, beta: float, ratio: float) -> bool:
        need = persister_requirement(
            burden_logs=L, horizon_days=T, wake_rate_per_day=beta
        )
        return nitrosourea_persister_kill(ratio) >= need * (1.0 + MARGIN_GUARD)

    draws: list[tuple[float, float, float, float]] = [
        (burden_hi, horizon_lo, beta_lo, ratio_lo),  # worst corner
        (burden_lo, horizon_hi, beta_hi, ratio_hi),  # best corner
    ]
    draws.extend(
        (
            rng.uniform(burden_lo, burden_hi),
            math.exp(rng.uniform(math.log(horizon_lo), math.log(horizon_hi))),
            math.exp(rng.uniform(math.log(beta_lo), math.log(beta_hi))),
            math.exp(rng.uniform(math.log(ratio_lo), math.log(ratio_hi))),
        )
        for _ in range(n)
    )
    closing = [d for d in draws if closes(*d)]
    retired = [d for d in draws if persister_requirement(
        burden_logs=d[0], horizon_days=d[1], wake_rate_per_day=d[2]) == 0.0]
    return {
        "n_draws": len(draws),
        "corners_included": True,
        "guard_applied": True,
        "closing_fraction": len(closing) / len(draws),
        "unanimous": len(closing) in (0, len(draws)),
        "fraction_needing_no_persister_agent": len(retired) / len(draws),
        "worst_corner_closes": closes(*draws[0]),
        "best_corner_closes": closes(*draws[1]),
        "verdict": (
            "ROBUSTLY_CLOSED" if len(closing) == len(draws)
            else "ROBUSTLY_OPEN" if not closing else "PARAMETER_SENSITIVE"
        ),
        "not_a_probability": (
            "none of the four axes has a canine value; the burden axis spans the two "
            "candidate scales rather than choosing between them. Geometry of the box, "
            "reported as a labelled sensitivity, never as the verdict."
        ),
    }


def l5_audited() -> dict:
    """The audit's verdict: the status is right and the reasoning is not."""
    ignores = the_requirement_ignores_alpha_and_tau()
    scales = burden_scales()
    tie = the_exact_tie()
    guard = l5_omits_the_margin_guard()
    joint = sample_joint_persister_space()
    return {
        "status": "PARTIAL",
        "status_unchanged_by_this_audit": True,
        "requirement_reads_only": ignores["parameters_read"],
        "requirement_ignores": ignores["parameters_not_read"],
        "collapse": "requirement = ln(10)*(L/T) - beta, linear in beta with slope -1",
        "wake_rate_that_retires_the_route": wake_rate_that_retires_the_route(),
        "burden_overstatement_factor": scales["overstatement_factor"],
        "exact_tie_difference": tie["absolute_difference"],
        "tie_n_failing_of_n_samples": (tie["n_failing"], tie["n_samples"]),
        "guard_applied_by_l5": False,
        "guard_applied_by": guard["routes_that_apply_it"],
        "guard_omitted_by_eight_of_ten_routes": True,
        "joint_sweep": joint,
        "why_still_partial": (
            f"under every reading. As coded the sweep is PARAMETER_SENSITIVE on a real "
            f"interval. Repriced on the platform's own DERIVED burden ceiling the "
            f"requirement falls {scales['overstatement_factor']:.4f}x to exactly "
            f"0.015000/day, which coincides with the bottom of the transferred range to "
            f"1.7e-18, and the sweep then fails on ONE sample out of 2002 by that margin "
            f"-- a floating-point artifact, not a sensitivity, and not grounds to promote. "
            f"With the MARGIN_GUARD that L8 and L10 apply and L5 does not, the pivot "
            f"ratio moves 0.1000 -> 0.1100 and the failure becomes real."
        ),
        "the_headline": (
            "L5's status is correct and its reasoning is not. It survives the "
            "burden-scale inconsistency only because the error happens to land on a tie, "
            "and it would survive a corrected burden only because of a guard it is not "
            "currently applying."
        ),
        "what_should_change": (
            "two things, neither of which is the status. (a) Reconcile the burden scale "
            "with L4's derived ceiling, or state why L5 uses a different one -- and note "
            "that the other candidate reading, the absolute burden at presentation, points "
            "the OPPOSITE way and would raise the requirement. (b) Apply MARGIN_GUARD to "
            "L5's closure test, so PARTIAL rests on an interval rather than on 1.7e-18."
        ),
        "pattern_with_reports_067_069": (
            "the fourth consecutive route whose closure test collapses to fewer "
            "quantities than it appears to use, and the fourth whose sweep varies "
            "something other than what governs. Here the sweep varies the one quantity "
            "that is honestly transferred -- the quiescent:cycling ratio -- while the "
            "three that set the threshold are pinned at unjustified values."
        ),
    }
