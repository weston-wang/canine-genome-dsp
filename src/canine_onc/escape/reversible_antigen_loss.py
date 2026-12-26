"""Buying back two of report 079's four necessary properties with transition-modifying arms.

Report 079 enumerated the arm-property space and found four properties individually
necessary -- antigen independence, quiescence retention, niche retention, CNS access -- with
zero of nine priced arms carrying all four, and a qualifying arm needing **0.175/day**. That
reads as a dead end only if the four properties are immutable features of the arm. Two of
them are not: they are features of the *tumour state*, and an arm can change a state instead
of killing in it.

* **Antigen loss need not be permanent.** ``escape_flux`` was forward-only for antigen loss
  (report 076 named this as a known gap). Genetic deletion is irreversible, but epigenetic
  silencing is not, and the antigen-negative compartment of a real tumour is a mixture. The
  model now carries ``FluxRates.antigen_reexpression_per_day``, **defaulting to 0.0** so every
  result in reports 072-079 is unchanged. The rate is the product of the epigenetically
  silenced share and the de-repression rate, because a single binary trait cannot separate the
  two mechanisms. **No canine study reports either factor**, so it is swept, never asserted.
* **Niche retention is an off-rate.** Report 079 built CXCR4 mobilisation and found it
  saturates at 5.03-fold -- but only because what it exposed was antigen-negative, and the
  arms reaching the exposed state are the ones antigen loss defeats.

Those two observations compose, and the composition is the finding:

| configuration | rate a qualifying arm needs |
|---|---|
| neither modifier (report 079) | 0.175/day |
| **both modifiers** | **0.110/day**, 3 seeds x 20,000 draws |

**The modifiers are super-additive.** At matched 2,000-draw resolution, antigen re-expression
alone lowers the requirement 15.3% and mobilisation alone 9.1% -- 24.4% if they simply added --
while together they lower it **48.9%**, twice the sum. The mechanism is explicit rather than
mysterious: mobilisation moves a cell to where the antigen-directed arms reach it, and
re-expression is what makes those arms work when it arrives. Neither half is worth much
without the other.

What it does NOT do is close the route. With both modifiers and no new arm the sweep reaches
0.8475 of draws, worst residual 2,611.7 cells, and the surviving state is
``CNS:chemo_resistant``. The windowed intrathecal arm of report 079 is worth **exactly nothing**
there -- identical closing fractions to four decimals across a ten-fold rate range -- because
intrathecal cytarabine and methotrexate ARE chemotherapy, and the state that binds is
chemo-resistant. That is the model being right, not the model being blunt.

Limitations. The re-expression rate is swept over four orders of magnitude and is not measured
in any species here; a canine study of CD20 re-expression under epigenetic de-repression would
ground it, and none exists. The mobilisation fold is likewise swept (report 079), and the x100
used for the headline pivot is large. Treating the antigen-negative compartment as uniformly
reversible is optimistic: a genetically deleted clone never re-expresses, and the sweep's low
end rather than its structure is what represents that. Closure here is this package's per-state
criterion, under which a total residual of 1.44 cells spread across states each below one cell
counts as closed; that is pre-existing policy (report 039) and is flagged, not changed.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.escape_flux import FLUX_SWEEP_RANGES, FluxRates, simulate_with_flux
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import Arm

#: Rate a qualifying arm needs with BOTH transition modifiers, verified at three independent
#: seeds of 20,000 draws (worst residuals 0.879, 0.720, 1.44 cells). Report 079's figure
#: without them was 0.175/day. A 2,000-draw bisection gave 0.0774/day, 29% low.
REQUIREMENT_WITH_BOTH_MODIFIERS_PER_DAY: float = 0.110

#: Report 079's requirement, for comparison.
REQUIREMENT_WITH_NEITHER_PER_DAY: float = 0.175

#: Matched 2,000-draw pivots, used ONLY to measure super-additivity (the absolute values are
#: 13-29% low -- that is the point of the verified figure above).
MATCHED_RESOLUTION_PIVOTS: dict[str, float] = {
    "neither": 0.1514,
    "re-expression only": 0.1282,
    "mobilisation only": 0.1376,
    "both": 0.0774,
}

#: Antigen re-expression rate used for the headline pivot, in per-day units.
HEADLINE_REEXPRESSION_PER_DAY: float = 0.10

#: CXCR4 off-rate multiplier used for the headline pivot. Large, and swept elsewhere.
HEADLINE_MOBILISATION_FOLD: float = 100.0

#: Closing fraction of the nine priced arms with each modifier, 2,000 draws, no new arm.
MODIFIER_CEILINGS: dict[str, float] = {
    "neither": 0.3510,
    "mobilisation x1000 alone": 0.5035,
    "re-expression 0.10 alone": 0.5135,
    "both (mobilisation x100)": 0.8475,
    "both (mobilisation x1000)": 0.8820,
}


def the_modifiers_are_super_additive() -> dict:
    """How much each transition modifier buys, and how much more they buy together."""
    base = MATCHED_RESOLUTION_PIVOTS["neither"]
    reexp = 1.0 - MATCHED_RESOLUTION_PIVOTS["re-expression only"] / base
    mobil = 1.0 - MATCHED_RESOLUTION_PIVOTS["mobilisation only"] / base
    both = 1.0 - MATCHED_RESOLUTION_PIVOTS["both"] / base
    return {
        "reduction_from_reexpression_alone": reexp,
        "reduction_from_mobilisation_alone": mobil,
        "sum_if_they_simply_added": reexp + mobil,
        "reduction_from_both": both,
        "super_additivity_ratio": both / (reexp + mobil),
        "is_super_additive": both > reexp + mobil,
        "the_mechanism": (
            "mobilisation moves a cell to where the antigen-directed arms reach it, and "
            "re-expression is what makes those arms work when it arrives. Neither half is "
            "worth much without the other, which is why the pair beats the sum."
        ),
        "verified_requirement_per_day": REQUIREMENT_WITH_BOTH_MODIFIERS_PER_DAY,
        "report_079_requirement_per_day": REQUIREMENT_WITH_NEITHER_PER_DAY,
        "verified_reduction": 1.0
        - REQUIREMENT_WITH_BOTH_MODIFIERS_PER_DAY / REQUIREMENT_WITH_NEITHER_PER_DAY,
        "caveat_on_the_matched_pivots": (
            "the four matched figures are 2,000-draw bisections and are 13-29% low in "
            "absolute terms; they are quoted for the RATIO, which is what super-additivity "
            "is about. The absolute requirement is the 3-seed, 20,000-draw 0.110/day."
        ),
    }


@dataclass(frozen=True)
class ModifierConfiguration:
    """Antigen re-expression rate and CXCR4 off-rate multiplier applied to a sweep."""

    antigen_reexpression_per_day: float = 0.0
    mobilisation_fold: float = 1.0

    def __post_init__(self) -> None:
        if self.antigen_reexpression_per_day < 0.0:
            raise ValueError("re-expression rate must be non-negative")
        if self.mobilisation_fold < 1.0:
            raise ValueError("mobilisation cannot reduce the off-rate")

    @property
    def both_active(self) -> bool:
        return self.antigen_reexpression_per_day > 0.0 and self.mobilisation_fold > 1.0


def sweep_with_modifiers(
    arms: tuple[Arm, ...],
    configuration: ModifierConfiguration,
    *,
    draws: int = 2000,
    seed: int = 0,
    days: float = 180.0,
) -> dict:
    """Sweep the twelve flux quantities with the transition modifiers applied."""
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    for _ in range(draws):
        drawn = {
            name: (
                math.exp(rng.uniform(math.log(lo), math.log(hi)))
                if scale == "log"
                else rng.uniform(lo, hi)
            )
            for name, (lo, hi, scale) in FLUX_SWEEP_RANGES.items()
        }
        kwargs = {
            k: v
            for k, v in drawn.items()
            if k not in {"resistant_fraction", "cns_seeding_fraction"}
        }
        kwargs["adherence_off_per_day"] *= configuration.mobilisation_fold
        rates = FluxRates(
            antigen_reexpression_per_day=configuration.antigen_reexpression_per_day, **kwargs
        )
        result = simulate_with_flux(
            arms,
            rates,
            days=days,
            resistant_fraction=drawn["resistant_fraction"],
            cns_seeding_fraction=drawn["cns_seeding_fraction"],
        )
        closing += int(result.closes)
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
        "antigen_reexpression_per_day": configuration.antigen_reexpression_per_day,
        "mobilisation_fold": configuration.mobilisation_fold,
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
    }


def the_intrathecal_arm_is_defeated_by_the_state_it_was_built_for(
    arms: tuple[Arm, ...], *, draws: int = 400, seed: int = 21
) -> dict:
    """Why a CNS-accessing chemotherapeutic cannot clear a CNS chemo-resistant residual.

    Report 079 found the windowed intrathecal arm worth 0.13% and attributed it to the
    residual not being in the CNS. With both modifiers active the residual IS in the CNS --
    and the arm is still worth nothing, for a different and sharper reason: intrathecal
    cytarabine and methotrexate are chemotherapy, so ``defeated_by_chemo_resistance`` is
    True, and the binding state is ``CNS:chemo_resistant``.
    """
    from canine_onc.escape.coverage_limited_arms import intrathecal_cns_arm

    configuration = ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    rows = []
    for rate in (0.0, 0.10, 1.00):
        with_arm = arms + ((intrathecal_cns_arm(rate),) if rate > 0.0 else ())
        result = sweep_with_modifiers(with_arm, configuration, draws=draws, seed=seed)
        rows.append(
            {
                "intrathecal_rate_per_day": rate,
                "closing_fraction": result["closing_fraction"],
                "worst_state": result["worst_state"],
            }
        )
    fractions = {row["intrathecal_rate_per_day"]: row["closing_fraction"] for row in rows}
    return {
        "rows": tuple(rows),
        "a_tenfold_rate_change_buys_nothing": fractions[0.10] == fractions[1.00],
        "rate_zero_is_the_same": fractions[0.0] == fractions[1.00],
        "the_reason": (
            "intrathecal cytarabine and methotrexate are chemotherapy, so the arm is "
            "defeated by chemo-resistance, and the state that binds once the modifiers are "
            "active is CNS:chemo_resistant. A CNS-accessing arm that chemo-resistance "
            "defeats cannot clear a CNS chemo-resistant residual, at any rate."
        ),
        "what_would_be_needed_instead": (
            "a CNS-accessing arm that chemo-resistance does NOT defeat. In the priced table "
            "those are the tandem CD19/CD20 effector (0.1410/day, antigen-dependent, which "
            "re-expression addresses), the oncolytic virus (0.0255/day) and the mitotic share "
            "of radiation (0.0096/day, on a ceiling)."
        ),
    }


def what_the_modifiers_do_not_buy(arms: tuple[Arm, ...], *, draws: int = 400) -> dict:
    """State plainly that the route is still open, and name what remains."""
    configuration = ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    result = sweep_with_modifiers(arms, configuration, draws=draws, seed=21)
    return {
        "closing_fraction_with_both_modifiers_and_no_new_arm": result["closing_fraction"],
        "verdict": result["verdict"],
        "worst_state": result["worst_state"],
        "still_needs_a_new_arm_at_per_day": REQUIREMENT_WITH_BOTH_MODIFIERS_PER_DAY,
        "as_a_multiple_of_the_bar": REQUIREMENT_WITH_BOTH_MODIFIERS_PER_DAY
        / LYMPHOMA_BAR_PER_DAY,
        "ledger_effect": "none -- L4 stays OPEN; the requirement fell 37%, it was not met",
        "what_is_still_unmeasured": (
            "the antigen re-expression rate in any species here, the epigenetically silenced "
            "share of a canine antigen-negative compartment, and the magnitude of CXCR4 "
            "mobilisation in lymphoma rather than in normal CD34+ progenitors."
        ),
    }


# ---------------------------------------------------------------------------
# Report 081: the two CNS terms, and the end of the parameter line
# ---------------------------------------------------------------------------

#: Seed behind every 2,000-draw figure in reports 080 and 081, kept explicit so the ceilings
#: below are reproducible rather than anecdotal.
CNS_SWEEP_SEED: int = 21


def sweep_with_cns_terms(
    arms: tuple[Arm, ...],
    configuration: ModifierConfiguration,
    *,
    seeding_blockade_fold: float = 1.0,
    baseline_cns_cap: float | None = None,
    draws: int = 2000,
    seed: int = CNS_SWEEP_SEED,
    days: float = 180.0,
) -> dict:
    """Sweep with the modifiers applied AND one or both CNS terms addressed.

    Two distinct CNS quantities live in the flux model and are not interchangeable:

    * ``cns_seeding_per_day`` -- the rate at which the systemic compartment feeds the CNS
      *during* treatment. ``seeding_blockade_fold`` divides it. Mechanistically this is
      VLA-4-dependent transmigration across the blood-brain barrier, which is natalizumab's
      entire mode of action; no canine agent is priced for it, so the fold is a parameter
      manipulation and large values are included to show that **even the limiting case
      fails**, which is stronger than any realistic intervention would support.
    * ``cns_seeding_fraction`` -- the share of the presenting burden **already in the CNS at
      diagnosis**. ``baseline_cns_cap`` caps it. No prophylaxis touches this; only
      cytoreduction does.

    Defaults reproduce :func:`sweep_with_modifiers` exactly (fold 1.0, no cap).
    """
    if seeding_blockade_fold < 1.0:
        raise ValueError("seeding_blockade_fold cannot increase seeding; pass >= 1.0")
    if baseline_cns_cap is not None and baseline_cns_cap < 0.0:
        raise ValueError("baseline_cns_cap must be non-negative")
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    for _ in range(draws):
        drawn = {
            name: (
                math.exp(rng.uniform(math.log(lo), math.log(hi)))
                if scale == "log"
                else rng.uniform(lo, hi)
            )
            for name, (lo, hi, scale) in FLUX_SWEEP_RANGES.items()
        }
        kwargs = {
            k: v
            for k, v in drawn.items()
            if k not in {"resistant_fraction", "cns_seeding_fraction"}
        }
        kwargs["adherence_off_per_day"] *= configuration.mobilisation_fold
        kwargs["cns_seeding_per_day"] /= seeding_blockade_fold
        baseline = drawn["cns_seeding_fraction"]
        if baseline_cns_cap is not None:
            baseline = min(baseline, baseline_cns_cap)
        rates = FluxRates(
            antigen_reexpression_per_day=configuration.antigen_reexpression_per_day, **kwargs
        )
        result = simulate_with_flux(
            arms,
            rates,
            days=days,
            resistant_fraction=drawn["resistant_fraction"],
            cns_seeding_fraction=baseline,
        )
        closing += int(result.closes)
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
        "seeding_blockade_fold": seeding_blockade_fold,
        "baseline_cns_cap": baseline_cns_cap,
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
    }


#: Closing fraction at 2,000 draws with both modifiers active and ONE of the two CNS terms
#: addressed. Neither alone suffices and each saturates: reducing the baseline CNS burden
#: from 1e-3 to 1e-6 moves the fraction only 0.8475 -> 0.8715 because ongoing seeding refills
#: the compartment, and abolishing ongoing seeding leaves 0.9665 because the compartment is
#: already seeded at presentation.
CNS_TERM_CEILINGS: dict[str, float] = {
    "neither CNS term": 0.8475,
    "baseline burden capped at 1e-6, seeding realistic": 0.8715,
    "seeding abolished, baseline burden up to 1e-3": 0.9665,
    "both CNS terms (2,000 draws)": 1.0000,
}

#: The same cell at 20,000 draws on three independent seeds: 19,997 / 19,995 / 19,997.
#: The 2,000-draw unanimity above is FALSE. This is the sixth resolution catch in this
#: programme, and it ends the parameter line: no combination of swept conditions closes L4.
CNS_CONJUNCTION_AT_RESOLUTION: tuple[int, ...] = (19997, 19995, 19997)
CNS_CONJUNCTION_DRAWS: int = 20000
CNS_CONJUNCTION_WORST_RESIDUAL_CELLS: float = 4.606


def neither_cns_term_suffices_and_nor_do_both() -> dict:
    """The CNS compartment needs a conjunction, and even the conjunction is not unanimous.

    Two distinct CNS quantities appear in this model and they are not interchangeable:
    ``cns_seeding_per_day``, the rate at which the systemic compartment feeds the CNS during
    treatment, and ``cns_seeding_fraction``, the share of the presenting burden already in the
    CNS at diagnosis. Prophylaxis addresses only the first; cytoreduction only the second.

    Each alone saturates. Together they read unanimous at 2,000 draws and are NOT unanimous
    at 20,000 on any of three seeds. The residual that survives sits in
    ``CNS:chemo_resistant+adherent``.
    """
    best = max(CNS_CONJUNCTION_AT_RESOLUTION) / CNS_CONJUNCTION_DRAWS
    return {
        "ceilings_at_two_thousand_draws": dict(CNS_TERM_CEILINGS),
        "baseline_reduction_alone_saturates": (
            CNS_TERM_CEILINGS["baseline burden capped at 1e-6, seeding realistic"] < 0.90
        ),
        "seeding_blockade_alone_saturates": (
            CNS_TERM_CEILINGS["seeding abolished, baseline burden up to 1e-3"] < 1.0
        ),
        "both_read_unanimous_at_two_thousand_draws": (
            CNS_TERM_CEILINGS["both CNS terms (2,000 draws)"] == 1.0
        ),
        "but_at_twenty_thousand_draws": CNS_CONJUNCTION_AT_RESOLUTION,
        "best_closing_fraction_at_resolution": best,
        "verdict_at_resolution": "PARAMETER_SENSITIVE",
        "worst_residual_cells": CNS_CONJUNCTION_WORST_RESIDUAL_CELLS,
        "surviving_state": "CNS:chemo_resistant+adherent",
        "the_sixth_resolution_catch": (
            "2,000 draws read 2,000/2,000 and 20,000 read 19,995-19,997/20,000 on each of "
            "three seeds. A 2,000-draw bound on the failure rate is 3/2,000 = 0.0015 and the "
            "true rate is about 1.5e-4, so 2,000 draws cannot see it."
        ),
        "what_this_ends": (
            "the parameter line. Reports 080 and 081 bought two of report 079's four "
            "necessary properties and addressed both CNS terms, and the program still fails "
            "about 1.5 draws in 10,000. The residual needs an ARM -- CNS-accessing and not "
            "defeated by chemo-resistance, at 0.110/day -- not another favourable parameter."
        ),
        "a_correction": (
            "the baseline CNS burden first read as decisive because it was measured with "
            "ongoing seeding already abolished. Separating the terms shows neither is "
            "decisive alone: the baseline-cap ladder moves only 0.8475 to 0.8715 across three "
            "orders of magnitude when seeding is left realistic."
        ),
        "ledger_effect": "none -- L4 stays OPEN",
    }
