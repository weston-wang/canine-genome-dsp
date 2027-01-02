"""MOMP competence is modelled as a population scalar, and averaging it hides 69 logs.

``program_simulation`` resolves five traits as an explicit 32-state product and then
applies apoptotic competence as a *single* population-wide multiplier,
``momp_retention``, identical in every state. Its own docstring names the other
approximation it makes -- "initial state occupancies are the product of the independent
trait frequencies, which is the only place independence is assumed" -- but the
retention scalar is not flagged anywhere, because it does not look like a distributional
assumption. It is one. Writing ``momp_retention = 0.50`` asserts that *every* cell in
*every* dog retains exactly half its mitochondrial outer-membrane permeabilisation
capacity, which is not a population any tumour presents.

Why it matters more than it looks. Survival over a horizon is
``exp((g - k(m)) t)``, convex in the kill rate, so by Jensen's inequality

    E[ exp((g - k(m)) t) ]  >=  exp((g - E[k(m)]) t)

with equality only when ``m`` is degenerate. The mean-field program evaluates the
right-hand side; a real population delivers the left. The gap is not a correction
factor. For the ``antigen_negative`` state the exponent *changes sign* across the
retention range:

======================  ==================  ==================  ====================
retention ``m``         kill/day            net/day             408-day survival
======================  ==================  ==================  ====================
0.01                    0.033496            **+0.056504**       1.0281e+10
0.50                    0.425303            -0.335303           3.8627e-60
0.99                    0.817110            -0.727110           1.4512e-129
======================  ==================  ==================  ====================

A population containing *any* MOMP-deficient fraction therefore contains a
subpopulation whose exponent is positive, and after a long enough horizon that
subpopulation is the whole tumour. The mean-field model reports clearance; the
population progresses.

How large, and how fragile is the claim. Holding the mean at 0.50 and sweeping the
deficient fraction from 0.1% upward over all 128 state x compartment x horizon corners:

=================  ============  =======================  ==================
deficient weight   variance      corners cured -> progressing   worst gap (logs)
=================  ============  =======================  ==================
0.001              0.00024       **9**                    66.43
0.010              0.00243       9                        67.43
0.020              0.00490       11                       67.73
0.100              0.02668       11                       68.43
0.500              0.24010       13                       69.12
=================  ============  =======================  ==================

Nine corners flip at a deficient fraction of **one in a thousand**, where the variance
is 0.00024 and the mixture is for all practical purposes a point mass at the mean. The
finding is therefore *structural*, not an artefact of an extreme variance choice: no
refinement of the scalar repairs it, because the quantity has to be a trait with a
frequency rather than a mean. Among the flipping corners are ``antigen_negative`` at
408 days (3.863e-49 cells -> 5.141e+20, i.e. cure -> frank progression beyond the
presenting burden), ``CNS:wild_type`` at 180 days (0.031 -> 3.741e+04) and
``CNS:quiescent`` at 408 days (7.472e-04 -> 1.576).

Scope, stated precisely so the result is not oversold. **No route decider consumes
``momp_retention``**: ``lymphoma_closure_program`` contains no reference to it, L1 and L2
close on their own grounds and L9 decides through ``_status_from_sweep``. So this does
not retroactively un-close anything and it moves no status. What it does invalidate is
the *optimism of the combination figures* every analysis module computes through the
scalar -- twelve modules, including the five written for reports 085-089, whose headline
rates (0.6653/day at ``m = 0.50``, L7's 2.22x, L5's 0.0101/day triple state) are
mean-field rates that overstate the program against a heterogeneous population.

This is the same error class report 089 found in L7, one level down. There, averaging
retained *sensitivity* inverted the sign of the heterogeneity effect; here, averaging
MOMP *competence* understates survival by up to 69 logs. Both arise from evaluating a
nonlinear function at a mean instead of taking the mean of the function, and in both the
direction is set by the curvature rather than by the biology.

A second, smaller finding of the same family: founder occupancy. Report 089 priced L5's
residual as the triple state ``quiescent + antigen_negative + chemo_resistant`` at
0.0101/day, 0.11x the bar. Whether that state can gate a verdict at all is an occupancy
question, and over most of the swept parameter space it cannot -- the state holds less
than one cell. The crossing sits at ``mu_antigen = 7.896e-07`` with chemo-resistance at
the top of its bracket, inside ``program_simulation``'s own (1e-7, 1e-6) sweep. Two
caveats keep this from being relief. Quiescence is *entered dynamically* at
``alpha = 0.01``/day rather than inherited, so the state's reachability is set by the
``antigen_negative + chemo_resistant`` double state, twice the triple figure; and one
surviving cell is not a small residual but a relapse, regrowing to 1e11 in **316.8
days**, inside the 408-day closing horizon.

Limitations. The two-point mixture is a *shape* choice: bimodality is the right shape
for lymphoma, where BCL2-translocated and TP53-null cells sit near zero competence and
the remainder near full, but neither the weight nor the endpoints are measured in canine
lymphoma, which is why the weight is swept rather than pinned and the conclusion is
stated as "flips at 0.1%" rather than at a preferred value. The mean is held at
``program_simulation``'s own 0.50 throughout so the comparison isolates the *averaging*
rather than the central estimate. Arm rates, the growth bar and the Luria-Delbruck
founder form are inherited unchanged from the modules cited above; nothing here is newly
measured.
"""

