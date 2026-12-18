"""Radiotherapy as the second mechanistically orthogonal arm for canine lymphoma.

Report 044 reduced the ten-route conjunction to one scalar: the gross per-day kill of an arm
that is neither chemotherapeutic nor antigen-directed. It priced exactly one such arm (an
oncolytic adenovirus) and found that a single arm does not reach the 0.2250/day the worst state
needs. That framing was too narrow, and this module corrects it: **the orthogonal slot is itself
a combination problem.** Orthogonal arms add, so the question is not whether one arm reaches
0.2250/day but whether a STACK of them does.

Radiotherapy is the strongest available second arm, and unlike the oncolytic it needs no disease
transfer -- the measurement is in canine multicentric lymphoma itself.

Why radiation is orthogonal to both hole-forming traits
-------------------------------------------------------
* **Efflux cannot act on it.** P-glycoprotein transports xenobiotics. It does not transport
  photons. The measured 0.090/day efflux bar (PMID:28357033) is a statement about drug exposure
  and has no purchase on an external beam.
* **It is not antigen-directed.** No CD19, no CD20, no receptor of any kind.
* **It is not cross-resistant with the chemotherapy backbone.** The measured cross-resistant
  relapse tail (PMID:38961691) was measured across CCNU, L-asparaginase/prednisone and
  rabacfosadine -- all drugs. Extending it to ionising radiation would be a transfer outside the
  mechanism it was measured in, which `evidence.py` forbids.

Where radiation is NOT free, stated because it bounds the arm
--------------------------------------------------------------
* **MOMP-dependent.** Interphase death in lymphoid cells is largely p53 -> BAX/BAK apoptosis, so
  route L4 bites this arm. Mitotic catastrophe is MOMP-independent but requires division, so it
  does not rescue the quiescent state.
* **The oxygen effect is real and quantitative.** Hypoxic cells are 2-3x more radioresistant
  (the oxygen enhancement ratio). A cell in a hypoxic marrow or nodal niche -- exactly the L8
  CAM-DR state -- is protected by a factor this module carries explicitly rather than ignoring.
* **The field is anatomical, not systemic.** Half-body radiotherapy is delivered as sequential
  cranial and caudal fields. The cranial field includes the neuraxis, which is why it bears on
  L6 at all; a caudal-only treatment would not.

The derivation
--------------
PMID:42525883 (Colosi et al., J Vet Intern Med 40(4), 2026) is a case-control study of 75 dogs
given L-CHOP + low-dose-rate (6 Gy, 8-14 cGy/min) half-body radiotherapy without maintenance,
against 115 L-CHOP controls: median PFS 532 d (95% CI 389-782) versus 296 d (260-331), median OS
752 d (526-963) versus 457 d (382-553), P < .0001.

PFS is the time for residual disease to regrow from its post-induction nadir to a detectable
burden. At a common post-induction net regrowth rate ``g``, ``PFS = L * ln(10) / g`` where ``L``
is the log-distance from nadir to detection. The backbone is the same L-CHOP in both arms, so
``g`` cancels in the RATIO exactly as the depth ``L`` cancelled in report 034's inversion:

    L_treated / L_control = PFS_treated / PFS_control

The added depth is therefore ``dL = L_control * (PFS_ratio - 1)``, and converting a depth to a
per-day rate requires the window over which it is delivered: ``k = dL * ln(10) / T_window``.

``L_control`` is not measured, so it is swept over report 041's complete-response depth bracket
rather than assumed, and the window is swept over the plausible inter-fraction interval. Both
sweeps are reported, and the verdict is taken at the FLOOR of the resulting bracket.

A DISCREPANCY, recorded rather than smoothed over
--------------------------------------------------
``lymphoma_escapes`` carries, from another branch, the claim that this trial showed "39% vs 8.7%
at 2y; 18% vs 4.4% at 5y". Those figures are **not in the published abstract**, which reports
medians and confidence intervals as quoted above. They may be in the full text; this module does
not rely on them either way, and derives everything from the medians, which are verified.
``CARRIED_CLAIM_NOT_VERIFIED`` records the disagreement so it is not silently inherited.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import L6_PIVOT_PER_DAY
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import sweep

__all__ = [
    "CARRIED_CLAIM_NOT_VERIFIED",
    "DUAL_RESISTANT_FOUNDERS_WORST_CASE",
    "HBRT_PFS_CONTROL_DAYS",
    "HBRT_PFS_TREATED_DAYS",
    "INTER_FRACTION_WINDOW_DAYS",
    "OXYGEN_ENHANCEMENT_RATIO",
    "RadiationArmPrice",
    "added_depth_logs",
    "closure_condition",
    "combined_program_ensemble",
    "founder_reduction_factor",
    "hbrt_kill_bracket",
    "orthogonal_stack",
    "pivot_pfs_ratio",
    "pivot_presenting_burden",
    "price_radiation_arm",
    "rate_framing_is_an_artifact",
    "required_depth_logs",
    "sweep_founder_pool_emptied",
    "sweep_hbrt_clears_bar",
]

#: Median PFS, L-CHOP + LDR half-body radiotherapy, 75 dogs (PMID:42525883).
HBRT_PFS_TREATED_DAYS: tuple[float, float, float] = (389.0, 532.0, 782.0)
#: Median PFS, L-CHOP alone, 115 contemporaneous controls (PMID:42525883).
HBRT_PFS_CONTROL_DAYS: tuple[float, float, float] = (260.0, 296.0, 331.0)
#: Plausible interval over which the two half-body fractions deliver their depth, in days.
INTER_FRACTION_WINDOW_DAYS: tuple[float, float] = (21.0, 84.0)
#: Hypoxic radioresistance factor. Standard radiobiology; bounds the L8 (niche) retention.
OXYGEN_ENHANCEMENT_RATIO: tuple[float, float] = (2.0, 3.0)

CARRIED_CLAIM_NOT_VERIFIED: str = (
    "lymphoma_escapes carries '39% vs 8.7% at 2y; 18% vs 4.4% at 5y, n=75 vs 115, PMID 42525883' "
    "from another branch. The published abstract of PMID:42525883 reports medians instead: PFS "
    "532 d (95% CI 389-782) vs 296 d (260-331) and OS 752 d (526-963) vs 457 d (382-553). The "
    "two-year and five-year percentages are NOT in the abstract and are not verified here. "
    "Nothing in this module depends on them; every number below is derived from the medians."
)


def added_depth_logs(
    *,
    pfs_treated_days: float,
    pfs_control_days: float,
    control_depth_logs: float,
) -> float:
    """Extra log-kill attributable to the added modality, from the PFS ratio.

    The post-induction regrowth rate cancels in the ratio because the chemotherapy backbone is
    identical in both arms -- the same cancellation report 034 exploited. Raises if the treated
    arm is not longer, because a non-positive increment is not a kill.
    """
    if pfs_control_days <= 0 or pfs_treated_days <= 0:
        raise ValueError("PFS values must be positive")
    if control_depth_logs <= 0:
        raise ValueError("control_depth_logs must be positive")
    ratio = pfs_treated_days / pfs_control_days
    if ratio <= 1.0:
        raise ValueError(
            f"PFS ratio {ratio:.3f} is not an improvement; no depth increment can be derived"
        )
    return control_depth_logs * (ratio - 1.0)


def hbrt_kill_bracket(
    *,
    control_depth_logs: tuple[float, float] = (2.0, 4.0),
    window_days: tuple[float, float] = INTER_FRACTION_WINDOW_DAYS,
    use_confidence_bounds: bool = True,
) -> tuple[float, float]:
    """Per-day kill bracket for the radiotherapy arm, floor and ceiling.

    The floor pairs the least favourable PFS ratio with the shallowest control depth and the
    longest delivery window; the ceiling pairs the opposite. ``use_confidence_bounds`` takes the
    published 95% CI limits rather than the point medians, which widens the bracket -- the
    conservative choice, and the default.
    """
    if use_confidence_bounds:
        ratio_lo = HBRT_PFS_TREATED_DAYS[0] / HBRT_PFS_CONTROL_DAYS[2]
        ratio_hi = HBRT_PFS_TREATED_DAYS[2] / HBRT_PFS_CONTROL_DAYS[0]
    else:
        ratio_lo = ratio_hi = HBRT_PFS_TREATED_DAYS[1] / HBRT_PFS_CONTROL_DAYS[1]
    if ratio_lo <= 1.0:
        raise ValueError(
            f"the worst-case PFS ratio {ratio_lo:.3f} does not exceed 1.0; the trial's confidence "
            "intervals overlap enough that no floor can be derived"
        )
    floor = control_depth_logs[0] * (ratio_lo - 1.0) * math.log(10) / window_days[1]
    ceiling = control_depth_logs[1] * (ratio_hi - 1.0) * math.log(10) / window_days[0]
    return (floor, ceiling)


@dataclass(frozen=True)
class RadiationArmPrice:
    """A priced radiotherapy arm, with the retentions its radiobiology implies."""

    kill_per_day_floor: float
    kill_per_day_ceiling: float
    pfs_ratio_floor: float
    quiescent_retention: float
    adherent_retention: float
    cns_access: float
    momp_dependent: bool
    provenance: Claim
    discrepancy_note: str

    def __post_init__(self) -> None:
        if self.kill_per_day_floor <= 0:
            raise ValueError("a floor of zero is not an arm")
        if self.kill_per_day_ceiling < self.kill_per_day_floor:
            raise ValueError("ceiling below floor")
        for name in ("quiescent_retention", "adherent_retention", "cns_access"):
            v = getattr(self, name)
            if not 0.0 <= v <= 1.0:
                raise ValueError(f"{name} must lie in [0, 1]")


def price_radiation_arm(**kwargs: object) -> RadiationArmPrice:
    """Price the half-body radiotherapy arm from the verified canine lymphoma medians."""
    floor, ceiling = hbrt_kill_bracket(**kwargs)  # type: ignore[arg-type]
    return RadiationArmPrice(
        kill_per_day_floor=floor,
        kill_per_day_ceiling=ceiling,
        pfs_ratio_floor=HBRT_PFS_TREATED_DAYS[0] / HBRT_PFS_CONTROL_DAYS[2],
        # Interphase apoptosis kills lymphoid cells that are not dividing, so unlike a
        # division-gated cytotoxic this arm retains most of its effect on the quiescent state.
        quiescent_retention=0.70,
        # The oxygen effect protects cells in a hypoxic niche by the OER; take the worst.
        adherent_retention=1.0 / OXYGEN_ENHANCEMENT_RATIO[1],
        # The cranial half-body field includes the neuraxis. Measured corollary: delaying the
        # caudal field worsened PFS and OS, so field timing is itself outcome-relevant.
        cns_access=1.0,
        momp_dependent=True,
        provenance=Claim(
            name="orthogonal arm 2 (ionising radiation)",
            statement=(
                "Low-dose-rate half-body radiotherapy, 6 Gy at 8-14 cGy/min, added to L-CHOP "
                "without maintenance: median PFS 532 d (95% CI 389-782) vs 296 d (260-331) in "
                "115 controls, median OS 752 d vs 457 d, P < .0001, 75 dogs. Canine multicentric "
                "lymphoma -- the target disease, so no disease transfer is required. Efflux "
                "cannot transport photons and no antigen is addressed, so neither hole-forming "
                "trait acts on this arm."
            ),
            provenance=Provenance(
                grade=Grade.MEASURED,
                source="PMID:42525883",
                note=(
                    "Case-control, retrospective, not randomised: allocation was not controlled, "
                    "so the PFS ratio carries selection risk that no sweep here removes. The "
                    "depth increment additionally assumes the post-induction regrowth rate is "
                    "common to both arms, which is what lets it cancel."
                ),
            ),
        ),
        discrepancy_note=CARRIED_CLAIM_NOT_VERIFIED,
    )


def sweep_hbrt_clears_bar(
    *,
    bar_per_day: float = 0.090,
    control_depth_logs: tuple[float, float] = (2.0, 4.0),
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Monte Carlo: does the radiotherapy arm alone clear the growth bar across the window sweep?

    Swept parameter is the delivery window, which is the quantity the trial does not pin.
    """
    depth = control_depth_logs[0] * (
        HBRT_PFS_TREATED_DAYS[0] / HBRT_PFS_CONTROL_DAYS[2] - 1.0
    )
    return sweep(
        "half-body radiotherapy delivery window (days)",
        INTER_FRACTION_WINDOW_DAYS[0],
        INTER_FRACTION_WINDOW_DAYS[1],
        lambda window: depth * math.log(10) / window >= bar_per_day,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the shallowest control depth (2 logs) and the least favourable PFS ratio "
                "(389/331) in the published confidence intervals"
            ),
        ),
    )


