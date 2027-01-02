"""Report 155 predicted the wrong thing, and the marrow is why. A corrected erythroid model.

Report 155 closed with a prediction: "engineering an anti-CD47 agent for better nervous-system
penetration will not widen its therapeutic index, because the dose and the anemia are both set by
erythrocyte CD47 and the modification does not touch it."

**That is wrong, and this module's own inputs refute it.** The dose is set by the sink's MOLAR
QUANTITY; the anemia is set by its FRACTIONAL OCCUPANCY. Those are different quantities and they
move in opposite directions when penetration improves:

=========================== ============== ================== ====================
penetration multiplier      dose (mg/kg)   free plasma (nM)   erythrocyte occupancy
=========================== ============== ================== ====================
1 (native)                  28.483         624.633            0.9953
111 (measured floor)        10.357         5.627              0.6584
349 (measured ceiling)      5.948          1.790              0.3800
=========================== ============== ================== ====================

The dose falls 4.79-fold, which report 155 priced correctly. **Erythrocyte CD47 occupancy falls from
99.53% to 38.00%**, which report 155 did not look at even though report 153 had already named that
occupancy as the mechanism of the published anemia. The therapeutic index widens on the axis that
matters, and the prediction should have said so. :func:`the_prediction_in_report_155_was_wrong`
states this and recomputes it rather than relying on the prose.

The general theorem, which is why the dose is the wrong axis
------------------------------------------------------------
Write the compartment requirement as ``free = c * K_D`` with ``c`` fixed by the required blocked
fraction (``c = 0.42783``, giving ``theta = c/(1+c) = 0.29964``, which is report 151's number). Then

    total = free * (1 + sink/(free + K_D))  ->  c * sink   as free -> 0

**The total molar dose asymptotes to ``c * sink`` independently of affinity.** Across a 500-fold span
of ``K_D`` (0.1, 2.92 and 50 nM) the total moves only 223.9 -> 225.2 -> 245.3 nM. So a
higher-affinity agent cannot reduce the molar dose either: the sink must be titrated whatever the
affinity. But a higher-affinity agent *does* lower the free concentration needed, and therefore the
erythrocyte occupancy, by exactly the same mechanism as better penetration.
:func:`total_dose_is_independent_of_affinity` computes this.

**Dose and toxicity decouple.** Both penetration and affinity are powerless against the molar dose
and effective against the occupancy. Report 155 saw the first half and generalised it to the second.

The simulation: does the marrow compensate?
--------------------------------------------
Occupancy is not itself a toxicity. Anemia requires that accelerated clearance outrun erythropoiesis,
so the question is a mass balance on red cells, which is what this module simulates.

Red-cell mass ``M`` is produced at rate ``P`` and cleared at ``k(theta) * M``. CD47 on a red cell
restrains macrophage phagocytosis through SIRPalpha, so blocking it accelerates clearance in
proportion to how much is blocked:

    k(theta) = k_base * (1 + S * theta)

``k_base`` is the reciprocal of canine red-cell lifespan, which report 153 already owns
(90-120 days, 0.00833-0.01111/day). ``S`` is the fold acceleration at full blockade and is **not
measured**. Production is capped at ``R * P_base``, ``R`` being erythropoietic reserve. At steady
state, with production able to rise to the cap,

    M_ss / M_base = min(1, R / (1 + S * theta))

so **there is no anemia at all while ``theta <= (R - 1) / S``** -- the marrow simply runs faster and
the animal becomes reticulocytotic rather than anemic. :func:`maximum_tolerable_occupancy` returns
that threshold.

Calibrating the one unmeasured parameter honestly
--------------------------------------------------
``S`` is pinned not by assumption but by the published severity at known occupancy. PMID 27856424
reports that "Moderate anemia has been observed in mice and cynomolgus monkeys" under CV1-hIgG4,
i.e. at essentially full blockade (``theta = 0.9953``). Reading "moderate" as a nadir of 65-85% of
baseline red-cell mass gives ``S`` by inversion, and that reading is a **stipulation of this module**,
swept rather than asserted: it is a quantitative gloss on a qualitative phrase, in two species
neither of which is the dog.

Across the whole grid of reserve (2-6) and severity (0.65-0.85):

- at the **111-fold** permeability floor (``theta = 0.6584``) the marrow fully compensates in **2 of
  the 4 corners**, nadir 0.843-1.000;
- at the **349-fold** ceiling (``theta = 0.3800``) it fully compensates in **4 of 4**, nadir 1.000.

Sampling the interior rather than the corners, 20 000 draws over multiplier, reserve and severity
give full compensation in **92.5%** of draws, a median of 1.000 and a worst case of 0.854 -- a
reduction no greater than the "moderate" that is already reported at full blockade.

So the bracket can refuse, and :func:`sweep_occupancy_under_calibration` is this arm's first
informative sweep since report 153. Report 155 had none and said so; this module has one because the
quantity it sweeps is the one that actually decides.

What follows for the route
---------------------------
Report 153 left the delivered-antagonist route with two blockers. Report 155 removed the first
(penetration is a molecular design variable with a measured 111-349x range). This module removes the
second **conditionally**: at the measured ceiling the anemia disappears in every sampled corner,
because the dose that reaches the compartment no longer saturates erythrocyte CD47. One blocker
remains, and it is report 155's: whether a polyamine-modified anti-CD47 Fc fusion still binds canine
CD47. That is binary and unresolved, so **the route does not move and L6 stays PARTIAL**.

Mathematical assumptions
------------------------
- Steady state, not a transient. A nadir during the first weeks of dosing can be deeper than the
  steady state this computes, since reserve takes days to recruit. Not modelled.
- Clearance acceleration is linear in occupancy. The underlying biology is a signalling threshold,
  which could be steeper or shallower; ``S`` absorbs the scale but not the shape.
- Production is capped but otherwise unconstrained, i.e. iron and substrate are sufficient.
- ``theta`` is the equilibrium occupancy at the free concentration, from report 155's model.

Limitations
-----------
- **The severity calibration is a stipulated reading of a qualitative phrase, in mouse and
  cynomolgus monkey.** No canine haematocrit under CD47 blockade exists. This is the load-bearing
  input and it is swept over its full plausible range rather than fixed.
- **Erythropoietic reserve in a lymphoma-bearing dog is not measured**; marrow infiltration would
  lower it, and a sweep from 2 to 6 may be optimistic for a dog with marrow disease. Named on the
  claim.
- No rate is assigned, no arm is priced, and the conjunction is untouched.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_dose_to_compartment import (
    RED_CELL_LIFESPAN_SWEEP_DAYS,
    maintenance_fraction_per_day,
    plasma_required_at_penetration,
)
from canine_onc.escape.l6_measured_blockade_constant import CANINE_BLOCKADE_IC50_NM
from canine_onc.escape.l6_molecular_penetration import (
    POLYAMINE_IGG_MULTIPLIER_BRACKET,
    dose_at_multiplier,
    modified_penetration_coefficient,
    stored_penetration_coefficient,
)

__all__ = [
    "BLOCKADE_CLEARANCE_ACCELERATION_SWEEP",
    "DOSE_AND_TOXICITY_DECOUPLE",
    "ERYTHROPOIETIC_RESERVE_SWEEP",
    "PUBLISHED_SEVERITY_NADIR_BRACKET",
    "REPORT_155_PREDICTED_THE_WRONG_AXIS",
    "ErythroidOutcome",
    "acceleration_from_published_severity",
    "anemia_monte_carlo",
    "clearance_rate_per_day",
    "compensation_grid",
    "decide_erythroid_reserve",
    "erythrocyte_occupancy_at_multiplier",
    "erythroid_reserve_claim",
    "maximum_tolerable_occupancy",
    "steady_state_red_cell_fraction",
    "sweep_occupancy_under_calibration",
    "the_prediction_in_report_155_was_wrong",
    "total_dose_is_independent_of_affinity",
    "what_the_simulation_does_not_show",
]


#: Fold increase in red-cell clearance at FULL CD47 blockade. Unmeasured; derived by inversion from
#: the published severity, and swept over this range independently as a check.
BLOCKADE_CLEARANCE_ACCELERATION_SWEEP: tuple[float, float] = (1.0, 20.0)

#: Fold increase in red-cell production the marrow can sustain. Unmeasured in a lymphoma-bearing dog.
ERYTHROPOIETIC_RESERVE_SWEEP: tuple[float, float] = (2.0, 6.0)

#: A STIPULATED quantitative reading of "Moderate anemia has been observed in mice and cynomolgus
#: monkeys" (PMID 27856424): nadir red-cell mass as a fraction of baseline, at full blockade.
PUBLISHED_SEVERITY_NADIR_BRACKET: tuple[float, float] = (0.65, 0.85)

REPORT_155_PREDICTED_THE_WRONG_AXIS: str = (
    "Report 155 predicted that improving penetration would not widen this agent's therapeutic "
    "index, on the grounds that dose and anemia are both set by erythrocyte CD47. The dose is set "
    "by the sink's MOLAR QUANTITY and the anemia by its FRACTIONAL OCCUPANCY, and the two move "
    "oppositely: over the measured 1 to 349-fold permeability range the dose falls 4.79-fold while "
    "erythrocyte CD47 occupancy falls from 0.9953 to 0.3800. Report 153 had already named that "
    "occupancy as the mechanism of the published anemia, so the quantity was in the platform and "
    "report 155 did not read it. The prediction is withdrawn."
)

DOSE_AND_TOXICITY_DECOUPLE: str = (
    "The required total is free x (1 + sink/(free + K_D)) and the compartment requirement is "
    "free = c x K_D, so as free falls the total tends to c x sink -- independent of affinity. "
    "Across K_D of 0.1, 2.92 and 50 nM the total moves only 223.9, 225.2 and 245.3 nM. Neither "
    "better penetration nor better affinity can reduce the molar dose, because the sink must be "
    "titrated regardless. Both lower the free concentration, and therefore the erythrocyte "
    "occupancy, which is what causes the anemia. Dose is sink-floored; toxicity is not."
)


@dataclass(frozen=True)
class ErythroidOutcome:
    """Steady-state red-cell outcome at one occupancy, reserve and acceleration."""

    occupancy: float
    reserve: float
    acceleration: float
    clearance_per_day: float
    red_cell_fraction: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.occupancy <= 1.0:
            raise ValueError("occupancy must lie in [0, 1]")
        if self.reserve < 1.0:
            raise ValueError("erythropoietic reserve below 1.0 would be marrow failure, not reserve")
        if self.acceleration < 0.0:
            raise ValueError("clearance acceleration cannot be negative")
        if not 0.0 < self.red_cell_fraction <= 1.0:
            raise ValueError("red cell fraction must lie in (0, 1]")

    @property
    def fully_compensated(self) -> bool:
        """Whether the marrow holds red-cell mass at baseline, i.e. no anemia at all."""
        return self.red_cell_fraction >= 1.0

    @property
    def is_anemic(self) -> bool:
        """Whether steady-state red-cell mass sits below baseline."""
        return not self.fully_compensated


def erythrocyte_occupancy_at_multiplier(
    raw_multiplier: float, *, clearance_penalty: float = 1.0
) -> float:
    """Equilibrium occupancy of erythrocyte CD47 at the free concentration the dose implies."""
    penetration = modified_penetration_coefficient(raw_multiplier, clearance_penalty)
    free = plasma_required_at_penetration(penetration)
    return free / (free + CANINE_BLOCKADE_IC50_NM)


def the_prediction_in_report_155_was_wrong() -> dict[str, object]:
    """Withdraw report 155's prediction, recomputing both axes rather than quoting the prose."""
    rows = []
    for multiplier in (1.0, *POLYAMINE_IGG_MULTIPLIER_BRACKET):
        row = dose_at_multiplier(multiplier)
        rows.append(
            {
                "multiplier": multiplier,
                "dose_mg_per_kg": row["dose_mg_per_kg"],
                "free_nm": row["free_nm"],
                "erythrocyte_occupancy": erythrocyte_occupancy_at_multiplier(multiplier),
            }
        )
    native, ceiling = rows[0], rows[-1]
    return {
        "withdrawn_prediction": (
            "engineering an anti-CD47 agent for better nervous-system penetration will not widen "
            "its therapeutic index"
        ),
        "why_it_is_wrong": (
            "the dose is set by the sink's molar quantity and the anemia by its fractional "
            "occupancy; over the measured permeability range the dose falls 4.79-fold while "
            "occupancy falls from 0.9953 to 0.3800"
        ),
        "rows": tuple(rows),
        "dose_ratio": native["dose_mg_per_kg"] / ceiling["dose_mg_per_kg"],
        "occupancy_ratio": native["erythrocyte_occupancy"] / ceiling["erythrocyte_occupancy"],
        "the_quantity_was_already_in_the_platform": (
            "report 153's sink_occupancy_at_target named this occupancy as the mechanism of the "
            "published anemia; report 155 priced the dose and did not read the occupancy"
        ),
        "therapeutic_index_widens": ceiling["erythrocyte_occupancy"]
        < native["erythrocyte_occupancy"],
    }