from __future__ import annotations

import itertools
import math

from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import (
    ANTIGEN_LOSS_SWEEP,
    TRAITS,
    Arm,
    state_kill_per_day,
)

__all__ = [
    "ANALYSIS_MODULES_CONSUMING_MOMP",
    "DECIDERS_CONSUMING_MOMP",
    "DEFICIENT_FRACTION_SWEEP",
    "DEFICIENT_RETENTION",
    "L5_REGROWTH_TO_PRESENTING_DAYS",
    "L5_TRIPLE_STATE_PER_DAY",
    "MEAN_FIELD_RETENTION",
    "PRESENTING_CELLS",
    "averaging_inverts_the_sign_of_the_exponent",
    "corners_that_flip",
    "critical_mu_for_one_founder",
    "founder_occupancy",
    "mean_field_survivors",
    "mixture_survivors",
    "the_gap_is_structural_not_parametric",
    "two_point_mixture",
    "where_the_scalar_reaches_the_ledger",
]

#: ``program_simulation``'s own default apoptotic-competence multiplier.
MEAN_FIELD_RETENTION: float = 0.50

#: The low point of the mixture. Not zero: ``state_kill_per_day`` requires (0, 1].
DEFICIENT_RETENTION: float = 0.01

#: Deficient fractions swept at fixed mean. Nine corners already flip at the first.
DEFICIENT_FRACTION_SWEEP: tuple[float, ...] = (0.001, 0.010, 0.020, 0.100, 0.500)

#: ``program_simulation``'s presenting burden for canine multicentric lymphoma.
PRESENTING_CELLS: float = 1e11

#: Report 089's L5 triple-state delivery at ``momp_retention = 0.50``.
L5_TRIPLE_STATE_PER_DAY: float = 0.010052

#: Days for one surviving triple-state cell to regrow to the presenting burden.
L5_REGROWTH_TO_PRESENTING_DAYS: float = 316.8

#: Route deciders that read ``momp_retention``. Empty -- which is why no status moves.
DECIDERS_CONSUMING_MOMP: tuple[str, ...] = ()

#: Analysis modules whose reported combination figures pass through the scalar.
ANALYSIS_MODULES_CONSUMING_MOMP: tuple[str, ...] = (
    "arm_profile_requirements",
    "combination_closure_search",
    "coverage_limited_arms",
    "effector_burden_coupling",
    "escape_flux",
    "horizon_attenuation",
    "l4_conjunction_pricing",
    "l5_l7_combination_pricing",
    "l6_combination_pivot",
    "program_simulation",
    "radiation_orthogonality",
    "single_agent_pricing",
)

_LD_COEFFICIENT: float = math.log(PRESENTING_CELLS) ** 2 / 2.0
_QUIESCENT_FRACTION: float = 0.50  # alpha / (alpha + beta) at program_simulation's 0.01/0.01


