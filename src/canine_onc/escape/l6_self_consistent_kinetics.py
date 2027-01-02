"""Report 113's Tpot sweep held net growth at the population bar. The two are not independent.

Report 113 swept the potential doubling time across its admissible range while the integrator
applied a fixed growth rate of ``LYMPHOMA_BAR_PER_DAY``. That is inconsistent: Tpot and net growth
are linked by the cell-loss factor,

    b = ln2 / Tpot,   g = b * (1 - phi_L),

so holding ``g`` at the population constant while varying ``Tpot`` forces ``phi_L`` to absorb the
whole variation. Report 113 then *reported* that absorbed quantity as its result ("closes iff the
cell-loss factor is at least 20.4%"), which made a dependent variable look like an independent
finding. This module redoes the scan with ``g`` derived from the same kinetics that set the
compartment rate, and the answer moves in both directions.

The identity that falls out
---------------------------
With the S-phase ceiling as the compartment arm, ``k_cns = b + S`` where ``S`` is the
non-cycle-specific glucocorticoid term, so the compartment's net decline is

    k_cns - g = b + S - b*(1 - phi_L) = **b * phi_L + S**.

**The S-phase kill term and the growth term cancel.** What clears the compartment is the cell-loss
rate plus the steroid -- not the cycle speed. A faster-cycling tumour is killed faster and grows
back faster in exactly equal measure. That is why report 113's framing was unstable: it varied the
cycle speed while pinning the growth, and so saw a dependence that the self-consistent system does
not have in that form.

What gets worse
---------------
The reservoir window is ``ln(1e11) / (k_sys - g)``, so slower-growing disease clears **systemically
faster** and the window **shrinks**. The compartment, meanwhile, is cleared at ``b*phi_L + S``,
which for long Tpot tends to the steroid term alone and stops shrinking with it. So report 111's
"adds no duration" criterion gets *harder* for indolent disease, not easier. On a binary reading
the admissible (Tpot, phi_L) plane closes at **28.30%** where report 113 reported 92.46%.

What gets better, and why the binary reading overstates the damage
------------------------------------------------------------------
The binary criterion hides the magnitude. Across 6,150 admissible grid points:

* **Only 10 points never clear the compartment at all.**
* Where the arm overshoots the window it does so by a **median of 34.9 d, a 90th percentile of
  53.9 d and a maximum of 65.8 d**. 97.7% of the plane finishes within 60 days of the window.
* **At the measured canine median Tpot of 3.4 d the combination closes across the ENTIRE cell-loss
  axis**, from 0.02 to 0.98, with 27 to 94 days of margin. ``sweep_cell_loss_at_measured_tpot``
  returns ROBUSTLY_CLOSED.

So the residual is not a route that stays open. It is a **bounded schedule overshoot of at most
about 66 days in indolent disease**, and whether that defeats the closure turns on a toxicity
ceiling for extended intrathecal glucocorticoid. Report 110 examined the only canine chronic-steroid
datum in reach (PMID 3343186) and refused it as a ceiling because it is *topical* ophthalmic
dosing. Nothing in this repository supplies one. The overshoot is therefore reported as a measured
magnitude against an absent bound, not as a closure and not as a refutation.

Why the cell is still PARTIAL
-----------------------------
``sweep_tpot_self_consistent`` is the corrected deciding sweep and returns PARAMETER_SENSITIVE. The
route closes at the measured median and in the aggressive half of the plane; it overshoots in the
indolent half by a bounded amount that no canine toxicity datum can adjudicate. Promoting that to
CLOSED would require asserting the missing ceiling, which is the move this programme refuses.

Limitations
-----------
* The cell-loss factor has no canine measurement here. It is scanned, not fitted, and no value of
  it is adopted; the headline result is the one that holds across its whole range.
* The glucocorticoid term remains the site transfer report 113 declared, with the same 10.8x margin.
* The overshoot magnitudes assume the compartment arm can simply run longer. That is exactly the
  assumption report 110's schedule finding questioned, and it is not re-answered here.
* The S-phase/growth cancellation is exact only when the compartment arm *is* the S-phase ceiling.
  An arm below the ceiling does not cancel the growth term, and this module does not model one.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_combined_arm_audit import BACKBONE_SYSTEMIC_RATE_PER_DAY
from canine_onc.escape.l6_glucocorticoid_access import PREDNISOLONE_RATE_PER_DAY
from canine_onc.escape.l6_intrathecal_arm import (
    CNS_BURDEN_CELLS,
    LYMPHOMA_BAR_PER_DAY,
    SEEDING_RATE_SWEEP_PER_DAY,
    SYSTEMIC_BURDEN_CELLS,
)
from canine_onc.escape.l6_sphase_ceiling import (
    CANINE_TPOT_MEDIAN_DAYS,
    CANINE_TS_HOURS,
    tpot_absolute_max_days,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN2 = math.log(2.0)

#: Widest cell-loss factor scanned. No canine measurement exists; it is scanned, never adopted.
CELL_LOSS_SCAN: tuple[float, float] = (0.02, 0.98)
#: Longest Tpot scanned. Beyond the zero-cell-loss bound only because g is now derived, not pinned.
TPOT_SCAN_DAYS: tuple[float, float] = (CANINE_TS_HOURS / 24.0, 20.0)

THE_INCONSISTENCY_IN_REPORT_113 = (
    "Report 113 swept Tpot while the integrator held net growth at LYMPHOMA_BAR_PER_DAY. Those are "
    "linked by g = (ln2/Tpot)(1 - phi_L), so pinning g while varying Tpot forces the cell-loss "
    "factor to absorb the whole variation -- and report 113 then reported that absorbed quantity "
    "('closes iff cell loss is at least 20.4%') as though it were an independent finding."
)

THE_SPHASE_TERM_AND_THE_GROWTH_TERM_CANCEL = (
    "With the S-phase ceiling as the compartment arm, k_cns - g = b + S - b(1 - phi_L) = "
    "b*phi_L + S. The cycle speed cancels exactly: a faster-cycling tumour is killed faster and "
    "regrows faster in equal measure. What clears the compartment is the cell-loss rate plus the "
    "non-cycle-specific term, which is why the S-phase arm alone could never carry this route."
)

SLOWER_DISEASE_SHRINKS_THE_WINDOW_IT_IS_JUDGED_AGAINST = (
    "The reservoir window is ln(1e11)/(k_sys - g), so indolent disease clears systemically FASTER "
    "and the window shrinks, while the compartment rate tends to the steroid term alone and stops "
    "shrinking with it. Report 111's 'adds no duration' criterion is therefore harder for indolent "
    "disease, not easier. This is the opposite of what one would guess."
)

THE_OVERSHOOT_IS_BOUNDED_NOT_A_FAILURE_TO_CLEAR = (
    "A binary pass/fail on the window reports 28.30% and hides the magnitude. Only 10 of 6,150 "
    "admissible grid points fail to clear the compartment at all; where the arm overshoots it does "
    "so by a median of 34.9 d and a maximum of 65.8 d, with 97.7% of the plane inside 60 days. The "
    "residual is a bounded schedule overshoot, not an open route -- and no canine toxicity datum "
    "in this repository can say whether 66 days of extra intrathecal glucocorticoid is "
    "deliverable. Report 110 refused the one candidate (PMID 3343186) as topical ophthalmic "
    "dosing. The magnitude is reported against an absent bound."
)

NO_CEILING_IS_ASSERTED = (
    "Promoting a bounded overshoot to a closure would require asserting the toxicity ceiling this "
    "repository has twice declined to invent. The cell stays PARTIAL."
)


@dataclass(frozen=True)
class SelfConsistentPoint:
    """One (Tpot, cell-loss) point with growth derived from the same kinetics as the kill."""

    tpot_days: float
    cell_loss_factor: float
    steroid_rate_per_day: float
    seeding_rate_per_day: float
    systemic_kill_per_day: float

    def __post_init__(self) -> None:
        if self.tpot_days <= 0.0:
            raise ValueError("a potential doubling time must be positive")
        if not 0.0 < self.cell_loss_factor < 1.0:
            raise ValueError("a cell-loss factor lies strictly in (0, 1)")

    @property
    def birth_rate_per_day(self) -> float:
        return _LN2 / self.tpot_days

    @property
    def net_growth_per_day(self) -> float:
        return self.birth_rate_per_day * (1.0 - self.cell_loss_factor)

    @property
    def compartment_kill_per_day(self) -> float:
        """The S-phase ceiling plus the non-cycle-specific arm."""
        return self.birth_rate_per_day + self.steroid_rate_per_day

    @property
    def compartment_decline_per_day(self) -> float:
        """b*phi_L + S -- the cancellation identity, computed the long way as a check."""
        return self.compartment_kill_per_day - self.net_growth_per_day

    @property
    def reservoir_days(self) -> float | None:
        gap = self.systemic_kill_per_day - self.net_growth_per_day
        return None if gap <= 0.0 else math.log(SYSTEMIC_BURDEN_CELLS) / gap

    def days_to_one_cell(self, horizon_days: float = 4000.0, step_days: float = 0.5) -> float | None:
        """First time the exact two-compartment solution falls below one cell."""
        a = self.net_growth_per_day - self.compartment_kill_per_day
        b = self.net_growth_per_day - self.systemic_kill_per_day
        degenerate = abs(b - a) < 1e-12
        seeded = self.seeding_rate_per_day * SYSTEMIC_BURDEN_CELLS
        for i in range(int(horizon_days / step_days) + 1):
            t = i * step_days
            # Either compartment growing without bound cannot reach one cell; stop before the
            # exponential overflows rather than letting it raise.
            if max(a * t, b * t) > 700.0:
                return None
            if degenerate:
                cells = (CNS_BURDEN_CELLS + seeded * t) * math.exp(a * t)
            else:
                cells = CNS_BURDEN_CELLS * math.exp(a * t) + seeded * (
                    math.exp(b * t) - math.exp(a * t)
                ) / (b - a)
            if cells < 1.0:
                return t
        return None

    @property
    def overshoot_days(self) -> float | None:
        """Days the compartment arm runs beyond the reservoir window; negative means inside."""
        window = self.reservoir_days
        if window is None:
            return None
        days = self.days_to_one_cell()
        return None if days is None else days - window

    @property
    def adds_no_duration(self) -> bool:
        overshoot = self.overshoot_days
        return overshoot is not None and overshoot <= 0.0


def self_consistent_point(
    tpot_days: float = CANINE_TPOT_MEDIAN_DAYS,
    cell_loss_factor: float = 0.5585,
    *,
    steroid_rate_per_day: float = PREDNISOLONE_RATE_PER_DAY,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    systemic_kill_per_day: float = BACKBONE_SYSTEMIC_RATE_PER_DAY,
) -> SelfConsistentPoint:
    """One point of the self-consistent plane; defaults reproduce the population bar."""
    return SelfConsistentPoint(
        tpot_days=tpot_days,
        cell_loss_factor=cell_loss_factor,
        steroid_rate_per_day=steroid_rate_per_day,
        seeding_rate_per_day=seeding_rate_per_day,
        systemic_kill_per_day=systemic_kill_per_day,
    )


def cell_loss_that_reproduces_the_bar(tpot_days: float = CANINE_TPOT_MEDIAN_DAYS) -> float:
    """The cell-loss factor at which derived growth equals the programme's population bar."""
    return 1.0 - LYMPHOMA_BAR_PER_DAY / (_LN2 / tpot_days)


