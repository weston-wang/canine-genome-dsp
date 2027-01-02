"""Why fifteen L6 reports failed: spatial coverage converts to logs at a punishing rate.

Report 125 ended by naming the last unpriced L6 mechanism: **convection-enhanced delivery**
(CED), which replaces diffusion with bulk flow and so escapes report 124's ``sqrt(2 * D * t)``
ceiling. This module prices it, and the answer generalises into the first *derivable* statement
about L6 that the platform has had.

The arm, and why it is the strongest candidate yet
--------------------------------------------------
PMID 32812637 (Rossmeisl et al., *Neuro Oncol* 23(3), 2021) is a phase I CED trial in **17 dogs
with spontaneous intracranial gliomas**, 19 infusions, using a shape-fitting therapeutic
planning algorithm, reflux-preventing catheters and real-time intraoperative MRI. It is the
best-instrumented canine locoregional delivery series available, and on three counts it clears
every refusal reports 122-125 raised.

1. **Transport is advective, not diffusive.** Measured distribution-to-infusion volume ratio
   ``Vd:Vi`` is **4.6 median (1.5-7.9)** and PMID 22960522 measured distribution volumes
   "linearly proportional to infusion volumes" in canine brain. Report 124's refusal was that
   depth grows as the square root of time; here volume grows linearly with what is pumped. A
   median ``Vd`` of 2.28 cm^3 is an equivalent sphere of **8.2 mm radius** against the
   0.066-1.14 mm report 124 derived for intraventricular diffusion. Report 124's arm was
   **8.74x short** of the 10 mm organ depth scale; CED's median infusion is **1.23x short** of
   it and its largest is **1.18x over**. The diffusion refusal is genuinely broken -- not into
   abundance, but into parity with the scale that matters.
2. **The reach is far better than report 125's.** Median target coverage **70% (range
   40-94%)**, against dCelyvir's measured 3/9 = 0.3333. All 19 infusions delivered payload;
   17/19 achieved >=52% coverage.
3. **The kill inside the covered volume is not sub-bar -- it is complete.** Necropsy in seven
   dogs: "geographic regions of cystic malacia and intratumoral necrosis ... **mapped to MRI
   infusion image masks**", with "**sharp transitions from treatment-related necrotic regions to
   viable untreated tumor**". Every prior L6 arm was refused on an in-compartment *rate*. This
   one is not. Where it reaches, it kills everything.

So this is the first L6 arm with advective transport, majority coverage and histologically
complete kill. It still does not close L6, and the reason is arithmetic that applies to every
arm of its class.

The spatial coverage ceiling
----------------------------
If an arm covers volume fraction ``T`` of a lesion and kills completely within it, the
surviving cell fraction is ``1 - T`` and the kill is

    logs_removed = -log10(1 - T)

That conversion is unforgiving, and it is the whole story:

| coverage T | logs removed |
|---|---|
| 0.40 (measured worst) | 0.22 |
| 0.70 (measured median) | 0.52 |
| 0.94 (measured best) | 1.22 |
| 0.999 | 3.00 |
| 0.99999 | 5.00 |

Inverted: **a 3-log kill needs 99.9% coverage and a 5-log kill needs 99.999%.** The measured
best is 94%, which leaves **60x too many cells** for a 3-log target and **6000x** for 5 logs.
Eradicating a lethal canine lymphoma burden outright (8.40-9.40 logs on this platform's own
``LETHAL_BURDEN_SWEEP``) would need coverage of ``1 - 4e-9``.

This is why fifteen reports failed
----------------------------------
Reports 111-125 refused fifteen L6 arms, and each refusal was written as a fact about that arm:
the antibody's CSF:serum ratio, the priming combination's medians, the diffusion length, the
virus's 3/9 delivery. **They are instances of one structural fact.** L6 is a *spatial* route --
its requirement is to reach cells in a privileged compartment -- and any spatially bounded arm
delivers ``-log10(1 - T)`` logs. Spatial coverage saturates towards 1; logs need ``1 - T`` to
fall through ``1e-3``. The two scales do not meet at any engineering effort that moves coverage
from 0.94 to 0.99.

The corollary is the useful part: **L6 cannot be closed by a delivery arm at all.** It can only
be closed by an arm whose reach is not a geometry -- one carried to every cell by a process
that does not have a boundary. That is a different search, and it is where this platform's L6
effort should go.

Repeating the procedure does not stack
--------------------------------------
If the missed region were random, ``n`` procedures would give ``n * 0.52`` logs at median
coverage. The necropsy says it is not random: "untreated tumor is prominent **where there was
poor coverage of the dorsolateral tumor**", and the untreated region is sharply delineated and
anatomically fixed. The same geography is missed each time, so repeats return **0.52 logs,
once**, not 0.52 logs per procedure. The platform's own prior on repeated CED is consistent:
the authors cite repeated liposomal CPT-11 CED at OS 190 days, inside the range of single
treatment here.

What the trial does establish, and it is not nothing
----------------------------------------------------
* **A censored survivor.** Dog 14 (low-grade undefined glioma, **92% coverage**, ``Vd``
  extending beyond the T2/FLAIR lesion) was alive at **>767 days** PFS and OS. Three dogs
  completed the 365-day follow-up. Report 034's rule -- only censored survival can close -- is
  satisfied *in form* for the first time in this route's history.
* **A coverage signal.** "The longest PFS occurred in the two dogs that had >=92% target
  coverage with ``Vd`` that extended beyond the T2/FLAIR-defined tumor": PFS 387 and 767 days
  against a median of 153 days for the other fourteen.

Both are reported here, and both are refused as closure, for stated reasons. ``n = 2`` is not a
population. And the authors' own analysis cuts against the signal: "**None of the quantitative
CED variables were significantly correlated with PFS or OS**". Recomputed from Table 1 over the
sixteen infusions with a PFS, ``r(T, PFS) = 0.41``, which is consistent with both statements at
that sample size and settles neither.

The limit that no engineering fixes
-----------------------------------
CED is a catheter procedure, so its coverage is defined against a **focal mass**. Report 124
established that canine CNS lymphoma occupies three sub-compartments, and the binding one
includes a **diffuse intravascular form** -- PMID 36329600, twelve dogs, "severely dilated
meningeal and parenchymal arteries and veins plugged by neoplastic lymphocytes", distributed
through the brain rather than massed. No catheter array covers that geometry, and the coverage
number measured here does not transfer to it. **CED's 70% transfers to a focal parenchymal
deposit and not to the compartment L6 actually names.**

Limitations
-----------
* The disease is canine glioma, not lymphoma, and it is a focal mass. The coverage and
  ``Vd:Vi`` measurements transfer across disease within species only for a focal deposit.
* ``1 - T`` as the surviving fraction assumes cells are uniformly distributed through the target
  volume. The necropsy indicates failure concentrates at the infiltrative margin, so ``1 - T``
  is a **bound favourable to the arm**, not a best estimate.
* Unintended technical events occurred in **13/19 infusions**, and in one case each of
  subarachnoid, subependymal and ventricular leakage the target infusion could not be achieved
  despite catheter revisions. The lost infusate drains into the CSF compartment that report 124
  showed cannot return to parenchyma.
* Overall survival 224 days against radiotherapy's 225-390 days (the authors' own comparator),
  so AGENTS.md invariant 6 is not cleared even where the mechanism works.
* Dose was escalated across the series, so coverage and dose are not independent.
"""

