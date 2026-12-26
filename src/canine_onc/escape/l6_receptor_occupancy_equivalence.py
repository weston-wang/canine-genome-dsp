"""Does disrupting SIRPalpha reproduce blocking CD47? Mass action answers, and the answer has a sign.

Report 148 replaced report 146's payload: the modification that belongs on a resident effector is
disruption of **SIRPalpha** (brake release, which is the nerve arm's deficit) rather than a chimeric
antigen receptor (recognition, which is not). That substitution was asserted on the grounds that the
two are "the two sides of one receptor-ligand pair". This module checks it, because an assertion of
that kind is exactly the sort report 148 was itself correcting.

The model, and why it invents nothing
-------------------------------------
CD47 and SIRPalpha bind 1:1. The inhibitory signal is carried by the **complexes**, so the quantity
to compare is the complex count at the contact. For a 1:1 equilibrium with target CD47 density ``T``,
effector SIRPalpha density ``S`` and dissociation constant ``Kd``, mass action gives a closed form::

    C = ( (T + S + Kd) - sqrt( (T + S + Kd)^2 - 4*T*S ) ) / 2

That is the exact solution of ``C^2 - (T+S+Kd)C + T*S = 0``, not a fitted or assumed relation. No
constitutive law is introduced anywhere in this module: the only physical input is 1:1 binding, which
is what the receptor pair is. This matters because a "high-fidelity model" whose core relation is
invented would be fabrication under invariant 1, and the whole point of using mass action here is that
it is not.

The identity that makes the substitution coherent
--------------------------------------------------
``C`` is **symmetric in T and S** -- swap the two densities and the complex count is unchanged. That is
visible in the formula and verified over a grid in :func:`the_complex_count_is_symmetric`. So the
inhibitory signal does not care which partner is removed; it cares how many complexes remain. Removing
SIRPalpha and removing CD47 act on the same scalar.

The result, which is a sign test rather than a magnitude
---------------------------------------------------------
Symmetry does **not** make equal fractional removals equivalent, because the two densities are not
equal. :func:`equivalent_sirpa_knockdown` inverts the model: what fractional SIRPalpha knockdown
reproduces the complex reduction of a given CD47 blockade, at a given density ratio.

======================  =========  =========  =========
CD47:SIRPalpha ratio    50% block  90% block  99% block
======================  =========  =========  =========
0.1                       87.21%     98.09%     99.82%
0.3                       78.43%     96.28%     99.64%
1.0                       50.00%     90.00%     99.00%
3.0                        9.54%     72.62%     97.19%
10.0                       1.34%     26.23%     90.90%
100.0                      0.10%      1.00%     26.94%
======================  =========  =========  =========

Two readings, and the second is the useful one:

1. At ``ratio = 1`` the substitution is **exactly** one-for-one -- 50% for 50%, 90% for 90%, 99% for
   99%. That row is the symmetry identity showing itself, and it is a check on the arithmetic.
2. Away from 1 the scarcer partner limits the complex count. **When CD47 is in excess -- which is the
   regime the entire axis is premised on, because tumour cells overexpress CD47 -- a small SIRPalpha
   knockdown reproduces a large CD47 blockade.** At a tenfold excess, 90% blockade is matched by 26%
   knockdown; at a hundredfold excess, by 1%.

So the substitution is not merely coherent in the CD47-overexpressing regime, it is **favourable**,
and the direction of that advantage is set by a single inequality: whether CD47 density exceeds
SIRPalpha density at the contact.

Why that is a much weaker requirement than the one it replaces
---------------------------------------------------------------
:func:`the_sign_needs_one_comparison_not_two_measurements` makes the practical point. Deciding whether
the substitution helps or hurts does not need either absolute density, and does not need ``Kd``: it
needs the **sign** of one comparison between two surface densities on cells that PMID 27856424 already
had in hand -- canine CLBL-1 and canine monocyte-derived macrophages. A sign is a far weaker thing to
establish than epsilon, which report 148 left as the binding gap and which needs a ratio of two
engulfment efficiencies.

Why a Monte Carlo over the ratio would be theatre
--------------------------------------------------
The platform's convention is to sweep an unmeasured parameter and report the closing fraction.
:func:`sweep_density_ratio` does that, and its result is reported with the caveat that it is close to
meaningless: because the answer is a **sign test**, a log-uniform sweep over a bracket I chose returns
approximately the measure of that bracket above 1, which is a statement about my bracket and not about
biology. Sweeping is the right instrument for a magnitude and the wrong one for a sign, and saying so
is more useful than quoting a number that looks like evidence. The honest output here is the
inequality, not a percentage.

What breaks the model
---------------------
Listed in :func:`what_breaks_the_model` rather than buried: cis CD47-SIRPalpha interactions on the same
membrane, which the two-density form does not represent; avidity from SIRPalpha clustering at the
synapse, which makes effective affinity depend on density and so breaks the clean inversion;
cooperativity, which 1:1 binding excludes by construction; SIRPalpha's other ligands, including the
surfactant proteins, which a knockdown also removes and a CD47 blockade does not; receptor turnover
and resynthesis over the days this arm acts, against an equilibrium that is instantaneous; and the
fact that **phagocytic commitment is a threshold on signalling rather than a linear readout of complex
count**, so equal complex counts are the right comparison only if the downstream transfer function is
shared -- which it is for the same receptor, and is the one assumption here beyond 1:1 binding.

What this does and does not do to L6
-------------------------------------
It removes a reason to doubt report 148's substitution and replaces it with a sign test that is
cheaper than anything else outstanding on this route. It does not supply epsilon, it does not build
the construct, and it does not touch report 147's spatial term. **No route moves.**
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "DENSITY_RATIOS",
    "DENSITY_RATIO_SWEEP",
    "REFERENCE_BLOCKADE_FRACTIONS",
    "EquivalencePoint",
    "decide_receptor_occupancy_equivalence",
    "equivalence_table",
    "equivalent_sirpa_knockdown",
    "inhibitory_complexes",
    "receptor_occupancy_claim",
    "sweep_density_ratio",
    "the_complex_count_is_symmetric",
    "the_crossover_is_at_equal_densities",
    "the_sign_needs_one_comparison_not_two_measurements",
    "what_breaks_the_model",
]


#: CD47:SIRPalpha surface-density ratios tabulated. Neither density is measured in this pairing.
DENSITY_RATIOS: tuple[float, ...] = (0.1, 0.3, 1.0, 3.0, 10.0, 100.0)

#: CD47 blockade fractions a delivered antagonist might achieve, for the inversion.
REFERENCE_BLOCKADE_FRACTIONS: tuple[float, ...] = (0.5, 0.9, 0.99)

#: Sweep bracket for the unmeasured density ratio. Chosen, not derived -- see the module docstring
#: on why sweeping a sign test reports the bracket rather than the biology.
DENSITY_RATIO_SWEEP: tuple[float, float] = (0.01, 100.0)


@dataclass(frozen=True)
class EquivalencePoint:
    """One cell of the inversion: the knockdown that matches a blockade at a density ratio."""

    density_ratio: float
    blockade_fraction: float
    equivalent_knockdown: float

    def __post_init__(self) -> None:
        if self.density_ratio <= 0.0:
            raise ValueError("a density ratio is positive")
        if not 0.0 < self.blockade_fraction < 1.0:
            raise ValueError("a blockade fraction lies strictly in (0, 1)")

    @property
    def substitution_is_favourable(self) -> bool:
        """Whether less SIRPalpha must go than the CD47 blockade it replaces."""
        return self.equivalent_knockdown < self.blockade_fraction


def inhibitory_complexes(cd47: float, sirpa: float, dissociation_constant: float) -> float:
    """CD47-SIRPalpha complexes at 1:1 equilibrium. Exact, not fitted.

    Solves ``C^2 - (T + S + Kd) C + T S = 0`` for the root below ``min(T, S)``. Densities and ``Kd``
    share units; only their ratios matter, so this module works in units of ``Kd``.
    """
    if cd47 < 0.0 or sirpa < 0.0:
        raise ValueError("densities are non-negative")
    if dissociation_constant <= 0.0:
        raise ValueError("a dissociation constant is positive")
    total = cd47 + sirpa + dissociation_constant
    discriminant = max(total * total - 4.0 * cd47 * sirpa, 0.0)
    return 0.5 * (total - math.sqrt(discriminant))


def the_complex_count_is_symmetric() -> dict[str, object]:
    """Verify the identity the substitution rests on: swapping the densities changes nothing."""
    violations = 0
    checks = 0
    for cd47 in (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0):
        for sirpa in (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0):
            for kd in (0.1, 1.0, 10.0):
                left = inhibitory_complexes(cd47, sirpa, kd)
                right = inhibitory_complexes(sirpa, cd47, kd)
                checks += 1
                if abs(left - right) > 1e-12 * max(1.0, abs(left)):
                    violations += 1
    return {
        "combinations_checked": checks,
        "violations": violations,
        "is_symmetric": violations == 0,
        "why_it_matters": (
            "the inhibitory signal does not care which partner is removed, only how many complexes "
            "remain, so removing SIRPalpha and removing CD47 act on the same scalar"
        ),
        "what_it_does_not_imply": (
            "that equal FRACTIONAL removals are equivalent -- they are not, unless the two "
            "densities are equal, which is what the inversion below quantifies"
        ),
    }


def equivalent_sirpa_knockdown(
    density_ratio: float,
    blockade_fraction: float,
    *,
    sirpa_density: float = 10.0,
    dissociation_constant: float = 1.0,
) -> float:
    """The fractional SIRPalpha knockdown reproducing a CD47 blockade's complex reduction.

    ``density_ratio`` is CD47:SIRPalpha. Bisected on the monotone complex count; the default
    densities are in units of ``Kd`` and only their ratios enter the answer.
    """
    if not 0.0 < blockade_fraction < 1.0:
        raise ValueError("a blockade fraction lies strictly in (0, 1)")
    if density_ratio <= 0.0:
        raise ValueError("a density ratio is positive")
    cd47 = density_ratio * sirpa_density
    target = inhibitory_complexes(
        cd47 * (1.0 - blockade_fraction), sirpa_density, dissociation_constant
    )
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if inhibitory_complexes(cd47, sirpa_density * mid, dissociation_constant) > target:
            hi = mid
        else:
            lo = mid
    return 1.0 - 0.5 * (lo + hi)


def equivalence_table() -> tuple[EquivalencePoint, ...]:
    """The inversion across tabulated density ratios and blockade fractions."""
    return tuple(
        EquivalencePoint(
            density_ratio=ratio,
            blockade_fraction=blockade,
            equivalent_knockdown=round(equivalent_sirpa_knockdown(ratio, blockade), 6),
        )
        for ratio in DENSITY_RATIOS
        for blockade in REFERENCE_BLOCKADE_FRACTIONS
    )


def the_crossover_is_at_equal_densities() -> dict[str, object]:
    """At equal densities the substitution is exactly one-for-one, which checks the arithmetic."""
    at_one = {
        blockade: round(equivalent_sirpa_knockdown(1.0, blockade), 6)
        for blockade in REFERENCE_BLOCKADE_FRACTIONS
    }
    return {
        "knockdown_equals_blockade_at_ratio_one": at_one,
        "exact": all(
            abs(value - blockade) < 1e-6 for blockade, value in at_one.items()
        ),
        "above_one": (
            "CD47 in excess: the scarcer SIRPalpha limits the complex count, so a small knockdown "
            "reproduces a large blockade"
        ),
        "below_one": (
            "CD47 scarcer: blockade is the efficient lever and a knockdown must be nearly complete"
        ),
        "which_regime_the_axis_assumes": (
            "CD47 in excess -- tumour CD47 overexpression is the premise of the whole axis, so the "
            "favourable regime is the one the arm operates in"
        ),
    }


def the_sign_needs_one_comparison_not_two_measurements() -> dict[str, object]:
    """The practical consequence: the decision is a sign, not a pair of absolute densities."""
    return {
        "what_the_decision_needs": (
            "the sign of one comparison -- whether CD47 surface density exceeds SIRPalpha surface "
            "density at the contact"
        ),
        "what_it_does_not_need": (
            "either absolute density, and not the dissociation constant either; both cancel out of "
            "the direction of the effect"
        ),
        "measurable_on_cells_already_in_hand": (
            "canine CLBL-1 and canine monocyte-derived macrophages, the two cell types PMID "
            "27856424 already used"
        ),
        "compared_with_epsilon": (
            "report 148 left epsilon as the binding gap, and epsilon is a ratio of two engulfment "
            "efficiencies. A sign is a far weaker thing to establish than that ratio"
        ),
        "this_does_not_close_anything": (
            "it makes one of the route's open questions cheap; it does not answer it, and epsilon "
            "is untouched"
        ),
    }


def _substitution_is_favourable(density_ratio: float) -> bool:
    """At the 90% reference blockade, does less SIRPalpha have to go than CD47 would?"""
    return equivalent_sirpa_knockdown(density_ratio, 0.9) < 0.9


def sweep_density_ratio(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the unmeasured density ratio. Reported, with the caveat that it reports the bracket."""
    lo, hi = DENSITY_RATIO_SWEEP
    return sweep(
        "CD47:SIRPalpha surface-density ratio at the contact",
        lo,
        hi,
        _substitution_is_favourable,
        n=n,
        seed=seed,
        contingent_on=(
            "1:1 binding, which is what the receptor pair is, and no other constitutive relation",
            "a shared downstream transfer function, which holds for one receptor",
            (
                "the sweep's own bracket of 0.01-100, which is chosen; because the answer is a sign "
                "test the closing fraction approximates the measure of this bracket above one and is "
                "therefore close to uninformative"
            ),
        ),
    )


