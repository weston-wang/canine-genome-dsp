"""L6 audited: the derived penetration is not wired into the verdict, and misses an arm.

``canine_onc.escape.cns_kinetics`` already replaced L6's three mutually inconsistent
assumed penetrations with one derived expression -- ``phi = 1/(1 + k_dec*tau_eq)``,
exact from two-compartment mass balance, grade ``DERIVED``. That work stands. This
module checks whether L6's *verdict* uses it, and finds four things.

**1. The derivation is not consumed.** ``lymphoma_closure_program`` imports nothing
from ``cns_kinetics``. ``_decide_l6`` hardcodes ``phi_delivered = 0.40`` and reports
"the compartment closes only once systemic kill reaches 0.225/day", and
``dominant_unknown`` likewise tabulates "L6 (CNS, at phi=0.40)". So the platform
holds a better model than its own verdict reads from -- a wiring defect, not a
modelling one, and the only one of these audits whose fix needs no new measurement.

**2. The single pivot is a point artifact, and the point flatters the route.** Under
the derived bracket ``phi in [0.19384, 0.99426]`` the pivot ``bar/phi`` spans
**0.0905 to 0.4643/day**. The backbone sweep tops out at 0.270/day, so at the
pessimistic corner of the repo's *own* derived bracket **no backbone kill in the
designed sweep closes L6 at all**. Exactly **17.43%** of the derived ``phi`` bracket
fails the requirement at the sweep top. The reported 0.225/day lands inside the
sweep because 0.40 was drawn from the comfortable part of the range, not because the
range is comfortable.

**3. The barrier-side requirement is one bench number.** Requiring ``phi >= 1/3`` at
the sweep top is exactly ``k_dec*tau_eq <= 2``, i.e. ``tau_eq <= 2.8854 * t_half``.
For the whole swept equilibration range (to 60 min) to clear it, the nitrosourea's
chemical half-life must satisfy

    t_half >= ln(2) * 60 / 2 = 20.794 min

That is a hydrolysis half-life in buffer at physiological pH and temperature -- a
bench measurement, not an animal study, and not a canine one at that. It is the
cheapest unresolved number in the whole lymphoma conjunction.

**4. The structural finding: the model cannot price the glucocorticoid arm.** The
derivation applies ``k_dec`` at the same rate in brain and plasma, and says why --
chloroethylnitrosoureas decompose *spontaneously*, by chemical hydrolysis rather
than enzymatically. Prednisolone does not. It is cleared metabolically, so its
elimination rate is emphatically **not** equal in the two compartments, and the
formula's central symmetry assumption fails for it. Yet L6's closing mechanism names
both agents -- "a lipophilic nitrosourea (nimustine) given WITH prednisolone, which
itself crosses at phi ~0.40". Half the named mechanism is therefore priced by a
model that structurally cannot apply to it, and the ``~0.40`` for prednisolone
remains one of the three assumed fractions ``cns_kinetics`` set out to retire.

This is the same shape as report 067's L10 finding: in both routes the model cannot
represent one of the two arms the closing mechanism names. There the missing piece
was an independent glutamine term; here it is a metabolically-cleared agent in a
model built for a spontaneously-decomposing one.

L6 stays PARTIAL. ``cns_kinetics`` already caps it there because ``phi`` is a
ceiling -- every omitted term (efflux, brain metabolism, binding asymmetry) reduces
it. This module does not change the status; it corrects what the status rests on.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import (
    BRAIN_EQUILIBRATION_MINUTES,
    DECOMPOSITION_HALF_LIFE_MINUTES,
    cns_penetration,
    penetration_fraction,
    pivot_equilibration_minutes,
    required_penetration,
)
from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    LYMPHOMA_BAR_PER_DAY,
)

__all__ = [
    "ASSUMED_POINT_PENETRATION",
    "GLUCOCORTICOID_ARM",
    "REQUIRED_HALF_LIFE_MINUTES",
    "PivotBracket",
    "closing_condition_in_one_group",
    "l6_audited",
    "pivot_bracket",
    "required_half_life_minutes",
    "sample_joint_cns_space",
    "the_derivation_is_not_wired_in",
    "the_model_cannot_price_the_glucocorticoid",
]

#: The value ``_decide_l6`` hardcodes, and that ``dominant_unknown`` tabulates.
ASSUMED_POINT_PENETRATION: float = 0.40


def required_half_life_minutes(
    *,
    systemic_kill_per_day: float = BACKBONE_KILL_SWEEP[1],
    tau_eq_minutes: float = BRAIN_EQUILIBRATION_MINUTES[1],
    bar: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """Chemical half-life needed so ``phi`` meets the requirement at the worst ``tau_eq``.

    From ``phi = 1/(1 + k_dec*tau_eq) >= bar/k``  with  ``k_dec = ln2/t_half``:

        t_half >= ln(2) * tau_eq / (k/bar - 1)

    Returns ``inf`` when the systemic kill does not exceed the bar at all, because then
    no penetration and no chemical lifetime suffice.
    """
    if systemic_kill_per_day <= 0 or bar <= 0:
        raise ValueError("systemic kill and bar must be positive per-day rates")
    if tau_eq_minutes <= 0:
        raise ValueError("equilibration time constant must be positive")
    headroom = systemic_kill_per_day / bar - 1.0
    if headroom <= 0.0:
        return math.inf
    return math.log(2.0) * tau_eq_minutes / headroom


#: The one bench number that settles L6's barrier side, at the top of the backbone sweep
#: and the slowest swept equilibration. A hydrolysis half-life in buffer -- not an animal study.
REQUIRED_HALF_LIFE_MINUTES: float = required_half_life_minutes()

#: Why the derived model does not reach the second arm of L6's closing mechanism.
GLUCOCORTICOID_ARM: dict = {
    "agent": "prednisolone",
    "role_in_the_closing_mechanism": (
        "named as crossing in its own right -- 'a lipophilic nitrosourea (nimustine) "
        "given WITH prednisolone, which itself crosses at phi ~0.40'"
    ),
    "assumed_penetration": ASSUMED_POINT_PENETRATION,
    "why_the_derivation_does_not_cover_it": (
        "cns_kinetics applies k_dec at the SAME rate in brain and plasma, and the "
        "module states the reason: chloroethylnitrosoureas decompose spontaneously by "
        "chemical hydrolysis rather than enzymatically. Prednisolone is cleared "
        "metabolically, predominantly hepatically, so its elimination rate is not "
        "equal in the two compartments and the symmetry the derivation rests on fails."
    ),
    "consequence": (
        "phi ~0.40 for the glucocorticoid is still one of the three assumed fractions "
        "cns_kinetics set out to retire; the derivation retired the nitrosourea's and "
        "left this one standing, while the closing mechanism depends on both."
    ),
    "what_a_corrected_model_needs": (
        "a two-compartment form with ASYMMETRIC elimination -- clearance from plasma "
        "at the systemic rate and from brain at the (much lower) local metabolic rate "
        "-- giving phi = (PS/V_b) / (PS/V_b + k_brain) rather than 1/(1 + k_dec*tau_eq). "
        "That form has no spontaneous-decomposition term at all."
    ),
    "identifiable": True,
    "what_would_determine_it": (
        "a canine unbound brain-to-plasma AUC ratio for prednisolone, which measures "
        "phi directly for this arm and needs no model"
    ),
    "not_built_here_because": (
        "k_brain for prednisolone is not reported in dogs and the asymmetric form has a "
        "second free parameter; writing either number would be invention (invariant 1)."
    ),
}


def _verdict_imports_the_derivation() -> bool:
    """Whether the verdict module actually imports the derivation, read from its source."""
    import pathlib as _pathlib

    from canine_onc.escape import lymphoma_closure_program

    source = _pathlib.Path(lymphoma_closure_program.__file__).read_text()
    return (
        "from canine_onc.escape.cns_kinetics import" in source
        or "import canine_onc.escape.cns_kinetics" in source
    )


def the_derivation_is_not_wired_in() -> dict:
    """L6's verdict reads an assumed point while the repo holds a derived bracket."""
    pen = cns_penetration()
    return {
        "derived_module": "canine_onc.escape.cns_kinetics",
        "derived_grade": "DERIVED (two-compartment mass balance, exact)",
        "derived_phi_bracket": pen.phi_bracket,
        "what_the_verdict_uses": ASSUMED_POINT_PENETRATION,
        "where": (
            "lymphoma_closure_program._decide_l6 hardcoded phi_delivered = 0.40 until report "
            "105, and dominant_unknown tabulated 'L6 (CNS, at phi=0.40)'"
        ),
        # Read from the source rather than hardcoded, so this entry cannot assert a defect
        # that has been fixed. It read False from report 068 until report 105 paid it.
        "imports_cns_kinetics": _verdict_imports_the_derivation(),
        "retired_in_report_105": (
            "PAID. `_decide_l6` now imports cns_kinetics and decides L6 on the derived phi "
            "bracket, narrowed by the measured ACNU CSF half-life bound (PMID 9754986), in "
            "place of the hardcoded point. The status did NOT change -- 1479 of 2002 samples "
            "close and the verdict stays PARAMETER_SENSITIVE -- which is what this finding "
            "predicted: the point was unrepresentative rather than wrong. Report 068's OTHER "
            "L6 finding, that the derivation cannot price prednisolone, is not paid."
        ),
        "classification": (
            "a WIRING defect, not a modelling one. Unlike every other gap these audits "
            "found, closing it needs no new measurement -- only that the verdict read "
            "the bracket the platform already derived."
        ),
        "why_it_matters": (
            "the point 0.40 sits inside the derived bracket, so it is not wrong; it is "
            "unrepresentative. A point drawn from the middle of a bracket hides that "
            "the bracket's pessimistic half puts the pivot outside the backbone sweep."
        ),
    }