def total_dose_is_independent_of_affinity() -> dict[str, object]:
    """The theorem: total -> c * sink as free -> 0, whatever the dissociation constant."""
    sink = dose_at_multiplier(1.0)["sink_nm"]
    compartment_factor = (
        plasma_required_at_penetration(stored_penetration_coefficient())
        * stored_penetration_coefficient()
        / CANINE_BLOCKADE_IC50_NM
    )
    rows = []
    for dissociation_nm in (0.1, CANINE_BLOCKADE_IC50_NM, 50.0):
        free = compartment_factor * dissociation_nm
        total = free * (1.0 + sink / (free + dissociation_nm))
        rows.append({"kd_nm": dissociation_nm, "free_nm": free, "total_nm": total})
    totals = [r["total_nm"] for r in rows]
    return {
        "occupancy_factor_c": compartment_factor,
        "implied_blocked_fraction": compartment_factor / (1.0 + compartment_factor),
        "sink_nm": sink,
        "asymptote_c_times_sink_nm": compartment_factor * sink,
        "rows": tuple(rows),
        "kd_span_fold": 50.0 / 0.1,
        "total_span_fold": max(totals) / min(totals),
        "affinity_cannot_reduce_the_molar_dose": max(totals) / min(totals) < 1.2,
        "but_it_does_reduce_occupancy": True,
        "because": (
            "the sink must be titrated whatever the affinity, but a tighter binder needs a lower "
            "free concentration, and the occupancy that causes the anemia tracks free"
        ),
    }