def what_breaks_the_model() -> tuple[str, ...]:
    """Every way the 1:1 form could be the wrong form, stated rather than buried."""
    return (
        (
            "cis CD47-SIRPalpha interactions on the same membrane, which a two-density trans-only "
            "form does not represent"
        ),
        (
            "avidity from SIRPalpha clustering at the synapse, which makes effective affinity "
            "depend on density and so breaks the clean inversion"
        ),
        "cooperativity, which 1:1 binding excludes by construction",
        (
            "SIRPalpha's other ligands, the surfactant proteins among them, which a knockdown also "
            "removes and a CD47 blockade does not -- the substitution is not conservative on "
            "specificity"
        ),
        (
            "receptor turnover and resynthesis over the days this arm acts, against an equilibrium "
            "that is instantaneous"
        ),
        (
            "phagocytic commitment being a threshold on signalling rather than a linear readout of "
            "complex count; equal complex counts are the right comparison only if the downstream "
            "transfer function is shared, which it is for the same receptor and is the one "
            "assumption here beyond 1:1 binding"
        ),
    )


def decide_receptor_occupancy_equivalence() -> dict[str, object]:
    """Decide the check. Report 148's substitution is coherent and, in the right regime, favourable."""
    symmetry = the_complex_count_is_symmetric()
    crossover = the_crossover_is_at_equal_densities()
    table = equivalence_table()
    favourable = [point for point in table if point.substitution_is_favourable]
    robustness = sweep_density_ratio()
    return {
        "model": "1:1 mass-action equilibrium, closed form, nothing fitted",
        "symmetry_verified": symmetry["is_symmetric"],
        "symmetry_checks": symmetry["combinations_checked"],
        "one_for_one_at_equal_densities": crossover["exact"],
        "table_cells": len(table),
        "cells_where_substitution_is_favourable": len(favourable),
        "favourable_iff": "CD47 density exceeds SIRPalpha density at the contact",
        "example_tenfold_excess_matching_90_percent_blockade": round(
            equivalent_sirpa_knockdown(10.0, 0.9), 4
        ),
        "sweep_verdict": robustness.verdict.name,
        "sweep_closed_fraction": round(robustness.closed_fraction, 4),
        "sweep_is_uninformative_because": "the answer is a sign test, not a magnitude",
        "what_it_makes_cheap": "the sign, on two cell types already used in PMID 27856424",
        "epsilon_still_unmeasured": True,
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
    }