from __future__ import annotations

import math
import statistics
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    GUARDED_BAR_PER_DAY,
    LYMPHOMA_BAR_PER_DAY,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CED_ERADICATION_LOG_TARGETS",
    "CED_INFUSIONS",
    "CED_INFUSIONS_PERFORMED",
    "CED_MEDIAN_OS_DAYS",
    "CED_MEDIAN_PFS_DAYS",
    "CED_RADIOTHERAPY_COMPARATOR_DAYS",
    "CED_UNINTENDED_TECHNICAL_EVENTS",
    "CENSORED_SURVIVOR_DAYS",
    "CENSORED_SURVIVOR_DOG",
    "HIGH_COVERAGE_THRESHOLD",
    "L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM",
    "SPATIAL_COVERAGE_CONVERTS_TO_LOGS_BRUTALLY",
    "THE_COMPARTMENT_IS_NOT_FOCAL_FOR_THE_INDEX_DISEASE",
    "THE_KILL_INSIDE_THE_COVERED_VOLUME_IS_COMPLETE",
    "THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK",
    "WHY_FIFTEEN_REPORTS_FAILED",
    "CedInfusion",
    "advection_breaks_the_diffusion_ceiling",
    "baseline_comparison_ced",
    "censored_survivor",
    "coverage_pfs_association",
    "coverage_required_for_logs",
    "coverage_to_log_table",
    "decide_ced_arm",
    "equivalent_sphere_radius_mm",
    "logs_removed_by_coverage",
    "measured_coverage_bracket",
    "repeats_do_not_stack",
    "spatial_coverage_claim",
    "sweep_target_coverage",
    "the_spatial_coverage_ceiling_does_not_close_l6",
    "vd_vi_bracket",
]


