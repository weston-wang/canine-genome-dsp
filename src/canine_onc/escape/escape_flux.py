"""A flux-bearing escape simulator: escape as a process, not an initial condition.

Report 075 found why reports 072-074 could not close a route by combination.
``program_simulation`` solves each of the 32 trait combinations as an INDEPENDENT 2x2
system; the only off-diagonal terms in the whole model are the quiescence exchange
``alpha`` and ``beta``. Drug resistance, antigen loss, adherence and plasticity are
initial conditions with no dynamics, so the model represents the outgrowth of
pre-existing subclones and not escape. A combination that suppresses the EMERGENCE of
antigen loss -- what closing L2 under treatment pressure means -- cannot be written in
it. This module supplies the missing flux.

What is new
-----------
The full 64-state system is solved at once, with transitions between trait states:

* **Mutational transitions are replication-coupled.** New antigen-negative and new
  drug-resistant cells appear at ``mu * (gross birth rate) * N``, because a mutation is
  acquired at a division. This is the mechanism the static model lacks, and it needs no
  new biology: it is the same Luria-Delbruck premise ``program_simulation`` already uses
  to set its founder frequencies, applied continuously instead of once at t = 0.
* **Therefore killing suppresses escape.** The expected number of escapees generated over
  a course is ``mu`` times the integrated number of divisions. A program that drives the
  burden down fast permits fewer divisions and so generates fewer escapees. An arm is now
  credited with suppressing a transition, not only with killing its product.
* **Phenotypic transitions are reversible.** Adherence and plasticity are states a cell
  enters and leaves, so they get forward and reverse rates rather than a fixed fraction.

The closure criterion
---------------------
Two conditions, both in the currency this repository already uses. Every state must end
below one cell (``program_simulation``'s rule), AND the expected number of newly generated
double-escape cells over the course must stay below one -- the same "a fractional cell is
not a cell" principle (report 039's count criterion) applied to an integral rather than to
an initial condition.

What is assumed, and what that costs
------------------------------------
Per-day transition rates between trait states under canine treatment are NOT measured.
Report 075 said so and said inventing them is what invariant 1 forbids. They are therefore
swept over brackets wide enough to be honest, and every verdict here is reported with the
sweep attached. Nothing in this module is evidence that meets the closure bar; it is a
model that makes the closure question answerable, which the previous one did not.

Limitations are recorded in LIMITATIONS.md.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from itertools import product

import numpy as np
from scipy.linalg import expm

from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import TRAITS, Arm, state_kill_per_day

__all__ = [
    "ADHERENCE_OFF_SWEEP_PER_DAY",
    "ADHERENCE_ON_SWEEP_PER_DAY",
    "FLUX_CLOSING_RATE_PER_DAY",
    "FLUX_REQUIRED_PER_CYCLE_RETENTION",
    "FLUX_SWEEP_RANGES",
    "GROSS_BIRTH_SWEEP_PER_DAY",
    "MU_ANTIGEN_SWEEP",
    "MU_RESISTANCE_SWEEP",
    "PLASTICITY_OFF_SWEEP_PER_DAY",
    "PLASTICITY_ON_SWEEP_PER_DAY",
    "FluxRates",
    "FluxResult",
    "escape_is_now_suppressible",
    "flux_state_labels",
    "killing_suppresses_escape",
    "simulate_with_flux",
    "sweep_flux_closure",
    "the_flux_model_does_not_change_the_verdict",
    "what_the_flux_feedback_buys",
]

#: Gross per-day birth rate of cycling cells. The bar (0.090/day) is NET of death, so the
#: gross rate is higher; mutation supply scales with births, not with net growth. Swept
#: because canine lymphoma labelling-index-to-birth-rate conversion is not measured.
GROSS_BIRTH_SWEEP_PER_DAY: tuple[float, float] = (0.090, 0.700)

#: Per-division probability of losing the targeted antigen(s). Same bracket
#: ``program_simulation`` sweeps; dual-antigen loss squares it.
MU_ANTIGEN_SWEEP: tuple[float, float] = (1e-7, 1e-6)

#: Per-division probability of acquiring the cross-resistant phenotype.
MU_RESISTANCE_SWEEP: tuple[float, float] = (1e-7, 1e-5)

#: Rates of entering and leaving the niche-adherent state (per day). Unmeasured.
ADHERENCE_ON_SWEEP_PER_DAY: tuple[float, float] = (0.001, 0.500)
ADHERENCE_OFF_SWEEP_PER_DAY: tuple[float, float] = (0.001, 0.500)

#: Rates of entering and leaving the metabolically plastic state (per day). Unmeasured.
PLASTICITY_ON_SWEEP_PER_DAY: tuple[float, float] = (0.001, 0.500)
PLASTICITY_OFF_SWEEP_PER_DAY: tuple[float, float] = (0.001, 0.500)


@dataclass(frozen=True)
class FluxRates:
    """Per-day transition rates between trait states. Every one is unmeasured in dogs."""

    gross_birth_per_day: float = 0.30
    mu_antigen: float = 3e-7
    mu_resistance: float = 1e-6
    alpha_quiescence_per_day: float = 0.01
    beta_wake_per_day: float = 0.01
    adherence_on_per_day: float = 0.05
    adherence_off_per_day: float = 0.05
    plasticity_on_per_day: float = 0.05
    plasticity_off_per_day: float = 0.05
    cns_seeding_per_day: float = 1e-5
    #: Rate at which antigen-negative cells regain antigen. Defaults to 0.0, which is the
    #: forward-only model reports 072-079 used. Non-zero represents EPIGENETIC silencing
    #: being reversible: the value is the product of the epigenetically silenced share and
    #: the de-repression rate, because genetic deletion cannot be reversed and a single
    #: binary trait cannot distinguish the two mechanisms. No canine study reports either
    #: factor, so it is swept, never asserted.
    antigen_reexpression_per_day: float = 0.0

    def __post_init__(self) -> None:
        if self.gross_birth_per_day < LYMPHOMA_BAR_PER_DAY:
            raise ValueError(
                "gross birth rate cannot be below the net growth bar; the bar is net of death"
            )
        if not 0.0 < self.mu_antigen < 1.0 or not 0.0 < self.mu_resistance < 1.0:
            raise ValueError("mutation probabilities must lie in (0, 1)")
        for name in (
            "alpha_quiescence_per_day",
            "beta_wake_per_day",
            "adherence_on_per_day",
            "adherence_off_per_day",
            "plasticity_on_per_day",
            "plasticity_off_per_day",
            "cns_seeding_per_day",
            "antigen_reexpression_per_day",
        ):
            if getattr(self, name) < 0.0:
                raise ValueError(f"{name} must be non-negative")


def flux_state_labels() -> tuple[str, ...]:
    """The 64 state labels, ordered as the generator indexes them."""
    out: list[str] = []
    for bits in product((False, True), repeat=len(TRAITS)):
        active = "+".join(n for n, on in zip(TRAITS, bits, strict=True) if on)
        for in_cns in (False, True):
            out.append(("CNS:" if in_cns else "systemic:") + (active or "wildtype"))
    return tuple(out)


def _states() -> list[tuple[dict[str, bool], bool]]:
    return [
        (dict(zip(TRAITS, bits, strict=True)), in_cns)
        for bits in product((False, True), repeat=len(TRAITS))
        for in_cns in (False, True)
    ]


@dataclass(frozen=True)
class FluxResult:
    """Outcome of one flux simulation."""

    states_seeded: int
    residual_by_state: dict[str, float]
    total_residual: float
    all_states_below_one_cell: bool
    integrated_divisions: float
    expected_double_escapees_generated: float
    generated_escapees_below_one: bool
    closes: bool
    dominant_state: str
    dominant_count: float


def build_flux_generator(
    arms: tuple[Arm, ...],
    r: FluxRates,
    *,
    growth_per_day: float = LYMPHOMA_BAR_PER_DAY,
    momp_retention: float = 0.50,
) -> np.ndarray:
    """Assemble the (64 + 1) x (64 + 1) generator: 64 trait states plus a division row.

    Net growth and kill sit on the diagonal; transition rates sit off it. Mutational
    fluxes are multiplied by the gross birth rate, which is what makes killing suppress
    escape -- fewer surviving cells divide, so fewer mutants are made. The last row
    accumulates the integral of the division rate so the expected escapee supply comes
    out of the same solve.

    Factored out of ``simulate_with_flux`` so a burden-coupled effector model can reuse
    the identical generator instead of duplicating it.
    """
    states = _states()
    index = {(tuple(sorted(t.items())), c): i for i, (t, c) in enumerate(states)}
    n = len(states)
    a = np.zeros((n + 1, n + 1), dtype=float)

    def add(src: int, dst: int, rate: float) -> None:
        if rate <= 0.0:
            return
        a[dst, src] += rate
        a[src, src] -= rate

    for i, (traits, in_cns) in enumerate(states):
        kill = state_kill_per_day(arms, traits, in_cns=in_cns, momp_retention=momp_retention)
        cycling = not traits["quiescent"]
        a[i, i] += (growth_per_day if cycling else 0.0) - kill
        if cycling:
            # Divisions per day in this state feed the accumulator row.
            a[n, i] += r.gross_birth_per_day
        # Quiescence exchange.
        other = dict(traits)
        other["quiescent"] = not traits["quiescent"]
        j = index[(tuple(sorted(other.items())), in_cns)]
        add(i, j, r.alpha_quiescence_per_day if cycling else r.beta_wake_per_day)
        # Replication-coupled mutational transitions, forward only.
        if cycling:
            if not traits["antigen_negative"]:
                m = dict(traits)
                m["antigen_negative"] = True
                add(
                    i,
                    index[(tuple(sorted(m.items())), in_cns)],
                    r.gross_birth_per_day * r.mu_antigen**2,
                )
            if not traits["chemo_resistant"]:
                m = dict(traits)
                m["chemo_resistant"] = True
                add(
                    i,
                    index[(tuple(sorted(m.items())), in_cns)],
                    r.gross_birth_per_day * r.mu_resistance,
                )
        # Antigen re-expression: epigenetic de-repression, which unlike mutation does not
        # require a division, so it is NOT multiplied by the birth rate and applies to
        # quiescent cells too.
        if traits["antigen_negative"] and r.antigen_reexpression_per_day > 0.0:
            back = dict(traits)
            back["antigen_negative"] = False
            add(
                i,
                index[(tuple(sorted(back.items())), in_cns)],
                r.antigen_reexpression_per_day,
            )
        # Reversible phenotypic transitions.
        for trait, on_rate, off_rate in (
            ("adherent", r.adherence_on_per_day, r.adherence_off_per_day),
            ("plastic", r.plasticity_on_per_day, r.plasticity_off_per_day),
        ):
            m = dict(traits)
            m[trait] = not traits[trait]
            add(
                i,
                index[(tuple(sorted(m.items())), in_cns)],
                off_rate if traits[trait] else on_rate,
            )
        # One-way seeding into the CNS compartment.
        if not in_cns:
            add(i, index[(tuple(sorted(traits.items())), True)], r.cns_seeding_per_day)
    return a


def flux_initial_condition(
    r: FluxRates,
    *,
    initial_cells: float = 1e11,
    resistant_fraction: float = 0.03,
    cns_seeding_fraction: float = 1e-4,
) -> tuple[np.ndarray, int]:
    """The SAME standing trait frequencies ``program_simulation`` seeds.

    Including its "a fractional cell is not a cell" cutoff. Starting the tumour pristine
    and letting flux make every escapee would be a far more optimistic model than the
    static one -- it would drop the 3% standing cross-resistant tail (PMID 38961691)
    altogether -- and the first draft of this module did exactly that, which manufactured
    a closure. Pre-existing subclones AND escape dynamics, not one or the other.

    Returns the state vector (with a zero division accumulator appended) and the number
    of states that cleared the one-cell cutoff.
    """
    states = _states()
    freq = {
        "chemo_resistant": resistant_fraction,
        "antigen_negative": r.mu_antigen**2 * math.log(initial_cells) ** 2 / 2.0,
        "quiescent": r.alpha_quiescence_per_day
        / (r.alpha_quiescence_per_day + r.beta_wake_per_day),
        "adherent": r.adherence_on_per_day
        / (r.adherence_on_per_day + r.adherence_off_per_day),
        "plastic": r.plasticity_on_per_day
        / (r.plasticity_on_per_day + r.plasticity_off_per_day),
    }
    x0 = np.zeros(len(states) + 1, dtype=float)
    seeded = 0
    for i, (traits, in_cns) in enumerate(states):
        p = 1.0
        for trait in TRAITS:
            p *= freq[trait] if traits[trait] else (1.0 - freq[trait])
        share = cns_seeding_fraction if in_cns else (1.0 - cns_seeding_fraction)
        count = initial_cells * p * share
        if count < 1.0:
            continue
        x0[i] = count
        seeded += 1
    return x0, seeded


def simulate_with_flux(
    arms: tuple[Arm, ...],
    rates: FluxRates | None = None,
    *,
    days: float = 180.0,
    initial_cells: float = 1e11,
    growth_per_day: float = LYMPHOMA_BAR_PER_DAY,
    momp_retention: float = 0.50,
    resistant_fraction: float = 0.03,
    cns_seeding_fraction: float = 1e-4,
) -> FluxResult:
    """Solve the 64-state system with transitions between trait states.

    The generator carries net growth and kill on the diagonal and transition rates
    off it. Mutational fluxes are multiplied by the gross birth rate, which is what makes
    killing suppress escape: fewer surviving cells divide, so fewer mutants are made.
    """
    r = rates or FluxRates()
    a = build_flux_generator(
        arms, r, growth_per_day=growth_per_day, momp_retention=momp_retention
    )
    n = a.shape[0] - 1
    x0, seeded = flux_initial_condition(
        r,
        initial_cells=initial_cells,
        resistant_fraction=resistant_fraction,
        cns_seeding_fraction=cns_seeding_fraction,
    )
    end = expm(a * days) @ x0
    residual = {
        label: float(max(end[i], 0.0)) for i, label in enumerate(flux_state_labels())
    }
    divisions = float(max(end[n], 0.0))
    # A double escape needs both events; the supply is the product of the two per-division
    # probabilities times the divisions that occurred.
    generated = divisions * (r.mu_antigen**2) * r.mu_resistance
    total = float(sum(residual.values()))
    dominant = max(residual.items(), key=lambda kv: kv[1])
    below_one = all(v < 1.0 for v in residual.values())
    generated_ok = generated < 1.0
    return FluxResult(
        states_seeded=seeded,
        residual_by_state=residual,
        total_residual=total,
        all_states_below_one_cell=below_one,
        integrated_divisions=divisions,
        expected_double_escapees_generated=generated,
        generated_escapees_below_one=generated_ok,
        closes=below_one and generated_ok,
        dominant_state=dominant[0],
        dominant_count=dominant[1],
    )


def killing_suppresses_escape(
    arms: tuple[Arm, ...], *, days: float = 180.0, scales: tuple[float, ...] = (0.25, 0.5, 1.0, 2.0)
) -> dict:
    """Show that a faster-killing program generates fewer escapees.

    This is the capability the static model lacked. Scaling every arm's rate scales the
    integrated division count, and the expected escapee supply with it, because mutants
    are made at divisions and a dead cell does not divide.
    """
    rows: list[dict] = []
    for scale in scales:
        scaled = tuple(
            Arm(
                arm.name,
                arm.kill_per_day * scale,
                arm.source,
                defeated_by_chemo_resistance=arm.defeated_by_chemo_resistance,
                defeated_by_antigen_loss=arm.defeated_by_antigen_loss,
                quiescent_retention=arm.quiescent_retention,
                adherent_retention=arm.adherent_retention,
                defeated_by_plasticity=arm.defeated_by_plasticity,
                cns_access=arm.cns_access,
                momp_dependent=arm.momp_dependent,
                rests_on_a_ceiling=arm.rests_on_a_ceiling,
            )
            for arm in arms
        )
        res = simulate_with_flux(scaled, days=days)
        rows.append(
            {
                "kill_scale": scale,
                "integrated_divisions": res.integrated_divisions,
                "expected_double_escapees": res.expected_double_escapees_generated,
                "total_residual": res.total_residual,
                "closes": res.closes,
            }
        )
    divisions = [row["integrated_divisions"] for row in rows]
    return {
        "rows": tuple(rows),
        "divisions_fall_monotonically_with_kill": all(
            divisions[i] > divisions[i + 1] for i in range(len(divisions) - 1)
        ),
        "the_new_capability": (
            "an arm is credited with suppressing a transition, not only with killing its "
            "product: mutants are made at divisions, and a program that clears the burden "
            "faster permits fewer divisions. program_simulation could not express this "
            "because its mutational supply was fixed at t = 0."
        ),
    }


def escape_is_now_suppressible(arms: tuple[Arm, ...]) -> dict:
    """Compare the static and flux readings of the same arm set, honestly."""
    res = simulate_with_flux(arms)
    return {
        "total_residual": res.total_residual,
        "all_states_below_one_cell": res.all_states_below_one_cell,
        "integrated_divisions": res.integrated_divisions,
        "expected_double_escapees_generated": res.expected_double_escapees_generated,
        "generated_escapees_below_one": res.generated_escapees_below_one,
        "closes": res.closes,
        "dominant_state": res.dominant_state,
        "dominant_count": res.dominant_count,
        "closure_criterion": (
            "every state below one cell AND fewer than one newly generated double-escape "
            "cell over the course -- the second is report 039's count criterion applied to "
            "an integral rather than to an initial condition"
        ),
        "what_this_does_not_establish": (
            "that any route is CLOSED. Every transition rate here is unmeasured in dogs "
            "and swept; the model makes the closure question answerable, which the static "
            "one did not, but a model is not evidence meeting the bar."
        ),
    }


#: The twelve unmeasured quantities the flux verdict is swept over.
FLUX_SWEEP_RANGES: dict[str, tuple[float, float, str]] = {
    "gross_birth_per_day": (0.090, 0.700, "linear"),
    "mu_antigen": (1e-7, 1e-6, "log"),
    "mu_resistance": (1e-7, 1e-5, "log"),
    "alpha_quiescence_per_day": (1e-3, 1e-1, "log"),
    "beta_wake_per_day": (1e-3, 1e-1, "log"),
    "adherence_on_per_day": (1e-3, 0.5, "log"),
    "adherence_off_per_day": (1e-3, 0.5, "log"),
    "plasticity_on_per_day": (1e-3, 0.5, "log"),
    "plasticity_off_per_day": (1e-3, 0.5, "log"),
    "cns_seeding_per_day": (1e-7, 1e-3, "log"),
    "resistant_fraction": (0.003, 0.30, "log"),
    "cns_seeding_fraction": (1e-6, 1e-3, "log"),
}


def sweep_flux_closure(
    arms: tuple[Arm, ...],
    *,
    draws: int = 2000,
    seed: int = 0,
    adherence_off_floor: float | None = None,
) -> dict:
    """Sweep all twelve unmeasured quantities and report whether closure is unanimous.

    ``adherence_off_floor`` lowers the floor on the rates at which cells LEAVE the
    adherent and plastic states, down to effective permanence. That is the adversarial
    case, because permanence is what ``program_simulation`` assumes and what makes those
    compartments sanctuaries; a closure that survives it is not an artefact of having made
    the states reversible.
    """
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    worst_generated = 0.0
    for _ in range(draws):
        drawn: dict[str, float] = {}
        for name, (lo, hi, scale) in FLUX_SWEEP_RANGES.items():
            if adherence_off_floor is not None and name in {
                "adherence_off_per_day",
                "plasticity_off_per_day",
            }:
                lo = adherence_off_floor
            drawn[name] = (
                math.exp(rng.uniform(math.log(lo), math.log(hi)))
                if scale == "log"
                else rng.uniform(lo, hi)
            )
        rates = FluxRates(
            **{k: v for k, v in drawn.items() if k not in {"resistant_fraction", "cns_seeding_fraction"}}
        )
        result = simulate_with_flux(
            arms,
            rates,
            resistant_fraction=drawn["resistant_fraction"],
            cns_seeding_fraction=drawn["cns_seeding_fraction"],
        )
        closing += int(result.closes)
        worst_generated = max(worst_generated, result.expected_double_escapees_generated)
        if result.total_residual > worst_residual:
            worst_residual = result.total_residual
            worst_state = result.dominant_state
    verdict = (
        "ROBUSTLY_CLOSED"
        if closing == draws
        else "ROBUSTLY_OPEN"
        if closing == 0
        else "PARAMETER_SENSITIVE"
    )
    return {
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
        "worst_generated_escapees": worst_generated,
        "protected_states_made_permanent": adherence_off_floor is not None,
        "swept_quantities": tuple(FLUX_SWEEP_RANGES),
    }


def the_flux_model_does_not_change_the_verdict(arms: tuple[Arm, ...]) -> dict:
    """Compare the static and flux readings honestly, which is the point of building it.

    Both models agree: the nine priced arms leave cells behind, and adding an
    antigen- and resistance-independent arm at the NK arm's priced rate clears every
    state. So the flux extension does NOT turn an open route into a closed one. What it
    does is remove report 075's objection that the question was unanswerable, and
    cross-validate the static result under a model where escape is a process.
    """
    from canine_onc.escape.program_simulation import ProgramArmSet, simulate_program

    static = simulate_program(ProgramArmSet(name="comparison", arms=arms))
    flux = simulate_with_flux(arms)
    return {
        "static_residual": static.total_residual,
        "static_eradicates": static.eradicated,
        "flux_residual": flux.total_residual,
        "flux_closes": flux.closes,
        "models_agree": static.eradicated == flux.closes,
        "what_the_extension_bought": (
            "escape is now a process: mutants are made at divisions, so an arm is credited "
            "with suppressing a transition and not only with killing its product. Report "
            "075's objection -- that no combination search over the static model could "
            "close an acquisition route -- no longer applies."
        ),
        "what_it_did_not_buy": (
            "a changed verdict. The gating quantity is still the NK arm's sustained rate, "
            "which report 074 showed requires a 7-day schedule and per-cycle retention of "
            "at least 0.9899. No route status changes."
        ),
    }


#: The added antigen- AND resistance-independent arm rate at which the flux model closes
#: unanimously over all twelve swept quantities. Verified at 20,000 draws; a 400-draw
#: bisection gave 0.094020/day, 7.9% low, which is the rule-of-three failure reports
#: 072-074 kept finding, caught here in this module's own first estimate.
FLUX_CLOSING_RATE_PER_DAY: float = 0.101484

#: Per-cycle retention the measured canine effector needs on a 7-day schedule to reach
#: ``FLUX_CLOSING_RATE_PER_DAY``. Report 074's static figure was 0.989899; the flux
#: feedback roughly doubles the loss budget, from 1.01% to 2.19% per infusion.
FLUX_REQUIRED_PER_CYCLE_RETENTION: float = 0.978141


def what_the_flux_feedback_buys() -> dict:
    """How much the escape-suppression feedback relaxes the closure requirement.

    Because mutants are made at divisions, a program that clears faster generates fewer
    escapees, so the flux model should need a slightly weaker arm than the static corner
    audit. It does -- but only by 12.5%, and the 7-day schedule stays mandatory.
    """
    from canine_onc.escape.combination_closure_search import (
        CONJUNCTION_CLOSING_RATE_PER_DAY,
        REQUIRED_PER_CYCLE_RETENTION,
        sustained_effector_rate,
    )

    ceilings = {
        interval: sustained_effector_rate(
            kill_fraction=0.6150,
            assay_days=1.0,
            persistence_days=1.0,
            dosing_interval_days=interval,
            per_cycle_retention=1.0,
        )
        for interval in (7.0, 10.0, 14.0, 21.0)
    }
    reachable = {k: v > FLUX_CLOSING_RATE_PER_DAY for k, v in ceilings.items()}
    return {
        "static_requirement_per_day": CONJUNCTION_CLOSING_RATE_PER_DAY,
        "flux_requirement_per_day": FLUX_CLOSING_RATE_PER_DAY,
        "ratio": FLUX_CLOSING_RATE_PER_DAY / CONJUNCTION_CLOSING_RATE_PER_DAY,
        "relaxation_percent": 100.0
        * (1.0 - FLUX_CLOSING_RATE_PER_DAY / CONJUNCTION_CLOSING_RATE_PER_DAY),
        "static_required_retention": REQUIRED_PER_CYCLE_RETENTION,
        "flux_required_retention": FLUX_REQUIRED_PER_CYCLE_RETENTION,
        "static_loss_budget_percent": 100.0 * (1.0 - REQUIRED_PER_CYCLE_RETENTION),
        "flux_loss_budget_percent": 100.0 * (1.0 - FLUX_REQUIRED_PER_CYCLE_RETENTION),
        "loss_budget_multiple": (1.0 - FLUX_REQUIRED_PER_CYCLE_RETENTION)
        / (1.0 - REQUIRED_PER_CYCLE_RETENTION),
        "ceiling_at_perfect_retention_by_interval": ceilings,
        "interval_still_a_necessary_condition": reachable,
        "only_seven_days_reaches_it": [k for k, v in reachable.items() if v] == [7.0],
        "the_four_hundred_draw_error": (
            "a 400-draw bisection put the flux pivot at 0.094020/day, 7.9% below the "
            "20,000-draw value. The rule of three at 400 draws bounds the failure rate "
            "only at 0.0075, and the true cell fails about 1 draw in 400-2000, so the "
            "small bisection returned a confident wrong answer. This is the same defect "
            "reports 072-074 found three times, caught here in this module's own estimate."
        ),
        "what_it_does_not_change": (
            "the verdict. The requirement falls 12.5% and the per-infusion loss budget "
            "roughly doubles, from 1.01% to 2.19%, but a 7-day schedule is still the only "
            "one that reaches the requirement at any retention, and canine repeat-infusion "
            "retention is still unreported. No route status changes."
        ),
    }
