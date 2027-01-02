"""Escape-clone frequency is not a parameter to sweep -- it is a mutation-supply calculation.

The placeholder this replaces
-----------------------------
Reports 035 and 041 priced the antigen-loss route (L7, and the antigen-negative compartment
that bounds any antigen-directed arm) by SWEEPING the negative fraction ``f_neg`` across
1e-4 to 0.5 and reporting the takeover time at each value. That is five orders of magnitude of
"we do not know", and a sweep that wide decides nothing -- which is exactly why L7 came back
PARAMETER_SENSITIVE every time it was asked.

But ``f_neg`` is not an unknown of the same kind as a potency. It is the frequency of a
pre-existing variant in a population that grew to its present size by division, and that
frequency is DETERMINED by the mutation rate and the population size. The model is
Luria-Delbruck, it is a century-old named external result, and applying it here replaces a
five-log sweep with a two-log prediction.

The model
---------
A tumour grows from one cell to ``N`` cells, so roughly ``N`` divisions occur. Variants arising
early expand with the population, which is why the mutant count is not simply ``mu*N``:

    mean mutant count     ~  mu * N * ln(N)        (inflated by jackpot lineages)
    median mutant count   ~  mu * N * ln(N * mu)   (Lea-Coulson)

so the mutant FRACTION is ``mu*ln(N)`` in the mean and ``mu*ln(N*mu)`` in the median. The mean
exceeds the median because the distribution is heavy-tailed, and both are reported: the median
is the better central estimate and the mean bounds it from above. Reporting only the mean would
overstate the escape clone; reporting only the median would understate the tail risk.

For a TANDEM construct, escape needs loss of BOTH antigens, which is a two-step process:

    expected double mutants  ~  N * mu1 * mu2 * ln(N)**2 / 2

-- the factor that makes a tandem design worth building, now derived rather than asserted.

Why this closes something a sweep could not
-------------------------------------------
Report 039 established the only criterion under which burden settles a route: the LAST-CELL
count ``N0 * f < 1``, reported as a count and never as an extinction probability. Mutation
supply feeds that criterion directly. If the number of founder cells that escape *every* arm of
a combination is below one, the escape clone **does not exist**, and no potency, persistence or
schedule is needed to kill it.

That is a statement about the combination and not about any single agent, which is the whole
point: a tandem-antigen effector leaves ~1e-6 to 1e-5 of the population single-antigen-negative
and ~1e-12 to 1e-10 dual-negative, while the chemotherapy backbone's own resistant tail is an
independent ~3%. The conjunction of the two is what empties the founder pool.

Honesty boundaries
------------------
* The per-division loss rate ``mu`` is NOT measured in canine lymphoma for CD19 or CD20. It is
  swept over the range conventional for loss-of-expression of a single locus, and the sweep is
  the model's weakest input. It is swept, not asserted, and the verdict is reported across it.
* Independence of the two antigen-loss events is ASSUMED. A shared mechanism (a common
  transcriptional regulator, a single deletion spanning both loci, lineage plasticity) would
  break it and collapse the double-mutant estimate toward the single-mutant one. That failure
  mode is reported alongside the result, and it is the one that would falsify this.
* Luria-Delbruck assumes variants arise by heritable events during division. A reversible,
  non-genetic antigen-negative state (modulation, internalisation, plasticity) is NOT in this
  model and is not bounded by it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cyclical_interception import (
    PRESENTING_BURDEN_CELLS,
    RESISTANT_SUBCLONE_FRACTION,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ANTIGEN_LOSS_RATE_PER_DIVISION",
    "FounderPool",
    "double_mutant_count",
    "escape_founder_count",
    "founder_pool",
    "l7_mutation_supply_ledger",
    "mutant_fraction_mean",
    "mutant_fraction_median",
    "pivot_mutation_rate",
    "single_mutant_count",
    "sweep_founder_pool",
    "takeover_days",
]

_BAR = 0.090
"""The canine lymphoma growth bar, as every other lymphoma module here prices it."""

ANTIGEN_LOSS_RATE_PER_DIVISION: tuple[float, float] = (1e-7, 1e-6)
"""Per-division rate of heritable loss of surface expression at ONE antigen locus. Swept.