@dataclass(frozen=True)
class PivotBracket:
    """L6's pivot (``bar/phi``) as a bracket rather than a single per-day figure."""

    phi_bracket: tuple[float, float]
    pivot_per_day: tuple[float, float]
    point_phi: float
    point_pivot_per_day: float
    backbone_sweep: tuple[float, float]

    def __post_init__(self) -> None:
        lo, hi = self.pivot_per_day
        if lo > hi:
            raise ValueError("pivot bracket must be ordered (lo, hi)")

    @property
    def point_pivot_inside_the_sweep(self) -> bool:
        lo, hi = self.backbone_sweep
        return lo <= self.point_pivot_per_day <= hi

    @property
    def worst_corner_exceeds_the_sweep(self) -> bool:
        """At the pessimistic phi, does NO backbone kill in the sweep close L6?"""
        return self.pivot_per_day[1] > self.backbone_sweep[1]

    @property
    def fraction_of_the_phi_bracket_that_closes(self) -> float:
        """Share of the derived phi bracket whose pivot lands at or below the sweep top."""
        phi_lo, phi_hi = self.phi_bracket
        phi_needed = required_penetration(self.backbone_sweep[1])
        if phi_needed <= phi_lo:
            return 1.0
        if phi_needed >= phi_hi:
            return 0.0
        return (phi_hi - phi_needed) / (phi_hi - phi_lo)