def two_point_mixture(
    deficient_fraction: float,
    *,
    mean: float = MEAN_FIELD_RETENTION,
    deficient: float = DEFICIENT_RETENTION,
) -> tuple[tuple[float, float], ...]:
    """Return ``((retention, weight), ...)`` with the given mean and deficient fraction.

    Raises ``ValueError`` when the mean is unreachable, i.e. when the competent arm of
    the mixture would have to exceed full retention.
    """
    if not 0.0 < deficient_fraction <= 1.0:
        raise ValueError("deficient fraction must lie in (0, 1]")
    if not 0.0 < deficient <= 1.0 or not 0.0 < mean <= 1.0:
        raise ValueError("retentions must lie in (0, 1]")
    if deficient_fraction == 1.0:
        if not math.isclose(mean, deficient):
            raise ValueError("a fully deficient population cannot carry a different mean")
        return ((deficient, 1.0),)
    competent = (mean - deficient_fraction * deficient) / (1.0 - deficient_fraction)
    if competent > 1.0:
        raise ValueError(
            f"mean {mean} is unreachable at deficient fraction {deficient_fraction}: "
            f"the competent arm would need retention {competent:.4f} > 1"
        )
    return ((deficient, deficient_fraction), (competent, 1.0 - deficient_fraction))


def _survivors(
    traits: dict[str, bool],
    mixture: tuple[tuple[float, float], ...],
    *,
    arms: tuple[Arm, ...],
    in_cns: bool,
    days: float,
    bar_per_day: float,
    initial_cells: float,
) -> float:
    total = 0.0
    for retention, weight in mixture:
        kill = state_kill_per_day(arms, traits, in_cns=in_cns, momp_retention=retention)
        total += weight * math.exp((bar_per_day - kill) * days)
    return initial_cells * total


def mean_field_survivors(
    traits: dict[str, bool],
    *,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    in_cns: bool = False,
    days: float = 408.0,
    retention: float = MEAN_FIELD_RETENTION,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    initial_cells: float = PRESENTING_CELLS,
) -> float:
    """Survivors under ``program_simulation``'s scalar: every cell at one retention."""
    return _survivors(
        traits,
        ((retention, 1.0),),
        arms=arms,
        in_cns=in_cns,
        days=days,
        bar_per_day=bar_per_day,
        initial_cells=initial_cells,
    )


def mixture_survivors(
    traits: dict[str, bool],
    *,
    deficient_fraction: float,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    in_cns: bool = False,
    days: float = 408.0,
    mean: float = MEAN_FIELD_RETENTION,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    initial_cells: float = PRESENTING_CELLS,
) -> float:
    """Survivors when retention is a two-point distribution of the *same* mean."""
    return _survivors(
        traits,
        two_point_mixture(deficient_fraction, mean=mean),
        arms=arms,
        in_cns=in_cns,
        days=days,
        bar_per_day=bar_per_day,
        initial_cells=initial_cells,
    )


def _corner_label(traits: dict[str, bool], in_cns: bool) -> str:
    body = "+".join(trait for trait in TRAITS if traits[trait]) or "wild_type"
    return ("CNS:" if in_cns else "") + body


def corners_that_flip(
    *,
    deficient_fraction: float = 0.001,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    horizons: tuple[float, ...] = (180.0, 408.0),
    mean: float = MEAN_FIELD_RETENTION,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    initial_cells: float = PRESENTING_CELLS,
) -> dict:
    """Corners the scalar calls cured and the mixture calls populated, at equal mean.

    A corner "flips" when the mean-field residual is below one cell -- the cutoff
    ``program_simulation`` already applies, a fractional cell not being a cell -- while
    the mixture residual is at or above one.
    """
    flipping: list[dict] = []
    gaps: list[float] = []
    scanned = 0
    for bits in itertools.product((False, True), repeat=len(TRAITS)):
        traits = dict(zip(TRAITS, bits, strict=True))
        for in_cns in (False, True):
            for days in horizons:
                scanned += 1
                common = {
                    "arms": arms,
                    "in_cns": in_cns,
                    "days": days,
                    "bar_per_day": bar_per_day,
                    "initial_cells": initial_cells,
                }
                field = mean_field_survivors(traits, retention=mean, **common)
                mixed = mixture_survivors(
                    traits, deficient_fraction=deficient_fraction, mean=mean, **common
                )
                if field > 0.0:
                    gaps.append(math.log10(mixed / field))
                if field < 1.0 <= mixed:
                    flipping.append(
                        {
                            "corner": _corner_label(traits, in_cns),
                            "days": days,
                            "mean_field_cells": field,
                            "mixture_cells": mixed,
                        }
                    )
    flipping.sort(key=lambda row: -row["mixture_cells"])
    return {
        "deficient_fraction": deficient_fraction,
        "corners_scanned": scanned,
        "n_flipping": len(flipping),
        "flipping": tuple(flipping),
        "worst_gap_logs": max(gaps) if gaps else 0.0,
        "any_flip": bool(flipping),
    }


