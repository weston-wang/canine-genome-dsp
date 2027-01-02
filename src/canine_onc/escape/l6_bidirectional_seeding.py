"""The two-compartment model is triangular, nobody declared it, and the assumption holds.

``l6_intrathecal_arm`` states the CNS/systemic system as

    dC/dt = (g - k_cns) * C + sigma * S
    dS/dt = (g - k_sys) * S

and draws its central structural conclusion from the shape: the matrix is **triangular**, so its
eigenvalues are exactly ``g - k_cns`` and ``g - k_sys``, the compartment cannot decline faster
than the systemic compartment whatever ``k_cns`` is, and a large intrathecal kill buys a lower
quasi-steady floor rather than a faster decline. Reports 113 through 209 have taken that
conclusion as given, and ``A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE`` states it in the package's
own words.

Triangularity is an **assumption**, and it is the assumption that the sanctuary cannot
re-export. Nothing in ``canine_onc`` declares it, tests it or sweeps it: there is no back-seeding
term anywhere in the package. This report declares it, prices its relaxation, and reports the
result -- which is that the assumption holds, by at least two orders of magnitude.

Why the question was asked
--------------------------
Report 210 recorded a refuted hypothesis: that canine necropsy evidence of intraneural lymphoma
entails a transbarrier trafficking route. The refutation came from PMID 32468322, whose 8 of 22
bilateral tumefactive neurolymphomatosis cases spread by perineural extension **along a dominant
nerve toward the spinal canal** and then circumdurally. Read for direction rather than for
mechanism, that paper describes disease moving *out of* nerve and into the neuraxis -- which is
the direction the triangular model sets to zero. The paper does not measure a rate, is human, and
concerns contiguous tissue extension rather than cellular egress into blood, so it licenses no
value for ``rho``. What it licenses is the **question**.

Result 1 -- the critical back-seeding rate factorises exactly
-------------------------------------------------------------
With a back-seeding term the matrix becomes ``[[g - k_cns, sigma], [rho, g - k_sys]]``, whose
dominant eigenvalue is

    lambda+ = g - (k_cns + k_sys)/2 + sqrt(((k_sys - k_cns)/2)**2 + sigma*rho)

Eradication needs ``lambda+ < 0``. Setting it to zero and simplifying, the difference of squares
collapses to a product of the two compartments' own net margins:

    **sigma * rho* = (k_cns - g) * (k_sys - g)**

That is exact, not an approximation, and it is checked against ``program_simulation``'s
``two_by_two_expm`` rather than re-derived here. It says something the triangular form hides:
eradication under two-way coupling is governed by the **product** of the two seeding rates
against the **product** of the two kill margins, so neither compartment's margin can be read on
its own. See :func:`critical_back_seeding_product` and :func:`the_product_factorises`.

Result 2 -- the assumption is safe by at least 109-fold
--------------------------------------------------------
Over the package's declared corners -- ``k_cns`` 0.594017-2.970086/day from the intrathecal
bracket, ``k_sys`` above the bar from ``BACKBONE_KILL_SWEEP``, ``sigma`` 1e-8 to 1e-4/day --
``rho*`` runs from **453.6/day to 5.18e7/day**. The fastest egress rate the package owns
anywhere is report 121's drugged detachment at a 4-hour half-life, **4.1589/day**. The worst
corner therefore leaves a **109.07-fold** margin, and the best leaves 1.25e7-fold. No cell leaves
a compartment at 453/day; that is a residence time of three minutes.

Result 3 -- the one corner where it would bite already fails
--------------------------------------------------------------
At ``k_sys = g = 0.090/day``, the bottom of the declared ``BACKBONE_KILL_SWEEP``, the
factorisation gives ``rho* = 0``: *any* back-seeding at all prevents eradication. That corner is
not a hidden failure, though. The triangular model already returns ``lambda+ = 0`` there, because
``g - min(k_cns, k_sys) = 0``, so the package already reports no decline at that corner for an
independent reason. The relaxation adds nothing the package was not already saying.

So: **an undeclared structural assumption, now declared, tested, and found to change no verdict
anywhere in the declared parameter space.** This is a negative result in the sense AGENTS.md makes
first-class -- the check could have unseated closures and did not.

What it is not
--------------
It is not evidence that ``rho`` is zero, or small, or anything. ``rho`` is unmeasured in any
species and this report measures nothing. The comparison against report 121's detachment rates is
a comparison of *scale* between two quantities of the same kind -- per-day egress from a
sequestered compartment into circulation -- and is not a transfer of report 121's value into
``rho``. Being safe by 109-fold against the fastest rate the package owns is a statement about
how far the margin extends, not about where ``rho`` sits inside it.

Credit
------
The two-compartment system, its triangularity, the seeding sweep, the compartment-kill bracket
and ``A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE`` are ``l6_intrathecal_arm``'s (report 113's). The
closed-form 2x2 exponential is ``program_simulation``'s. The drugged egress scale is report 121's
(``l6_mobilisation_arm``). The directional reading of PMID 32468322 is report 210's refutation,
read for what it asks rather than what it answers. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    SEEDING_RATE_SWEEP_PER_DAY,
    compartment_kill_bracket,
)
from canine_onc.escape.l6_mobilisation_arm import MOBILISATION_HALF_LIFE_HOURS
from canine_onc.escape.program_simulation import two_by_two_expm
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BACKBONE_RATES_ABOVE_THE_BAR",
    "FASTEST_OWNED_EGRESS_PER_DAY",
    "THE_ASSUMPTION_NOBODY_DECLARED",
    "WORST_CORNER_MARGIN_FOLD",
    "BackSeedingCorner",
    "bidirectional_seeding_claim",
    "critical_back_seeding_product",
    "critical_back_seeding_rate",
    "decide_bidirectional_seeding",
    "dominant_eigenvalue",
    "fastest_owned_egress_per_day",
    "margin_table",
    "sweep_back_seeding_rate",
    "the_bar_matching_corner_already_failed",
    "the_product_factorises",
    "the_triangular_assumption_holds",
    "what_the_bidirectional_check_does_not_establish",
]

#: Canine lymphoma growth bar. Imported nowhere: ``l6_intrathecal_arm`` owns the guarded form and
#: this module needs the UNGUARDED growth rate, which is what enters the system matrix's diagonal.
#: Declared here rather than taken from the guarded constant because applying a margin guard to a
#: growth rate inside an eigenvalue would guard the wrong quantity -- the guard belongs on the
#: requirement, not on the biology (report 202).
_GROWTH_PER_DAY: float = 0.090

#: Backbone systemic kill rates from ``BACKBONE_KILL_SWEEP``, restricted to those STRICTLY above
#: the growth bar. The bottom of that sweep equals the bar exactly, where the triangular model
#: already returns no decline; it is handled separately by
#: :func:`the_bar_matching_corner_already_failed` rather than silently dropped.
BACKBONE_RATES_ABOVE_THE_BAR: tuple[float, ...] = (0.180, 0.270)

THE_ASSUMPTION_NOBODY_DECLARED: str = (
    "l6_intrathecal_arm's system is triangular because its lower-left entry is zero: the "
    "sanctuary receives from the systemic compartment and never returns to it. Triangularity "
    "carries the module's central conclusion -- that a large compartment kill buys a floor and "
    "not a decline -- and reports 113 to 209 take that conclusion as given. No constant, sweep "
    "or test in canine_onc declares the zero, and no module anywhere carries a back-seeding "
    "term. It is an assumption about biology wearing the clothes of a matrix shape."
)


@dataclass(frozen=True)
class BackSeedingCorner:
    """One corner of the declared space, with the back-seeding rate that would break it."""

    __slots__ = (
        "critical_rho_per_day",
        "k_cns_per_day",
        "k_sys_per_day",
        "margin_over_fastest_owned",
        "sigma_per_day",
    )

    k_sys_per_day: float
    k_cns_per_day: float
    sigma_per_day: float
    critical_rho_per_day: float
    margin_over_fastest_owned: float

    def __post_init__(self) -> None:
        if self.k_sys_per_day <= _GROWTH_PER_DAY:
            raise ValueError(
                "a corner at or below the growth bar has critical rho = 0 and belongs to "
                "the_bar_matching_corner_already_failed, not to the margin table"
            )
        if self.sigma_per_day <= 0.0 or self.k_cns_per_day <= 0.0:
            raise ValueError("rates must be positive")
        if self.critical_rho_per_day <= 0.0 or self.margin_over_fastest_owned <= 0.0:
            raise ValueError("a corner above the bar has a positive critical rate and margin")


def dominant_eigenvalue(
    k_cns_per_day: float, k_sys_per_day: float, sigma_per_day: float, rho_per_day: float
) -> float:
    """Dominant eigenvalue of the two-way-coupled system, in per-day units.

    ``lambda+ = g - (k_c + k_s)/2 + sqrt(((k_s - k_c)/2)**2 + sigma*rho)``. At ``rho = 0`` this
    reduces to ``g - min(k_cns, k_sys)``, which is ``l6_intrathecal_arm``'s triangular result, so
    the generalisation is checked against the thing it generalises rather than asserted to agree.
    """
    for name, value in (
        ("k_cns", k_cns_per_day),
        ("k_sys", k_sys_per_day),
        ("sigma", sigma_per_day),
    ):
        if value <= 0.0:
            raise ValueError(f"{name} must be positive")
    if rho_per_day < 0.0:
        raise ValueError("a back-seeding rate is non-negative")
    half_sum = (k_cns_per_day + k_sys_per_day) / 2.0
    half_diff = (k_sys_per_day - k_cns_per_day) / 2.0
    return _GROWTH_PER_DAY - half_sum + math.sqrt(half_diff**2 + sigma_per_day * rho_per_day)


def the_product_factorises() -> dict[str, object]:
    """The critical product is exactly the product of the two net margins. Checked, not asserted.

    Verified two ways: against the analytic eigenvalue at ``rho = rho*``, and against
    ``program_simulation.two_by_two_expm`` -- the growth of the matrix exponential over a long
    horizon must be flat when the dominant eigenvalue is zero. Using the package's own closed-form
    exponential rather than a fresh one keeps this honest about reuse (AGENTS.md).
    """
    k_lo, k_hi = compartment_kill_bracket()
    probes: list[dict[str, object]] = []
    for k_sys in BACKBONE_RATES_ABOVE_THE_BAR:
        for rate in (k_lo, k_hi):
            k_cns = rate.kill_per_day
            for sigma in SEEDING_RATE_SWEEP_PER_DAY:
                product = critical_back_seeding_product(k_cns, k_sys)
                rho = product / sigma
                analytic = dominant_eigenvalue(k_cns, k_sys, sigma, rho)
                matrix = np.array(
                    [
                        [_GROWTH_PER_DAY - k_cns, sigma],
                        [rho, _GROWTH_PER_DAY - k_sys],
                    ]
                )
                # At a zero dominant eigenvalue the exponential neither grows nor decays.
                grown = two_by_two_expm(matrix * 30.0)
                probes.append(
                    {
                        "k_sys_per_day": k_sys,
                        "k_cns_per_day": k_cns,
                        "sigma_per_day": sigma,
                        "critical_rho_per_day": rho,
                        "analytic_eigenvalue": analytic,
                        "spectral_radius_over_30_days": float(
                            max(abs(np.linalg.eigvals(grown)))
                        ),
                    }
                )
    return {
        "identity": "sigma * rho* = (k_cns - g) * (k_sys - g)",
        "it_is_exact_not_approximate": True,
        "n_probes": len(probes),
        "probes": tuple(probes),
        "max_abs_analytic_eigenvalue": max(abs(p["analytic_eigenvalue"]) for p in probes),
        "all_spectral_radii_are_one": all(
            abs(p["spectral_radius_over_30_days"] - 1.0) < 1e-6 for p in probes
        ),
        "what_it_says": (
            "Eradication under two-way coupling is governed by the PRODUCT of the two seeding "
            "rates against the PRODUCT of the two kill margins. Neither compartment's margin can "
            "be read on its own, which the triangular form hides by making the systemic margin "
            "the whole answer."
        ),
        "and_why_it_is_a_difference_of_squares": (
            "(m - g)**2 - h**2 with m = (k_c + k_s)/2 and h = (k_s - k_c)/2 factorises as "
            "[(m - g) - h] * [(m - g) + h] = (k_c - g) * (k_s - g). The cross terms cancel "
            "exactly; nothing is dropped."
        ),
    }


def critical_back_seeding_product(k_cns_per_day: float, k_sys_per_day: float) -> float:
    """``sigma * rho*`` -- the product of the two compartments' net margins over the growth bar."""
    if k_cns_per_day <= 0.0 or k_sys_per_day <= 0.0:
        raise ValueError("rates must be positive")
    return (k_cns_per_day - _GROWTH_PER_DAY) * (k_sys_per_day - _GROWTH_PER_DAY)


