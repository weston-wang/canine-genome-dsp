"""The marking requirement is set at a seeding share of 1.0, which the platform elsewhere excludes.

Every marking report from 134 to 190 has been priced against a requirement computed by
``required_cycle_multiplier()`` with no argument, which defaults to ``LETHAL_BURDEN_SWEEP[1]``
-- the top of the **whole-animal** presenting burden, 2.5e9 cells. ``l6_axis_exhaustion``'s
``SANCTUARY_BURDEN_SWEEP`` likewise runs ``(1.0, 2.5e9)``, so its top assumes **every cell in
the animal sits inside the sanctuary**. That is a seeding share of 1.0.

The platform declares the seeding share separately, and far lower.
``reversible_antigen_loss.FLUX_SWEEP_RANGES["cns_seeding_fraction"]`` is ``(1e-6, 1e-3)`` on a
log scale: the share of the presenting burden already in the sanctuary compartment.
``l6_finite_course_eradication.cns_burden_at_presentation`` consumes exactly that range. So two
parts of the same package hold incompatible beliefs about how much disease is in the
compartment, and the one that sets the governing requirement is the one with no seeding model.
The gap is **three orders of magnitude at the pessimistic end and six at the other**.

This is not the burden axis ``l6_axis_exhaustion`` already dismissed
--------------------------------------------------------------------
``THE_BURDEN_AXIS_IS_CIRCULAR`` is correct on its own terms, and it is not what this module
disputes. Its argument is about **debulking achieved by treatment**: reaching a marked fraction
of 0.60 would need a 6.29-log debulk *inside* the sanctuary, performed by the very arms the
route has refused, so an axis that requires the answer as its input is not a lever.

The burden *at presentation* is a different quantity. It is natural history, not a treatment
lever; it requires no arm and no answer as input; and the platform already declares its range.
Dismissing a treatment lever as circular says nothing about the initial condition, and the
initial condition is what the cap is computed from.

What changes when the scope is corrected
----------------------------------------
Using the **top** of the declared range -- 1e-3, the most pessimistic share the platform admits
-- the compartment burden is 2.5e6 cells and the cap rises from 0.4208 to 0.5547:

* the binding floor-rate requirement falls from **0.8558 to 0.7819** (best interval 8.4 -> 6.8 d);
* the ceiling-rate requirement falls from 0.7093 to 0.6004;
* the **irreducible** requirement ``1 - cap``, which grants a perfect effector and complete
  growth arrest at once, falls from **0.5792 to 0.4453**.

That last one matters most. Report 137 showed the published ecto-calreticulin statistic cannot
resolve a marked fraction above 0.5, and ``l6_axis_exhaustion`` returned **UNDECIDABLE ON THE
AVAILABLE STATISTIC** precisely because 0.5792 sits inside that censored region. At every share
in the platform's declared range the irreducible requirement sits **below** the censoring point.
The undecidability was an artefact of the seeding share, not a property of the statistic.

What does not change
--------------------
**The arm stays refuted and the route stays PARTIAL.** Across the whole declared range the
binding floor-rate requirement runs 0.6603 to 0.7819, and report 190's measured maximum of 0.52
-- reachable only with a RhoA transfection that has no route to a nerve trunk -- clears none of
it. The deliverable maximum of 0.24 is not close at any share. Report 190's refutation survives
the correction with a reduced margin, which is the honest outcome: a correction that moved the
requirement in the arm's favour and still did not rescue it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_axis_exhaustion import SANCTUARY_BURDEN_SWEEP
from canine_onc.escape.l6_marking_identifiability import CENSORING_POINT
from canine_onc.escape.l6_marking_independence import (
    _growth_bar_per_day,
    _resident_rate_bracket,
    required_cycle_multiplier,
)
from canine_onc.escape.l6_measured_marking_fraction import measured_marking_fractions
from canine_onc.escape.reversible_antigen_loss import FLUX_SWEEP_RANGES
from canine_onc.escape.robustness import sweep

__all__ = [
    "INTERVAL_GRID_DAYS",
    "ScopedRequirement",
    "compartment_burden",
    "decide_sanctuary_burden_scope",
    "declared_seeding_range",
    "implied_seeding_share",
    "monte_carlo_the_requirement_over_seeding",
    "requirement_at_share",
    "sanctuary_burden_scope_claim",
    "the_circularity_argument_does_not_cover_presentation",
    "the_irreducible_requirement_leaves_the_censored_region",
    "the_sweep_top_assumes_the_whole_animal",
    "what_the_scope_correction_does_not_establish",
]


#: Interval grid for the requirement minimisation, matching l6_marking_window_correction.
INTERVAL_GRID_DAYS: tuple[float, float] = (1.0, 70.0)


@dataclass(frozen=True)
class ScopedRequirement:
    """The marking requirement at one seeding share and one resident effector rate."""

    seeding_share: float
    compartment_burden_cells: float
    cap: float
    rate_per_day: float
    required_marked_fraction: float
    best_interval_days: float

    def __post_init__(self) -> None:
        if not 0.0 < self.seeding_share <= 1.0:
            raise ValueError("a seeding share must lie in (0, 1]")
        if self.compartment_burden_cells <= 1.0:
            raise ValueError("a compartment burden must exceed one cell")
        if not 0.0 < self.cap < 1.0:
            raise ValueError("the per-cycle cap must lie strictly in (0, 1)")
        if self.rate_per_day <= 0.0:
            raise ValueError("an effector rate must be positive")

    @property
    def is_decidable_on_the_statistic(self) -> bool:
        """A requirement at or below report 137's censoring point can be read off the statistic."""
        return self.required_marked_fraction <= CENSORING_POINT


