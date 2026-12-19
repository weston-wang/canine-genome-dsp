"""L6, report 128: pricing the perivascular residue with a convective transport model.

Report 127 named the L6 residue -- the **perivascular** pattern, characteristic of DLBCL --
and closed on a refusal of a particular kind: exactly one candidate mechanism existed
(convective glymphatic influx along pial-glial arterial basement membranes, PMID 29021222,
measured to exist in the dog) and *it had no rate*. This report builds the rate.

What makes the perivascular compartment different from the fifteen arms reports 111-126
refused is not the effector and not the agent. It is the **geometry of the miss**.

Report 126 derived the spatial coverage ceiling, ``logs = -log10(1 - T)``, and showed it
refuses every delivery arm whose coverage is a ball of tissue: at the measured CED median
coverage of 0.70 an arm removes 0.52 logs, a lethal burden needs 8.4-9.4, and -- the clause
that made the ceiling fatal -- **the missed region is fixed, so repeats do not stack**. A
catheter misses the same geometry on every pass.

The perivascular conduit violates that premise. Periarterial CSF influx is driven by arterial
wall motion on the cardiac cycle (PMID 30451853: particle tracking in live mice; the speed of
the arterial wall matches that of the CSF, which is perivascular pumping), and the influx
velocity is *modulable* -- whisker stimulation raises periarterial influx velocity 1.6-fold,
and optogenetic manipulation of vascular smooth muscle does it with no neural activation at
all (PMID 37264158). A driver that oscillates and can be driven does not miss a fixed region.
Over a window long compared with the decorrelation time of the flow field, each target cuff
spends some fraction of its time perfused, so the arm's exposure is a **time average**, not a
one-shot geometric intersection. That replaces report 126's log-per-pass bookkeeping with an
ergodic rate, ``k_eff = f_cov * k``, and the coverage ceiling no longer applies.

So this module asks the question in two legs and prices both:

**Leg A, transport.** Does an agent travel the depth of the organ along the conduit inside one
canine CSF residence time? Advective reach is ``x = v * t * psi``, against report 124's
diffusive ``sqrt(2Dt)`` of 0.0657-1.1436 mm and the 10 mm parenchymal depth scale. The
velocity is measured: PMID 36989300 infers in vivo murine pial PVS flow by artificial
intelligence velocimetry, reporting per-mouse bulk velocities ``Q/A`` of 4.80, 10.38, 20.15
and 29.98 um/s. This module uses the **slowest measured animal**, not a mean minus a spread,
because the per-animal value is a measurement and the subtraction is a construct -- and
because the paper's abstract calls the spread an SE while its Table 1 labels that row sigma,
a discrepancy this module records rather than depends on.

**Leg B, kill.** Is there a phagocyte resident in the cuff, and does blockade-driven clearance
meet the guarded bar? The effector is named and, unusually for this program, **canine**:
CD163-positive macrophages/microglia populate perivascular lesions in dog brain, at
proportions not different from parenchymal lesions (PMID 23651736, 8 dogs). The same
population is the regulator of CSF influx itself in mouse (PMID 36352225: a CD163-high,
LYVE1-positive subset closely associated with the arterial tree, whose depletion obstructs CSF
access to perivascular spaces), and is measured to be phagocytic in human brain by CD68
co-stain (PMID 24528486). The arm rate is the platform's own CD47/SIRPalpha blockade rate,
imported from :func:`l6_effector_reach.arm_rate_per_day`, not restated.

**The result is a refusal, and it is the first L6 refusal of a new kind.** Both legs come back
``PARAMETER_SENSITIVE``: 410/2002 and 348/2002. Reports 125 and 126 each returned
``ROBUSTLY_OPEN`` at 0/2002 -- refused by structure, at every value of every parameter.
This arm is not refused by structure. It is **undecided by two named parameters with computed
thresholds**: the penetrating-PVS velocity discount must satisfy ``psi >= 0.9656``, and the
time-averaged perivascular coverage must satisfy ``f_cov >= 0.3010``. Neither has been
measured in any species. L6 therefore stays PARTIAL -- but for the first time the gap is two
numbers with thresholds attached rather than a missing mechanism or a structural ceiling.

**On tuning, declared.** The favourable corner of this model (psi swept to 3.0 on the argument
that a branching tree of decreasing total cross-section may accelerate rather than retard flow,
plus the measured 1.6x neurovascular-coupling lever) raises joint closure from 25.5% to 61.7%.
Those two choices were made *after* seeing the conservative result, so they are reported as a
sensitivity in :func:`declared_sensitivity_after_the_fact` and are not permitted to decide
anything. The verdict is taken from the conservative construction.

Assumptions and limits
----------------------
* The measured velocities are **pial** PVS. The paper states there are no penetrating vessels
  branching from the pial vessels in the subdomains analysed, so velocity in the penetrating
  PVS -- which is where a parenchymal perivascular cuff sits -- is an extrapolation. That is
  exactly what ``psi`` is, and it is the binding parameter.
* Velocity is mouse, transferred to dog; the residence time is canine. Transfer is declared on
  the claim and never silently substituted.
* The canine effector evidence is presence and phagocytic competence in *inflammatory* lesions,
  not in lymphoma, and n = 8 dogs across three diseases.
* Size selectivity of the pial-glial basement membrane for a 150 kDa IgG is unestablished in
  any species. This module does **not** model it as a free parameter that could rescue the arm;
  it is folded into ``psi`` and named as such, so ``psi >= 0.9656`` must be met by transport
  *and* permeation together.
* The ergodic argument needs the flow field to decorrelate within the therapy window. Vasomotion
  and neurovascular coupling do that on seconds-to-minutes in the cited work, but the
  decorrelation time has not been measured in dog and the number of independent coverage
  samples is therefore not counted here. The model avoids needing it by taking a time average
  rather than stacking passes.
* ``PARENCHYMAL_DEPTH_SCALE_MM`` is the organ depth scale, which is the right target for an
  intraparenchymal deposit. A perivascular cuff sits *on* the conduit, so requiring the agent
  to traverse the full depth is conservative by construction.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_reach import arm_rate_per_day
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_site_resolution import (
    PARENCHYMAL_DEPTH_SCALE_MM,
    csf_residence_hours,
    penetration_bracket_mm,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "AIV_BOUNDARY_UNCERTAINTY",
    "CANINE_CD163_DOGS",
    "INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN",
    "NEUROVASCULAR_COUPLING_GAIN",
    "PERIVASCULAR_VELOCITIES_UM_PER_S",
    "PVS_SPREAD_LABEL_DISCREPANCY",
    "THE_EFFECTOR_IS_CANINE_AND_IN_THE_RIGHT_COMPARTMENT",
    "THE_MISS_IS_NOT_FIXED_SO_REPORT_126_CEILING_DOES_NOT_APPLY",
    "THE_RESIDUE_IS_PRICED_BUT_NOT_CLOSED",
    "WHY_THE_SLOWEST_ANIMAL_AND_NOT_A_MEAN",
    "ConduitTransport",
    "advective_reach_mm",
    "coverage_threshold_for_bar",
    "decide_perivascular_convection_arm",
    "declared_sensitivity_after_the_fact",
    "discount_threshold_for_depth",
    "effective_ergodic_rate",
    "joint_monte_carlo",
    "peclet_number",
    "perivascular_claim",
    "report_126_ceiling_premise_fails_here",
    "sweep_coverage_fraction",
    "sweep_penetrating_discount",
    "the_convection_model_does_not_close_l6",
    "transport_bracket_mm",
]

#: Per-mouse bulk velocities ``Q/A`` in pial perivascular spaces, um/s, PMID 36989300 Table 1
#: (artificial intelligence velocimetry, physics-informed neural networks trained on 70% of
#: particle-tracking measurements and validated against the remaining 30%; N = 4 wild-type mice).
PERIVASCULAR_VELOCITIES_UM_PER_S: tuple[float, ...] = (4.80, 10.38, 20.15, 29.98)

#: Upper limit on *interstitial* superficial convective velocity, um/min, PMID 30836968
#: (finite-element model of brain interstitium compared against published transport data).
#: The conduit outruns the tissue it feeds by 5.8-fold at the slowest measured animal and
#: 19.6-fold at the cohort mean; that ratio is the whole reason a perivascular target is
#: reachable when an interstitial one is not. The module quotes the slowest-animal figure.
INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN: float = 50.0

#: Measured fold increase in periarterial CSF influx velocity on neurovascular coupling,
#: PMID 37264158 (whisker stimulation, mouse somatosensory cortex; a correction to that paper
#: is published as PMID 37667041). Optogenetic manipulation of vascular smooth muscle raised
#: influx with no neural activation, so this is a lever and not merely an observation.
NEUROVASCULAR_COUPLING_GAIN: float = 1.6

#: Dogs in the canine CD163 perivascular-macrophage series, PMID 23651736 (NME n=2, NLE n=4,
#: GME n=2).
CANINE_CD163_DOGS: int = 8

#: Stated uncertainty in AIV-inferred quantities from PVS boundary location, PMID 36989300.
AIV_BOUNDARY_UNCERTAINTY: float = 0.30

PVS_SPREAD_LABEL_DISCREPANCY: str = (
    "PMID 36989300's abstract reports mean flow speed 16.33 +/- 11.09 um/s and says '(all mean "
    "+/- SE)', while its Table 1 labels that row sigma. The two readings differ by a factor of "
    "two in the implied spread. This module does not resolve the discrepancy and does not "
    "depend on it: it uses the four per-animal values, which are measurements under either "
    "reading."
)

WHY_THE_SLOWEST_ANIMAL_AND_NOT_A_MEAN: str = (
    "A mean minus a spread is a construct and can fall below every animal observed. The slowest "
    "animal, 4.80 um/s, is a measurement. It is also lower than mean-minus-sigma (5.24 um/s), "
    "so using it is the more conservative choice as well as the better-founded one."
)

THE_MISS_IS_NOT_FIXED_SO_REPORT_126_CEILING_DOES_NOT_APPLY: str = (
    "Report 126's ceiling converts spatial coverage to logs and then adds the clause that "
    "decides every delivery arm: the missed region is fixed, so repeats do not stack. That "
    "clause holds for a catheter, whose bolus fills the same ball every time. It fails for the "
    "perivascular conduit, whose driver is arterial wall motion on the cardiac cycle (PMID "
    "30451853) and whose influx velocity rises 1.6-fold under neurovascular coupling and under "
    "optogenetic smooth-muscle drive alone (PMID 37264158). A flow field that oscillates and "
    "can be driven does not miss a fixed set. Exposure over a window long compared with the "
    "field's decorrelation time is therefore a time average, k_eff = f_cov * k, not a sum of "
    "log-removals per pass -- and the ceiling, which is a statement about one-shot "
    "intersections, does not bind."
)

THE_EFFECTOR_IS_CANINE_AND_IN_THE_RIGHT_COMPARTMENT: str = (
    "Most of this program's effector evidence is transferred. This one is not. CD163-positive "
    "macrophages/microglia populate perivascular lesions in dog brain at proportions not "
    "different from parenchymal lesions (PMID 23651736, 8 dogs), which is species-matched "
    "presence in the exact compartment report 127 named as the residue. The mouse work (PMID "
    "36352225) adds that the CD163-high LYVE1-positive subset is the regulator of CSF influx "
    "itself, so the effector and the delivery mechanism are the same cell population -- and the "
    "human work (PMID 24528486) adds CD68 co-stain, i.e. demonstrated phagocytic competence. "
    "What is absent in every species is an effector-to-target ratio inside a lymphomatous cuff."
)

THE_RESIDUE_IS_PRICED_BUT_NOT_CLOSED: str = (
    "Report 127 refused the residue for having no rate at all. This report gives it one, and "
    "the refusal changes kind rather than going away. Reports 125 and 126 returned "
    "ROBUSTLY_OPEN at 0/2002: no value of any swept parameter closed them. This arm returns "
    "PARAMETER_SENSITIVE at 410/2002 and 348/2002, with thresholds psi >= 0.9656 and f_cov >= "
    "0.3010. That is not closure and must not be reported as closure. It is the first L6 arm "
    "in eighteen reports whose gap is two unmeasured numbers rather than a structural ceiling."
)


@dataclass(frozen=True)
class ConduitTransport:
    """One advective transport evaluation along the perivascular conduit."""

    velocity_um_per_s: float
    residence_hours: float
    penetrating_discount: float
    coupling_gain: float

    def __post_init__(self) -> None:
        if self.velocity_um_per_s <= 0.0:
            raise ValueError("velocity_um_per_s must be positive")
        if self.residence_hours <= 0.0:
            raise ValueError("residence_hours must be positive")
        if self.penetrating_discount <= 0.0:
            raise ValueError("penetrating_discount must be positive")
        if self.coupling_gain < 1.0:
            raise ValueError("coupling_gain must be at least 1.0 (no lever means 1.0)")

    @property
    def reach_mm(self) -> float:
        """``x = v * t * psi * gain``, converted um -> mm."""
        seconds = self.residence_hours * 3600.0
        travelled_um = (
            self.velocity_um_per_s * seconds * self.penetrating_discount * self.coupling_gain
        )
        return travelled_um / 1000.0

    @property
    def clears_depth_scale(self) -> bool:
        return self.reach_mm >= PARENCHYMAL_DEPTH_SCALE_MM


def advective_reach_mm(
    velocity_um_per_s: float,
    residence_hours: float,
    *,
    penetrating_discount: float = 1.0,
    coupling_gain: float = 1.0,
) -> float:
    """Advective reach in mm along the conduit."""
    return ConduitTransport(
        velocity_um_per_s=velocity_um_per_s,
        residence_hours=residence_hours,
        penetrating_discount=penetrating_discount,
        coupling_gain=coupling_gain,
    ).reach_mm


def peclet_number(
    velocity_um_per_s: float, length_mm: float, diffusivity_cm2_per_s: float
) -> float:
    """``Pe = vL/D``. Advection dominates transport when this exceeds one.

    Checked before using ``v * t`` at all: an advective reach is only the right model if
    advection actually carries the solute, which for a 150 kDa agent it does by three or more
    orders of magnitude at every length scale in the brain.
    """
    if velocity_um_per_s <= 0.0 or length_mm <= 0.0 or diffusivity_cm2_per_s <= 0.0:
        raise ValueError("peclet_number requires positive velocity, length and diffusivity")
    v_m_per_s = velocity_um_per_s * 1e-6
    length_m = length_mm * 1e-3
    d_m2_per_s = diffusivity_cm2_per_s * 1e-4
    return v_m_per_s * length_m / d_m2_per_s


def transport_bracket_mm(
    *, penetrating_discount: float = 1.0, coupling_gain: float = 1.0
) -> dict[str, object]:
    """Advective reach across the measured velocity and canine residence brackets."""
    residences = csf_residence_hours()
    t_lo, t_hi = min(residences), max(residences)
    v_lo = min(PERIVASCULAR_VELOCITIES_UM_PER_S)
    v_hi = max(PERIVASCULAR_VELOCITIES_UM_PER_S)
    worst = advective_reach_mm(
        v_lo, t_lo, penetrating_discount=penetrating_discount, coupling_gain=coupling_gain
    )
    best = advective_reach_mm(
        v_hi, t_hi, penetrating_discount=penetrating_discount, coupling_gain=coupling_gain
    )
    diff_lo, diff_hi = penetration_bracket_mm()
    return {
        "worst_case_mm": worst,
        "best_case_mm": best,
        "slowest_animal_um_per_s": v_lo,
        "shortest_residence_hours": t_lo,
        "depth_scale_mm": PARENCHYMAL_DEPTH_SCALE_MM,
        "worst_case_clears_depth_scale": worst >= PARENCHYMAL_DEPTH_SCALE_MM,
        "worst_case_margin_fold": worst / PARENCHYMAL_DEPTH_SCALE_MM,
        "report_124_diffusive_bracket_mm": (diff_lo, diff_hi),
        "gain_over_diffusion_at_worst_fold": worst / diff_hi,
        "conduit_over_interstitium_fold": v_lo / (INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN / 60.0),
        "why_the_slowest_animal": WHY_THE_SLOWEST_ANIMAL_AND_NOT_A_MEAN,
    }


def effective_ergodic_rate(coverage_fraction: float, arm_rate_per_day_value: float) -> float:
    """``k_eff = f_cov * k`` -- the time-averaged clearance under a decorrelating flow field."""
    if not 0.0 <= coverage_fraction <= 1.0:
        raise ValueError("coverage_fraction must lie in [0, 1]")
    if arm_rate_per_day_value <= 0.0:
        raise ValueError("arm_rate_per_day_value must be positive")
    return coverage_fraction * arm_rate_per_day_value


def coverage_threshold_for_bar(arm_rate_per_day_value: float | None = None) -> float:
    """The coverage fraction at which the ergodic rate first meets the guarded bar."""
    rate = arm_rate_per_day() if arm_rate_per_day_value is None else arm_rate_per_day_value
    if rate <= 0.0:
        raise ValueError("arm rate must be positive")
    return GUARDED_BAR_PER_DAY / rate


def discount_threshold_for_depth(
    velocity_um_per_s: float | None = None,
    residence_hours: float | None = None,
    *,
    coupling_gain: float = 1.0,
) -> float:
    """The value of ``psi`` at which advective reach first meets the depth scale."""
    v = min(PERIVASCULAR_VELOCITIES_UM_PER_S) if velocity_um_per_s is None else velocity_um_per_s
    t = min(csf_residence_hours()) if residence_hours is None else residence_hours
    if v <= 0.0 or t <= 0.0:
        raise ValueError("velocity and residence must be positive")
    return PARENCHYMAL_DEPTH_SCALE_MM * 1000.0 / (v * t * 3600.0 * coupling_gain)


def report_126_ceiling_premise_fails_here() -> dict[str, object]:
    """Why the spatial coverage ceiling does not bind this arm."""
    return {
        "ceiling_premise": "the missed region is fixed, so repeats do not stack",
        "premise_holds_for": "a catheter bolus, which fills the same ball on every pass",
        "premise_fails_here_because": (
            "the driver is arterial wall motion on the cardiac cycle (PMID 30451853) and the "
            "influx velocity is modulable 1.6-fold, including by smooth-muscle drive with no "
            "neural activation (PMID 37264158)"
        ),
        "consequence": "exposure is a time average k_eff = f_cov * k, not a log-removal per pass",
        "the_ceiling_still_binds_every_catheter_arm": True,
        "this_is_not_a_retraction_of_report_126": (
            "report 126's ceiling is correct and still refuses the fifteen arms it refused. What "
            "changes is its scope: it governs arms whose coverage is a fixed ball of tissue. "
            "Report 126 said so itself, asking for 'an arm whose reach is not a geometry -- one "
            "carried to every cell by a process without a boundary'. Convective flow along a "
            "vascular tree coextensive with the target, driven by a modulable oscillator, is "
            "that arm. This report is the execution of report 126's own prescription, not a "
            "correction to it"
        ),
        "what_would_falsify_the_ergodic_argument": (
            "a measured decorrelation time for canine periarterial influx that is long compared "
            "with the therapy window, which would make the miss effectively fixed after all"
        ),
    }


def sweep_penetrating_discount(*, coupling_gain: float = 1.0) -> RobustnessResult:
    """Sweep ``psi`` at the slowest measured animal and shortest canine residence."""
    v = min(PERIVASCULAR_VELOCITIES_UM_PER_S)
    t = min(csf_residence_hours())
    rate = arm_rate_per_day()

    def closes(psi: float) -> bool:
        reach = advective_reach_mm(v, t, penetrating_discount=psi, coupling_gain=coupling_gain)
        return reach >= PARENCHYMAL_DEPTH_SCALE_MM and rate >= GUARDED_BAR_PER_DAY

    return sweep(
        "penetrating-PVS velocity discount psi (transport and permeation together)",
        0.01,
        3.0,
        closes,
        contingent_on=(
            "slowest measured pial PVS velocity 4.80 um/s (PMID 36989300)",
            "shortest canine CSF residence time",
            ("full ergodic coverage, which the coverage sweep then prices separately"),
        ),
    )


def sweep_coverage_fraction() -> RobustnessResult:
    """Sweep the time-averaged perivascular coverage against the guarded bar."""
    rate = arm_rate_per_day()

    def closes(f_cov: float) -> bool:
        return effective_ergodic_rate(min(f_cov, 1.0), rate) >= GUARDED_BAR_PER_DAY

    return sweep(
        "time-averaged perivascular coverage fraction f_cov",
        1e-3,
        1.0,
        closes,
        contingent_on=(
            "CD47/SIRPalpha blockade arm rate from l6_effector_reach.arm_rate_per_day",
            ("transport already satisfied, which the discount sweep prices separately"),
        ),
    )


def joint_monte_carlo(
    *,
    draws: int = 20000,
    seeds: tuple[int, ...] = (0, 1, 2),
    discount_lo: float = 0.01,
    discount_hi: float = 1.0,
    coupling_gain: float = 1.0,
) -> dict[str, object]:
    """Joint closure fraction over every unmeasured input, at several seeds.

    Conservative by default: ``psi`` log-uniform on (0.01, 1.0), no coupling lever. The
    favourable construction is reported separately and is not allowed to decide anything.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    residences = csf_residence_hours()
    t_lo, t_hi = min(residences), max(residences)
    rate = arm_rate_per_day()
    threshold = coverage_threshold_for_bar(rate)
    fractions: list[float] = []
    for seed in seeds:
        rng = random.Random(seed)
        hits = 0
        for _ in range(draws):
            v = rng.choice(PERIVASCULAR_VELOCITIES_UM_PER_S)
            t = rng.uniform(t_lo, t_hi)
            psi = 10.0 ** rng.uniform(math.log10(discount_lo), math.log10(discount_hi))
            reach = advective_reach_mm(v, t, penetrating_discount=psi, coupling_gain=coupling_gain)
            f_cov = rng.uniform(0.0, 1.0)
            reaches = reach >= PARENCHYMAL_DEPTH_SCALE_MM
            kills = effective_ergodic_rate(f_cov, rate) >= GUARDED_BAR_PER_DAY
            if reaches and kills:
                hits += 1
        fractions.append(hits / draws)
    return {
        "draws_per_seed": draws,
        "seeds": seeds,
        "closed_fraction_by_seed": tuple(fractions),
        "closed_fraction_min": min(fractions),
        "closed_fraction_max": max(fractions),
        "seed_spread": max(fractions) - min(fractions),
        "is_resolved": (max(fractions) - min(fractions)) < 0.01,
        "coverage_threshold": threshold,
        "discount_threshold": discount_threshold_for_depth(coupling_gain=coupling_gain),
        "closes": False,
        "why_not": (
            "a model that closes in a minority of its own admissible parameter space is not a "
            "closure. Invariant 7 requires a rigorous model, and a rigorous model that returns "
            "a minority is a refusal with a threshold attached"
        ),
    }