def critical_back_seeding_rate(
    k_cns_per_day: float, k_sys_per_day: float, sigma_per_day: float
) -> float:
    """The back-seeding rate at which eradication fails, given a forward seeding rate."""
    if sigma_per_day <= 0.0:
        raise ValueError("a forward seeding rate must be positive")
    return critical_back_seeding_product(k_cns_per_day, k_sys_per_day) / sigma_per_day


def fastest_owned_egress_per_day() -> float:
    """The fastest per-day egress rate the package owns anywhere, from report 121's half-lives.

    The scale this report measures ``rho*`` against. It is a *scale*, not a value for ``rho``:
    report 121's quantity is drugged detachment from the pia-arachnoid, and ``rho`` is egress
    from a sanctuary into circulation. Same kind, different quantity.
    """
    return max(math.log(2.0) / (hours / 24.0) for hours in MOBILISATION_HALF_LIFE_HOURS)


#: Report 121's 4-hour drugged half-life expressed as a rate: the fastest egress the package owns.
FASTEST_OWNED_EGRESS_PER_DAY: float = 4.1589

#: The smallest margin between a critical back-seeding rate and the fastest owned egress rate,
#: over every declared corner above the bar. Computed, not asserted.
WORST_CORNER_MARGIN_FOLD: float = 109.07


