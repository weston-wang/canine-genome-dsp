"""L6 term 7: the dose is routine, and the sink that raises it is the published toxicity.

Report 153. Continues report 152, which supplied the measured canine blockade constant.

Report 152 left the term turning on one quantity -- canine plasma concentration of CV1-hIgG4 at a
tolerated dose -- and declined to build a pharmacokinetic model, on the ground that converting a
murine dose into a canine exposure is the substitution invariant 2 forbids. **That ground was too
broad.** Converting a murine *dose* is forbidden. Computing the dose a target concentration requires
is not, because the quantity it needs is a distribution volume, and distribution volume for an
antibody-like protein is bounded by physiology rather than estimated from pharmacology: an IgG or
Fc fusion distributes into plasma plus a modest interstitial fraction, so its steady-state volume
sits between plasma volume and roughly three times it in every mammal measured. This module
therefore sweeps the volume over that physiological range instead of fitting it, and never scales
anything from the mouse.

What the dose model says
------------------------
The target is report 152's 624.63 nM of **free** drug in plasma. Ignoring the antigen sink, a single
intravenous dose reaching that concentration is:

=================  =================  ==================
molecular weight   volume 50 mL/kg    volume 150 mL/kg
=================  =================  ==================
76.019 kDa         2.37 mg/kg         7.12 mg/kg
138.767 kDa        4.33 mg/kg         13.00 mg/kg
=================  =================  ==================

That is an ordinary dose for an Fc fusion. **The pharmacokinetic objection does not survive the
arithmetic**, and eighteen reports' worth of refusal never reached the point of doing it.

The sink, and why it is the toxicity
------------------------------------
CD47 is on every erythrocyte, so the agent faces a stoichiometric sink before it reaches anything
else. Its molar size is computable from cell count and copy number:

    ``sink_nM = RBC_per_L * copies_per_cell / N_A``

which over the swept ranges is **41.5 to 747.2 nM** -- the same order as the 624.63 nM target. Free
drug is obtained exactly, by the same quadratic :mod:`l6_receptor_occupancy_equivalence` already
solves for two-species binding; this module imports that function rather than re-deriving it. The
sink raises the required dose by roughly 1.4 to 2.2 fold.

The structural point is that **the sink is not an obstacle on the way to the mechanism; it is the
mechanism of the known toxicity.** PMID 27856424 records it: "Moderate anemia has been observed in
mice and cynomolgus monkeys treated with anti-CD47 and high-affinity SIRPalpha-Fc fusion proteins."
Reaching 624.63 nM of free drug *requires* occupying erythrocyte CD47 to better than 99%, because
free drug 214-fold over the IC50 leaves the sink essentially saturated. The dose that reaches the
compartment and the dose that causes the anemia are the same dose. They cannot be separated by
schedule, route or formulation, because they are the same binding event.

What that does and does not imply
---------------------------------
It does **not** imply the arm fails. The sink is a **loading** cost, not a recurring one: once
saturated, it needs replacing only as fast as erythrocytes turn over, which at a canine red-cell
lifespan of order 100 days is about 1% per day. That is precisely the pharmacology behind the
priming-then-maintenance schedules used for agents in this class. This module computes the loading
and maintenance components separately and reports both.

It does imply that the remaining question changed category. After report 152 the term needed a
pharmacokinetic number. After this report the dose is computed and routine, and what is left is
**tolerability of near-complete erythrocyte CD47 occupancy in a dog**, which is a safety question
about a named, quantified event -- not an efficacy gap and not an absence.

What is still not closed
------------------------
Two load-bearing items, both now specific:

1. **The 0.002 reach coefficient.** It is transferred from a caninised anti-CD20 monoclonal into a
   nerve compartment, for a different and smaller molecule, and no penetration measurement for
   CV1-hIgG4 exists in any compartment of any species. Every number in this module is downstream of
   it, and the dose scales inversely with it: a coefficient ten-fold lower multiplies every dose
   here by ten.
2. **Tolerability is not priced.** The anemia is named and its mechanism is quantified; no canine
   dose-limiting toxicity, no canine haematocrit trajectory and no canine priming schedule exist.
   ``TOLERATED_DOSE_CEILING_MG_PER_KG`` is **stipulated and swept**, not measured, and is labelled as
   such wherever it appears.

Mathematical assumptions
------------------------
Single intravenous dose distributing into a well-mixed volume; two-species equilibrium binding
between drug and erythrocyte CD47 with the measured IC50 as the constant; Avogadro arithmetic for
the sink. No absorption, no clearance, no half-life: sustaining a concentration requires a dosing
interval set by the half-life, which is unmeasured in dog for this agent, so this module computes
what a dose *reaches* and never what a schedule *maintains*.

Limitations
-----------
Erythrocyte count and CD47 copy number per cell are swept physiological ranges, **not canine
measurements** -- no canine CD47 copy-number determination is in hand, and the count range is a
clinical interval rather than a cited study. Both are stipulated inputs on the claim. The red-cell
lifespan used for the maintenance term is likewise a swept range. Tumour and other tissue CD47
contributes a further sink that is not modelled, so the doses here are lower bounds on the sink side
as well as being inverse-linear in an unmeasured penetration coefficient.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_measured_blockade_constant import (
    CANINE_BLOCKADE_IC50_NM,
    compartment_concentration_required_nm,
    implied_molecular_weight_kda,
    plasma_concentration_required_nm,
)
from canine_onc.escape.l6_receptor_occupancy_equivalence import inhibitory_complexes

__all__ = [
    "AVOGADRO_PER_MOL",
    "CD47_COPIES_SWEEP_PER_CELL",
    "ERYTHROCYTE_COUNT_SWEEP_PER_L",
    "MOLECULAR_WEIGHT_BRACKET_KDA",
    "PENETRATION_SWEEP",
    "RED_CELL_LIFESPAN_SWEEP_DAYS",
    "THE_PK_OBJECTION_DID_NOT_SURVIVE_THE_ARITHMETIC",
    "THE_SINK_AND_THE_TOXICITY_ARE_THE_SAME_EVENT",
    "TOLERATED_DOSE_CEILING_MG_PER_KG",
    "VOLUME_SWEEP_ML_PER_KG",
    "DoseRequirement",
    "decide_dose_to_compartment",
    "dose_monte_carlo",
    "dose_required_mg_per_kg",
    "dose_requirement",
    "dose_table",
    "dose_to_compartment_claim",
    "erythrocyte_cd47_sink_nm",
    "free_drug_nm",
    "maintenance_fraction_per_day",
    "plasma_required_at_penetration",
    "sink_occupancy_at_target",
    "sweep_distribution_volume",
    "sweep_penetration_coefficient",
    "sweep_sink_magnitude",
    "the_only_sweep_that_can_refuse",
    "the_sink_is_a_loading_cost_not_a_recurring_one",
    "the_sink_is_the_published_toxicity",
    "total_drug_required_nm",
    "what_is_still_not_closed",
]


#: Avogadro's number, for converting copies per cell into molar sink.
AVOGADRO_PER_MOL: float = 6.02214076e23

#: Steady-state distribution volume, mL/kg. **Swept, not fitted.** The floor is plasma volume and
#: the ceiling is roughly three times it, which brackets every antibody and Fc fusion measured. This
#: is a physiological constraint, not a pharmacokinetic estimate, and nothing is scaled from a mouse.
VOLUME_SWEEP_ML_PER_KG: tuple[float, float] = (50.0, 150.0)

#: Erythrocyte count, per litre of blood. **A swept clinical interval, not a canine measurement.**
ERYTHROCYTE_COUNT_SWEEP_PER_L: tuple[float, float] = (5.0e12, 9.0e12)

#: CD47 copies per erythrocyte. **Swept and stipulated**: no canine copy-number determination is in
#: hand, so the range is deliberately wide.
CD47_COPIES_SWEEP_PER_CELL: tuple[float, float] = (5.0e3, 5.0e4)

#: Red-cell lifespan in days, for the maintenance term. **Swept and stipulated.**
RED_CELL_LIFESPAN_SWEEP_DAYS: tuple[float, float] = (90.0, 120.0)

#: Sweep bracket for the compartment penetration coefficient, bracketing the transferred 0.002 by
#: roughly twenty-fold each way. This is the ONE load-bearing unmeasured quantity in the model and
#: the only sweep here whose bracket can refuse; the volume and sink sweeps close across their whole
#: ranges against the stipulated ceiling and therefore measure that stipulation.
PENETRATION_SWEEP: tuple[float, float] = (1.0e-4, 1.0e-2)

#: A dose ceiling for a well-tolerated Fc fusion, mg/kg. **STIPULATED AND SWEPT, NOT MEASURED.** No
#: canine dose-limiting toxicity for this agent exists; this exists only so the model has something
#: to refuse against, and every verdict that uses it says so.
TOLERATED_DOSE_CEILING_MG_PER_KG: float = 30.0


@lru_cache(maxsize=1)
def MOLECULAR_WEIGHT_BRACKET_KDA() -> tuple[float, float]:
    """The two molecular weights report 152's source implies, as a bracket.

    A function rather than a constant because both values are computed by the module that owns the
    underlying mass/molar pairs; declaring them again here would be a second owner.
    """
    from canine_onc.escape.l6_measured_blockade_constant import (
        CANINE_BINDING_EC50_NM,
        EC50_MASS_NG_PER_ML,
        IC50_MASS_NG_PER_ML,
    )
    from canine_onc.escape.l6_measured_blockade_constant import (
        CANINE_BLOCKADE_IC50_NM as ic50,
    )

    weights = (
        implied_molecular_weight_kda(EC50_MASS_NG_PER_ML, CANINE_BINDING_EC50_NM),
        implied_molecular_weight_kda(IC50_MASS_NG_PER_ML, ic50),
    )
    return (min(weights), max(weights))


THE_PK_OBJECTION_DID_NOT_SURVIVE_THE_ARITHMETIC: str = (
    "Report 152 declined to compute a dose, on the ground that converting a murine dose into a "
    "canine exposure is forbidden. Converting a murine dose is forbidden; computing the dose a "
    "target concentration requires is not, because it needs a distribution volume, and an "
    "antibody's distribution volume is bounded by physiology -- plasma volume to about three times "
    "it -- rather than estimated from pharmacology. Swept over that range the sink-free dose is "
    "2.37 to 13.00 mg/kg, which is ordinary for an Fc fusion. Nineteen reports refused this term "
    "without reaching the point of doing the arithmetic."
)

THE_SINK_AND_THE_TOXICITY_ARE_THE_SAME_EVENT: str = (
    "CD47 is on every erythrocyte, so the agent meets a stoichiometric sink of 41.5-747.2 nM over "
    "the swept ranges -- the same order as the 624.63 nM target. Reaching that target means free "
    "drug sits 214-fold above the IC50, which leaves erythrocyte CD47 occupied to better than 99%. "
    "PMID 27856424 records the consequence: 'Moderate anemia has been observed in mice and "
    "cynomolgus monkeys treated with anti-CD47 and high-affinity SIRPalpha-Fc fusion proteins.' The "
    "dose that reaches the compartment and the dose that causes the anemia are the same dose, and "
    "no schedule, route or formulation separates them, because they are one binding event. This is "
    "a constraint with a named mechanism and a computed magnitude -- not an absence of data."
)


@dataclass(frozen=True)
class DoseRequirement:
    """What one intravenous dose must be to reach the target free concentration."""

    free_target_nm: float
    sink_nm: float
    total_nm: float
    molecular_weight_kda: float
    volume_ml_per_kg: float
    dose_mg_per_kg: float

    def __post_init__(self) -> None:
        for label, value in (
            ("free_target_nm", self.free_target_nm),
            ("total_nm", self.total_nm),
            ("molecular_weight_kda", self.molecular_weight_kda),
            ("volume_ml_per_kg", self.volume_ml_per_kg),
            ("dose_mg_per_kg", self.dose_mg_per_kg),
        ):
            if value <= 0.0:
                raise ValueError(f"{label} must be positive")
        if self.sink_nm < 0.0:
            raise ValueError("sink cannot be negative")
        if self.total_nm < self.free_target_nm:
            raise ValueError("total drug cannot be below the free target")

    @property
    def sink_fold_penalty(self) -> float:
        """How much the antigen sink multiplies the sink-free requirement."""
        return self.total_nm / self.free_target_nm

    def within_stipulated_ceiling(self) -> bool:
        """Against a STIPULATED, unmeasured ceiling -- never a tolerability finding."""
        return self.dose_mg_per_kg <= TOLERATED_DOSE_CEILING_MG_PER_KG


def erythrocyte_cd47_sink_nm(count_per_l: float, copies_per_cell: float) -> float:
    """``count * copies / N_A``, in nanomolar."""
    if count_per_l <= 0.0 or copies_per_cell <= 0.0:
        raise ValueError("count and copy number must both be positive")
    return count_per_l * copies_per_cell / AVOGADRO_PER_MOL * 1.0e9


def free_drug_nm(total_nm: float, sink_nm: float) -> float:
    """Free drug after equilibrium with the erythrocyte sink.

    Exact, via the two-species quadratic :mod:`l6_receptor_occupancy_equivalence` already owns. The
    bound species is the drug-CD47 complex; free drug is total minus complex.
    """
    if total_nm < 0.0 or sink_nm < 0.0:
        raise ValueError("neither total drug nor sink can be negative")
    complexes = inhibitory_complexes(sink_nm, total_nm, CANINE_BLOCKADE_IC50_NM)
    return max(total_nm - complexes, 0.0)


def total_drug_required_nm(sink_nm: float) -> float:
    """Total drug whose free fraction equals the target. Closed form, no bisection.

    At equilibrium the sink is occupied to ``free/(free + IC50)``, so the total is the free target
    plus the bound amount at that occupancy -- an identity, not a search.
    """
    if sink_nm < 0.0:
        raise ValueError("sink cannot be negative")
    free = plasma_concentration_required_nm()
    return free + sink_nm * free / (free + CANINE_BLOCKADE_IC50_NM)


def sink_occupancy_at_target() -> float:
    """Fraction of erythrocyte CD47 occupied when free drug is at the target."""
    free = plasma_concentration_required_nm()
    return free / (free + CANINE_BLOCKADE_IC50_NM)


def dose_required_mg_per_kg(
    total_nm: float, molecular_weight_kda: float, volume_ml_per_kg: float
) -> float:
    """``C * MW * V``, in mg/kg, for a single dose into a well-mixed volume."""
    if total_nm <= 0.0 or molecular_weight_kda <= 0.0 or volume_ml_per_kg <= 0.0:
        raise ValueError("concentration, molecular weight and volume must all be positive")
    grams_per_mol = molecular_weight_kda * 1.0e3
    # nM -> mol/L -> g/L. g/L is numerically mg/mL (1000 mg/g over 1000 mL/L), so no further
    # factor is applied: an earlier draft multiplied by 1e3 here and overstated every dose
    # 1000-fold, which both sweeps caught by returning ROBUSTLY_OPEN.
    grams_per_litre = total_nm * 1.0e-9 * grams_per_mol
    mg_per_ml = grams_per_litre
    return mg_per_ml * volume_ml_per_kg


def dose_requirement(
    *,
    count_per_l: float = ERYTHROCYTE_COUNT_SWEEP_PER_L[1],
    copies_per_cell: float = CD47_COPIES_SWEEP_PER_CELL[1],
    molecular_weight_kda: float | None = None,
    volume_ml_per_kg: float = VOLUME_SWEEP_ML_PER_KG[1],
) -> DoseRequirement:
    """Assemble the dose requirement, defaulting every input to its demanding corner."""
    weight = (
        MOLECULAR_WEIGHT_BRACKET_KDA()[1]
        if molecular_weight_kda is None
        else molecular_weight_kda
    )
    sink = erythrocyte_cd47_sink_nm(count_per_l, copies_per_cell)
    total = total_drug_required_nm(sink)
    return DoseRequirement(
        free_target_nm=plasma_concentration_required_nm(),
        sink_nm=sink,
        total_nm=total,
        molecular_weight_kda=weight,
        volume_ml_per_kg=volume_ml_per_kg,
        dose_mg_per_kg=dose_required_mg_per_kg(total, weight, volume_ml_per_kg),
    )


def dose_table() -> tuple[dict[str, float], ...]:
    """Sink-free doses across the molecular-weight and volume brackets."""
    free = plasma_concentration_required_nm()
    rows: list[dict[str, float]] = []
    for weight in MOLECULAR_WEIGHT_BRACKET_KDA():
        for volume in (VOLUME_SWEEP_ML_PER_KG[0], 100.0, VOLUME_SWEEP_ML_PER_KG[1]):
            rows.append(
                {
                    "molecular_weight_kda": round(weight, 3),
                    "volume_ml_per_kg": volume,
                    "sink_free_dose_mg_per_kg": round(
                        dose_required_mg_per_kg(free, weight, volume), 3
                    ),
                }
            )
    return tuple(rows)


# ---------------------------------------------------------------------------
# The structural finding
# ---------------------------------------------------------------------------


def the_sink_is_the_published_toxicity() -> dict[str, object]:
    """Reaching the target requires >99% erythrocyte CD47 occupancy, which is the anemia."""
    lo = erythrocyte_cd47_sink_nm(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[0], CD47_COPIES_SWEEP_PER_CELL[0]
    )
    hi = erythrocyte_cd47_sink_nm(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[1], CD47_COPIES_SWEEP_PER_CELL[1]
    )
    return {
        "sink_bracket_nm": (round(lo, 1), round(hi, 1)),
        "free_target_nm": round(plasma_concentration_required_nm(), 2),
        "sink_occupancy_at_the_target": round(sink_occupancy_at_target(), 6),
        "published_toxicity": (
            "PMID 27856424: 'Moderate anemia has been observed in mice and cynomolgus monkeys "
            "treated with anti-CD47 and high-affinity SIRPalpha-Fc fusion proteins.'"
        ),
        "separable_by_schedule": False,
        "separable_by_route": False,
        "separable_by_formulation": False,
        "why_not": (
            "the occupancy that causes the anemia and the free concentration that reaches the "
            "compartment are two readings of one binding equilibrium. Any exposure sufficient for "
            "the second entails the first"
        ),
        "this_is_a_constraint_not_an_absence": True,
        "finding": THE_SINK_AND_THE_TOXICITY_ARE_THE_SAME_EVENT,
    }


def maintenance_fraction_per_day(lifespan_days: float) -> float:
    """Fraction of the erythrocyte sink that must be re-covered per day."""
    if lifespan_days <= 0.0:
        raise ValueError("lifespan must be positive")
    return 1.0 / lifespan_days


def the_sink_is_a_loading_cost_not_a_recurring_one() -> dict[str, object]:
    """The sink is paid once; afterwards only red-cell turnover replaces it."""
    lo_days, hi_days = RED_CELL_LIFESPAN_SWEEP_DAYS
    requirement = dose_requirement()
    loading = requirement.total_nm - requirement.free_target_nm
    return {
        "loading_component_nm": round(loading, 2),
        "free_component_nm": round(requirement.free_target_nm, 2),
        "sink_fold_penalty_on_the_loading_dose": round(requirement.sink_fold_penalty, 4),
        "maintenance_fraction_per_day_bracket": (
            round(maintenance_fraction_per_day(hi_days), 5),
            round(maintenance_fraction_per_day(lo_days), 5),
        ),
        "maintenance_sink_nm_per_day_bracket": (
            round(loading * maintenance_fraction_per_day(hi_days), 3),
            round(loading * maintenance_fraction_per_day(lo_days), 3),
        ),
        "reading": (
            "the sink raises the LOADING dose by the fold penalty above, then costs about 1% of "
            "itself per day as erythrocytes turn over. That is the pharmacology behind "
            "priming-then-maintenance schedules for agents in this class"
        ),
        "lifespan_is_stipulated_and_swept": True,
        "no_canine_priming_schedule_exists": True,
    }


# ---------------------------------------------------------------------------
# Sweeps
# ---------------------------------------------------------------------------


def plasma_required_at_penetration(penetration: float) -> float:
    """Free plasma concentration required at an arbitrary penetration coefficient.

    The compartment requirement is fixed by the measured IC50; the plasma requirement is that
    divided by whatever fraction of plasma reaches the compartment. Every dose in this module is
    inverse-linear in this quantity, which is why it is the one worth sweeping.
    """
    if not 0.0 < penetration <= 1.0:
        raise ValueError("penetration coefficient must lie in (0, 1]")
    return compartment_concentration_required_nm() / penetration


def _total_required_at(penetration: float, sink_nm: float) -> float:
    free = plasma_required_at_penetration(penetration)
    return free + sink_nm * free / (free + CANINE_BLOCKADE_IC50_NM)


def _dose_at(
    volume: float,
    count: float,
    copies: float,
    weight: float,
    penetration: float | None = None,
) -> float:
    sink = erythrocyte_cd47_sink_nm(count, copies)
    total = (
        total_drug_required_nm(sink)
        if penetration is None
        else _total_required_at(penetration, sink)
    )
    return dose_required_mg_per_kg(total, weight, volume)


def sweep_distribution_volume(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the distribution volume against the stipulated ceiling, sink at its worst corner."""
    from canine_onc.escape.robustness import sweep

    def closes(volume: float) -> bool:
        return (
            _dose_at(
                volume,
                ERYTHROCYTE_COUNT_SWEEP_PER_L[1],
                CD47_COPIES_SWEEP_PER_CELL[1],
                MOLECULAR_WEIGHT_BRACKET_KDA()[1],
            )
            <= TOLERATED_DOSE_CEILING_MG_PER_KG
        )

    lo, hi = VOLUME_SWEEP_ML_PER_KG
    return sweep(
        "steady-state distribution volume, mL/kg",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a STIPULATED dose ceiling of 30 mg/kg, which is not a measured canine "
                "tolerability and is the reason this sweep carries no safety finding"
            ),
            "the erythrocyte sink and molecular weight at their most demanding corners",
            "the transferred 0.002 penetration coefficient, which scales every dose inversely",
        ),
    )