def declared_seeding_range() -> tuple[float, float]:
    """The share of the presenting burden already in the sanctuary, as the platform declares it."""
    low, high, _scale = FLUX_SWEEP_RANGES["cns_seeding_fraction"]
    return (low, high)


def implied_seeding_share() -> dict[str, object]:
    """The seeding share the governing requirement is actually computed at."""
    low, high = declared_seeding_range()
    return {
        "share_the_requirement_uses": 1.0,
        "where_it_comes_from": (
            "required_cycle_multiplier() defaults to LETHAL_BURDEN_SWEEP[1], the top of the "
            "whole-animal presenting burden, so the compartment is charged the whole animal"
        ),
        "declared_range": (low, high),
        "declared_range_owner": 'reversible_antigen_loss.FLUX_SWEEP_RANGES["cns_seeding_fraction"]',
        "also_consumed_by": "l6_finite_course_eradication.cns_burden_at_presentation",
        "fold_above_the_pessimistic_end_of_the_declared_range": round(1.0 / high, 1),
        "fold_above_the_optimistic_end_of_the_declared_range": round(1.0 / low, 1),
        "orders_of_magnitude_pessimistic_end": round(math.log10(1.0 / high), 1),
        "orders_of_magnitude_optimistic_end": round(math.log10(1.0 / low), 1),
        "the_two_beliefs_are_incompatible": True,
    }


def the_sweep_top_assumes_the_whole_animal() -> dict[str, object]:
    """``SANCTUARY_BURDEN_SWEEP``'s top is the whole-animal burden, not a compartment's."""
    sweep_low, sweep_high = SANCTUARY_BURDEN_SWEEP
    _whole_low, whole_high = LETHAL_BURDEN_SWEEP
    return {
        "sanctuary_burden_sweep": (sweep_low, sweep_high),
        "whole_animal_lethal_burden_top": whole_high,
        "the_sweep_top_equals_the_whole_animal_top": sweep_high == whole_high,
        "what_that_means": (
            "the top of the sanctuary sweep is the state in which every cell in the animal is "
            "inside the sanctuary, which is the negation of a sanctuary problem"
        ),
        "the_sweep_itself_covers_the_compartment_range": bool(
            sweep_low <= LETHAL_BURDEN_SWEEP[1] * declared_seeding_range()[0]
        ),
        "the_defect_is_the_reported_default_not_the_sweep": (
            "the sweep spans a single cell to the whole animal, so the compartment range is "
            "inside it; what is mis-scoped is the load-bearing default that every marking "
            "report quotes, which is taken at the top"
        ),
    }


def the_circularity_argument_does_not_cover_presentation() -> dict[str, object]:
    """``l6_axis_exhaustion`` dismissed a treatment lever, not an initial condition."""
    return {
        "what_was_dismissed": "debulking the sanctuary by treatment, as a lever on the requirement",
        "why_that_dismissal_is_right": (
            "reaching a marked fraction of 0.60 needs a 6.29 log debulk inside the sanctuary, "
            "performed by the arms this route has already refused, so the axis requires the "
            "answer as its input"
        ),
        "what_is_different_here": (
            "the burden at presentation is natural history, not a treatment lever: it needs no "
            "arm, takes no answer as input, and the platform already declares its range"
        ),
        "so_the_dismissal_does_not_transfer": True,
        "the_cap_is_computed_from_the_initial_condition": True,
        "neither_module_is_withdrawn": (
            "THE_BURDEN_AXIS_IS_CIRCULAR stands as written; this narrows its scope rather than "
            "contradicting it"
        ),
    }