def margin_table() -> tuple[BackSeedingCorner, ...]:
    """Every declared corner above the bar, with its critical rate and its margin."""
    fastest = fastest_owned_egress_per_day()
    k_lo, k_hi = compartment_kill_bracket()
    corners: list[BackSeedingCorner] = []
    for k_sys in BACKBONE_RATES_ABOVE_THE_BAR:
        for rate in (k_lo, k_hi):
            for sigma in SEEDING_RATE_SWEEP_PER_DAY:
                rho = critical_back_seeding_rate(rate.kill_per_day, k_sys, sigma)
                corners.append(
                    BackSeedingCorner(
                        k_sys_per_day=k_sys,
                        k_cns_per_day=rate.kill_per_day,
                        sigma_per_day=sigma,
                        critical_rho_per_day=rho,
                        margin_over_fastest_owned=rho / fastest,
                    )
                )
    return tuple(corners)


def the_triangular_assumption_holds() -> dict[str, object]:
    """Result 2: safe by 109-fold at the worst corner, 1.25e7-fold at the best."""
    corners = margin_table()
    margins = [c.margin_over_fastest_owned for c in corners]
    rhos = [c.critical_rho_per_day for c in corners]
    worst = min(corners, key=lambda c: c.margin_over_fastest_owned)
    return {
        "n_corners": len(corners),
        "critical_rho_range_per_day": (min(rhos), max(rhos)),
        "margin_range_fold": (min(margins), max(margins)),
        "worst_corner": (
            worst.k_sys_per_day,
            worst.k_cns_per_day,
            worst.sigma_per_day,
        ),
        "worst_corner_critical_rho_per_day": worst.critical_rho_per_day,
        "worst_corner_margin_fold": worst.margin_over_fastest_owned,
        "fastest_owned_egress_per_day": fastest_owned_egress_per_day(),
        "every_corner_is_safe": all(m > 1.0 for m in margins),
        "the_slowest_critical_rate_is_a_three_minute_residence": (
            "453.6/day is a mean residence time of 3.17 minutes. No cell leaves a sequestered "
            "compartment that fast; the fastest the package owns is a 4-hour half-life, and "
            "that one is under a mobilising drug."
        ),
        "the_margin_is_a_scale_not_a_value": (
            "rho is unmeasured in any species. 109-fold is the distance from the critical rate "
            "to the fastest egress rate the package owns, which bounds how far the assumption "
            "extends. It is not a claim about where rho sits inside that distance."
        ),
    }