def pivot_bracket() -> PivotBracket:
    """The derived bracket read as a requirement on the backbone, not on the barrier."""
    pen = cns_penetration()
    phi_lo, phi_hi = pen.phi_bracket
    return PivotBracket(
        phi_bracket=pen.phi_bracket,
        pivot_per_day=(LYMPHOMA_BAR_PER_DAY / phi_hi, LYMPHOMA_BAR_PER_DAY / phi_lo),
        point_phi=ASSUMED_POINT_PENETRATION,
        point_pivot_per_day=LYMPHOMA_BAR_PER_DAY / ASSUMED_POINT_PENETRATION,
        backbone_sweep=BACKBONE_KILL_SWEEP,
    )


def closing_condition_in_one_group() -> dict:
    """``phi >= bar/k`` reduces to a bound on the dimensionless group, then on ``t_half``."""
    k_top = BACKBONE_KILL_SWEEP[1]
    phi_needed = required_penetration(k_top)
    group_ceiling = 1.0 / phi_needed - 1.0
    return {
        "requirement": "phi >= bar / systemic_kill",
        "at_the_sweep_top": {"systemic_kill_per_day": k_top, "phi_needed": phi_needed},
        "in_the_dimensionless_group": f"k_dec * tau_eq <= {group_ceiling:.4f}",
        "group_ceiling": group_ceiling,
        "in_minutes": f"tau_eq <= {group_ceiling / math.log(2.0):.4f} * t_half",
        "tau_multiple_of_half_life": group_ceiling / math.log(2.0),
        "whole_tau_range_closes_iff_half_life_at_least_minutes": REQUIRED_HALF_LIFE_MINUTES,
        "swept_half_life_range": DECOMPOSITION_HALF_LIFE_MINUTES,
        "threshold_is_inside_the_swept_range": (
            DECOMPOSITION_HALF_LIFE_MINUTES[0]
            < REQUIRED_HALF_LIFE_MINUTES
            < DECOMPOSITION_HALF_LIFE_MINUTES[1]
        ),
        "pivot_tau_at_the_worst_half_life_minutes": pivot_equilibration_minutes(
            phi_needed, DECOMPOSITION_HALF_LIFE_MINUTES[0]
        ),
        "what_settles_it": (
            "a hydrolysis half-life for the nitrosourea in buffer at physiological pH "
            "and temperature. A bench measurement, not an animal study and not a canine "
            "one -- the cheapest unresolved number in the lymphoma conjunction."
        ),
        "direction_of_error": (
            "phi is a CEILING (no efflux, no brain metabolism, no binding asymmetry), so "
            "the true required half-life is LONGER than this threshold, never shorter."
        ),
    }