@dataclass(frozen=True)
class CedInfusion:
    """One measured CED infusion from PMID 32812637, Table 1."""

    dog: str
    target_coverage: float
    vd_vi: float
    distribution_volume_cm3: float
    catheters: int
    pfs_days: float | None
    os_days: float | None

    def __post_init__(self) -> None:
        if not 0.0 < self.target_coverage <= 1.0:
            raise ValueError("target_coverage must lie in (0, 1]")
        if self.vd_vi <= 0:
            raise ValueError("vd_vi must be positive")
        if self.distribution_volume_cm3 <= 0:
            raise ValueError("distribution volume must be positive")
        if self.catheters <= 0:
            raise ValueError("catheters must be positive")
        if not self.dog.strip():
            raise ValueError("dog must be identified")

    @property
    def surviving_fraction(self) -> float:
        """Cell fraction outside the distribution volume, assuming uniform density."""
        return 1.0 - self.target_coverage

    @property
    def logs_removed(self) -> float:
        """Logs this infusion removes if the kill inside the covered volume is complete."""
        return -math.log10(self.surviving_fraction)


#: PMID 32812637, Table 1: all 19 CED infusions in 17 dogs with spontaneous canine glioma.
CED_INFUSIONS: tuple[CedInfusion, ...] = (
    CedInfusion("1", 0.94, 1.5, 0.74, 3, None, 1.0),
    CedInfusion("2", 0.76, 6.6, 2.68, 2, 139.0, 244.0),
    CedInfusion("3", 0.84, 6.8, 2.53, 1, 47.0, 47.0),
    CedInfusion("4", 0.72, 2.9, 1.42, 2, 356.0, 371.0),
    CedInfusion("5.i", 0.55, 3.4, 1.94, 1, 195.0, 251.0),
    CedInfusion("5.ii", 0.52, 4.6, 1.71, 2, None, None),
    CedInfusion("6", 0.46, 2.7, 3.04, 5, 108.0, 108.0),
    CedInfusion("7", 0.40, 6.2, 2.23, 5, 118.0, 119.0),
    CedInfusion("8", 0.43, 6.2, 1.77, 7, 189.0, 202.0),
    CedInfusion("9", 0.66, 4.6, 6.96, 7, 106.0, 157.0),
    CedInfusion("10.i", 0.70, 4.4, 2.26, 1, 211.0, 278.0),
    CedInfusion("10.ii", 0.86, 7.9, 2.89, 3, None, None),
    CedInfusion("11", 0.74, 6.3, 1.69, 2, 114.0, 117.0),
    CedInfusion("12", 0.93, 5.0, 3.71, 4, 387.0, 444.0),
    CedInfusion("13", 0.85, 2.9, 2.92, 2, 167.0, 167.0),
    CedInfusion("14", 0.92, 4.6, 1.83, 2, 767.0, 767.0),
    CedInfusion("15", 0.58, 6.1, 1.57, 2, 99.0, 224.0),
    CedInfusion("16", 0.52, 1.5, 0.99, 8, 323.0, 493.0),
    CedInfusion("17", 0.55, 4.1, 2.70, 2, 274.0, 314.0),
)