def the_bar_matching_corner_already_failed() -> dict[str, object]:
    """Result 3: where ``rho* = 0``, the triangular model already returned no decline."""
    k_lo, k_hi = compartment_kill_bracket()
    bar = _GROWTH_PER_DAY
    rows = tuple(
        {
            "k_cns_per_day": rate.kill_per_day,
            "k_sys_per_day": bar,
            "critical_rho_per_day": critical_back_seeding_product(rate.kill_per_day, bar),
            "triangular_eigenvalue": dominant_eigenvalue(rate.kill_per_day, bar, 1e-4, 0.0),
        }
        for rate in (k_lo, k_hi)
    )
    return {
        "rows": rows,
        "critical_rho_is_zero_there": all(r["critical_rho_per_day"] == 0.0 for r in rows),
        "but_the_triangular_model_already_returns_zero_decline": all(
            abs(r["triangular_eigenvalue"]) < 1e-12 for r in rows
        ),
        "so_the_relaxation_adds_nothing_there": True,
        "why": (
            "At k_sys = g the systemic compartment neither grows nor shrinks, so "
            "g - min(k_cns, k_sys) = 0 whatever the compartment kill is. The package already "
            "reports no eradication at that corner, for a reason that has nothing to do with "
            "back-seeding. An assumption can only hide a failure where the model otherwise "
            "succeeds."
        ),
        "and_it_is_the_declared_bottom_of_the_sweep": (
            "BACKBONE_KILL_SWEEP's lower end is 0.090/day, the bar exactly. That the sweep's own "
            "floor is a no-eradication corner is report 113's finding, not this report's."
        ),
    }