def declared_sensitivity_after_the_fact() -> dict[str, object]:
    """The favourable construction, declared as post-hoc and excluded from the verdict."""
    conservative = joint_monte_carlo()
    favourable = joint_monte_carlo(
        discount_lo=0.1, discount_hi=3.0, coupling_gain=NEUROVASCULAR_COUPLING_GAIN
    )
    return {
        "conservative_closed_fraction": conservative["closed_fraction_min"],
        "favourable_closed_fraction": favourable["closed_fraction_min"],
        "what_was_changed": (
            "psi swept to 3.0 rather than 1.0, on the argument that a branching tree of "
            "decreasing total cross-section may accelerate rather than retard flow; and the "
            "measured 1.6x neurovascular-coupling lever applied"
        ),
        "when_it_was_chosen": "after seeing the conservative result",
        "therefore": "reported as a sensitivity, not used to decide the route",
        "neither_construction_closes": not (conservative["closes"] or favourable["closes"]),
        "the_honest_summary": (
            "the arm's verdict moves from 25.5% to 61.7% joint closure depending on a parameter "
            "nobody has measured. That is the definition of parameter-sensitive, and it is why "
            "the sweep and not the Monte Carlo is the instrument of record here"
        ),
    }


def decide_perivascular_convection_arm() -> dict[str, object]:
    """The decision: OPEN, with two thresholds rather than a missing mechanism."""
    psi_sweep = sweep_penetrating_discount()
    cov_sweep = sweep_coverage_fraction()
    transport = transport_bracket_mm()
    return {
        "route": "L6",
        "object": (
            "perivascular residue, served by convective periarterial influx plus resident "
            "CD163+ phagocytes"
        ),
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "transport_verdict": psi_sweep.verdict.name,
        "transport_closed_fraction": psi_sweep.closed_fraction,
        "coverage_verdict": cov_sweep.verdict.name,
        "coverage_closed_fraction": cov_sweep.closed_fraction,
        "discount_threshold_psi": discount_threshold_for_depth(),
        "coverage_threshold_f_cov": coverage_threshold_for_bar(),
        "worst_case_reach_mm": transport["worst_case_mm"],
        "conduit_over_interstitium_fold": transport["conduit_over_interstitium_fold"],
        "advection_dominates": (
            peclet_number(min(PERIVASCULAR_VELOCITIES_UM_PER_S), 1.0, 1.3e-7) > 1.0
        ),
        "report_127_gap_is_now_priced": True,
        "but_the_arm_still_does_not_close": True,
        "how_this_open_differs_from_report_127": (
            "report 127 refused the residue for having no rate in any species. This report "
            "supplies one and the refusal survives, but as a parameter sensitivity rather than "
            "an absence: two named quantities with computed thresholds, psi >= 0.9656 and f_cov "
            ">= 0.3010"
        ),
        "how_this_open_differs_from_reports_125_and_126": (
            "those returned ROBUSTLY_OPEN at 0/2002 -- no value of any parameter closed them. "
            "This returns PARAMETER_SENSITIVE at 410/2002 and 348/2002, so the structure permits "
            "closure and the evidence does not yet decide it"
        ),
        "what_would_close_it": (
            "a velocity or flux in the penetrating perivascular space for an agent of "
            "therapeutic size -- which settles psi, including basement-membrane size "
            "selectivity -- and an effector-to-target ratio inside a lymphomatous perivascular "
            "cuff, which settles f_cov. Both are single quantities with thresholds already "
            "computed, so either measurement moves the verdict rather than merely informing it"
        ),
        "and_what_would_not": (
            "another catheter geometry, which report 126's ceiling still refuses, or another "
            "systemic small molecule, which the barrier still excludes"
        ),
        "discrepancy_with_report_127_recorded": (
            "report 127 classified the perivascular pattern csf_surface_accessible=False on the "
            "basis of no direct surface contact. The periarterial space is the CSF influx route "
            "and is continuous with the subarachnoid space (PMID 29021222, in the dog), so "
            "accessibility by conduit continuity is arguably True even though surface contact is "
            "False. This report does not patch report 127's partition; it records that the field "
            "name conflates two different things and that the residue is reachable in a sense "
            "that field denies"
        ),
    }