def compartment_burden(seeding_share: float) -> float:
    """Cells inside the sanctuary at presentation, at a given share of the presenting burden."""
    if not 0.0 < seeding_share <= 1.0:
        raise ValueError("a seeding share must lie in (0, 1]")
    return LETHAL_BURDEN_SWEEP[1] * seeding_share


def requirement_at_share(seeding_share: float, rate_per_day: float) -> ScopedRequirement:
    """Minimise the marking requirement over the interval, at one share and one effector rate.

    The operator is ``l6_axis_exhaustion``'s, unchanged:
    ``needed(r, dt) = (1 - cap * exp(-g * dt)) / (1 - exp(-r * dt))``. Only ``cap``'s burden
    argument is rescoped from the whole animal to the compartment.
    """
    if rate_per_day <= 0.0:
        raise ValueError("an effector rate must be positive")
    burden = compartment_burden(seeding_share)
    cap = required_cycle_multiplier(burden)
    growth = _growth_bar_per_day()
    low, high = INTERVAL_GRID_DAYS
    best_value = math.inf
    best_interval = low
    # The same grid l6_marking_window_correction.best_interval uses, so the whole-animal
    # corner reproduces its 0.8558 exactly rather than to within a grid step.
    steps = 346
    for index in range(steps):
        interval = low + (high - low) * index / (steps - 1)
        denominator = 1.0 - math.exp(-rate_per_day * interval)
        if denominator <= 0.0:
            continue
        value = (1.0 - cap * math.exp(-growth * interval)) / denominator
        if value < best_value:
            best_value = value
            best_interval = interval
    return ScopedRequirement(
        seeding_share=seeding_share,
        compartment_burden_cells=burden,
        cap=round(cap, 6),
        rate_per_day=rate_per_day,
        required_marked_fraction=round(best_value, 4),
        best_interval_days=round(best_interval, 1),
    )


def the_irreducible_requirement_leaves_the_censored_region() -> dict[str, object]:
    """The sharp consequence: report 177's UNDECIDABLE was an artefact of the seeding share."""
    low, high = declared_seeding_range()
    whole_cap = required_cycle_multiplier()
    irreducible_whole = 1.0 - whole_cap
    by_share = {
        f"share_{share:g}": round(1.0 - required_cycle_multiplier(compartment_burden(share)), 4)
        for share in (high, low)
    }
    return {
        "censoring_point": CENSORING_POINT,
        "irreducible_at_a_seeding_share_of_one": round(irreducible_whole, 4),
        "inside_the_censored_region_at_a_share_of_one": irreducible_whole > CENSORING_POINT,
        "irreducible_across_the_declared_range": by_share,
        "below_the_censoring_point_throughout_the_declared_range": all(
            value < CENSORING_POINT for value in by_share.values()
        ),
        "the_verdict_this_overturns": "UNDECIDABLE ON THE AVAILABLE STATISTIC",
        "whose_verdict": "l6_axis_exhaustion.decide_axis_exhaustion",
        "why_it_was_reached": (
            "0.5792 sits inside report 137's censored region of 0.5 to 0.99, so the operator's "
            "irreducible requirement could not be read off the ecto-calreticulin statistic"
        ),
        "what_is_true_instead": (
            "the undecidability was a property of the seeding share, not of the statistic; "
            "rescoped to the compartment the irreducible requirement is decidable"
        ),
        "this_is_not_a_closure": (
            "the irreducible requirement grants a perfect effector and complete growth arrest "
            "at once, and no arm supplies either; it is a limit, not an achievable state"
        ),
    }