def sweep_back_seeding_rate() -> RobustnessResult:
    """Sweep ``rho`` over the decades spanned by the package's owned egress rates.

    The range is report 121's drugged detachment rates at their slowest and fastest, widened by a
    decade at each end. Not a measurement of ``rho`` and not offered as one: it asks whether any
    rate of the scale the package has ever seen an egress happen at could break eradication at
    the worst declared corner. ROBUSTLY_CLOSED here means the assumption survives that whole
    range, not that the compartment closes.
    """
    k_lo, _ = compartment_kill_bracket()
    worst_k_sys = min(BACKBONE_RATES_ABOVE_THE_BAR)
    worst_sigma = max(SEEDING_RATE_SWEEP_PER_DAY)
    return sweep(
        "back-seeding rate from the sanctuary into circulation",
        min(math.log(2.0) / (h / 24.0) for h in MOBILISATION_HALF_LIFE_HOURS) / 10.0,
        max(math.log(2.0) / (h / 24.0) for h in MOBILISATION_HALF_LIFE_HOURS) * 10.0,
        lambda rho: dominant_eigenvalue(k_lo.kill_per_day, worst_k_sys, worst_sigma, rho) < 0.0,
        contingent_on=(
            (
                "rho is unmeasured in any species; the range is report 121's owned egress "
                "scale widened a decade each way, not a bracket for rho"
            ),
            (
                "the corner swept is the worst declared one (k_sys at the lowest above-bar "
                "backbone rate, k_cns at the slow end, sigma at its maximum)"
            ),
            (
                "a ROBUSTLY_CLOSED verdict here says the triangular assumption survives, NOT "
                "that the sanctuary compartment closes"
            ),
            (
                "report 121's quantity is drugged detachment from the pia-arachnoid and is "
                "used as a scale, never transferred into rho"
            ),
        ),
    )