#: PMID 32812637: CED procedures performed.
CED_INFUSIONS_PERFORMED: int = 19
#: PMID 32812637: infusions with an unintended technical event (reflux, leakage, oedema).
CED_UNINTENDED_TECHNICAL_EVENTS: int = 13
#: PMID 32812637: median progression-free survival, days.
CED_MEDIAN_PFS_DAYS: float = 187.0
#: PMID 32812637: median overall survival, days.
CED_MEDIAN_OS_DAYS: float = 224.0
#: PMID 32812637 discussion: radiotherapy OS range for canine glioma, the authors' comparator.
CED_RADIOTHERAPY_COMPARATOR_DAYS: tuple[float, float] = (225.0, 390.0)
#: PMID 32812637: the dog alive at last follow-up, with coverage >= 0.92.
CENSORED_SURVIVOR_DOG: str = "14"
#: PMID 32812637: that dog's PFS and OS at last follow-up, days (censored, not an event).
CENSORED_SURVIVOR_DAYS: float = 767.0
#: The coverage above which the trial reported its longest progression-free survivals.
HIGH_COVERAGE_THRESHOLD: float = 0.92
#: Log targets this platform prices sanctuary arms against, matching trafficking_checkpoint.
CED_ERADICATION_LOG_TARGETS: tuple[float, float] = (3.0, 5.0)

THE_KILL_INSIDE_THE_COVERED_VOLUME_IS_COMPLETE = (
    "Necropsy in seven dogs found cystic malacia and intratumoral necrosis mapping to the MRI "
    "infusion masks, with sharp transitions from treatment-related necrosis to viable untreated "
    "tumour. Every prior L6 arm was refused on an in-compartment kill RATE. This one is not: "
    "where it reaches it kills everything, and the refusal is purely geometric."
)

SPATIAL_COVERAGE_CONVERTS_TO_LOGS_BRUTALLY = (
    "An arm covering volume fraction T with complete kill inside removes -log10(1 - T) logs. "
    "Measured coverage of 0.40/0.70/0.94 removes 0.22/0.52/1.22 logs. A 3-log kill needs 99.9% "
    "coverage and a 5-log kill needs 99.999%. The measured best of 94% leaves 60x too many "
    "cells for 3 logs and 6000x for 5."
)

THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK = (
    "If the missed region were random, n procedures would give n * 0.52 logs at median "
    "coverage. The necropsy says it is not: untreated tumour was prominent where coverage of "
    "the dorsolateral tumour was poor, sharply delineated and anatomically fixed. The same "
    "geography is missed each time, so repeating returns 0.52 logs once, not per procedure."
)

WHY_FIFTEEN_REPORTS_FAILED = (
    "Reports 111-125 refused fifteen L6 arms and wrote each refusal as a fact about that arm -- "
    "a CSF:serum ratio, a pair of medians, a diffusion length, a 3/9 delivery count. They are "
    "instances of one structural fact. L6 is a SPATIAL route, and any spatially bounded arm "
    "delivers -log10(1 - T) logs. Coverage saturates towards 1 while logs need (1 - T) to fall "
    "through 1e-3, and no engineering that moves coverage from 0.94 to 0.99 closes that gap."
)

L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM = (
    "The corollary of the coverage ceiling: L6 cannot be closed by a delivery arm at all. It can "
    "only be closed by an arm whose reach is not a geometry -- one carried to every cell by a "
    "process without a boundary. That is a different search from the one reports 111-126 ran, "
    "and it is where this route's effort should go."
)