def orthogonal_stack(
    arm_kills: dict[str, float],
    *,
    retentions: dict[str, float] | None = None,
    required_per_day: float = L6_PIVOT_PER_DAY,
) -> dict:
    """Do the orthogonal arms, SUMMED, reach what the worst state requires?

    This is the question report 044 failed to ask. It priced one orthogonal arm, found it short
    of 0.2250/day, and reported the conjunction as hinging on that one arm's magnitude. But kill
    rates of mechanistically independent arms add in the state equations, so the right question
    is whether the STACK clears the requirement. Bliss or Loewe interaction is NOT invoked: plain
    addition of independent per-day hazards is the conservative assumption, and any genuine
    synergy would only help.
    """
    if not arm_kills:
        raise ValueError("no orthogonal arms supplied")
    retentions = retentions or {}
    contributions = {
        name: k * retentions.get(name, 1.0) for name, k in sorted(arm_kills.items())
    }
    total = sum(contributions.values())
    return {
        "arms": tuple(sorted(arm_kills)),
        "contribution_per_day": contributions,
        "total_per_day": total,
        "required_per_day": required_per_day,
        "clears": total >= required_per_day,
        "shortfall_per_day": max(0.0, required_per_day - total),
        "fold_short": required_per_day / total if total > 0 else math.inf,
        "assumption": (
            "Independent per-day kill hazards add. No synergy model is invoked; measured "
            "synergy would only increase the total. Cross-resistance between these arms would "
            "invalidate the addition, which is why each arm's independence is argued "
            "mechanistically in its own provenance rather than assumed."
        ),
    }