def the_gap_is_structural_not_parametric(
    *,
    weights: tuple[float, ...] = DEFICIENT_FRACTION_SWEEP,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    mean: float = MEAN_FIELD_RETENTION,
) -> dict:
    """Flip count against deficient fraction, to show the finding survives tiny variance.

    If the flips only appeared at large variance the result would be an artefact of an
    extreme mixture. They do not: nine corners flip at one deficient cell in a thousand,
    where the variance is 0.00024.
    """
    rows: list[dict] = []
    for weight in weights:
        mixture = two_point_mixture(weight, mean=mean)
        variance = sum(w * (m - mean) ** 2 for m, w in mixture)
        scan = corners_that_flip(deficient_fraction=weight, arms=arms, mean=mean)
        rows.append(
            {
                "deficient_fraction": weight,
                "competent_retention": mixture[-1][0],
                "variance": variance,
                "n_flipping": scan["n_flipping"],
                "worst_gap_logs": scan["worst_gap_logs"],
            }
        )
    smallest = rows[0]
    return {
        "rows": tuple(rows),
        "flips_at_the_smallest_weight": smallest["n_flipping"],
        "variance_at_the_smallest_weight": smallest["variance"],
        "monotone_in_weight": all(
            later["n_flipping"] >= earlier["n_flipping"]
            for earlier, later in itertools.pairwise(rows)
        ),
        "structural": smallest["n_flipping"] > 0,
        "reading": (
            f"{smallest['n_flipping']} corners flip at a deficient fraction of "
            f"{smallest['deficient_fraction']:.3f} (variance "
            f"{smallest['variance']:.5f}), so the gap is not an artefact of an extreme "
            "variance choice -- the quantity has to be a trait with a frequency, not a "
            "population mean"
        ),
    }