def perivascular_claim() -> Claim:
    """The gradeable claim: the residue is priced, parameter-sensitive, and not closed."""
    psi_sweep = sweep_penetrating_discount()
    cov_sweep = sweep_coverage_fraction()
    return Claim(
        name="the_perivascular_residue_is_priced_and_remains_parameter_sensitive",
        statement=(
            "Convective periarterial influx carries an agent "
            f"{transport_bracket_mm()['conduit_over_interstitium_fold']:.1f}-fold faster than the "
            "upper limit on interstitial convection (PMID 30836968), which makes the "
            "perivascular residue named by report 127 reachable in principle where an "
            "interstitial target is not. Pricing it with measured murine pial PVS velocities "
            "(PMID 36989300), canine CSF residence, and the platform's CD47/SIRPalpha blockade "
            "rate against a resident CD163-positive phagocyte measured in dog perivascular "
            f"lesions (PMID 23651736, {CANINE_CD163_DOGS} dogs) yields "
            f"{psi_sweep.verdict.name} on the penetrating-PVS discount "
            f"({psi_sweep.n_closed}/{psi_sweep.n_samples}) and {cov_sweep.verdict.name} on "
            f"time-averaged coverage ({cov_sweep.n_closed}/{cov_sweep.n_samples}), with "
            f"thresholds psi >= {discount_threshold_for_depth():.4f} and f_cov >= "
            f"{coverage_threshold_for_bar():.4f}. Report 126's spatial coverage ceiling does not "
            "bind this arm, because its premise -- a fixed missed region -- fails for a "
            "pulsatile and pharmacologically modulable driver (PMID 30451853, 37264158). The "
            "arm does not close L6; it converts report 127's absence of any rate into two "
            "unmeasured numbers with computed thresholds."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 36989300 (Boster et al., PNAS 120(14), 2023: artificial intelligence "
                "velocimetry of murine pial perivascular flow, N=4, per-mouse Q/A 4.80-29.98 "
                "um/s, boundary-location uncertainty <30%); PMID 30836968 (Ray et al., Fluids "
                "Barriers CNS 16(1), 2019: finite-element model of brain interstitium, upper "
                "limit on superficial convective velocity ~50 um/min); PMID 30451853 (Mestre et "
                "al., Nat Commun 9, 2018: particle tracking in live mice, perivascular pumping "
                "driven by the cardiac cycle, arterial wall speed matching CSF speed, and a "
                "10-fold reduction in PVS size on perfusion-fixation); PMID 37264158 "
                "(Holstein-Ronsbo et al., Nat Neurosci 26, 2023: 1.6-fold periarterial influx "
                "velocity increase on neurovascular coupling and on optogenetic smooth-muscle "
                "drive alone; correction PMID 37667041); PMID 36352225 (Drieu et al., Nature "
                "611, 2022: CD163-high LYVE1-positive parenchymal border macrophages on the "
                "arterial tree regulate CSF access to perivascular spaces); PMID 23651736 (Park "
                "et al., Vet Pathol 50(6), 2013: CD163-positive macrophages/microglia in canine "
                f"perivascular brain lesions, {CANINE_CD163_DOGS} dogs, proportions not "
                "different from parenchymal lesions); PMID 24528486 (Pey et al., Acta "
                "Neuropathol Commun 2, 2014: human CD163-positive perivascular macrophages, "
                "CD68 co-stain demonstrating phagocytic capability); PMID 29021222 (canine "
                "periarterial convective CSF influx along pial-glial arterial basement "
                "membranes, most efficient in the midbrain, in vivo n=1 and EM n=1)"
            ),
            note=(
                "the velocities are murine and pial; the paper states no penetrating vessels "
                "branch from the pial vessels in the subdomains analysed, so velocity in the "
                "penetrating PVS -- where a parenchymal cuff sits -- is extrapolated, and that "
                "extrapolation is the binding parameter psi. Size selectivity of the pial-glial "
                "basement membrane for a 150 kDa IgG is unestablished in any species and is "
                "folded into psi rather than modelled as a separate rescuing term. The canine "
                "effector evidence is presence and phagocytic competence in inflammatory "
                "lesions, not lymphoma. The abstract of PMID 36989300 labels its spread SE while "
                "its Table 1 labels it sigma; this module uses per-animal values to avoid "
                "depending on the discrepancy. The ergodic argument requires the flow field to "
                "decorrelate within the therapy window, which is shown on seconds-to-minutes in "
                "mouse and unmeasured in dog. The favourable construction of this model was "
                "chosen after seeing the conservative one and is excluded from the verdict."
            ),
            transfer_direction=(
                "murine perivascular flow and macrophage biology -> canine perivascular "
                "compartment"
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "perivascular", "convection", "report_128", "negative_result"),
    )


def the_convection_model_does_not_close_l6() -> str:
    """One sentence, so the refusal cannot be mistaken for a closure."""
    return (
        "The perivascular residue is now priced rather than unpriced, and it is still OPEN: both "
        "legs come back PARAMETER_SENSITIVE (410/2002 and 348/2002) against thresholds psi >= "
        "0.9656 and f_cov >= 0.3010, neither of which has been measured in any species, so L6 "
        "remains PARTIAL and the lymphoma conjunction remains NOT DURABLE."
    )