def sample_joint_cns_space(*, n: int = 20000, seed: int = 0) -> dict:
    """Joint Monte Carlo over ``(tau_eq, t_half, backbone kill)``.

    ``cns_kinetics.sweep_cns_penetration`` varies ``tau_eq`` with the half-life pinned
    at its worst value and the kill pinned at the sweep top -- a deliberate slice that
    isolates the barrier. This samples all three together, which is the question the
    route actually asks, and includes both corners (report 058).
    """
    if n < 2:
        raise ValueError("n must be at least 2 so both corners can be drawn")
    rng = random.Random(seed)
    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    t_lo, t_hi = DECOMPOSITION_HALF_LIFE_MINUTES
    k_lo, k_hi = BACKBONE_KILL_SWEEP

    def closes(tau: float, t_half: float, kill: float) -> bool:
        return penetration_fraction(tau, t_half) >= required_penetration(kill)

    draws: list[tuple[float, float, float]] = [
        (tau_hi, t_lo, k_lo),  # worst corner
        (tau_lo, t_hi, k_hi),  # best corner
    ]
    draws.extend(
        (
            math.exp(rng.uniform(math.log(tau_lo), math.log(tau_hi))),
            math.exp(rng.uniform(math.log(t_lo), math.log(t_hi))),
            math.exp(rng.uniform(math.log(k_lo), math.log(k_hi))),
        )
        for _ in range(n)
    )
    closing = [d for d in draws if closes(*d)]
    return {
        "n_draws": len(draws),
        "corners_included": True,
        "closing_fraction": len(closing) / len(draws),
        "unanimous": len(closing) in (0, len(draws)),
        "verdict": (
            "ROBUSTLY_CLOSED" if len(closing) == len(draws)
            else "ROBUSTLY_OPEN" if not closing
            else "PARAMETER_SENSITIVE"
        ),
        "worst_corner_closes": closes(*draws[0]),
        "best_corner_closes": closes(*draws[1]),
        "sampling": "log-uniform on all three axes, as robustness.sweep samples one",
        "not_a_probability": (
            "no canine prior exists for any of the three, so this is the geometry of "
            "the box and is reported as a labelled sensitivity, never as the verdict."
        ),
    }