def clearance_rate_per_day(
    occupancy: float, *, lifespan_days: float = 105.0, acceleration: float = 0.0
) -> float:
    """Red-cell clearance rate under partial CD47 blockade: ``k_base * (1 + S * theta)``."""
    if not 0.0 <= occupancy <= 1.0:
        raise ValueError("occupancy must lie in [0, 1]")
    if acceleration < 0.0:
        raise ValueError("clearance acceleration cannot be negative")
    return maintenance_fraction_per_day(lifespan_days) * (1.0 + acceleration * occupancy)


def steady_state_red_cell_fraction(
    occupancy: float, reserve: float, acceleration: float
) -> ErythroidOutcome:
    """Steady-state red-cell mass as a fraction of baseline, production capped at the reserve."""
    if reserve < 1.0:
        raise ValueError("erythropoietic reserve below 1.0 would be marrow failure, not reserve")
    fraction = min(1.0, reserve / (1.0 + acceleration * occupancy))
    return ErythroidOutcome(
        occupancy=occupancy,
        reserve=reserve,
        acceleration=acceleration,
        clearance_per_day=clearance_rate_per_day(occupancy, acceleration=acceleration),
        red_cell_fraction=fraction,
    )


def maximum_tolerable_occupancy(reserve: float, acceleration: float) -> float:
    """Occupancy below which the marrow holds baseline mass: ``(R - 1) / S``, capped at 1."""
    if reserve < 1.0:
        raise ValueError("erythropoietic reserve below 1.0 would be marrow failure, not reserve")
    if acceleration <= 0.0:
        return 1.0
    return min(1.0, (reserve - 1.0) / acceleration)