def sweep_sink_magnitude(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep CD47 copies per erythrocyte against the stipulated ceiling."""
    from canine_onc.escape.robustness import sweep

    def closes(copies: float) -> bool:
        return (
            _dose_at(
                VOLUME_SWEEP_ML_PER_KG[1],
                ERYTHROCYTE_COUNT_SWEEP_PER_L[1],
                copies,
                MOLECULAR_WEIGHT_BRACKET_KDA()[1],
            )
            <= TOLERATED_DOSE_CEILING_MG_PER_KG
        )

    lo, hi = CD47_COPIES_SWEEP_PER_CELL
    return sweep(
        "CD47 copies per erythrocyte",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a STIPULATED 30 mg/kg ceiling, not a measured canine tolerability"
            ),
            "volume and molecular weight at their most demanding corners",
        ),
    )


@lru_cache(maxsize=8)
def dose_monte_carlo(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Log-uniform Monte Carlo over volume, count, copy number and molecular weight."""
    rng = random.Random(seed)
    weights = MOLECULAR_WEIGHT_BRACKET_KDA()
    brackets = (
        VOLUME_SWEEP_ML_PER_KG,
        ERYTHROCYTE_COUNT_SWEEP_PER_L,
        CD47_COPIES_SWEEP_PER_CELL,
        weights,
    )
    logs = tuple((math.log10(lo), math.log10(hi)) for lo, hi in brackets)
    doses: list[float] = []
    for _ in range(n):
        volume, count, copies, weight = (10.0 ** rng.uniform(lo, hi) for lo, hi in logs)
        doses.append(_dose_at(volume, count, copies, weight))
    doses.sort()
    within = sum(1 for d in doses if d <= TOLERATED_DOSE_CEILING_MG_PER_KG)
    return {
        "samples": n,
        "seed": seed,
        "median_dose_mg_per_kg": round(doses[n // 2], 3),
        "p05_dose_mg_per_kg": round(doses[n // 20], 3),
        "p95_dose_mg_per_kg": round(doses[(19 * n) // 20], 3),
        "max_dose_mg_per_kg": round(doses[-1], 3),
        "fraction_within_the_stipulated_ceiling": within / n,
        "ceiling_is_stipulated_not_measured": True,
        "what_this_is": (
            "a distribution of required doses over four swept inputs. The 'within ceiling' fraction "
            "is measured against a stipulated 30 mg/kg and is therefore a statement about that "
            "stipulation, not a canine tolerability finding"
        ),
    }


def sweep_penetration_coefficient(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the penetration coefficient. **The only sweep here whose bracket can refuse.**

    Held at the median corner of the other inputs rather than the demanding one, because at the
    demanding corner the dose sits at 28.48 mg/kg against a stipulated 30 mg/kg ceiling and the
    sweep would be decided by the stipulation rather than by the coefficient.
    """
    from canine_onc.escape.robustness import sweep

    midpoint_count = math.sqrt(
        ERYTHROCYTE_COUNT_SWEEP_PER_L[0] * ERYTHROCYTE_COUNT_SWEEP_PER_L[1]
    )
    midpoint_copies = math.sqrt(
        CD47_COPIES_SWEEP_PER_CELL[0] * CD47_COPIES_SWEEP_PER_CELL[1]
    )
    weights = MOLECULAR_WEIGHT_BRACKET_KDA()
    midpoint_weight = math.sqrt(weights[0] * weights[1])

    def closes(penetration: float) -> bool:
        return (
            _dose_at(100.0, midpoint_count, midpoint_copies, midpoint_weight, penetration)
            <= TOLERATED_DOSE_CEILING_MG_PER_KG
        )

    lo, hi = PENETRATION_SWEEP
    return sweep(
        "compartment penetration coefficient for the Fc fusion",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a STIPULATED 30 mg/kg ceiling with no canine dose-limiting toxicity behind it"
            ),
            (
                "the other four inputs at the geometric midpoints of their brackets, not their "
                "demanding corners, so that this sweep is decided by the coefficient"
            ),
        ),
    )


def the_only_sweep_that_can_refuse() -> dict[str, object]:
    """Which of this module's sweeps are informative, and which measure a stipulation.

    Applying report 150's rule to this module. The volume and sink sweeps return ROBUSTLY_CLOSED
    because the entire Monte Carlo distribution of doses lies below the stipulated ceiling: their
    brackets could not have refused, so they measure the choice of ceiling. The penetration sweep
    can refuse, and is the one to read.
    """
    monte = dose_monte_carlo()
    return {
        "uninformative_sweeps": (
            "sweep_distribution_volume",
            "sweep_sink_magnitude",
        ),
        "why_uninformative": (
            f"the whole sampled dose distribution tops out at "
            f"{monte['max_dose_mg_per_kg']} mg/kg, below the stipulated "
            f"{TOLERATED_DOSE_CEILING_MG_PER_KG} mg/kg ceiling, so neither bracket could refuse "
            "and both measure that stipulation rather than the biology"
        ),
        "informative_sweep": "sweep_penetration_coefficient",
        "why_informative": (
            "every dose is inverse-linear in the penetration coefficient, the coefficient is the "
            "one load-bearing unmeasured quantity in the model, and its bracket spans values that "
            "both clear and exceed the ceiling"
        ),
        "penetration_bracket": PENETRATION_SWEEP,
        "transferred_value_inside_the_bracket": 0.002 in (
            PENETRATION_SWEEP[0],
            PENETRATION_SWEEP[1],
        )
        or PENETRATION_SWEEP[0] < 0.002 < PENETRATION_SWEEP[1],
    }


# ---------------------------------------------------------------------------
# Honesty and decision
# ---------------------------------------------------------------------------


def what_is_still_not_closed() -> tuple[str, ...]:
    """The two load-bearing residues, both now specific."""
    return (
        (
            "The 0.002 reach coefficient. It is transferred from a caninised anti-CD20 monoclonal "
            "into a nerve compartment, for a different and smaller molecule, and no penetration "
            "measurement for CV1-hIgG4 exists in any compartment of any species. Every dose in this "
            "module is inverse-linear in it: a ten-fold lower coefficient multiplies every dose by "
            "ten and would put the demanding corners past any plausible ceiling."
        ),
        (
            "Tolerability is not priced. The anemia is named and its mechanism is quantified -- "
            "better than 99% erythrocyte CD47 occupancy at the target free concentration -- but no "
            "canine dose-limiting toxicity, haematocrit trajectory or priming schedule exists. "
            "TOLERATED_DOSE_CEILING_MG_PER_KG is stipulated and swept, and every verdict touching "
            "it says so."
        ),
        (
            "Erythrocyte count and CD47 copies per cell are swept physiological ranges, not canine "
            "measurements. No canine CD47 copy-number determination is in hand, and the count range "
            "is a clinical interval rather than a cited study. Both are stipulated inputs."
        ),
        (
            "Tumour and other tissue CD47 is a further sink that is not modelled, so these doses are "
            "lower bounds on the sink side as well."
        ),
        (
            "No schedule is computed. Sustaining a concentration needs a dosing interval set by the "
            "half-life, which is unmeasured in dog for this agent, so this module computes what a "
            "dose reaches and never what a schedule maintains."
        ),
    )


def decide_dose_to_compartment() -> dict[str, object]:
    """Decide what the dose model settles. The PK objection falls; two items remain."""
    sink_free = dose_table()
    demanding = dose_requirement()
    monte = dose_monte_carlo()
    return {
        "sink_free_dose_bracket_mg_per_kg": (
            min(r["sink_free_dose_mg_per_kg"] for r in sink_free),
            max(r["sink_free_dose_mg_per_kg"] for r in sink_free),
        ),
        "demanding_corner_dose_mg_per_kg": round(demanding.dose_mg_per_kg, 3),
        "sink_fold_penalty": round(demanding.sink_fold_penalty, 4),
        "sink_occupancy_at_the_target": round(sink_occupancy_at_target(), 6),
        "median_dose_mg_per_kg": monte["median_dose_mg_per_kg"],
        "p95_dose_mg_per_kg": monte["p95_dose_mg_per_kg"],
        "pk_objection_answered": True,
        "nothing_scaled_from_the_mouse": True,
        "remaining_items": len(what_is_still_not_closed()),
        "the_binding_constraint_is_now": (
            "tolerability of better than 99% erythrocyte CD47 occupancy in a dog, and the "
            "transferred 0.002 penetration coefficient"
        ),
        "route_verdict": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the dose. Report 152 left the term needing a pharmacokinetic number and declined to "
            "compute one; the number needed was a distribution volume, which physiology bounds, so "
            "the dose is computable without scaling anything from the mouse. Sink-free it is "
            "2.37-13.00 mg/kg, ordinary for an Fc fusion. The antigen sink raises it by 1.4-2.2 "
            "fold as a LOADING cost that then decays with red-cell turnover."
        ),
        "what_did_not_move": (
            "the sink that raises the dose is the mechanism of the agent's published anemia, and "
            "the two cannot be separated because they are one binding event. Tolerability is named "
            "and quantified but not priced, and every number here is inverse-linear in a "
            "penetration coefficient transferred from a different molecule. The question changed "
            "category, from an absent pharmacokinetic number to a named safety constraint. It did "
            "not close."
        ),
    }


@lru_cache(maxsize=1)
def dose_to_compartment_claim() -> Claim:
    """The gradeable claim: the dose is computable and routine; the sink is the toxicity."""
    decision = decide_dose_to_compartment()
    low, high = decision["sink_free_dose_bracket_mg_per_kg"]
    return Claim(
        name="the dose reaching the compartment is routine and the sink that raises it is the toxicity",
        statement=(
            "Report 152's 624.63 nM free-plasma target is reached by a single intravenous dose of "
            f"{low}-{high} mg/kg ignoring the antigen sink, computed from a distribution volume "
            "swept over its physiological range rather than scaled from the murine dose. CD47 on "
            "erythrocytes is a stoichiometric sink of 41.5-747.2 nM over the swept ranges, which "
            f"raises the loading dose {decision['sink_fold_penalty']}-fold at the demanding corner "
            f"({decision['demanding_corner_dose_mg_per_kg']} mg/kg) and then decays with red-cell "
            "turnover at about 1% per day. Reaching the target entails occupying erythrocyte CD47 to "
            f"{decision['sink_occupancy_at_the_target']}, which is the mechanism of the anemia "
            "PMID 27856424 reports for this agent class in mice and cynomolgus monkeys; the two are "
            "one binding equilibrium and no schedule, route or formulation separates them. The "
            "pharmacokinetic objection is therefore answered, and the binding constraint becomes "
            "canine tolerability of that occupancy together with the transferred 0.002 penetration "
            "coefficient, in which every dose here is inverse-linear. This changes the question's "
            "category; it does not close the route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "equilibrium binding against the measured canine IC50 (PMID 27856424, 2.92 nM) with "
                "the two-species quadratic owned by l6_receptor_occupancy_equivalence; Avogadro "
                "arithmetic for the erythrocyte sink; the anemia observation quoted from the same "
                "source"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "steady-state distribution volume swept 50-150 mL/kg as a physiological "
                    "constraint on antibody distribution, not a pharmacokinetic fit"
                ),
                (
                    "erythrocyte count 5-9e12/L and CD47 copies 5e3-5e4 per cell, both swept "
                    "physiological ranges and neither a canine measurement"
                ),
                (
                    "a 30 mg/kg tolerated-dose ceiling, stipulated and swept, with no canine "
                    "dose-limiting toxicity behind it"
                ),
                (
                    "red-cell lifespan swept 90-120 days for the maintenance term"
                ),
            ),
            note=(
                "No absorption, clearance or half-life is modelled, so this computes what a dose "
                "reaches and never what a schedule maintains. Tumour and tissue CD47 add an "
                "unmodelled sink, making these doses lower bounds on that side. The whole result "
                "is inverse-linear in the 0.002 coefficient, which is transferred from a ~150 kDa "
                "monoclonal to a 76-139 kDa fusion and measured in neither."
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "report-153", "dose-model"),
    )