def receptor_occupancy_claim() -> Claim:
    """The graded claim. DERIVED: it is mathematics over a stated physical premise."""
    decision = decide_receptor_occupancy_equivalence()
    return Claim(
        name="SIRPalpha disruption reproduces CD47 blockade, and does so favourably when CD47 is in excess",
        statement=(
            "CD47 and SIRPalpha bind 1:1, so the inhibitory complex count at the contact has the "
            "closed form C = ((T+S+Kd) - sqrt((T+S+Kd)^2 - 4TS))/2. That form is symmetric in the "
            "two densities, verified over "
            f"{decision['symmetry_checks']} combinations, so the inhibitory signal depends on how "
            "many complexes remain and not on which partner was removed -- which is what makes "
            "report 148's substitution coherent rather than merely plausible. Inverting the model "
            "shows equal fractional removals are equivalent only at equal densities, where the "
            "substitution is exactly one-for-one; away from that the scarcer partner limits the "
            "count, so when CD47 is in excess -- the regime the axis is premised on -- a small "
            "SIRPalpha knockdown reproduces a large CD47 blockade (at tenfold excess, "
            f"{decision['example_tenfold_excess_matching_90_percent_blockade']:.1%} knockdown "
            "matches a 90% blockade). The direction of the effect is set by the sign of one "
            "comparison between two surface densities and needs neither absolute density nor Kd, "
            "which is a far weaker requirement than the epsilon report 148 left open."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "mass-action equilibrium for 1:1 binding, solved in closed form; the physical "
                "premise is the CD47/SIRPalpha pair's 1:1 stoichiometry. Applied to report 148's "
                "substitution and to the cell pairing of PMID 27856424 (canine CLBL-1, canine "
                "monocyte-derived macrophages)"
            ),
            note=(
                "No constitutive relation is fitted or assumed beyond 1:1 binding and a shared "
                "downstream transfer function, the latter holding because it is the same receptor. "
                "The density ratio is unmeasured in this pairing, so the result is reported as a "
                "sign condition rather than as a number; a Monte Carlo over the ratio would return "
                "the measure of a bracket the author chose and is labelled uninformative rather "
                "than quoted as evidence."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that trans binding dominates: cis CD47-SIRPalpha interaction on one membrane "
                    "is not represented by a two-density form"
                ),
                (
                    "that avidity from SIRPalpha clustering does not make effective affinity "
                    "density-dependent, which would break the inversion"
                ),
                (
                    "that a SIRPalpha knockdown's loss of its other ligands, the surfactant "
                    "proteins among them, does not change the comparison -- the substitution is "
                    "not conservative on specificity"
                ),
                (
                    "that receptor turnover over the days this arm acts does not move the "
                    "densities away from the equilibrium compared here"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "mechanism", "model", "immunotherapy", "report-149"),
    )
