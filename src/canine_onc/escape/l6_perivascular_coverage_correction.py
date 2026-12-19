"""L6, report 129: report 128 double-counted penetration depth, and the corrected threshold.

Report 128 priced the perivascular residue and returned PARAMETER_SENSITIVE on two legs,
with a binding threshold of ``psi >= 0.9656`` on the penetrating-PVS velocity discount. That
threshold is wrong, and this module corrects it. The correction is to the platform's own
arithmetic, not to any measurement.

**The defect.** Report 128 imposed two conditions and treated them as independent:

1. a binary transport gate -- advective reach must meet ``PARENCHYMAL_DEPTH_SCALE_MM``; and
2. a coverage fraction ``f_cov``, swept separately, entering the kill rate as
   ``k_eff = f_cov * k``.

Those are the same physical quantity entered twice. The perivascular target is distributed
*along a branching conduit*, so an agent that penetrates to depth ``x`` reaches every cuff
within ``x`` of the surface and no others. Penetration depth **is** what sets coverage. Report
128's own docstring called the full-depth requirement "conservative by construction"; it is not
merely conservative, it is a double count, because partial penetration was credited with
nothing and then multiplied by a coverage term as well.

**The correction.** Cuff density tracks vascular length density, which for a space-filling
arterial tree is approximately uniform per unit tissue volume. The fraction of targets reached
by penetration ``x`` into a tissue sphere of radius ``R`` is therefore the volume fraction of
the shell of thickness ``x``:

``f_cov(x, R) = 1 - ((R - x) / R)**3`` for ``0 < x < R``.

One quantity, one gate. Inverting it at the unchanged kill threshold ``f_cov >= 0.3010`` gives
a required penetration of **1.125 mm** at ``R = 10 mm`` rather than the full 10 mm, and the
binding transport threshold falls from ``psi >= 0.9656`` to ``psi >= 0.1086`` -- **8.9-fold
relief, 0.95 decades**.

**And psi should not be swept blindly either.** Bulk velocity along a branching conduit is set
by continuity: ``v = Q/A``, so velocity falls as total cross-sectional area grows distally.
Murray's law for a symmetric bifurcation with exponent 3 gives daughter/parent diameter
``2**(-1/3) = 0.7937``, hence per generation:

* PVS area proportional to ``d**2`` (annular gap scaling with calibre): area x1.2599, velocity
  **x0.7937**;
* PVS area proportional to ``d**1`` (constant annular gap): area x1.5874, velocity **x0.6300**.

So ``psi = ratio**n`` for ``n`` generations from the pial surface, and the uncertainty becomes
two structural quantities -- a generation count and an area-scaling exponent -- instead of an
unbounded discount.

**The result is still a refusal.** Closure holds across a wide and physically ordinary region
(proportional-annulus scaling out to roughly eight generations at ``R = 10 mm``) and fails
across another (constant-gap scaling beyond four generations, or large ``R``). Neither the
canine periarterial generation count to a lymphomatous cuff, nor the PVS area-scaling exponent,
nor the tissue radius has been measured. **L6 remains PARTIAL.**

**What is NOT claimed.** This module does not assert a canine brain radius. PMID 31467332
measured brain length, width and total volume across 286 canine MRI scans spanning a 40-fold
body-weight range (1.2-97.0 kg), but the numeric values live in that paper's Figure 1e and
supplementary data files, which were not retrievable as text. Rather than invent a radius, this
module sweeps ``R`` and anchors its lower end at the platform's own
``PARENCHYMAL_DEPTH_SCALE_MM``. The 40-fold size range is itself the argument for sweeping
rather than fixing it.

Assumptions and limits
----------------------
* Uniform cuff density per unit tissue volume. If perivascular lymphoma preferentially seeds
  deep structures, the shell model over-credits the arm; if it seeds superficially, it
  under-credits. Canine data on the depth distribution of perivascular cuffs was not found.
* Murray's law is established for blood flow in the vessel lumen. Extending it to the
  perivascular annulus requires the area-scaling exponent, which is unmeasured; both bounding
  cases are carried rather than one being chosen.
* Symmetric bifurcation. Real trees branch asymmetrically, which spreads velocity across
  daughters rather than halving it evenly; the effect on the mean is second-order and is not
  modelled.
* The kill threshold ``f_cov >= 0.3010`` is unchanged from report 128 and still rests on the
  platform's CD47/SIRPalpha arm rate against an unmeasured effector-to-target ratio in a
  lymphomatous cuff.
* Basement-membrane size selectivity for a 150 kDa IgG remains folded into ``psi``, so the
  generation count must absorb permeation loss as well as velocity loss.
* Report 128 is **not** rewritten. Its published threshold stands in the record as what the
  double-counted model gave; this module supersedes it and says so.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_reach import arm_rate_per_day
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_perivascular_convection_model import (
    PERIVASCULAR_VELOCITIES_UM_PER_S,
    coverage_threshold_for_bar,
    discount_threshold_for_depth,
)
from canine_onc.escape.l6_site_resolution import (
    PARENCHYMAL_DEPTH_SCALE_MM,
    csf_residence_hours,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "AREA_EXPONENT_CASES",
    "GENERATION_SWEEP",
    "MURRAY_DIAMETER_RATIO",
    "MURRAY_EXPONENT",
    "NO_CANINE_BRAIN_RADIUS_IS_ASSERTED",
    "PENETRATION_DEPTH_IS_COVERAGE_NOT_A_SEPARATE_GATE",
    "RZECHORZEK_BODY_WEIGHT_RANGE_KG",
    "RZECHORZEK_SCANS",
    "THE_CORRECTION_IS_TO_OUR_OWN_ARITHMETIC",
    "TISSUE_RADIUS_SWEEP_MM",
    "CoverageCell",
    "closure_grid",
    "corrected_claim",
    "corrected_discount_threshold",
    "decide_corrected_perivascular_arm",
    "depth_required_for_coverage",
    "generations_affordable",
    "murray_velocity_ratio_per_generation",
    "psi_from_generations",
    "reach_at_unit_discount_mm",
    "report_128_transport_leg_was_double_counted",
    "shell_coverage_fraction",
    "sweep_generation_count",
    "sweep_tissue_radius",
    "the_corrected_model_does_not_close_l6",
]

#: Murray's law exponent for a vascular bifurcation: ``d_parent**3 = sum(d_daughter**3)``.
MURRAY_EXPONENT: float = 3.0

#: Daughter/parent diameter ratio for a symmetric bifurcation under Murray's law.
MURRAY_DIAMETER_RATIO: float = 2.0 ** (-1.0 / MURRAY_EXPONENT)

#: The two bounding assumptions for how perivascular annulus area scales with vessel calibre.
#: Neither is measured; both are carried, and the verdict is reported under each.
AREA_EXPONENT_CASES: tuple[tuple[float, str], ...] = (
    (2.0, "annular gap scales with calibre (PVS area ~ d**2)"),
    (1.0, "constant annular gap (PVS area ~ d**1)"),
)

#: Generations from the pial surface to a perivascular cuff. Unmeasured in dog; swept.
GENERATION_SWEEP: tuple[float, float] = (1.0, 20.0)

#: Tissue radius over which coverage is computed, mm. Lower end anchored at the platform's own
#: parenchymal depth scale; upper end left wide because canine brain size varies ~40-fold.
TISSUE_RADIUS_SWEEP_MM: tuple[float, float] = (PARENCHYMAL_DEPTH_SCALE_MM, 40.0)

#: Canine brain MRI scans in PMID 31467332 (morphometry measured, values not retrievable as text).
RZECHORZEK_SCANS: int = 286

#: Body-weight range of that cohort, kg -- the argument for sweeping the radius, not fixing it.
RZECHORZEK_BODY_WEIGHT_RANGE_KG: tuple[float, float] = (1.2, 97.0)

PENETRATION_DEPTH_IS_COVERAGE_NOT_A_SEPARATE_GATE: str = (
    "Report 128 required the agent to traverse the full parenchymal depth scale AND then "
    "multiplied by an independently swept coverage fraction. Those are one quantity, not two: "
    "the target is distributed along a branching conduit, so an agent penetrating to depth x "
    "reaches exactly the cuffs within x of the surface. Crediting partial penetration with "
    "nothing, and then applying a coverage term on top, counts the same limitation twice."
)

THE_CORRECTION_IS_TO_OUR_OWN_ARITHMETIC: str = (
    "No measurement changed between report 128 and this one. The velocities, the canine "
    "residence time, the arm rate and the guarded bar are identical. What changed is that the "
    "model stopped counting penetration depth twice, which moves the binding threshold from "
    "psi >= 0.9656 to psi >= 0.1086 -- 8.9-fold, 0.95 decades. A platform that reports a "
    "threshold an order of magnitude too strict refuses arms it should have been testing."
)

NO_CANINE_BRAIN_RADIUS_IS_ASSERTED: str = (
    "PMID 31467332 measured brain length, width and total volume across 286 canine MRI scans "
    "spanning body weights of 1.2-97.0 kg, but the numeric values are in its Figure 1e and "
    "supplementary data files and were not retrievable as text. This module therefore asserts "
    "no canine brain radius. It sweeps R, anchoring the lower end at the platform's own "
    "parenchymal depth scale. The cohort's 40-fold size range is itself the reason a single "
    "radius would be the wrong object to state."
)


@dataclass(frozen=True)
class CoverageCell:
    """One cell of the closure grid: generations x tissue radius, under one area exponent."""

    generations: float
    tissue_radius_mm: float
    area_exponent: float
    penetration_mm: float
    coverage_fraction: float
    effective_rate_per_day: float

    def __post_init__(self) -> None:
        if self.generations <= 0.0:
            raise ValueError("generations must be positive")
        if self.tissue_radius_mm <= 0.0:
            raise ValueError("tissue_radius_mm must be positive")
        if self.area_exponent <= 0.0:
            raise ValueError("area_exponent must be positive")

    @property
    def meets_bar(self) -> bool:
        return self.effective_rate_per_day >= GUARDED_BAR_PER_DAY


def shell_coverage_fraction(penetration_mm: float, tissue_radius_mm: float) -> float:
    """Fraction of a space-filling vascular tree within ``penetration_mm`` of the surface.

    ``1 - ((R - x)/R)**3`` -- the volume fraction of a shell of thickness ``x`` in a sphere of
    radius ``R``, which is the reached fraction when cuff density tracks vascular length
    density and that is uniform per unit tissue volume.
    """
    if tissue_radius_mm <= 0.0:
        raise ValueError("tissue_radius_mm must be positive")
    if penetration_mm <= 0.0:
        return 0.0
    if penetration_mm >= tissue_radius_mm:
        return 1.0
    return 1.0 - ((tissue_radius_mm - penetration_mm) / tissue_radius_mm) ** 3


def depth_required_for_coverage(coverage_fraction: float, tissue_radius_mm: float) -> float:
    """Invert :func:`shell_coverage_fraction` -- the penetration a coverage target demands."""
    if not 0.0 < coverage_fraction < 1.0:
        raise ValueError("coverage_fraction must lie strictly in (0, 1)")
    if tissue_radius_mm <= 0.0:
        raise ValueError("tissue_radius_mm must be positive")
    return tissue_radius_mm * (1.0 - (1.0 - coverage_fraction) ** (1.0 / 3.0))


def murray_velocity_ratio_per_generation(area_exponent: float) -> float:
    """Bulk-velocity ratio per bifurcation, from continuity and Murray's law.

    Total daughter area / parent area is ``2 * ratio**p`` for diameter ratio ``ratio`` and
    PVS-area exponent ``p``; velocity is the reciprocal because volume flow is conserved.
    """
    if area_exponent <= 0.0:
        raise ValueError("area_exponent must be positive")
    return 1.0 / (2.0 * MURRAY_DIAMETER_RATIO**area_exponent)


def psi_from_generations(generations: float, area_exponent: float) -> float:
    """``psi = ratio**n`` -- the velocity discount after ``n`` bifurcations."""
    if generations < 0.0:
        raise ValueError("generations must be non-negative")
    return murray_velocity_ratio_per_generation(area_exponent) ** generations


def reach_at_unit_discount_mm() -> float:
    """Advective reach at ``psi = 1``: slowest measured animal, shortest canine residence."""
    v = min(PERIVASCULAR_VELOCITIES_UM_PER_S)
    t = min(csf_residence_hours())
    return v * t * 3600.0 / 1000.0


def corrected_discount_threshold(tissue_radius_mm: float = PARENCHYMAL_DEPTH_SCALE_MM) -> float:
    """The corrected binding threshold on ``psi``, with coverage derived from depth."""
    required_depth = depth_required_for_coverage(coverage_threshold_for_bar(), tissue_radius_mm)
    return required_depth / reach_at_unit_discount_mm()


def generations_affordable(
    area_exponent: float, tissue_radius_mm: float = PARENCHYMAL_DEPTH_SCALE_MM
) -> float:
    """How many bifurcations the arm can absorb and still meet the bar."""
    psi_star = corrected_discount_threshold(tissue_radius_mm)
    if psi_star >= 1.0:
        return 0.0
    return math.log(psi_star) / math.log(murray_velocity_ratio_per_generation(area_exponent))


def closure_grid(
    generations: tuple[float, ...] = (2.0, 4.0, 6.0, 8.0, 10.0, 12.0),
    radii_mm: tuple[float, ...] = (10.0, 15.0, 20.0, 25.0, 30.0),
) -> dict[str, object]:
    """The full grid: generations x tissue radius, under both area exponents."""
    rate = arm_rate_per_day()
    x_full = reach_at_unit_discount_mm()
    cells: list[CoverageCell] = []
    for exponent, _label in AREA_EXPONENT_CASES:
        for n in generations:
            psi = psi_from_generations(n, exponent)
            x = x_full * psi
            for radius in radii_mm:
                f = shell_coverage_fraction(x, radius)
                cells.append(
                    CoverageCell(
                        generations=n,
                        tissue_radius_mm=radius,
                        area_exponent=exponent,
                        penetration_mm=x,
                        coverage_fraction=f,
                        effective_rate_per_day=f * rate,
                    )
                )
    closing = [c for c in cells if c.meets_bar]
    return {
        "n_cells": len(cells),
        "n_closing": len(closing),
        "closing_fraction": len(closing) / len(cells),
        "cells": tuple(cells),
        "closes_everywhere": len(closing) == len(cells),
        "closes_nowhere": not closing,
        "max_generations_that_close": max((c.generations for c in closing), default=0.0),
        "max_radius_that_closes": max((c.tissue_radius_mm for c in closing), default=0.0),
        "the_grid_is_mixed": 0 < len(closing) < len(cells),
    }


def sweep_generation_count(
    area_exponent: float = 2.0, tissue_radius_mm: float = PARENCHYMAL_DEPTH_SCALE_MM
) -> RobustnessResult:
    """Sweep the number of bifurcations from pial surface to cuff."""
    rate = arm_rate_per_day()
    x_full = reach_at_unit_discount_mm()

    def closes(n: float) -> bool:
        x = x_full * psi_from_generations(n, area_exponent)
        return shell_coverage_fraction(x, tissue_radius_mm) * rate >= GUARDED_BAR_PER_DAY

    return sweep(
        "arterial generations from pial surface to perivascular cuff",
        *GENERATION_SWEEP,
        closes,
        contingent_on=(
            f"Murray's law with PVS area exponent {area_exponent}",
            f"tissue radius {tissue_radius_mm} mm",
            ("slowest measured pial PVS velocity and shortest canine CSF residence"),
        ),
    )


def sweep_tissue_radius(area_exponent: float = 2.0, generations: float = 6.0) -> RobustnessResult:
    """Sweep the tissue radius over which coverage is computed."""
    rate = arm_rate_per_day()
    x = reach_at_unit_discount_mm() * psi_from_generations(generations, area_exponent)

    def closes(radius: float) -> bool:
        return shell_coverage_fraction(x, radius) * rate >= GUARDED_BAR_PER_DAY

    return sweep(
        "tissue radius over which perivascular coverage is computed",
        *TISSUE_RADIUS_SWEEP_MM,
        closes,
        contingent_on=(
            f"{generations} arterial generations",
            f"Murray's law with PVS area exponent {area_exponent}",
            ("no canine brain radius is asserted; this is why it is swept"),
        ),
    )


def report_128_transport_leg_was_double_counted() -> dict[str, object]:
    """The correction record: what report 128 got wrong and by how much."""
    old = discount_threshold_for_depth()
    new = corrected_discount_threshold()
    return {
        "report_128_threshold_psi": old,
        "corrected_threshold_psi": new,
        "relief_fold": old / new,
        "relief_decades": math.log10(old / new),
        "what_was_wrong": PENETRATION_DEPTH_IS_COVERAGE_NOT_A_SEPARATE_GATE,
        "no_measurement_changed": True,
        "report_128_is_not_rewritten": (
            "its published threshold stands in the record as what the double-counted model "
            "gave; this module supersedes it and says so"
        ),
        "report_128_flagged_it_as_conservative": (
            "report 128's own docstring called the full-depth requirement 'conservative by "
            "construction'. It was not merely conservative: a conservative choice costs margin, "
            "a double count costs an order of magnitude"
        ),
        "does_the_defect_propagate": (
            "no, and this was checked rather than assumed. Every escape module referencing a "
            "depth scale or penetration bracket was searched for a conjunction of a reach gate "
            "with a separately applied coverage factor. The only occurrence is report 128's own "
            "decider; l6_spatial_coverage_ceiling uses coverage but never conjoins it with a "
            "depth gate, and no other route decider pairs the two. The defect is confined to the "
            "module this report corrects"
        ),
        "why_it_mattered_here": (
            "a platform that reports a threshold an order of magnitude too strict refuses arms "
            "it should have been testing -- which is what happened to this one for exactly one "
            "report"
        ),
    }


def decide_corrected_perivascular_arm() -> dict[str, object]:
    """The decision after the correction: still OPEN, on two structural unknowns."""
    grid = closure_grid()
    gen_sweep = sweep_generation_count()
    rad_sweep = sweep_tissue_radius()
    return {
        "route": "L6",
        "object": "perivascular residue, coverage derived from penetration depth",
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "corrected_threshold_psi": corrected_discount_threshold(),
        "superseded_threshold_psi": discount_threshold_for_depth(),
        "coverage_threshold_unchanged": coverage_threshold_for_bar(),
        "generation_sweep_verdict": gen_sweep.verdict.name,
        "generation_sweep_closed": f"{gen_sweep.n_closed}/{gen_sweep.n_samples}",
        "radius_sweep_verdict": rad_sweep.verdict.name,
        "radius_sweep_closed": f"{rad_sweep.n_closed}/{rad_sweep.n_samples}",
        "generations_affordable_d2": generations_affordable(2.0),
        "generations_affordable_d1": generations_affordable(1.0),
        "grid_closing_fraction": grid["closing_fraction"],
        "grid_is_mixed": grid["the_grid_is_mixed"],
        "why_still_open": (
            "closure holds across a wide and physically ordinary region -- proportional-annulus "
            "scaling out to roughly eight generations at the platform's own depth scale -- and "
            "fails across another, at constant-gap scaling beyond four generations or at large "
            "tissue radius. The canine periarterial generation count to a lymphomatous cuff, the "
            "PVS area-scaling exponent and the tissue radius are all unmeasured, and the verdict "
            "turns on all three"
        ),
        "what_would_close_it": (
            "a count of arterial generations from the pial surface to perivascular lymphoma "
            "cuffs in dog, with the perivascular annulus area measured at two or more calibres "
            "so the scaling exponent is fixed. Both are histological measurements on tissue that "
            "canine neuropathology series already collect, and the thresholds are computed, so "
            "either moves the verdict"
        ),
        "and_what_would_not": (
            "a faster agent or a larger dose. The limitation is geometric, and the correction "
            "did not remove it -- it relocated it from velocity to branching"
        ),
    }


def corrected_claim() -> Claim:
    """The gradeable claim: the platform's own threshold was an order of magnitude too strict."""
    correction = report_128_transport_leg_was_double_counted()
    grid = closure_grid()
    return Claim(
        name="report_128_double_counted_penetration_depth_and_the_corrected_threshold_is_9x_looser",
        statement=(
            "Report 128's transport leg imposed a binary reach gate at the full parenchymal "
            "depth scale and then multiplied by an independently swept coverage fraction, which "
            "counts penetration depth twice: for a target distributed along a branching conduit, "
            "penetration depth IS coverage. Deriving coverage from depth as the shell volume "
            "fraction of a space-filling tree moves the binding threshold from psi >= "
            f"{correction['report_128_threshold_psi']:.4f} to psi >= "
            f"{correction['corrected_threshold_psi']:.4f} -- "
            f"{correction['relief_fold']:.1f}-fold, {correction['relief_decades']:.2f} decades -- "
            "with no measurement changed. Resolving psi by continuity and Murray's law rather "
            "than by blind sweep gives a per-generation velocity ratio of 0.7937 for a "
            "calibre-scaled annulus and 0.6300 for a constant gap, so the arm can absorb "
            f"{generations_affordable(2.0):.1f} and {generations_affordable(1.0):.1f} "
            "bifurcations respectively at the platform's own depth scale. The closure grid is "
            f"mixed ({grid['n_closing']}/{grid['n_cells']} cells meet the bar), so L6 remains "
            "PARTIAL -- but the residual uncertainty is now a generation count and an area "
            "exponent, both of which are histological measurements, rather than an unbounded "
            "velocity discount."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived from the platform's own quantities: report 128's measured murine pial "
                "PVS velocities (PMID 36989300), report 124's canine CSF residence time and "
                "parenchymal depth scale, report 122's CD47/SIRPalpha arm rate, and the guarded "
                "bar from l6_intrathecal_arm. Murray's law for a symmetric bifurcation supplies "
                "the diameter ratio 2**(-1/3). PMID 31467332 (Rzechorzek et al., Sci Rep 9, "
                f"2019: {RZECHORZEK_SCANS} canine brain MRI scans, body weights "
                f"{RZECHORZEK_BODY_WEIGHT_RANGE_KG[0]}-{RZECHORZEK_BODY_WEIGHT_RANGE_KG[1]} kg) "
                "establishes that canine brain morphometry was measured over a ~40-fold size "
                "range, which is cited as the reason the tissue radius is swept rather than "
                "stated; its numeric dimensions were not retrievable as text and none is asserted"
            ),
            note=(
                "the correction is to the platform's own arithmetic and introduces no new "
                "measurement. It rests on cuff density tracking vascular length density "
                "uniformly per unit tissue volume, which is unverified in canine perivascular "
                "lymphoma: deep-seeded disease would make the shell model over-credit the arm. "
                "Murray's law is established for luminal blood flow; extending it to the "
                "perivascular annulus needs an area-scaling exponent that is unmeasured, so both "
                "bounding cases are carried rather than one chosen. Bifurcation is idealised as "
                "symmetric. Basement-membrane size selectivity for a 150 kDa IgG is still folded "
                "into psi, so the affordable generation count must absorb permeation loss too. "
                "The kill threshold is unchanged and still rests on an unmeasured "
                "effector-to-target ratio inside a lymphomatous cuff."
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "perivascular", "self_correction", "report_129", "negative_result"),
    )


def the_corrected_model_does_not_close_l6() -> str:
    """One sentence, so the correction cannot be mistaken for a closure."""
    return (
        "Correcting report 128's double count loosens the binding threshold 8.9-fold, from psi "
        ">= 0.9656 to psi >= 0.1086, and the arm still does not close: the grid over generation "
        "count, area exponent and tissue radius is mixed rather than uniformly closing, all "
        "three quantities are unmeasured, so L6 remains PARTIAL and the lymphoma conjunction "
        "remains NOT DURABLE."
    )