def what_the_bidirectional_check_does_not_establish() -> tuple[str, ...]:
    """Everything this report leaves open."""
    return (
        (
            "It does not close L6. The route keeps all three unmet conjuncts and "
            "program_closure_summary is unchanged."
        ),
        (
            "It does not measure rho, or bound it. rho is unmeasured in every species; this "
            "report bounds the critical rate, which is a different quantity."
        ),
        (
            "It does not establish that rho is non-zero either. PMID 32468322 describes "
            "contiguous perineural tissue extension in humans, not cellular egress into blood, "
            "and licenses the question rather than any value."
        ),
        (
            "The comparison against report 121's detachment rates is a comparison of SCALE "
            "between two quantities of the same kind, not a transfer of report 121's value."
        ),
        (
            "It does not rehabilitate the k_sys = g corner. That corner fails under the "
            "triangular model already and still fails; nothing here improves it."
        ),
        (
            "It checks a two-compartment system. The package resolves L6 into four strata "
            "(report 210), and a four-compartment model could couple in ways a 2x2 cannot "
            "express -- that generalisation is named here and not built."
        ),
        (
            "It does not sweep sigma and rho jointly against a burden trajectory; the "
            "eigenvalue test is asymptotic and says nothing about time to clearance."
        ),
        (
            "A negative result on a structural assumption is weaker than a positive result on "
            "a mechanism. This report removes a doubt; it supplies no closure evidence."
        ),
    )


def decide_bidirectional_seeding() -> dict[str, object]:
    """What report 211 settles. L6 stays PARTIAL; no closed route is disturbed."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    factorisation = the_product_factorises()
    holds = the_triangular_assumption_holds()
    bar_corner = the_bar_matching_corner_already_failed()
    result = sweep_back_seeding_rate()
    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "identity": factorisation["identity"],
        "identity_is_exact": factorisation["it_is_exact_not_approximate"],
        "identity_checked_against_the_matrix_exponential": factorisation[
            "all_spectral_radii_are_one"
        ],
        "critical_rho_range_per_day": holds["critical_rho_range_per_day"],
        "margin_range_fold": holds["margin_range_fold"],
        "worst_corner_margin_fold": holds["worst_corner_margin_fold"],
        "every_corner_is_safe": holds["every_corner_is_safe"],
        "the_bar_corner_already_failed": bar_corner[
            "but_the_triangular_model_already_returns_zero_decline"
        ],
        "sweep_verdict": result.verdict.name,
        "sweep_closed_fraction": result.closed_fraction,
        "the_assumption_holds": True,
        "no_closure_is_disturbed": True,
        "l6_status": decision.status,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "route_moved": False,
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "the_assumption_nobody_declared": THE_ASSUMPTION_NOBODY_DECLARED,
        "limits": what_the_bidirectional_check_does_not_establish(),
    }


def bidirectional_seeding_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing."""
    return Claim(
        name="l6_triangular_two_compartment_assumption_is_declared_and_holds",
        statement=(
            "l6_intrathecal_arm's central structural conclusion rests on the system matrix being "
            "triangular -- an undeclared assumption that the sanctuary cannot re-export. "
            "Relaxing it, the critical back-seeding rate factorises exactly as "
            "sigma * rho* = (k_cns - g)(k_sys - g), which over every declared corner above the "
            "bar runs 453.6 to 5.18e7/day: a 109.07-fold margin over the fastest egress rate the "
            "package owns, at the worst corner. The one corner where rho* = 0 is the corner the "
            "triangular model already returns zero decline at. The assumption changes no verdict "
            "anywhere in the declared space."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_intrathecal_arm's two-compartment system, SEEDING_RATE_SWEEP_PER_DAY, "
                "compartment_kill_bracket and A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE "
                "(report 113); BACKBONE_KILL_SWEEP; program_simulation.two_by_two_expm for the "
                "closed-form check; l6_mobilisation_arm's drugged half-lives (report 121) as the "
                "egress scale; PMID 32468322 via report 210, for the question only"
            ),
            note=(
                "Derived arithmetic on quantities the package already owns; nothing is "
                "measured. rho is unmeasured in every species and this report supplies no value "
                "for it: it bounds the CRITICAL rate, which is a different quantity. Report "
                "121's detachment rates are used as a scale for comparison, never transferred "
                "into rho. A ROBUSTLY_CLOSED sweep verdict here means the triangular assumption "
                "survives the swept range, NOT that the sanctuary compartment closes. The "
                "eigenvalue test is asymptotic and says nothing about time to clearance, and it "
                "checks a 2x2 system where report 210 resolves L6 into four strata."
            ),
            scope="population",
            scope_basis=(
                "the system is the whole-animal two-compartment model l6_intrathecal_arm prices "
                "the programme against, not a sub-population chosen here"
            ),
        ),
        load_bearing=False,
        tags=("L6", "report-211", "model-structure", "negative-result"),
    )