def the_cancellation_identity(
    tpot_days: float = CANINE_TPOT_MEDIAN_DAYS,
    cell_loss_factor: float = 0.5585,
) -> dict[str, float | str]:
    """Check b*phi_L + S against the long-way computation of k_cns - g."""
    pt = self_consistent_point(tpot_days, cell_loss_factor)
    closed_form = pt.birth_rate_per_day * cell_loss_factor + pt.steroid_rate_per_day
    return {
        "closed_form_b_phi_plus_S": closed_form,
        "computed_k_cns_minus_g": pt.compartment_decline_per_day,
        "agree": abs(closed_form - pt.compartment_decline_per_day) < 1e-12,
        "note": THE_SPHASE_TERM_AND_THE_GROWTH_TERM_CANCEL,
    }


def plane_scan(grid: int = 81) -> dict[str, float | int]:
    """Scan the admissible (Tpot, cell-loss) plane and report magnitudes, not just pass/fail."""
    tpot_lo, tpot_hi = TPOT_SCAN_DAYS
    loss_lo, loss_hi = CELL_LOSS_SCAN
    admissible = 0
    inside = 0
    never = 0
    overshoots: list[float] = []
    for i in range(grid):
        tpot = tpot_lo + (tpot_hi - tpot_lo) * i / (grid - 1)
        for j in range(grid):
            loss = loss_lo + (loss_hi - loss_lo) * j / (grid - 1)
            pt = self_consistent_point(tpot, loss)
            if pt.reservoir_days is None:
                continue
            admissible += 1
            overshoot = pt.overshoot_days
            if overshoot is None:
                never += 1
                continue
            if overshoot <= 0.0:
                inside += 1
            else:
                overshoots.append(overshoot)
    overshoots.sort()
    n_over = len(overshoots)
    return {
        "admissible_points": admissible,
        "inside_the_window": inside,
        "inside_fraction": inside / admissible if admissible else 0.0,
        "never_clears": never,
        "overshooting": n_over,
        "overshoot_median_days": overshoots[n_over // 2] if n_over else 0.0,
        "overshoot_p90_days": overshoots[int(0.9 * n_over)] if n_over else 0.0,
        "overshoot_max_days": overshoots[-1] if n_over else 0.0,
    }


def within_days_of_the_window(threshold_days: float, grid: int = 81) -> float:
    """Fraction of the admissible plane finishing within this many days of the window."""
    if threshold_days < 0.0:
        raise ValueError("a tolerance in days cannot be negative")
    tpot_lo, tpot_hi = TPOT_SCAN_DAYS
    loss_lo, loss_hi = CELL_LOSS_SCAN
    admissible = 0
    within = 0
    for i in range(grid):
        tpot = tpot_lo + (tpot_hi - tpot_lo) * i / (grid - 1)
        for j in range(grid):
            loss = loss_lo + (loss_hi - loss_lo) * j / (grid - 1)
            pt = self_consistent_point(tpot, loss)
            if pt.reservoir_days is None:
                continue
            admissible += 1
            overshoot = pt.overshoot_days
            if overshoot is not None and overshoot <= threshold_days:
                within += 1
    return within / admissible if admissible else 0.0


def sweep_cell_loss_at_measured_tpot() -> RobustnessResult:
    """At the MEASURED canine median Tpot, across the whole cell-loss range."""
    lo, hi = CELL_LOSS_SCAN
    return sweep(
        "cell-loss factor at the measured canine median Tpot",
        lo,
        hi,
        lambda f: self_consistent_point(CANINE_TPOT_MEDIAN_DAYS, f).adds_no_duration,
        contingent_on=(
            "Tpot at the measured canine median of 3.4 d",
            "intrathecal glucocorticoid at the systemic price",
        ),
    )


def sweep_tpot_self_consistent() -> RobustnessResult:
    """THE CORRECTED DECIDING SWEEP: Tpot with growth derived, not pinned to the bar."""
    return sweep(
        "potential doubling time (days), growth derived from the same kinetics",
        CANINE_TS_HOURS / 24.0,
        tpot_absolute_max_days(),
        lambda t: self_consistent_point(t, cell_loss_that_reproduces_the_bar(CANINE_TPOT_MEDIAN_DAYS)).adds_no_duration,
        contingent_on=("the cell-loss factor that reproduces the bar at the median Tpot",),
    )


def report_113s_tpot_sweep_is_corrected() -> dict[str, object]:
    """What report 113 claimed, what it should have claimed, and which way each moves."""
    return {
        "the_inconsistency": THE_INCONSISTENCY_IN_REPORT_113,
        "adverse_direction": (
            "On a binary window criterion the admissible plane closes at "
            f"{plane_scan()['inside_fraction']:.4f} where report 113 reported 0.9246."
        ),
        "favourable_direction": (
            "At the measured median Tpot the route closes across the ENTIRE cell-loss range, and "
            "the binary criterion hides that the failures are bounded near-misses."
        ),
        "what_stands_from_report_113": (
            "The S-phase ceiling itself, ln2/Tpot from 42 dogs; its conviction of report 107's "
            "clearance bracket; the identification of the non-cycle-specific third arm; and the "
            "dissolution of reports 109-111's penetration objections. None of those depends on how "
            "the growth rate was wired."
        ),
        "what_is_withdrawn": (
            "Report 113's statement that the combination 'closes iff the cell-loss factor is at "
            "least 20.4%'. That threshold was an artefact of pinning g while varying Tpot."
        ),
        "status_effect": NO_CEILING_IS_ASSERTED,
    }


def self_consistent_kinetics_claim() -> Claim:
    """The corrected load-bearing claim for L6's compartment arm."""
    scan = plane_scan()
    median_sweep = sweep_cell_loss_at_measured_tpot()
    return Claim(
        name="L6 compartment arm under self-consistent kinetics",
        statement=(
            f"With net growth derived from the same kinetics that set the compartment rate "
            f"(g = (ln2/Tpot)(1 - phi_L)), the compartment's net decline is exactly "
            f"b*phi_L + S: the S-phase kill and the growth term cancel, so what clears the "
            f"compartment is the cell-loss rate plus the non-cycle-specific arm. At the MEASURED "
            f"canine median Tpot of {CANINE_TPOT_MEDIAN_DAYS} d the combination finishes inside "
            f"the reservoir window across the ENTIRE cell-loss range "
            f"({median_sweep.n_closed}/{median_sweep.n_samples} samples, "
            f"{median_sweep.verdict.name}). Across the full admissible (Tpot, phi_L) plane it "
            f"finishes inside at {scan['inside_fraction']:.1%} of "
            f"{scan['admissible_points']} points, but only {scan['never_clears']} points fail to "
            f"clear the compartment at all: elsewhere the arm overshoots the window by a median of "
            f"{scan['overshoot_median_days']:.1f} d and at most "
            f"{scan['overshoot_max_days']:.1f} d. The residual is a BOUNDED SCHEDULE OVERSHOOT in "
            f"indolent disease, not an open route, and no canine toxicity datum in this repository "
            f"can adjudicate it. The cell stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="derivation:l6_self_consistent_kinetics",
            note=(
                "Derived from PMID 10598945's measured canine Tpot and this repository's exact "
                "two-compartment solution, with the growth rate no longer pinned to the population "
                "bar while the cycle time varies. Corrects report 113's cell-loss threshold, which "
                "was an artefact of that pinning."
            ),
            scope="population",
            scope_basis=(
                "The cancellation identity and the overshoot bound hold across the scanned plane "
                "rather than for a subgroup. The cell-loss factor has no canine measurement and is "
                "scanned, never adopted."
            ),
            stipulated_inputs=(
                (
                    f"the intrathecal glucocorticoid rate of "
                    f"{PREDNISOLONE_RATE_PER_DAY:.4f}/day, carried from this repository's "
                    f"systemic canine glucocorticoid price as report 113 declared, at a 10.8x "
                    f"margin to the 0.00924/day the combination requires"
                ),
                (
                    "the cell-loss factor, which has no canine measurement and is scanned "
                    "across its whole range rather than adopted at any value"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "cell-kinetics", "self-consistency", "report-114"),
    )