def monte_carlo_the_requirement_over_seeding() -> dict[str, object]:
    """Sweep the seeding share across the platform's own declared range, log-uniform."""
    low, high = declared_seeding_range()
    floor_rate, ceiling_rate = _resident_rate_bracket()
    measured = measured_marking_fractions()
    best_any = max(m.marked_fraction for m in measured)
    best_deliverable = max(m.marked_fraction for m in measured if m.is_deliverable_in_situ)
    corners: dict[str, object] = {}
    for rate_name, rate in (("floor_rate", floor_rate), ("ceiling_rate", ceiling_rate)):
        for fraction_name, achieved in (
            ("measured_maximum", best_any),
            ("deliverable_maximum", best_deliverable),
        ):
            result = sweep(
                "cns_seeding_fraction",
                low,
                high,
                lambda share, _r=rate, _a=achieved: (
                    _a >= requirement_at_share(share, _r).required_marked_fraction
                ),
            )
            corners[f"{rate_name}__{fraction_name}"] = {
                "achieved_fraction": achieved,
                "closed_fraction": round(result.closed_fraction, 4),
                "verdict": result.verdict.name,
                "n_samples": result.n_samples,
            }
    return {
        "declared_range_swept": (low, high),
        "scale": "log-uniform, endpoints included",
        **corners,
        "unanimous_corners": tuple(
            name
            for name, corner in corners.items()
            if corner["closed_fraction"] in (0.0, 1.0)  # type: ignore[index]
        ),
        "unanimous_in_the_closing_direction": any(
            corner["closed_fraction"] == 1.0  # type: ignore[index]
            for corner in corners.values()
        ),
        "unanimous_in_the_refusing_direction": any(
            corner["closed_fraction"] == 0.0  # type: ignore[index]
            for corner in corners.values()
        ),
        "the_binding_corner": "floor_rate__deliverable_maximum",
        "why": (
            "report 120's least-accessible rule makes the floor rate bind, and report 190's "
            "0.52 corner needs a transfection with no route to a nerve trunk"
        ),
    }


def decide_sanctuary_burden_scope() -> dict[str, object]:
    """Decide the scope correction. The route does not move."""
    low, high = declared_seeding_range()
    floor_rate, ceiling_rate = _resident_rate_bracket()
    pessimistic_floor = requirement_at_share(high, floor_rate)
    pessimistic_ceiling = requirement_at_share(high, ceiling_rate)
    optimistic_floor = requirement_at_share(low, floor_rate)
    measured = measured_marking_fractions()
    best_any = max(m.marked_fraction for m in measured)
    best_deliverable = max(m.marked_fraction for m in measured if m.is_deliverable_in_situ)
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis), the binding one",
        "corrects": "the scope of the burden every marking report from 134 to 190 was priced at",
        "the_requirement_was_computed_at_a_seeding_share_of": 1.0,
        "the_platform_declares_the_share_as": (low, high),
        "orders_of_magnitude_of_overstatement": (
            round(math.log10(1.0 / high), 1),
            round(math.log10(1.0 / low), 1),
        ),
        # Computed, never typed: the detector in defect_class_audit flagged these as unowned
        # literals when they were hardcoded, and they are exactly what requirement_at_share
        # returns at a seeding share of 1.0.
        "requirement_before": {
            "floor_rate": requirement_at_share(1.0, floor_rate).required_marked_fraction,
            "ceiling_rate": requirement_at_share(1.0, ceiling_rate).required_marked_fraction,
        },
        "requirement_after_at_the_pessimistic_share": {
            "floor_rate": pessimistic_floor.required_marked_fraction,
            "floor_best_interval_days": pessimistic_floor.best_interval_days,
            "ceiling_rate": pessimistic_ceiling.required_marked_fraction,
            "ceiling_best_interval_days": pessimistic_ceiling.best_interval_days,
        },
        "requirement_at_the_optimistic_share_floor_rate": (
            optimistic_floor.required_marked_fraction
        ),
        "requirement_range_at_the_binding_rate": (
            optimistic_floor.required_marked_fraction,
            pessimistic_floor.required_marked_fraction,
        ),
        "measured_maximum": best_any,
        "deliverable_maximum": best_deliverable,
        "measured_maximum_clears_the_binding_requirement_anywhere_in_range": bool(
            best_any >= optimistic_floor.required_marked_fraction
        ),
        "deliverable_maximum_clears_it_anywhere_in_range": bool(
            best_deliverable >= optimistic_floor.required_marked_fraction
        ),
        "irreducible_requirement_is_now_decidable": (
            the_irreducible_requirement_leaves_the_censored_region()[
                "below_the_censoring_point_throughout_the_declared_range"
            ]
        ),
        "arm_status": "REFUTED ON MEASURED DATA",
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the governing requirement, and one standing verdict. The requirement every marking "
            "report since 134 quoted was computed at a seeding share of 1.0, three to six orders "
            "of magnitude above the range the platform declares for that share elsewhere in the "
            "same package. Rescoped to the compartment it falls from 0.8558 to 0.7819 at the "
            "pessimistic end of the declared range and 0.6603 at the other. Separately, the "
            "irreducible requirement falls from 0.5792 to 0.4453 or below, leaving report 137's "
            "censored region, so l6_axis_exhaustion's UNDECIDABLE ON THE AVAILABLE STATISTIC was "
            "an artefact of the seeding share rather than a property of the statistic."
        ),
        "what_did_not_move": (
            "the arm and the route. Across the whole declared range the binding floor-rate "
            "requirement runs 0.6603 to 0.7819, and report 190's measured maximum of 0.52 -- "
            "reachable only with a transfection that has no route to a nerve trunk -- clears "
            "none of it; the deliverable maximum of 0.24 is not close at any share. A "
            "correction that moved the requirement in the arm's favour and still did not rescue "
            "it is the honest outcome."
        ),
        "what_would_change_it": (
            "a canine measurement of the share of presenting burden resident in peripheral nerve "
            "at diagnosis, which would replace the declared range with a measured one, and a "
            "marked fraction above 0.6603 from an agent deliverable to the endoneurium. Neither "
            "exists in the retrieved evidence."
        ),
    }