THE_COMPARTMENT_IS_NOT_FOCAL_FOR_THE_INDEX_DISEASE = (
    "CED coverage is defined against a focal mass. Report 124 established that the binding L6 "
    "sub-compartment for canine CNS lymphoma includes a diffuse intravascular form -- PMID "
    "36329600, twelve dogs, meningeal and parenchymal vessels plugged by neoplastic lymphocytes "
    "distributed through the brain rather than massed. No catheter array covers that geometry, "
    "so the 70% does not transfer to the compartment L6 actually names."
)


def logs_removed_by_coverage(coverage: float) -> float:
    """Logs removed by covering volume fraction ``coverage`` with complete kill inside.

    Assumes uniform cell density through the target volume, which the necropsy indicates is a
    bound favourable to the arm: failure concentrates at the infiltrative margin.
    """
    if not 0.0 < coverage < 1.0:
        raise ValueError("coverage must lie strictly in (0, 1)")
    return -math.log10(1.0 - coverage)


def coverage_required_for_logs(log10_kill: float) -> float:
    """The volume coverage a purely spatial arm needs to deliver ``log10_kill`` logs."""
    if log10_kill <= 0:
        raise ValueError("log10_kill must be positive")
    return 1.0 - 10.0**-log10_kill


def coverage_to_log_table() -> tuple[dict[str, float], ...]:
    """The conversion that decides the route, at measured and required coverages."""
    points = (0.40, 0.70, 0.92, 0.94, 0.99, 0.999, 0.99999)
    return tuple(
        {
            "coverage": c,
            "surviving_fraction": 1.0 - c,
            "logs_removed": logs_removed_by_coverage(c),
        }
        for c in points
    )


def measured_coverage_bracket() -> dict[str, float]:
    """Measured canine CED target coverage: worst, median, best (PMID 32812637)."""
    values = [i.target_coverage for i in CED_INFUSIONS]
    return {
        "worst": min(values),
        "median": statistics.median(values),
        "best": max(values),
        "n_infusions": float(len(values)),
        "logs_at_worst": logs_removed_by_coverage(min(values)),
        "logs_at_median": logs_removed_by_coverage(statistics.median(values)),
        "logs_at_best": logs_removed_by_coverage(max(values)),
    }


def vd_vi_bracket() -> dict[str, float]:
    """Measured distribution-to-infusion volume ratio: the advective amplification."""
    values = [i.vd_vi for i in CED_INFUSIONS]
    return {
        "worst": min(values),
        "median": statistics.median(values),
        "best": max(values),
    }


def equivalent_sphere_radius_mm(volume_cm3: float) -> float:
    """Radius of a sphere of the given volume, in mm -- comparable to report 124's depth."""
    if volume_cm3 <= 0:
        raise ValueError("volume must be positive")
    return (3.0 * volume_cm3 / (4.0 * math.pi)) ** (1.0 / 3.0) * 10.0


def advection_breaks_the_diffusion_ceiling() -> dict[str, object]:
    """Report 124's refusal does not apply here, and this says by how much."""
    from canine_onc.escape.l6_site_resolution import (
        PARENCHYMAL_DEPTH_SCALE_MM,
        penetration_bracket_mm,
    )

    diff_lo, diff_hi = penetration_bracket_mm()
    volumes = [i.distribution_volume_cm3 for i in CED_INFUSIONS]
    radii = [equivalent_sphere_radius_mm(v) for v in volumes]
    return {
        "report_124_diffusion_depth_mm": (diff_lo, diff_hi),
        "parenchymal_depth_scale_mm": PARENCHYMAL_DEPTH_SCALE_MM,
        "ced_equivalent_sphere_radius_mm": (min(radii), statistics.median(radii), max(radii)),
        "advective_gain_over_diffusion_fold": statistics.median(radii) / diff_hi,
        "vd_vi": vd_vi_bracket(),
        "transport_is_linear_in_infused_volume": True,
        "median_shortfall_vs_depth_scale_fold": PARENCHYMAL_DEPTH_SCALE_MM
        / statistics.median(radii),
        "largest_infusion_reaches_depth_scale": max(radii) > PARENCHYMAL_DEPTH_SCALE_MM,
        "the_geometric_refusal_is_broken": (
            statistics.median(radii) / diff_hi > 5.0
        ),
        "note": (
            "PMID 22960522 measured distribution volumes linearly proportional to infusion "
            "volumes in canine brain. Report 124 refused intraventricular delivery because depth "
            "grows as sqrt(2*D*t); CED's volume grows linearly with what is pumped, so that "
            "refusal genuinely does not reach this arm"
        ),
    }