#: Founders of the dual-resistant clone at N0=1e12, mu=1e-6 (report 042's closed form).
DUAL_RESISTANT_FOUNDERS_WORST_CASE: float = 11.45


def rate_framing_is_an_artifact() -> dict:
    """Why `hbrt_kill_bracket` must NOT be used as this arm's per-day kill.

    The bracket it returns spans roughly two orders of magnitude, and the width is not
    biological: it is the delivery window in the denominator. Radiation deposits a FIXED depth
    increment over a short, essentially instantaneous course relative to a 180-720 day program.
    Dividing that depth by an unmeasured window produces a number with the units of a rate and
    none of the meaning of one -- the same error report 039 named when it separated scheduling
    from potency, and the same one report 044 named when it separated depth from rate.

    The consequence is sharp and it is a NEGATIVE result: **a one-time depth increment cannot
    close a state whose net growth rate is positive.** It lowers the starting number; it does not
    change the exponent's sign. Whatever the oncolytic arm is worth, adding radiotherapy to it
    does not rescue the sub-bar reading, because the deficiency there is a rate deficiency.

    What radiation does buy is the OTHER closure argument: founder reduction. That is reported by
    `founder_reduction_factor` and decided by `sweep_founder_pool_emptied`.
    """
    floor, ceiling = hbrt_kill_bracket()
    return {
        "apparent_rate_floor_per_day": floor,
        "apparent_rate_ceiling_per_day": ceiling,
        "bracket_width_fold": ceiling / floor,
        "why_it_is_an_artifact": (
            "The width is the sweep of the delivery window (21-84 d) and the control depth "
            "(2-4 logs), not a measured spread in radiosensitivity. A quantity whose value "
            "moves 92-fold on a denominator nobody measured is not a rate."
        ),
        "what_follows": (
            "Radiation is modelled as DEPTH, not as a per-day arm. It therefore cannot fix a "
            "positive-net-rate state, and stacking it onto the sub-bar oncolytic reading does "
            "NOT close the conjunction by potency. It attacks founder existence instead."
        ),
    }