NOT measured in canine lymphoma for CD19 or CD20, and the model's weakest input. The range is
the conventional one for loss-of-expression at a single locus -- inactivating mutation, focal
deletion or silencing of one gene -- and it is swept rather than fixed. Every number below is
reported across the whole range, and the verdict is read from the sweep rather than from a
point estimate.
"""


def single_mutant_count(n_cells: float, mu: float, *, statistic: str = "median") -> float:
    """Expected count of single-locus escape variants in a tumour grown to ``n_cells``.

    ``statistic`` selects the mean (``mu*N*ln(N)``, inflated by jackpot lineages) or the median
    (``mu*N*ln(N*mu)``, Lea-Coulson). The median is the better central estimate; the mean bounds
    it from above. Below ``N*mu = 1`` the median form is not defined and 0 is returned, which is
    the honest answer: at that size the expected number of mutational events is under one.
    """
    if n_cells <= 1.0:
        raise ValueError("population must exceed one cell")
    if not 0.0 < mu < 1.0:
        raise ValueError("mutation rate must lie in (0, 1)")
    if statistic == "mean":
        return mu * n_cells * math.log(n_cells)
    if statistic == "median":
        return 0.0 if n_cells * mu <= 1.0 else mu * n_cells * math.log(n_cells * mu)
    raise ValueError("statistic must be 'mean' or 'median'")


def mutant_fraction_mean(n_cells: float, mu: float) -> float:
    """``mu*ln(N)`` -- the mean variant fraction, independent of N except logarithmically."""
    return single_mutant_count(n_cells, mu, statistic="mean") / n_cells


def mutant_fraction_median(n_cells: float, mu: float) -> float:
    """``mu*ln(N*mu)`` -- the median variant fraction."""
    return single_mutant_count(n_cells, mu, statistic="median") / n_cells


def double_mutant_count(n_cells: float, mu_a: float, mu_b: float) -> float:
    """Expected count of cells having lost BOTH antigens, assuming independent events.

    ``N * mu_a * mu_b * ln(N)**2 / 2`` -- the two-step form. The squared logarithm is the reason
    a tandem construct is worth building: it does not merely multiply two small numbers, it
    multiplies two small numbers against a population that had to supply both events.

    INDEPENDENCE IS ASSUMED. A shared regulator, a deletion spanning both loci, or non-genetic
    plasticity would break it and collapse this estimate toward the single-locus one.
    """
    if n_cells <= 1.0:
        raise ValueError("population must exceed one cell")
    for mu in (mu_a, mu_b):
        if not 0.0 < mu < 1.0:
            raise ValueError("mutation rate must lie in (0, 1)")
    return n_cells * mu_a * mu_b * math.log(n_cells) ** 2 / 2.0


def escape_founder_count(
    n_cells: float, mu: float, *, tandem: bool, also_chemo_resistant: bool
) -> float:
    """Founder cells that escape EVERY arm of the combination.

    This is report 039's last-cell criterion applied to a combination rather than an agent: a
    cell escapes only if it is antigen-negative for every antigen the effector targets AND
    independently survives the chemotherapy backbone. Below one, the escape clone does not
    exist and nothing needs to kill it.
    """
    count = (
        double_mutant_count(n_cells, mu, mu) if tandem
        else single_mutant_count(n_cells, mu, statistic="mean")
    )
    return count * (RESISTANT_SUBCLONE_FRACTION if also_chemo_resistant else 1.0)


def pivot_mutation_rate(
    *, tandem: bool = True, also_chemo_resistant: bool = True, n_cells: float | None = None
) -> float:
    """The per-division loss rate at which the escape founder pool is exactly one cell.

    Below it the clone does not exist; above it, it does. Solved in closed form rather than
    searched, because the founder count is a monomial in ``mu``: for the tandem-plus-backbone
    design, ``N*mu^2*ln(N)^2/2 * f_res = 1``.
    """
    n = n_cells if n_cells is not None else PRESENTING_BURDEN_CELLS[1]
    f_res = RESISTANT_SUBCLONE_FRACTION if also_chemo_resistant else 1.0
    if tandem:
        return math.sqrt(2.0 / (n * math.log(n) ** 2 * f_res))
    return 1.0 / (n * math.log(n) * f_res)


def takeover_days(n_cells: float, founders: float, g: float = _BAR) -> float:
    """Days for ``founders`` cells to regrow to clinical burden at the growth bar.

    ``ln(N/founders)/g``. Returns ``inf`` when the founder pool is empty, which is the point of
    the whole calculation: a clone that does not exist never retakes the disease.
    """
    if founders <= 0.0:
        return math.inf
    if founders >= n_cells:
        return 0.0
    return math.log(n_cells / founders) / g


@dataclass(frozen=True)
class FounderPool:
    """The founder count for one design, across the swept mutation rate."""

    design: str
    tandem: bool
    also_chemo_resistant: bool
    founders_at_low_mu: float
    founders_at_high_mu: float
    takeover_days_at_high_mu: float
    clone_exists_at_low_mu: bool
    clone_exists_at_high_mu: bool

    @property
    def clone_exists_everywhere(self) -> bool:
        return self.clone_exists_at_low_mu and self.clone_exists_at_high_mu


def founder_pool(
    design: str, *, tandem: bool, also_chemo_resistant: bool, n_cells: float | None = None
) -> FounderPool:
    """Founder counts for one design at both ends of the swept mutation rate."""
    n = n_cells if n_cells is not None else PRESENTING_BURDEN_CELLS[1]
    mu_lo, mu_hi = ANTIGEN_LOSS_RATE_PER_DIVISION
    lo = escape_founder_count(
        n, mu_lo, tandem=tandem, also_chemo_resistant=also_chemo_resistant
    )
    hi = escape_founder_count(
        n, mu_hi, tandem=tandem, also_chemo_resistant=also_chemo_resistant
    )
    return FounderPool(
        design=design,
        tandem=tandem,
        also_chemo_resistant=also_chemo_resistant,
        founders_at_low_mu=lo,
        founders_at_high_mu=hi,
        takeover_days_at_high_mu=takeover_days(n, hi),
        clone_exists_at_low_mu=lo >= 1.0,
        clone_exists_at_high_mu=hi >= 1.0,
    )


def sweep_founder_pool(
    *, tandem: bool, also_chemo_resistant: bool, n: int = 2000
) -> RobustnessResult:
    """Across the swept mutation rate, is the escape founder pool empty?"""
    mu_lo, mu_hi = ANTIGEN_LOSS_RATE_PER_DIVISION
    burden = PRESENTING_BURDEN_CELLS[1]
    return sweep(
        "per-division antigen-loss rate at one locus", mu_lo, mu_hi,
        lambda mu: escape_founder_count(
            burden, mu, tandem=tandem, also_chemo_resistant=also_chemo_resistant
        ) < 1.0,
        n=n,
        contingent_on=(
            "Luria-Delbruck mutation supply during clonal growth",
            "independence of the two antigen-loss events",
            "heritable rather than reversible loss of expression",
        ),
    )


def l7_mutation_supply_ledger() -> dict:
    """L7 decided by mutation supply rather than by a five-log sweep of the negative fraction."""
    burden = PRESENTING_BURDEN_CELLS[1]
    mu_lo, mu_hi = ANTIGEN_LOSS_RATE_PER_DIVISION
    designs = {
        "single-antigen effector alone": founder_pool(
            "single-antigen effector alone", tandem=False, also_chemo_resistant=False
        ),
        "tandem CD19/CD20 effector alone": founder_pool(
            "tandem CD19/CD20 effector alone", tandem=True, also_chemo_resistant=False
        ),
        "single-antigen effector + chemotherapy backbone": founder_pool(
            "single-antigen effector + chemotherapy backbone",
            tandem=False, also_chemo_resistant=True,
        ),
        "tandem CD19/CD20 effector + chemotherapy backbone": founder_pool(
            "tandem CD19/CD20 effector + chemotherapy backbone",
            tandem=True, also_chemo_resistant=True,
        ),
    }
    res = sweep_founder_pool(tandem=True, also_chemo_resistant=True)
    status = {
        "ROBUSTLY_CLOSED": "CLOSED",
        "PARAMETER_SENSITIVE": "PARTIAL",
        "ROBUSTLY_OPEN": "OPEN",
    }[res.verdict.name]
    return {
        "route": "L7",
        "model": "Luria-Delbruck mutation supply + report 039's last-cell criterion",
        "external_model_named": "Luria & Delbruck (1943) fluctuation analysis; Lea-Coulson median",
        "presenting_burden_cells": burden,
        "swept_mutation_rate": (mu_lo, mu_hi),
        "variant_fraction_single_locus": {
            "mean": (mutant_fraction_mean(burden, mu_lo), mutant_fraction_mean(burden, mu_hi)),
            "median": (
                mutant_fraction_median(burden, mu_lo),
                mutant_fraction_median(burden, mu_hi),
            ),
        },
        "founder_pools": designs,
        "pivot_mutation_rate": pivot_mutation_rate(),
        "sweep_verdict": res.verdict.name,
        "status": status,
        "mechanism": (
            "a tandem CD19/CD20 construct plus the chemotherapy backbone, closing by FOUNDER "
            "EXHAUSTION rather than by potency: escape requires heritable loss of BOTH "
            "antigens AND independent survival of the backbone, and mutation supply during "
            "clonal growth does not deliver a cell that has all three properties"
        ),
        "why_the_combination_and_not_either_arm": (
            f"neither arm empties the pool alone. A single-antigen effector leaves "
            f"{designs['single-antigen effector alone'].founders_at_low_mu:.3g}-"
            f"{designs['single-antigen effector alone'].founders_at_high_mu:.3g} founders and "
            f"a tandem effector alone leaves "
            f"{designs['tandem CD19/CD20 effector alone'].founders_at_low_mu:.3g}-"
            f"{designs['tandem CD19/CD20 effector alone'].founders_at_high_mu:.3g}; only the "
            f"conjunction with the backbone's independent 3% resistant tail brings the count "
            f"below one. That is a statement about a COMBINATION, which is what this route was "
            f"asked for, and it is the reason the tandem design is worth building rather than "
            f"a preference for it"
        ),
        "why_the_backbone_arms_cannot_be_multiplied": (
            "the obvious move that WOULD close this route is to treat the backbone's arms as "
            "independent and multiply their resistant fractions -- a founder would then have to "
            "survive an alkylator AND a nucleotide analogue AND XPO1 inhibition AND a "
            "glucocorticoid. Canine data forbids it: in 187 dogs, short PFI during or after "
            "first-line CHOP predicted lower rescue response and shorter post-rescue PFI and "
            "survival across CCNU, L-asparaginase/prednisone AND rabacfosadine "
            "(PMID 38961691) -- the tail is CROSS-resistant, so those fractions are not "
            "independent and multiplying them would contradict a measurement. Only the "
            "antigen-loss / chemotherapy-survival independence is claimed here, because those "
            "mechanisms share no pathway, and even that is an assumption rather than a datum"
        ),
        "what_would_falsify_it": (
            "any mechanism that makes the two antigen-loss events NON-independent -- a shared "
            "transcriptional regulator, a single deletion spanning both loci, or reversible "
            "non-genetic antigen modulation, which Luria-Delbruck does not model at all. Any "
            "of those collapses the double-mutant estimate toward the single-locus one, where "
            "the founder pool is 1e4-1e6 cells and the route reopens immediately"
        ),
        "claim": Claim(
            name="escape-founder count for a tandem-antigen effector plus chemotherapy",
            statement=(
                f"Under Luria-Delbruck mutation supply, a tumour grown to {burden:.0e} cells "
                f"carries a single-locus antigen-negative fraction of "
                f"{mutant_fraction_median(burden, mu_lo):.2e}-"
                f"{mutant_fraction_median(burden, mu_hi):.2e} (median) at a per-division loss "
                f"rate of {mu_lo:.0e}-{mu_hi:.0e}. Dual loss is a two-step event, "
                f"N*mu^2*ln(N)^2/2, giving "
                f"{designs['tandem CD19/CD20 effector alone'].founders_at_low_mu:.3g}-"
                f"{designs['tandem CD19/CD20 effector alone'].founders_at_high_mu:.3g} "
                f"dual-negative cells; requiring independent survival of the backbone's 3% "
                f"resistant tail leaves "
                f"{designs['tandem CD19/CD20 effector + chemotherapy backbone'].founders_at_low_mu:.3g}-"
                f"{designs['tandem CD19/CD20 effector + chemotherapy backbone'].founders_at_high_mu:.3g} "
                f"founders. Report 039's last-cell criterion then applies as a COUNT and never "
                f"as a probability: below one founder the escape clone does not exist, and "
                f"nothing has to kill it."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source=(
                    "model:Luria-Delbruck-1943+Lea-Coulson-median"
                    "+derivation:last-cell-criterion-report-039"
                ),
                note=(
                    "DERIVED from a NAMED external mathematical model, not from a canine "
                    "measurement and not from a transfer of anyone's clinical outcome. The "
                    "per-division antigen-loss rate is not measured in canine lymphoma and is "
                    "swept over the conventional single-locus range; independence of the two "
                    "loss events is assumed and is the single assumption that would overturn "
                    "the result. Reversible, non-genetic antigen modulation is outside the "
                    "model entirely and is NOT bounded by it."
                ),
            ),
        ),
    }