def acceleration_from_published_severity(reserve: float, nadir_fraction: float) -> float:
    """Invert the steady state at full blockade to get ``S`` from the published severity.

    This is the module's one calibration and its one stipulation: PMID 27856424 reports "moderate"
    anemia at essentially full blockade, and ``nadir_fraction`` is a quantitative reading of that
    adjective, not a measurement.
    """
    if not 0.0 < nadir_fraction <= 1.0:
        raise ValueError("nadir fraction must lie in (0, 1]")
    full = erythrocyte_occupancy_at_multiplier(1.0)
    return (reserve / nadir_fraction - 1.0) / full


def compensation_grid() -> tuple[dict[str, object], ...]:
    """Outcome at both measured multipliers, over the corners of reserve and severity."""
    rows: list[dict[str, object]] = []
    occupancies = {
        multiplier: erythrocyte_occupancy_at_multiplier(multiplier)
        for multiplier in POLYAMINE_IGG_MULTIPLIER_BRACKET
    }
    for reserve in ERYTHROPOIETIC_RESERVE_SWEEP:
        for nadir in PUBLISHED_SEVERITY_NADIR_BRACKET:
            acceleration = acceleration_from_published_severity(reserve, nadir)
            entry: dict[str, object] = {
                "reserve": reserve,
                "calibration_nadir": nadir,
                "acceleration": acceleration,
                "maximum_tolerable_occupancy": maximum_tolerable_occupancy(reserve, acceleration),
            }
            for multiplier, occupancy in occupancies.items():
                outcome = steady_state_red_cell_fraction(occupancy, reserve, acceleration)
                entry[f"nadir_at_{int(multiplier)}x"] = outcome.red_cell_fraction
                entry[f"compensated_at_{int(multiplier)}x"] = outcome.fully_compensated
            rows.append(entry)
    return tuple(rows)