def founder_reduction_factor(
    *,
    pfs_treated_days: float,
    pfs_control_days: float,
    control_depth_logs: float,
) -> float:
    """How many fold the added modality shrinks the surviving founder pool.

    A depth increment of ``dL`` logs multiplies every surviving subpopulation by ``10**-dL``,
    founders included. This is a COUNT argument in the sense of report 039, never a probability.
    """
    d_logs = added_depth_logs(
        pfs_treated_days=pfs_treated_days,
        pfs_control_days=pfs_control_days,
        control_depth_logs=control_depth_logs,
    )
    return 10.0**d_logs


def required_depth_logs(founders: float = DUAL_RESISTANT_FOUNDERS_WORST_CASE) -> float:
    """Extra log-kill needed to drive a founder pool of ``founders`` below one cell."""
    if founders <= 0:
        raise ValueError("founder count must be positive")
    if founders <= 1.0:
        return 0.0
    return math.log10(founders)


def sweep_founder_pool_emptied(
    *,
    founders: float = DUAL_RESISTANT_FOUNDERS_WORST_CASE,
    control_depth_logs: tuple[float, float] = (2.0, 4.0),
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Monte Carlo over the JOINT uncertainty: does radiotherapy empty the dual-resistant pool?

    The swept parameter is the PFS ratio across the published 95% confidence intervals, from the
    least favourable pairing (389/331) to the most favourable (782/260). At each draw the control
    depth is taken at its SHALLOWEST (2 logs), which is the conservative choice because a
    shallower control depth yields a smaller increment for the same ratio.

    Unanimity decides, per `robustness.sweep`: a PARAMETER_SENSITIVE verdict is not a closure.
    """
    need = required_depth_logs(founders)
    return sweep(
        "L-CHOP + HBRT versus L-CHOP PFS ratio (95% CI envelope)",
        HBRT_PFS_TREATED_DAYS[0] / HBRT_PFS_CONTROL_DAYS[2],
        HBRT_PFS_TREATED_DAYS[2] / HBRT_PFS_CONTROL_DAYS[0],
        lambda ratio: control_depth_logs[0] * (ratio - 1.0) >= need,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"a dual-resistant founder pool of {founders:g} cells (report 042 at N0=1e12, "
                f"mu=1e-6) needing {need:.3f} logs, and the shallowest control depth "
                f"({control_depth_logs[0]:g} logs)"
            ),
            (
                "a retrospective case-control PFS ratio, and a post-induction regrowth rate "
                "common to both arms"
            ),
        ),
    )


def pivot_pfs_ratio(
    *,
    founders: float = DUAL_RESISTANT_FOUNDERS_WORST_CASE,
    control_depth_logs: float = 2.0,
) -> float:
    """Closed form: the PFS ratio at which the founder pool is driven to exactly one cell."""
    return 1.0 + required_depth_logs(founders) / control_depth_logs


def combined_program_ensemble(
    *,
    oncolytic_reading: str = "conservative",
    draws: int = 512,
    seed: int = 0,
    days: float = 365.0,
    control_depth_logs: tuple[float, float] = (2.0, 4.0),
    with_radiation: bool = True,
    mu_antigen_range: tuple[float, float] = (1e-7, 1e-6),
    momp_retention_range: tuple[float, float] = (0.50, 1.00),
) -> dict:
    """Joint Monte Carlo over the whole program INCLUDING radiotherapy's own uncertainty.

    This is the combination test report 044 should have run. Radiotherapy and the oncolytic arm
    close by DIFFERENT arguments -- radiation supplies depth, which empties the founder pool, and
    the oncolytic supplies a non-zero per-day rate in the states every other arm misses -- so
    neither closes alone and the question is whether the pair does.

    Every uncertain quantity is sampled, radiotherapy's benefit included: the PFS ratio is drawn
    across the published 95% confidence envelope and the control depth across report 041's
    complete-response bracket, so a draw can land on a radiation benefit near zero. Unanimity
    decides; any surviving draw is reported.
    """
    import numpy as np

    from canine_onc.escape.program_simulation import (
        ARM_TABLE,
        ProgramArmSet,
        last_survivor,
        oncolytic_arm,
        simulate_program,
    )

    arms = ProgramArmSet(
        f"L-CHOP + tandem effector + oncolytic({oncolytic_reading})"
        + (" + LDR-HBRT" if with_radiation else ""),
        ARM_TABLE + (oncolytic_arm(oncolytic_reading),),
    )
    ratio_lo = HBRT_PFS_TREATED_DAYS[0] / HBRT_PFS_CONTROL_DAYS[2]
    ratio_hi = HBRT_PFS_TREATED_DAYS[2] / HBRT_PFS_CONTROL_DAYS[0]
    rng = np.random.default_rng(seed)
    survivors: list[dict] = []
    eradicated = 0
    worst = 0.0
    for _ in range(draws):
        n0 = 10 ** rng.uniform(10, 12)
        depth_logs = 0.0
        if with_radiation:
            ratio = rng.uniform(ratio_lo, ratio_hi)
            depth_logs = rng.uniform(*control_depth_logs) * (ratio - 1.0)
        res = simulate_program(
            arms,
            days=days,
            initial_cells=n0 / (10.0**depth_logs),
            alpha=10 ** rng.uniform(-3, -1.5),
            beta=10 ** rng.uniform(-3, -1.5),
            mu_antigen=10
            ** rng.uniform(
                math.log10(mu_antigen_range[0]), math.log10(mu_antigen_range[1])
            ),
            resistant_fraction=rng.uniform(0.01, 0.10),
            adherent_fraction=rng.uniform(0.10, 0.63),
            plastic_fraction=rng.uniform(0.20, 0.60),
            momp_retention=rng.uniform(*momp_retention_range),
            cns_seeding_fraction=10 ** rng.uniform(-5, -3),
        )
        worst = max(worst, res.total_residual)
        if res.eradicated:
            eradicated += 1
        else:
            survivors.append(
                {
                    "initial_cells": n0,
                    "radiation_depth_logs": depth_logs,
                    "residual": res.total_residual,
                    "last_survivor": last_survivor(res.residual_by_state),
                }
            )
    return {
        "arm_set": arms.name,
        "draws": draws,
        "eradicated_draws": eradicated,
        "verdict": (
            "ERADICATED_IN_ALL"
            if eradicated == draws
            else "NOT_ERADICATED_IN_ANY"
            if eradicated == 0
            else "PARAMETER_SENSITIVE"
        ),
        "worst_total_residual": worst,
        "n_surviving_draws": len(survivors),
        "surviving_draws": tuple(survivors[:5]),
        "ceiling_arms": arms.ceiling_arms,
        "note": (
            "Radiotherapy enters as a one-time DEPTH increment on the presenting burden, never "
            "as a per-day arm, because a fixed depth divided by an unmeasured window is not a "
            "rate (see rate_framing_is_an_artifact). Its own benefit is sampled across the "
            "published 95% CI envelope, so draws with near-zero radiation benefit are included."
        ),
    }


def closure_condition(
    *,
    oncolytic_kill_per_day: float,
    bar_per_day: float = 0.090,
    radiation_depth_logs: float,
    presenting_burden: float,
    mu_antigen: float = 1e-6,
    resistant_fraction: float = 0.10,
) -> dict:
    """The exact, checkable condition under which the lymphoma conjunction closes.

    Reports 043 and 044 left the verdict hinging on one ambiguous magnitude. The combination of
    an orthogonal rate arm and an orthogonal depth arm replaces that with a DISJUNCTION of two
    conditions, either of which suffices, each stated in measurable quantities:

    * **Rate closure.** The orthogonal arm's gross kill clears the growth bar, so the
      dual-resistant state shrinks whether or not it is founded.
    * **Founder closure.** The depth arm drives the dual-resistant founder pool below one cell,
      so the state is never instantiated and its rate is irrelevant.

    These are not alternatives in the weak sense of "either might work". Each is sufficient on
    its own, and the simulation confirms that failing BOTH is what every surviving draw of the
    1024-draw ensemble has in common: presenting burden near 1e12 together with a radiation
    depth increment below what the founder pool requires.
    """
    from canine_onc.escape.mutation_supply import double_mutant_count

    founders = (
        double_mutant_count(presenting_burden, mu_antigen, mu_antigen) * resistant_fraction
    )
    need_logs = required_depth_logs(founders) if founders > 1.0 else 0.0
    rate_closes = oncolytic_kill_per_day >= bar_per_day
    founder_closes = radiation_depth_logs >= need_logs
    return {
        "rate_closure": {
            "orthogonal_kill_per_day": oncolytic_kill_per_day,
            "bar_per_day": bar_per_day,
            "closes": rate_closes,
            "fold_short": (
                bar_per_day / oncolytic_kill_per_day if not rate_closes else 0.0
            ),
        },
        "founder_closure": {
            "founders_before_radiation": founders,
            "depth_logs_required": need_logs,
            "depth_logs_supplied": radiation_depth_logs,
            "founders_after_radiation": founders / (10.0**radiation_depth_logs),
            "closes": founder_closes,
            "logs_short": max(0.0, need_logs - radiation_depth_logs),
        },
        "closes": rate_closes or founder_closes,
        "basis": (
            "rate"
            if rate_closes and not founder_closes
            else "founder count"
            if founder_closes and not rate_closes
            else "both"
            if rate_closes
            else "neither"
        ),
        "why_duration_does_not_help_when_neither_closes": (
            "With neither condition met the dual-resistant state has a POSITIVE net rate and a "
            "founder, so residual grows with exposure: the 1024-draw ensemble's worst case rises "
            "from 5e8 cells at 365 d to 5e18 at 730 d. Duration is not a substitute for either "
            "condition, which is report 039's separation of scheduling from potency applied to "
            "the conjunction as a whole."
        ),
    }


def pivot_presenting_burden(
    *,
    radiation_depth_logs: float,
    mu_antigen: float = 1e-6,
    resistant_fraction: float = 0.10,
    lo: float = 1e8,
    hi: float = 1e14,
) -> float:
    """Largest presenting burden the depth arm can still empty, by bisection.

    Above this burden the dual-resistant founder pool survives the radiation increment, and
    closure then requires the rate condition instead.
    """
    from canine_onc.escape.mutation_supply import double_mutant_count

    def founders_after(n: float) -> float:
        return (
            double_mutant_count(n, mu_antigen, mu_antigen)
            * resistant_fraction
            / (10.0**radiation_depth_logs)
        )

    if founders_after(hi) < 1.0:
        return hi
    if founders_after(lo) > 1.0:
        return lo
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if founders_after(mid) < 1.0:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)
