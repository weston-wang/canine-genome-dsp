"""L8 audited: the sweep froze the parameter that governs and swept the one that does not.

L8 (CAM-DR niche protection) is decided by sweeping the adherent fraction ``f`` over
[0.01, 0.99] with protection pinned at ``pi = 0.99`` as the worst case, and reports
"closed only while the adherent fraction stays under ~0.63". Pinning ``pi`` high is
genuinely conservative for the model as written -- higher protection makes closure
harder. The defect is not the direction. It is that the model averages a kill rate
across two compartments whose rates differ by two orders of magnitude.

**The collapse.** Closure is ``k*(1 - f*pi) >= bar*(1+G)``, i.e.

    f*pi <= 1 - (1+G)/kappa,        kappa = k/bar

so the route depends on the **product** ``f*pi`` and on one dimensionless ratio
``kappa``, the backbone's kill-to-bar ratio. Both rates collapse into ``kappa``, as
depth ``L`` collapsed in L4 and ``g0`` collapsed in L10. Below ``kappa = 1+G = 1.10``
no shielding at all is tolerable, which is why the sweep floor fails at every ``f``.

**The inversion.** ``k*(1 - f*pi)`` is a *population average* over a shielded stratum
of size ``f`` killed at ``k*(1-pi)`` and a free stratum of size ``1-f`` killed at
``k``. A two-stratum population does not decline as one exponential at the average
rate; it declines as a sum of two, and the slower term dominates. Resolving the
compartments:

    shielded stratum clears the bar  <=>  k*(1-pi) >= bar*(1+G)  <=>  pi <= 1 - (1+G)/kappa

which is **independent of f**. At the sweep top that ceiling is ``pi <= 0.6333``,
while the sweep pins ``pi = 0.99`` and the shielded stratum is killed at
``0.270 * 0.01 = 0.0027/day`` against a 0.099/day requirement -- short by a factor of 36.7.
So under the conjunction, which is governed by the worst stratum and not by the mean,
**L8 turns on the protection coefficient, and the live decision froze exactly that
parameter while sweeping the one that drops out.**

**The pivot is an initial condition, not a requirement.** The shielded stratum
outgrows the free one at ``k*pi`` per day, so ``f`` is not a constant to be bounded --
it rises. Using the same arithmetic this repository already applies to L2's
antigen-negative compartment (``cell_therapy.antigen_negative_takeover_days``), from
the reported pivot ``f = 0.6333`` the shielded stratum reaches 99% of the burden in
**15.2 days**, and even from ``f = 0.01`` in **34.4 days**. Both lie inside any
plausible treatment window, so "the adherent fraction is currently under 0.63" is a
statement about a quantity that undoes itself within weeks.

**A smaller inconsistency, recorded for accuracy.** The requirement text computes the
pivot as ``1 - bar*(1+G)/k = 0.6333``, which solves the closure condition at
``pi = 1``, while the sweep that sets the status uses ``pi = 0.99``, whose pivot is
``0.6397``. The reported figure is the stricter of the two, so nothing is overstated;
the two should still agree.

L8 stays PARTIAL. It cannot be promoted -- the compartment reading is *worse* than
the averaged one, not better -- and it is not demoted to OPEN here because the
protection coefficient has no canine value in either direction: the ledgers record
this route as having no canine mechanistic data at all. The honest change is to the
requirement, which should name ``pi`` and the takeover time rather than a bound on a
fraction that moves.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import L6_PIVOT_PER_DAY
from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    LYMPHOMA_BAR_PER_DAY,
    MARGIN_GUARD,
)
from canine_onc.escape.niche_protection import NicheProtection, protected_kill_ceiling

__all__ = [
    "PROTECTION_SWEPT_WORST_CASE",
    "REPORTED_PIVOT_ADHERENT_FRACTION",
    "ShieldedReading",
    "collapse_to_one_ratio",
    "l8_audited",
    "protection_ceiling",
    "sample_joint_niche_space",
    "shielded_compartment_kill",
    "shielded_takeover_days",
    "the_pivot_is_an_initial_condition",
    "the_requirement_text_omits_protection",
    "the_route_turns_on_protection_not_adherence",
]

#: The value the live sweep pins while varying the adherent fraction.
PROTECTION_SWEPT_WORST_CASE: float = 0.99

#: The figure the requirement text reports, computed at an implicit ``pi = 1``.
REPORTED_PIVOT_ADHERENT_FRACTION: float = 1.0 - (
    LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)
) / BACKBONE_KILL_SWEEP[1]


def _need_per_day() -> float:
    """The guard-discounted requirement an effective kill must meet."""
    return LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


def protection_ceiling(systemic_kill_per_day: float = BACKBONE_KILL_SWEEP[1]) -> float:
    """Largest protection whose *shielded stratum* still clears the bar with margin.

    From ``k*(1-pi) >= bar*(1+G)``. Returns a value <= 0 when no protection at all is
    tolerable, which happens whenever ``kappa <= 1+G``.
    """
    if systemic_kill_per_day <= 0:
        raise ValueError("systemic kill must be a positive per-day rate")
    return 1.0 - _need_per_day() / systemic_kill_per_day


def shielded_compartment_kill(
    systemic_kill_per_day: float, protection: float
) -> float:
    """``k*(1-pi)`` -- the rate at which the protected stratum itself is killed."""
    if systemic_kill_per_day < 0:
        raise ValueError("systemic kill cannot be negative")
    if not 0.0 <= protection <= 1.0:
        raise ValueError("protection must lie in [0, 1]")
    return systemic_kill_per_day * (1.0 - protection)


def shielded_takeover_days(
    adherent_fraction: float,
    *,
    systemic_kill_per_day: float = BACKBONE_KILL_SWEEP[1],
    protection: float = PROTECTION_SWEPT_WORST_CASE,
    target_fraction: float = 0.99,
) -> float:
    """Days for the shielded stratum to reach ``target_fraction`` of the burden.

    The two strata are killed at ``k*(1-pi)`` and ``k``, so the shielded one gains
    share at ``k*pi`` per day and the odds ratio grows exponentially:

        t = ln[ (q/(1-q)) / (f/(1-f)) ] / (k*pi)

    Credited to ``cell_therapy.antigen_negative_takeover_days``, which applies the
    same reasoning to L2's antigen-negative compartment; neither the arm's potency
    beyond ``k`` nor its schedule appears, because neither enters the derivation.
    """
    if not 0.0 < adherent_fraction < 1.0:
        raise ValueError("adherent fraction must lie in (0, 1)")
    if not 0.0 < target_fraction < 1.0:
        raise ValueError("target fraction must lie in (0, 1)")
    if target_fraction <= adherent_fraction:
        raise ValueError("target fraction must exceed the starting adherent fraction")
    rate = systemic_kill_per_day * protection
    if rate <= 0.0:
        return math.inf  # no protection, so the shielded stratum never gains share
    start_odds = adherent_fraction / (1.0 - adherent_fraction)
    end_odds = target_fraction / (1.0 - target_fraction)
    return math.log(end_odds / start_odds) / rate


def collapse_to_one_ratio() -> dict:
    """Both rates collapse into ``kappa = k/bar``; the parameters into their product."""
    rows = []
    for k in (BACKBONE_KILL_SWEEP[0], 0.135, 0.180, L6_PIVOT_PER_DAY, BACKBONE_KILL_SWEEP[1]):
        ceiling = protection_ceiling(k)
        rows.append({
            "systemic_kill_per_day": k,
            "kappa": k / LYMPHOMA_BAR_PER_DAY,
            "shielded_fraction_ceiling": ceiling,
            "any_shielding_tolerable": ceiling > 0.0,
        })
    return {
        "closure_condition": "f*pi <= 1 - (1+G)/kappa,  kappa = k/bar",
        "what_collapses": ("the growth bar", "the systemic kill", "into kappa alone"),
        "minimum_kappa": 1.0 + MARGIN_GUARD,
        "minimum_kill_per_day": _need_per_day(),
        "by_backbone_kill": tuple(rows),
        "parallel_collapses": (
            "L4: depth L cancels in k = g*(1 - T_b/T_t)",
            "L10: g0 and the bar cancel, leaving p*(1-phi) > G/(1+G)",
            "L8: bar and k collapse into kappa, leaving a bound on f*pi",
        ),
    }


@dataclass(frozen=True)
class ShieldedReading:
    """The compartment-resolved reading of L8, against the averaged one."""

    systemic_kill_per_day: float
    protection: float
    adherent_fraction: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.protection <= 1.0:
            raise ValueError("protection must lie in [0, 1]")
        if not 0.0 <= self.adherent_fraction <= 1.0:
            raise ValueError("adherent fraction must lie in [0, 1]")

    @property
    def averaged_kill_per_day(self) -> float:
        """What the live model scores: ``k*(1 - f*pi)``."""
        return self.systemic_kill_per_day * (
            1.0 - self.adherent_fraction * self.protection
        )

    @property
    def shielded_kill_per_day(self) -> float:
        """What the shielded stratum actually experiences: ``k*(1-pi)``."""
        return shielded_compartment_kill(self.systemic_kill_per_day, self.protection)

    @property
    def averaged_reading_closes(self) -> bool:
        return self.averaged_kill_per_day >= _need_per_day()

    @property
    def shielded_reading_closes(self) -> bool:
        return self.shielded_kill_per_day >= _need_per_day()

    @property
    def readings_disagree(self) -> bool:
        return self.averaged_reading_closes != self.shielded_reading_closes

    @property
    def shortfall_factor(self) -> float:
        """How many times short of the requirement the shielded stratum falls."""
        if self.shielded_kill_per_day <= 0.0:
            return math.inf
        return _need_per_day() / self.shielded_kill_per_day


def the_route_turns_on_protection_not_adherence() -> dict:
    """The inversion: the governing condition is on ``pi`` and is free of ``f``."""
    k = BACKBONE_KILL_SWEEP[1]
    at_the_pivot = ShieldedReading(
        systemic_kill_per_day=k,
        protection=PROTECTION_SWEPT_WORST_CASE,
        adherent_fraction=REPORTED_PIVOT_ADHERENT_FRACTION,
    )
    # Cross-check against the live model, so the averaged figure is not re-derived here.
    from canine_onc.escape.lymphoma_closure_program import _model_basis

    live = protected_kill_ceiling(
        NicheProtection(
            g=LYMPHOMA_BAR_PER_DAY,
            adherent_fraction=REPORTED_PIVOT_ADHERENT_FRACTION,
            protection=PROTECTION_SWEPT_WORST_CASE,
            basis=_model_basis("CAM-DR niche protection"),
        ),
        k,
    )
    return {
        "what_the_sweep_varies": "adherent fraction f over [0.01, 0.99]",
        "what_the_sweep_pins": f"protection pi = {PROTECTION_SWEPT_WORST_CASE}",
        "pinning_pi_high_is_conservative_for_the_model_as_written": True,
        "but_the_model_averages": (
            "k*(1 - f*pi) is a population average over a shielded stratum killed at "
            "k*(1-pi) and a free stratum killed at k. A two-stratum population declines "
            "as a SUM of two exponentials and the slower term dominates, so the mean "
            "rate is not what the conjunction is decided on."
        ),
        "governing_condition": "k*(1-pi) >= bar*(1+G)   <=>   pi <= 1 - (1+G)/kappa",
        "condition_is_independent_of_f": True,
        "protection_ceiling_at_the_sweep_top": protection_ceiling(k),
        "protection_the_sweep_assumes": PROTECTION_SWEPT_WORST_CASE,
        "shielded_kill_per_day": at_the_pivot.shielded_kill_per_day,
        "requirement_per_day": _need_per_day(),
        "shortfall_factor": at_the_pivot.shortfall_factor,
        "averaged_kill_per_day": at_the_pivot.averaged_kill_per_day,
        "averaged_kill_matches_the_live_model": math.isclose(
            at_the_pivot.averaged_kill_per_day, live, rel_tol=1e-12
        ),
        "the_two_readings_disagree_at_the_pivot": at_the_pivot.readings_disagree,
        "inversion": (
            "L8 turns on the protection coefficient, and the live decision froze exactly "
            "that parameter while sweeping the one that drops out of the governing "
            "condition. The sweep is not wrong about the averaged model; the averaged "
            "model is the wrong object for a conjunction over strata."
        ),
    }


def the_pivot_is_an_initial_condition() -> dict:
    """``f`` is not a constant to bound -- it rises at ``k*pi`` per day."""
    k = BACKBONE_KILL_SWEEP[1]
    rows = []
    for f0 in (0.01, 0.10, REPORTED_PIVOT_ADHERENT_FRACTION, 0.90):
        rows.append({
            "starting_adherent_fraction": f0,
            "days_to_99_percent": shielded_takeover_days(f0, systemic_kill_per_day=k),
        })
    return {
        "share_gain_rate_per_day": k * PROTECTION_SWEPT_WORST_CASE,
        "why": (
            "the strata are killed at k*(1-pi) and k, so the shielded stratum gains "
            "share at the difference, k*pi, and the odds ratio grows exponentially"
        ),
        "credited_to": "cell_therapy.antigen_negative_takeover_days (L2's compartment)",
        "takeover": tuple(rows),
        "days_from_the_reported_pivot": shielded_takeover_days(
            REPORTED_PIVOT_ADHERENT_FRACTION, systemic_kill_per_day=k
        ),
        "consequence": (
            "'the adherent fraction stays under ~0.63' is a statement about an initial "
            "condition that undoes itself within weeks: from the pivot the shielded "
            "stratum reaches 99% of the burden in about 15 days, and from 1% in about "
            "34 days. Both lie inside any plausible treatment window."
        ),
        "what_the_requirement_should_name": (
            "the protection coefficient pi and the takeover time, not a bound on f"
        ),
    }


def the_requirement_text_omits_protection() -> dict:
    """A small internal inconsistency, recorded because accuracy is cheap."""
    k = BACKBONE_KILL_SWEEP[1]
    pivot_at_pi_one = 1.0 - _need_per_day() / k
    pivot_at_swept_pi = pivot_at_pi_one / PROTECTION_SWEPT_WORST_CASE
    return {
        "reported_in_the_requirement": pivot_at_pi_one,
        "formula_used": "1 - bar*(1+G)/k, which solves the condition at pi = 1",
        "protection_the_sweep_uses": PROTECTION_SWEPT_WORST_CASE,
        "pivot_consistent_with_the_sweep": pivot_at_swept_pi,
        "discrepancy": pivot_at_swept_pi - pivot_at_pi_one,
        "direction": (
            "the reported figure is the STRICTER of the two, so nothing is overstated"
        ),
        "fix": "divide by pi, or state that the pivot is quoted at pi = 1",
    }


def sample_joint_niche_space(*, n: int = 20000, seed: int = 0) -> dict:
    """Joint Monte Carlo over ``(f, pi, k)`` under both readings, with corners."""
    if n < 2:
        raise ValueError("n must be at least 2 so both corners can be drawn")
    rng = random.Random(seed)
    k_lo, k_hi = BACKBONE_KILL_SWEEP
    draws: list[ShieldedReading] = [
        ShieldedReading(systemic_kill_per_day=k_lo, protection=1.0, adherent_fraction=1.0),
        ShieldedReading(systemic_kill_per_day=k_hi, protection=0.0, adherent_fraction=0.0),
    ]
    draws.extend(
        ShieldedReading(
            systemic_kill_per_day=math.exp(
                rng.uniform(math.log(k_lo), math.log(k_hi))
            ),
            protection=rng.uniform(0.0, 1.0),
            adherent_fraction=rng.uniform(0.0, 1.0),
        )
        for _ in range(n)
    )
    averaged = [d for d in draws if d.averaged_reading_closes]
    shielded = [d for d in draws if d.shielded_reading_closes]
    disagree = [d for d in draws if d.readings_disagree]
    return {
        "n_draws": len(draws),
        "corners_included": True,
        "closing_fraction_averaged": len(averaged) / len(draws),
        "closing_fraction_shielded": len(shielded) / len(draws),
        "fraction_where_the_readings_disagree": len(disagree) / len(draws),
        "shielded_is_never_more_optimistic": len(shielded) <= len(averaged),
        "verdict_averaged": (
            "ROBUSTLY_CLOSED" if len(averaged) == len(draws)
            else "ROBUSTLY_OPEN" if not averaged else "PARAMETER_SENSITIVE"
        ),
        "verdict_shielded": (
            "ROBUSTLY_CLOSED" if len(shielded) == len(draws)
            else "ROBUSTLY_OPEN" if not shielded else "PARAMETER_SENSITIVE"
        ),
        "not_a_probability": (
            "no canine value exists for f or pi -- the ledgers record this route as "
            "having NO canine mechanistic data -- so this is the geometry of the box, "
            "reported as a labelled sensitivity and never as the verdict."
        ),
    }


def l8_audited() -> dict:
    """The audit's verdict. L8 stays PARTIAL; the requirement is what should change."""
    inversion = the_route_turns_on_protection_not_adherence()
    takeover = the_pivot_is_an_initial_condition()
    inconsistency = the_requirement_text_omits_protection()
    joint = sample_joint_niche_space()
    return {
        "status": "PARTIAL",
        "status_unchanged_by_this_audit": True,
        "collapse": "f*pi <= 1 - (1+G)/kappa, kappa = k/bar",
        "governing_condition": inversion["governing_condition"],
        "condition_is_independent_of_f": True,
        "protection_ceiling": inversion["protection_ceiling_at_the_sweep_top"],
        "protection_assumed": PROTECTION_SWEPT_WORST_CASE,
        "shielded_shortfall_factor": inversion["shortfall_factor"],
        "takeover_days_from_the_pivot": takeover["days_from_the_reported_pivot"],
        "requirement_pivot_discrepancy": inconsistency["discrepancy"],
        "joint_sweep": joint,
        "why_still_partial": (
            f"the compartment-resolved reading is WORSE than the averaged one, not "
            f"better: at the swept pi = {PROTECTION_SWEPT_WORST_CASE} the shielded "
            f"stratum is killed at {inversion['shielded_kill_per_day']:.6f}/day against "
            f"a {inversion['requirement_per_day']:.6f}/day requirement, short by a "
            f"factor of {inversion['shortfall_factor']:.1f}, and that condition does not "
            f"involve f at all. So L8 cannot be promoted. It is not demoted to OPEN "
            f"either, because pi has no canine value in EITHER direction -- the ledgers "
            f"record this route as having no canine mechanistic data at all, and a "
            f"demotion on an assumed pi would be as unfounded as a closure on one."
        ),
        "what_should_change": (
            "the requirement text. It should name the protection coefficient and the "
            f"takeover time -- the shielded stratum reaches 99% of the burden in "
            f"{takeover['days_from_the_reported_pivot']:.1f} days from the quoted pivot "
            f"-- rather than a bound on an adherent fraction that rises at "
            f"{takeover['share_gain_rate_per_day']:.4f}/day. What settles it is "
            f"unchanged: the adherent/stroma-contacted fraction AND the protection it "
            f"confers, both flow-cytometry questions rather than trials."
        ),
        "pattern_with_reports_067_and_068": (
            "a third variant of one defect. L10 and L6 had models that could not "
            "represent one named arm; L8 has a model that cannot represent the "
            "STRATIFICATION its own parameters describe -- it averages two rates that "
            "differ by a factor of 36.7 and scores the mean. In all three the defect was "
            "invisible while the route was judged on a point value of one parameter."
        ),
    }