def the_model_cannot_price_the_glucocorticoid() -> dict:
    """The structural finding, with the corrected form specified and not fabricated."""
    return dict(GLUCOCORTICOID_ARM)


def l6_audited() -> dict:
    """The audit's verdict. L6 stays PARTIAL; what it rests on is corrected."""
    wiring = the_derivation_is_not_wired_in()
    bracket = pivot_bracket()
    condition = closing_condition_in_one_group()
    joint = sample_joint_cns_space()
    return {
        "status": "PARTIAL",
        "status_unchanged_by_this_audit": True,
        "derivation_consumed_by_the_verdict": wiring["imports_cns_kinetics"],
        "derived_phi_bracket": bracket.phi_bracket,
        "pivot_bracket_per_day": bracket.pivot_per_day,
        "point_pivot_per_day": bracket.point_pivot_per_day,
        "point_pivot_inside_the_sweep": bracket.point_pivot_inside_the_sweep,
        "worst_corner_exceeds_the_sweep": bracket.worst_corner_exceeds_the_sweep,
        "fraction_of_phi_bracket_that_closes": bracket.fraction_of_the_phi_bracket_that_closes,
        "required_half_life_minutes": REQUIRED_HALF_LIFE_MINUTES,
        "joint_sweep": joint,
        "four_findings": (
            (
                "1. lymphoma_closure_program imports nothing from cns_kinetics, so L6's "
                "verdict reads an assumed 0.40 while the platform holds a DERIVED bracket. "
                "That is a wiring defect and the only gap these audits found that needs no "
                "new measurement."
            ),
            (
                f"2. The single pivot is a point artifact: under the derived bracket it "
            f"spans {bracket.pivot_per_day[0]:.4f}-{bracket.pivot_per_day[1]:.4f}/day, "
            f"and the pessimistic corner exceeds the backbone sweep top of "
            f"{BACKBONE_KILL_SWEEP[1]:.3f}/day -- so at that corner no backbone kill in "
            f"the designed sweep closes L6 at all. Only "
            f"{bracket.fraction_of_the_phi_bracket_that_closes * 100:.1f}% of the "
                f"derived phi bracket clears the requirement at the sweep top."
            ),
            (
                f"3. The barrier side reduces to one bench number: closure at the sweep top "
            f"is exactly k_dec*tau_eq <= {condition['group_ceiling']:.1f}, i.e. a "
            f"chemical half-life of at least {REQUIRED_HALF_LIFE_MINUTES:.3f} min for "
                f"the whole swept equilibration range. A hydrolysis measurement in buffer."
            ),
            (
                "4. The derivation cannot price prednisolone, the second agent the closing "
            "mechanism names: k_dec is applied equally to both compartments because "
            "nitrosoureas decompose spontaneously, and a metabolically-cleared steroid "
                "breaks exactly that symmetry."
            ),
        ),
        "pattern_with_report_067": (
            "in L10 and L6 alike the model cannot represent one of the two arms its "
            "closing mechanism names -- there an independent glutamine dependency, here "
            "a metabolically-cleared agent in a model built for a spontaneously-"
            "decomposing one. Both were invisible while the route was judged on a point "
            "value of a single parameter."
        ),
        "not_promoted_because": (
            "phi is a ceiling by construction (no efflux, no brain metabolism, no "
            "binding asymmetry), the n=2 censored case reports cannot establish a "
            "population closure, and the countervailing canine data stands -- lomustine "
            "added at CNS progression did not rescue (PMID 41495378). cns_kinetics "
            "already caps this route at PARTIAL for the first reason; this audit adds "
            "that the glucocorticoid half of the mechanism is unpriced."
        ),
    }