def what_the_scope_correction_does_not_establish() -> tuple[str, ...]:
    """The limits. Rescoping a requirement is not evidence about the compartment."""
    return (
        (
            "No canine measurement of peripheral-nerve seeding share exists. The declared range "
            "is the platform's CNS seeding range, reused here for a nerve compartment because "
            "the platform holds no nerve-specific one; that reuse is itself a transfer."
        ),
        (
            "The correction assumes the marking course must eradicate only the compartment's own "
            "burden. If disease re-seeds the compartment from systemic sites during the course, "
            "the effective burden is higher and the requirement moves back up."
        ),
        (
            "No backbone reduction is credited before marking starts, which is the pessimistic "
            "choice; crediting it would lower the requirement further and is not done here."
        ),
        (
            "The 0.5 censoring point is report 137's, derived from a published ecto-calreticulin "
            "statistic in another species. Falling below it makes the requirement readable on "
            "that statistic, not measured."
        ),
        (
            "Nothing here supplies a marking agent. The requirement moved; no arm moved with it, "
            "and report 190's refutation of the one priced arm stands."
        ),
        (
            "l6_axis_exhaustion and l6_marking_independence still report the uncorrected 0.8611 "
            "and 0.8558. They are left as written and inventoried here rather than rewritten, "
            "so the record of what was priced at which scope stays legible."
        ),
        (
            "The route does not move: route_moved False, route_status PARTIAL, programme "
            "verdict NOT DURABLE."
        ),
    )


def sanctuary_burden_scope_claim() -> Claim:
    """The graded claim. Load-bearing: it rescopes the number every marking report quotes."""
    decision = decide_sanctuary_burden_scope()
    low, high = decision["requirement_range_at_the_binding_rate"]  # type: ignore[misc]
    return Claim(
        name="l6_marking_requirement_was_scoped_to_the_whole_animal",
        statement=(
            "The marking requirement governing reports 134 to 190 is computed at a seeding "
            "share of 1.0, three to six orders of magnitude above the range the platform "
            "declares for that share. Rescoped to the compartment the binding requirement runs "
            f"{low} to {high} rather than 0.8558, and the irreducible requirement falls below "
            "report 137's censoring point, overturning an UNDECIDABLE verdict. The arm stays "
            "refuted: no measured marked fraction clears the rescoped requirement at any share."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "reversible_antigen_loss.FLUX_SWEEP_RANGES; l6_axis_exhaustion; "
                "l6_marking_independence; PMID 34589605"
            ),
            note=(
                "Derived by rescoping an existing operator's burden argument from the "
                "whole-animal presenting burden to the compartment share the platform declares. "
                "No new biological input."
            ),
            transfer_direction="",
            scope="stratum",
            scope_fraction=1e-3,
            scope_basis=(
                "the pessimistic end of the platform's declared cns_seeding_fraction range, the "
                "largest share of presenting burden it admits as resident in the sanctuary"
            ),
            stipulated_inputs=(),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "peripheral_nerve", "scope_correction", "report_191"),
    )