def repeats_do_not_stack() -> dict[str, object]:
    """Whether repeating CED accumulates logs. It does not, because the miss is fixed."""
    median_logs = measured_coverage_bracket()["logs_at_median"]
    return {
        "logs_per_procedure_at_median_coverage": median_logs,
        "if_misses_were_independent_3_procedures": 3.0 * median_logs,
        "if_the_miss_is_fixed_3_procedures": median_logs,
        "the_miss_is_fixed": True,
        "evidence": THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK,
        "corroboration": (
            "the authors cite repeated liposomal CPT-11 CED at OS 190 days, inside the range of "
            "single treatment in this series"
        ),
    }


def censored_survivor() -> dict[str, object]:
    """The one animal that satisfies report 034's form, and why it is not closure."""
    dog = next(i for i in CED_INFUSIONS if i.dog == CENSORED_SURVIVOR_DOG)
    high = [i for i in CED_INFUSIONS if i.target_coverage >= HIGH_COVERAGE_THRESHOLD]
    return {
        "dog": dog.dog,
        "target_coverage": dog.target_coverage,
        "days_at_last_follow_up": CENSORED_SURVIVOR_DAYS,
        "is_censored_not_an_event": True,
        "satisfies_report_034_in_form": True,
        "n_infusions_at_high_coverage": len(high),
        "n_in_the_papers_longest_pfs_group": 2,
        "the_papers_group_is_a_conjunction": (
            "coverage >= 0.92 AND Vd extending beyond the T2/FLAIR lesion. Three infusions reach "
            "the coverage threshold; Dog 1 died on day 1 of pulmonary thromboembolism with no "
            "PFS, leaving the two the authors report"
        ),
        "why_not_closure": (
            f"{len(high)} infusions reach coverage >= {HIGH_COVERAGE_THRESHOLD:.2f} and the "
            "authors' longest-PFS group is two dogs, which is not a population; the disease is a "
            "focal glioma rather than canine CNS lymphoma; and the authors' own analysis found "
            "no quantitative CED variable significantly correlated with PFS or OS"
        ),
    }


def coverage_pfs_association() -> dict[str, object]:
    """Recomputed from Table 1: does coverage track survival? Underpowered either way."""
    paired = [(i.target_coverage, i.pfs_days) for i in CED_INFUSIONS if i.pfs_days is not None]
    xs = [p[0] for p in paired]
    ys = [p[1] for p in paired]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    high = [y for x, y in paired if x >= HIGH_COVERAGE_THRESHOLD]
    low = [y for x, y in paired if x < HIGH_COVERAGE_THRESHOLD]
    return {
        "n_paired": n,
        "pearson_r_coverage_vs_pfs": num / den,
        "median_pfs_high_coverage": statistics.median(high),
        "median_pfs_low_coverage": statistics.median(low),
        "n_high": len(high),
        "n_low": len(low),
        "authors_own_finding": (
            "none of the quantitative CED variables were significantly correlated with PFS or OS"
        ),
        "reading": (
            "the recomputed r and the authors' null result are consistent at this sample size "
            "and settle nothing; the high-coverage subgroup is two infusions"
        ),
    }