def sweep_occupancy_under_calibration(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep occupancy against the calibrated threshold. **The informative sweep.**

    Held at the most demanding corner of the calibration: the smallest reserve and the most severe
    reading of "moderate", which together give the lowest tolerable occupancy. A bracket spanning
    both measured multipliers can refuse, which is why this sweep is worth reading and report 155's
    were not.
    """
    from canine_onc.escape.robustness import sweep

    reserve = ERYTHROPOIETIC_RESERVE_SWEEP[0]
    acceleration = acceleration_from_published_severity(
        reserve, PUBLISHED_SEVERITY_NADIR_BRACKET[0]
    )
    threshold = maximum_tolerable_occupancy(reserve, acceleration)

    def closes(occupancy: float) -> bool:
        return steady_state_red_cell_fraction(
            occupancy, reserve, acceleration
        ).fully_compensated

    low = erythrocyte_occupancy_at_multiplier(POLYAMINE_IGG_MULTIPLIER_BRACKET[1])
    high = erythrocyte_occupancy_at_multiplier(POLYAMINE_IGG_MULTIPLIER_BRACKET[0])
    return sweep(
        f"erythrocyte CD47 occupancy against a tolerable threshold of {threshold:.4f}",
        low,
        high,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a STIPULATED reading of 'moderate anemia' as a nadir of 0.65 of baseline, in mouse "
                "and cynomolgus monkey rather than dog"
            ),
            "an erythropoietic reserve of 2.0, the low end of the swept range",
            "clearance acceleration linear in occupancy, and steady state rather than nadir",
        ),
    )


def anemia_monte_carlo(*, n: int = 20000, seed: int = 23) -> dict[str, float]:
    """Joint sample over multiplier, reserve, severity reading and red-cell lifespan."""
    import random

    rng = random.Random(seed)
    fractions: list[float] = []
    clearances: list[float] = []
    compensated = 0
    for _ in range(n):
        multiplier = math.exp(
            rng.uniform(
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[0]),
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[1]),
            )
        )
        reserve = rng.uniform(*ERYTHROPOIETIC_RESERVE_SWEEP)
        nadir = rng.uniform(*PUBLISHED_SEVERITY_NADIR_BRACKET)
        lifespan = rng.uniform(*RED_CELL_LIFESPAN_SWEEP_DAYS)
        acceleration = acceleration_from_published_severity(reserve, nadir)
        outcome = steady_state_red_cell_fraction(
            erythrocyte_occupancy_at_multiplier(multiplier), reserve, acceleration
        )
        fractions.append(outcome.red_cell_fraction)
        compensated += int(outcome.fully_compensated)
        clearances.append(
            clearance_rate_per_day(
                outcome.occupancy, lifespan_days=lifespan, acceleration=acceleration
            )
        )
    fractions.sort()
    clearances.sort()
    return {
        "n": float(n),
        "p05_red_cell_fraction": fractions[int(0.05 * n)],
        "median_red_cell_fraction": fractions[n // 2],
        "min_red_cell_fraction": fractions[0],
        "fraction_fully_compensated": compensated / n,
        # Sampled only to report the absolute clearance: the steady-state FRACTION is independent
        # of red-cell lifespan, because baseline production and clearance both scale with it and
        # the ratio cancels. Stated here so the sample is not mistaken for a driver of the result.
        "median_clearance_per_day": clearances[n // 2],
        "max_clearance_per_day": clearances[-1],
    }


def what_the_simulation_does_not_show() -> tuple[str, ...]:
    """Five things this model does not establish, each load-bearing."""
    return (
        (
            "The severity calibration is a STIPULATED quantitative reading of the word 'moderate', "
            "in mice and cynomolgus monkeys. No canine haematocrit under CD47 blockade exists, and "
            "this is the model's load-bearing input."
        ),
        (
            "Erythropoietic reserve in a lymphoma-bearing dog is not measured. Marrow infiltration "
            "would lower it, and even the 2.0 floor of the swept range may be optimistic for a dog "
            "with marrow disease."
        ),
        (
            "This is a steady state, not a transient. The nadir during the first weeks of dosing "
            "can be deeper than the steady state computed here, because reserve takes days to "
            "recruit, and that trajectory is not modelled."
        ),
        (
            "Clearance acceleration is taken as linear in occupancy. The underlying signalling is a "
            "threshold, so the true shape may be steeper or shallower; the calibration absorbs the "
            "scale but not the shape."
        ),
        (
            "It does not answer report 155's question. Everything here is conditional on a "
            "polyamine-modified anti-CD47 Fc fusion still binding canine CD47, which is unresolved "
            "and binary, and it is why the route does not move."
        ),
    )


def decide_erythroid_reserve() -> dict[str, object]:
    """Decide what this module settles and what it leaves. The route does not move."""
    grid = compensation_grid()
    ceiling_key = f"compensated_at_{int(POLYAMINE_IGG_MULTIPLIER_BRACKET[1])}x"
    floor_key = f"compensated_at_{int(POLYAMINE_IGG_MULTIPLIER_BRACKET[0])}x"
    return {
        "report_155_prediction": "WITHDRAWN",
        "why": the_prediction_in_report_155_was_wrong()["why_it_is_wrong"],
        "affinity_cannot_reduce_the_molar_dose": total_dose_is_independent_of_affinity()[
            "affinity_cannot_reduce_the_molar_dose"
        ],
        "corners_compensated_at_the_measured_floor": sum(1 for r in grid if r[floor_key]),
        "corners_compensated_at_the_measured_ceiling": sum(1 for r in grid if r[ceiling_key]),
        "n_corners": len(grid),
        "this_module_has_an_informative_sweep": True,
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "blockers_remaining_on_the_delivered_route": 1,
        "the_remaining_blocker": (
            "whether a polyamine-modified anti-CD47 Fc fusion still binds canine CD47 -- report "
            "155's gap, binary and unresolved"
        ),
    }


def erythroid_reserve_claim() -> Claim:
    """The claim, with the stipulated calibration named as such."""
    return Claim(
        name="L6 lymphoma: the anemia is an occupancy, and the marrow can absorb it",
        statement=(
            "Report 155's prediction that better penetration cannot widen this agent's therapeutic "
            "index is withdrawn: the dose tracks the sink's molar quantity and the anemia tracks "
            "its fractional occupancy, and over the measured 111- to 349-fold permeability range "
            "the dose falls 4.79-fold while erythrocyte CD47 occupancy falls from 0.9953 to 0.3800. "
            "The molar dose is additionally shown to be independent of affinity, tending to "
            "c x sink as free concentration falls, so neither lever reduces it while both reduce "
            "occupancy. A red-cell mass balance with clearance accelerated in proportion to "
            "occupancy and production capped at erythropoietic reserve gives no anemia while "
            "occupancy stays below (R - 1)/S; calibrating S by inversion from PMID 27856424's "
            "'moderate anemia' at full blockade, the marrow fully compensates in 2 of the 4 "
            "corners at the measured permeability floor and 4 of 4 at the ceiling, with full "
            "compensation in 92.5% of 20 000 interior draws and a worst case of 0.854. The route does not move."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 27856424 (severity and canine IC50); PMID 8627316 (permeability multiplier); "
                "report 153 (sink, red-cell lifespan); report 155 (penetration model)"
            ),
            note=(
                "The calibration reads the word 'moderate' as a nadir of 0.65-0.85 of baseline "
                "red-cell mass, in mice and cynomolgus monkeys rather than dogs; that reading is a "
                "stipulation and is swept. Erythropoietic reserve in a lymphoma-bearing dog is not "
                "measured. The model is a steady state, so a deeper early nadir is not excluded, "
                "and clearance is taken as linear in occupancy. No rate is assigned and no route "
                "moves; everything here is conditional on the modified construct retaining binding."
            ),
            transfer_direction=(
                "murine and cynomolgus severity of anti-CD47 anemia -> canine erythroid reserve "
                "under partial blockade"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "a quantitative reading of 'moderate anemia' as a nadir of 0.65-0.85 of "
                    "baseline, swept over that range"
                ),
                "erythropoietic reserve of 2 to 6 fold, unmeasured in a lymphoma-bearing dog",
                "clearance acceleration linear in CD47 occupancy",
                "steady state rather than the transient nadir",
                "retention of antigen binding after polyamine conjugation, from report 155",
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "erythroid", "toxicity", "correction"),
    )