def averaging_inverts_the_sign_of_the_exponent(
    *,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    retentions: tuple[float, ...] = (DEFICIENT_RETENTION, MEAN_FIELD_RETENTION, 0.99),
    days: float = 408.0,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """The mechanism, on one state: net growth changes *sign* across the retention range.

    ``antigen_negative`` is the clearest case because both antibody arms are already
    gone, so what remains is dominated by MOMP-dependent chemotherapy.
    """
    traits = {trait: trait == "antigen_negative" for trait in TRAITS}
    rows = []
    for retention in retentions:
        kill = state_kill_per_day(arms, traits, in_cns=False, momp_retention=retention)
        net = bar_per_day - kill
        rows.append(
            {
                "retention": retention,
                "kill_per_day": kill,
                "net_per_day": net,
                "grows": net > 0.0,
                "survival_fraction": math.exp(net * days),
            }
        )
    growing = tuple(row["retention"] for row in rows if row["grows"])
    return {
        "state": "antigen_negative",
        "days": days,
        "rows": tuple(rows),
        "retentions_that_grow": growing,
        "sign_changes": bool(growing) and len(growing) < len(rows),
        "reading": (
            "the exponent is positive at low retention and negative at the mean, so a "
            "population carrying any deficient fraction carries a growing subpopulation "
            "that the mean-field model never instantiates"
        ),
    }


def where_the_scalar_reaches_the_ledger() -> dict:
    """Honest scoping: the scalar never reaches a route decider, only the pricing.

    Stated as a function rather than prose so a test can hold it to the repository: if a
    decider ever starts reading ``momp_retention``, ``DECIDERS_CONSUMING_MOMP`` stops
    being empty and the claim stops being true.
    """
    return {
        "deciders_consuming_momp": DECIDERS_CONSUMING_MOMP,
        "n_deciders": len(DECIDERS_CONSUMING_MOMP),
        "analysis_modules_consuming_momp": ANALYSIS_MODULES_CONSUMING_MOMP,
        "n_analysis_modules": len(ANALYSIS_MODULES_CONSUMING_MOMP),
        "any_status_moves": bool(DECIDERS_CONSUMING_MOMP),
        "reading": (
            "no route decider reads the retention scalar, so nothing is un-closed and no "
            "status moves; what the finding invalidates is the optimism of the "
            f"combination figures computed through it in "
            f"{len(ANALYSIS_MODULES_CONSUMING_MOMP)} analysis modules, reports 085-089 "
            "included"
        ),
    }


def founder_occupancy(
    *,
    mu_antigen: float,
    chemo_resistant_fraction: float,
    quiescent_fraction: float = _QUIESCENT_FRACTION,
    initial_cells: float = PRESENTING_CELLS,
) -> dict:
    """Expected founders of L5's triple state, and of the double state that feeds it.

    Quiescence is entered dynamically at ``alpha``/day rather than inherited, so the
    reachable pool is the ``antigen_negative + chemo_resistant`` double state; the triple
    figure is reported alongside it for comparison with report 089.
    """
    if mu_antigen <= 0.0:
        raise ValueError("mu_antigen must be positive")
    for name, value in (
        ("chemo_resistant_fraction", chemo_resistant_fraction),
        ("quiescent_fraction", quiescent_fraction),
    ):
        if not 0.0 < value <= 1.0:
            raise ValueError(f"{name} must lie in (0, 1]")
    antigen = mu_antigen**2 * _LD_COEFFICIENT
    double = initial_cells * antigen * chemo_resistant_fraction
    triple = double * quiescent_fraction
    return {
        "mu_antigen": mu_antigen,
        "antigen_negative_fraction": antigen,
        "double_state_cells": double,
        "triple_state_cells": triple,
        "double_state_gates": double >= 1.0,
        "triple_state_gates": triple >= 1.0,
        "reachable_pool_is_the_double_state": True,
        "regrowth_to_presenting_days": L5_REGROWTH_TO_PRESENTING_DAYS,
    }


def critical_mu_for_one_founder(
    *,
    chemo_resistant_fraction: float,
    quiescent_fraction: float = _QUIESCENT_FRACTION,
    initial_cells: float = PRESENTING_CELLS,
    sweep: tuple[float, float] = ANTIGEN_LOSS_SWEEP,
) -> dict:
    """The mutation rate at which L5's triple state first holds one cell.

    Inverting the occupancy rather than pinning a rate: no canine measurement of
    ``mu_antigen`` exists, so the useful object is the threshold and whether it lies
    inside the sweep the platform already runs.
    """
    if not 0.0 < chemo_resistant_fraction <= 1.0:
        raise ValueError("chemo_resistant_fraction must lie in (0, 1]")
    denominator = initial_cells * quiescent_fraction * _LD_COEFFICIENT * chemo_resistant_fraction
    critical = math.sqrt(1.0 / denominator)
    return {
        "chemo_resistant_fraction": chemo_resistant_fraction,
        "critical_mu_antigen": critical,
        "sweep": sweep,
        "inside_the_sweep": sweep[0] <= critical <= sweep[1],
        "reading": (
            f"the triple state crosses one cell at mu_antigen = {critical:.4e}, "
            + (
                "inside the platform's own sweep, so L5's residual gates at the top of "
                "the swept space and cannot be dismissed on occupancy"
                if sweep[0] <= critical <= sweep[1]
                else "above the platform's own sweep ceiling, so the state holds less "
                "than one cell throughout and cannot gate on the founder pool alone"
            )
        ),
    }