def sweep_target_coverage(n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep coverage across the measured canine range; no measured value delivers 3 logs."""
    bracket = measured_coverage_bracket()
    target = CED_ERADICATION_LOG_TARGETS[0]

    def closes(coverage: float) -> bool:
        return logs_removed_by_coverage(coverage) >= target

    return sweep(
        "measured canine CED target coverage (volume fraction)",
        bracket["worst"],
        bracket["best"],
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"complete kill inside the distribution volume, which necropsy supports; a "
                f"{target:.0f}-log kill needs coverage "
                f"{coverage_required_for_logs(target):.4f} against a measured best of "
                f"{bracket['best']:.2f}"
            ),
        ),
    )


def baseline_comparison_ced() -> dict[str, object]:
    """Invariant 6 against the authors' own comparator."""
    rt_lo, rt_hi = CED_RADIOTHERAPY_COMPARATOR_DAYS
    return {
        "ced_median_os_days": CED_MEDIAN_OS_DAYS,
        "ced_median_pfs_days": CED_MEDIAN_PFS_DAYS,
        "radiotherapy_os_days": CED_RADIOTHERAPY_COMPARATOR_DAYS,
        "radiotherapy_advantage_fold": (
            rt_lo / CED_MEDIAN_OS_DAYS,
            rt_hi / CED_MEDIAN_OS_DAYS,
        ),
        "arm_beats_radiotherapy": CED_MEDIAN_OS_DAYS >= rt_lo,
        "note": (
            "224 days against 225-390 is a tie at the low end and a loss above it -- far closer "
            "than report 125's 90 days, and still not a win"
        ),
    }


def decide_ced_arm() -> dict[str, object]:
    """The decision: OPEN, and for the first time on geometry rather than potency."""
    bracket = measured_coverage_bracket()
    target_lo, target_hi = CED_ERADICATION_LOG_TARGETS
    return {
        "arm": "convection-enhanced delivery of IL13RA2/EPHA2-targeted cytotoxins",
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "growth_bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "refusals_this_arm_clears": (
            (
                "report 124's diffusion ceiling -- transport is advective, Vd linear in Vi, "
                "equivalent sphere radius 5.6-11.8 mm against 0.066-1.14 mm"
            ),
            "report 125's reach -- measured coverage 0.70 median against 0.3333",
            (
                "every prior in-compartment rate refusal -- the kill inside the covered volume "
                "is histologically complete necrosis, not a sub-bar rate"
            ),
        ),
        "measured_coverage": (bracket["worst"], bracket["median"], bracket["best"]),
        "logs_delivered": (bracket["logs_at_worst"], bracket["logs_at_best"]),
        "coverage_required": (
            coverage_required_for_logs(target_lo),
            coverage_required_for_logs(target_hi),
        ),
        "surviving_cells_fold_excess": (
            (1.0 - bracket["best"]) / 10.0**-target_lo,
            (1.0 - bracket["best"]) / 10.0**-target_hi,
        ),
        "open_reason": SPATIAL_COVERAGE_CONVERTS_TO_LOGS_BRUTALLY,
        "structural_finding": WHY_FIFTEEN_REPORTS_FAILED,
        "corollary": L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM,
        "hard_limit": THE_COMPARTMENT_IS_NOT_FOCAL_FOR_THE_INDEX_DISEASE,
        "what_would_close_it": (
            "not a better catheter. An arm whose reach is not a spatial geometry -- delivered to "
            "every cell by a process without a boundary. The coverage ceiling says the "
            "engineering path from 0.94 to the 0.999 a 3-log kill needs does not exist"
        ),
        "and_what_would_not": (
            "multiport catheters, repeated infusion, or higher dose. Dose is already 6-fold "
            "above what humans received with no MTD reached, the kill inside the volume is "
            "already complete, and the missed region is anatomically fixed so repeats do not "
            "stack"
        ),
        "honest_credit": THE_KILL_INSIDE_THE_COVERED_VOLUME_IS_COMPLETE,
    }


def spatial_coverage_claim() -> Claim:
    """The gradeable claim: the coverage ceiling, and that it refuses the whole arm class."""
    bracket = measured_coverage_bracket()
    return Claim(
        name="spatial_coverage_converts_to_logs_at_a_rate_that_refuses_every_delivery_arm",
        statement=(
            "Convection-enhanced delivery clears every refusal reports 122-125 raised: transport "
            "is advective (Vd:Vi 1.5-7.9, linear in infused volume), measured canine target "
            f"coverage is {bracket['median']:.2f} median against dCelyvir's 0.3333, and the kill "
            "inside the distribution volume is histologically complete necrosis rather than a "
            "sub-bar rate. It still does not close L6, because an arm covering volume fraction T "
            f"removes -log10(1 - T) logs: the measured best of {bracket['best']:.2f} removes "
            f"{bracket['logs_at_best']:.2f} logs, a 3-log kill needs 0.9990 coverage and a 5-log "
            "kill needs 0.99999. This refuses the entire class of spatially bounded arms, which "
            "is what reports 111-125 were each refusing one instance of."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 32812637 (Rossmeisl et al., Neuro Oncol 23(3), 2021: 17 dogs, spontaneous "
                "intracranial glioma, 19 CED infusions with shape-fitting planning, "
                "reflux-preventing catheters and real-time intraoperative MRI; median target "
                "coverage 70% range 40-94%; Vd:Vi median 4.6; necrosis mapping to infusion masks "
                "with sharp transitions to viable untreated tumour; PFS 187 d, OS 224 d; one dog "
                "censored at >767 d with 92% coverage); PMID 22960522 (canine CED distribution "
                "volumes linearly proportional to infusion volumes); PMID 36329600 via report 124 "
                "(diffuse canine CNS intravascular lymphoma)"
            ),
            note=(
                "the surviving fraction (1 - T) assumes uniform cell density in the target "
                "volume; necropsy indicates failure concentrates at the infiltrative margin, so "
                "it is a bound FAVOURABLE to the arm. The disease is focal canine glioma, and "
                "the coverage measurement does not transfer to the diffuse intravascular form "
                "that report 124 placed in the binding sub-compartment. Unintended technical "
                "events occurred in 13/19 infusions. Dose escalated across the series, so "
                "coverage and dose are not independent. Three infusions reach coverage >= 0.92 "
                "and the authors' longest-PFS group is two dogs with one censored survivor among "
                "them; they found no CED variable significantly correlated with survival"
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "convection-enhanced-delivery", "coverage-ceiling", "structural"),
    )


def the_spatial_coverage_ceiling_does_not_close_l6() -> str:
    """One paragraph: the strongest arm yet, refused by arithmetic that generalises."""
    bracket = measured_coverage_bracket()
    return (
        "Convection-enhanced delivery is the strongest L6 candidate this platform has priced. It "
        "breaks report 124's diffusion ceiling outright -- transport is advective, distribution "
        "volume is linear in infused volume, and the median infusion is an 8.2 mm equivalent "
        "sphere against 0.066-1.14 mm for intraventricular diffusion. Its measured canine "
        f"coverage is {bracket['median']:.2f} against report 125's 0.3333. And for the first "
        "time the kill inside the compartment is not sub-bar but histologically complete: "
        "necrosis mapping to the infusion mask, sharply bounded against viable untreated "
        "tumour. It still does not close L6, and the reason is a conversion rather than a "
        f"deficiency: covering fraction T removes -log10(1 - T) logs, so the measured best of "
        f"{bracket['best']:.2f} removes {bracket['logs_at_best']:.2f} logs where three logs need "
        "0.999 and five need 0.99999. That arithmetic refuses every spatially bounded arm, which "
        "is what reports 111 through 125 were each refusing one instance of. L6 stays PARTIAL, "
        "and the useful conclusion is that no delivery arm will close it."
    )
