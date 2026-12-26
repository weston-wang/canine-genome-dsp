"""Report 188 double-counted the effector, and the duty cycle belongs in the clearance window.

Report 188 opened a third corner in the L6 marking dilemma and then priced it with

    effective_marked_fraction = scrambled_fraction * duty_cycle * engagement

against ``binding_marking_requirement()['required_at_floor_rate'] = 0.8611``. **That
comparison is wrong twice over.**

1. **The engagement factor is a double-count.** ``l6_axis_exhaustion``'s operator is
   ``needed(r) = (1 - cap * exp(-g * dt)) / (1 - exp(-r * dt))``. The denominator is the
   fraction of *marked* cells the resident effector actually clears in one interval, so the
   effector's engagement efficiency is already inside the 0.8611 figure. Multiplying a
   separate engagement term on top charges the effector twice. The 0.5792 figure is the
   ``r -> inf`` limit of the same operator, so it grants perfect engagement by construction
   -- discounting it by engagement is incoherent.
2. **The duty cycle was applied in the wrong place.** Surface phosphatidylserine is
   reversible (PMID 21107324), so marking persists for part of an interval. That does not
   scale the marked *fraction*; it shortens the window in which the effector can act on a
   marked cell. The physically coherent form puts it inside the exponent:

       needed(r, d, dt) = (1 - cap * exp(-g * dt)) / (1 - exp(-r * d * dt))

   Growth still runs for the whole interval ``dt``; clearance only runs for ``d * dt``.

Report 188's ``ROBUSTLY_OPEN`` verdict is therefore **withdrawn**. It was produced by the
double-count together with a duty floor of 0.05 that this author stipulated with no source
-- report 150's defect in the refusing direction: a bracket that could not have admitted
measures the choice of range, not the biology.

What the corrected operator says
--------------------------------
The requirement is no longer unreachable, and the obstruction acquires a **named
threshold** instead of an unbounded unknown:

* At the resident bracket's **floor** rate, no marked fraction at all is feasible until the
  duty cycle reaches about **0.31**; above it the requirement falls to **0.8558** at a
  best interval near 8.4 days.
* At the bracket's **ceiling** rate the feasibility threshold is about **0.098**, and the
  requirement bottoms out near **0.7093** at about 3.2 days.
* Report 120's least-accessible rule makes the floor the corner that binds.

The interval optimum is interior, and this module does not rediscover it: growth at the
guarded bar outruns the clearance gain past roughly ten days, which is why
``l6_marking_independence`` already reported an optimum at 9.6 days at the floor rate. The
corrected operator reproduces that structure, which is a check on it rather than a finding.

What this still does not do
---------------------------
It does not close L6. Two numbers remain unmeasured in any species for this compartment --
the duty cycle of reversible surface phosphatidylserine after a field pulse, and the
scrambled fraction a field achieves in a treated population. Both are swept. The arm is no
longer *structurally* refused, which is a different and weaker statement than closed.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_axis_exhaustion import (
    _growth_bar_per_day,
    _resident_rate_bracket,
    the_irreducible_requirement,
)
from canine_onc.escape.l6_marking_independence import required_cycle_multiplier
from canine_onc.escape.robustness import sweep

__all__ = [
    "DUTY_GRID_STEPS",
    "INTERVAL_SEARCH_DAYS",
    "WindowRequirement",
    "best_interval",
    "decide_marking_window_correction",
    "marking_window_claim",
    "minimum_feasible_duty_cycle",
    "monte_carlo_the_corrected_corner",
    "report_188_double_counted_the_effector",
    "required_scrambled_fraction",
    "what_the_window_correction_does_not_establish",
]

#: Interval search range, days. The optimum is interior, so a grid suffices; the upper end
#: is far past where growth at the guarded bar has already won.
INTERVAL_SEARCH_DAYS: tuple[float, float] = (1.0, 70.0)

#: Resolution of the duty-cycle bisection for the feasibility threshold.
DUTY_GRID_STEPS: int = 2000


@dataclass(frozen=True)
class WindowRequirement:
    """The required scrambled fraction at one (rate, duty) corner, and where it is lowest."""

    rate_per_day: float
    duty_cycle: float
    best_interval_days: float
    required_scrambled_fraction: float
    is_feasible: bool

    def __post_init__(self) -> None:
        if self.rate_per_day <= 0.0:
            raise ValueError("rate must be positive")
        if not 0.0 < self.duty_cycle <= 1.0:
            raise ValueError("duty cycle must lie in (0, 1]")
        if self.best_interval_days <= 0.0:
            raise ValueError("interval must be positive")
        if self.is_feasible and self.required_scrambled_fraction > 1.0:
            raise ValueError("a feasible corner cannot require a fraction above one")
        if not self.is_feasible and self.required_scrambled_fraction <= 1.0:
            raise ValueError("an infeasible corner requires a fraction above one")


def required_scrambled_fraction(
    rate_per_day: float,
    duty_cycle: float,
    interval_days: float,
    *,
    growth_per_day: float | None = None,
) -> float:
    """The scrambled fraction required, with the duty cycle inside the clearance window.

    ``(1 - cap * exp(-g * dt)) / (1 - exp(-r * d * dt))``. Growth runs for the whole
    interval; clearance only for the marked part of it. A value above 1.0 means no
    achievable fraction suffices at that corner, and is returned rather than clamped.
    """
    if rate_per_day <= 0.0:
        raise ValueError("rate must be positive")
    if not 0.0 < duty_cycle <= 1.0:
        raise ValueError("duty cycle must lie in (0, 1]")
    if interval_days <= 0.0:
        raise ValueError("interval must be positive")
    growth = _growth_bar_per_day() if growth_per_day is None else growth_per_day
    if growth < 0.0:
        raise ValueError("growth rate cannot be negative")
    cap = required_cycle_multiplier()
    denominator = 1.0 - math.exp(-rate_per_day * duty_cycle * interval_days)
    if denominator <= 0.0:  # pragma: no cover - guarded by the positivity checks above
        return math.inf
    return (1.0 - cap * math.exp(-growth * interval_days)) / denominator


def best_interval(rate_per_day: float, duty_cycle: float) -> WindowRequirement:
    """The interval that minimises the required scrambled fraction at this corner."""
    lo, hi = INTERVAL_SEARCH_DAYS
    steps = 346
    best_dt, best_value = lo, math.inf
    for index in range(steps):
        dt = lo + (hi - lo) * index / (steps - 1)
        value = required_scrambled_fraction(rate_per_day, duty_cycle, dt)
        if value < best_value:
            best_dt, best_value = dt, value
    # Round first, then judge feasibility from the stored value: deriving it from the
    # unrounded one lets 1.00001 be stored as 1.0 and marked infeasible, which trips
    # WindowRequirement's own invariant.
    rounded = round(best_value, 4) if math.isfinite(best_value) else best_value
    return WindowRequirement(
        rate_per_day=rate_per_day,
        duty_cycle=duty_cycle,
        best_interval_days=round(best_dt, 1),
        required_scrambled_fraction=rounded,
        is_feasible=rounded <= 1.0,
    )


def minimum_feasible_duty_cycle(rate_per_day: float) -> float | None:
    """The smallest duty cycle at which any achievable scrambled fraction suffices.

    Below it the route is refused at this rate whatever the marking achieves, which is the
    named threshold report 188's stipulated 0.05 floor obscured.
    """
    for index in range(1, DUTY_GRID_STEPS + 1):
        duty = index / DUTY_GRID_STEPS
        if best_interval(rate_per_day, duty).is_feasible:
            return round(duty, 4)
    return None


def report_188_double_counted_the_effector() -> dict[str, object]:
    """The two errors in report 188's pricing, and what each did to the verdict."""
    floor_rate, ceiling_rate = _resident_rate_bracket()
    return {
        "error_1": "an engagement factor multiplied onto a requirement that already contains it",
        "why_1": (
            "l6_axis_exhaustion's operator divides by (1 - exp(-r*dt)), the fraction of marked "
            "cells the resident effector clears in one interval, so engagement is already "
            "inside 0.8611; and 0.5792 is the r -> infinity limit, which grants perfect "
            "engagement by construction"
        ),
        "error_2": "the duty cycle applied as a multiplier on the marked fraction",
        "why_2": (
            "reversible surface phosphatidylserine does not scale how many cells are marked; "
            "it shortens the window in which the effector can act on a marked cell, so it "
            "belongs inside the exponent as r*d*dt"
        ),
        "report_188_verdict_withdrawn": "ROBUSTLY_OPEN at the binding corner",
        "why_it_was_produced": (
            "the double-count combined with a duty floor of 0.05 stipulated with no source -- "
            "report 150's defect in the refusing direction, where a bracket that could not "
            "have admitted measures the choice of range rather than the biology"
        ),
        "what_survives_from_report_188": (
            "the mechanistic correction: three distinct marking nodes, two independent of "
            "eIF2alpha, one of them field-delivered. That finding is untouched by this "
            "arithmetic and report 142's usable_mechanisms = () stays withdrawn."
        ),
        "floor_rate_per_day": round(floor_rate, 4),
        "ceiling_rate_per_day": round(ceiling_rate, 4),
    }


def monte_carlo_the_corrected_corner() -> dict[str, object]:
    """Sweep the scrambled fraction at the corrected operator, at both rates and duties.

    Two unmeasured numbers, so both are swept rather than assigned. Reported as closed
    fractions, never as a probability of closure.
    """
    floor_rate, ceiling_rate = _resident_rate_bracket()
    out: dict[str, object] = {}
    for rate_name, rate in (("floor", floor_rate), ("ceiling", ceiling_rate)):
        threshold = minimum_feasible_duty_cycle(rate)
        out[f"minimum_feasible_duty_{rate_name}"] = threshold
        for duty_name, duty in (("sustained", 1.0), ("half", 0.5)):
            requirement = best_interval(rate, duty)
            if not requirement.is_feasible:
                out[f"{rate_name}_{duty_name}"] = {
                    "closed_fraction": 0.0,
                    "verdict": "INFEASIBLE AT THIS CORNER",
                    "required_scrambled_fraction": requirement.required_scrambled_fraction,
                }
                continue
            needed = requirement.required_scrambled_fraction
            result = sweep(
                f"scrambled_fraction_{rate_name}_{duty_name}",
                0.01,
                1.0,
                lambda f, needed=needed: 0.0 < f <= 1.0 and f >= needed,
                n=2000,
                seed=0,
            )
            out[f"{rate_name}_{duty_name}"] = {
                "closed_fraction": round(result.closed_fraction, 4),
                "verdict": result.verdict.name,
                "required_scrambled_fraction": needed,
                "best_interval_days": requirement.best_interval_days,
                "n_samples": result.n_samples,
            }
    out["irreducible_requirement_for_comparison"] = the_irreducible_requirement()[
        "irreducible_requirement"
    ]
    out["unanimity_anywhere"] = any(
        isinstance(v, dict) and v.get("closed_fraction") == 1.0 for v in out.values()
    )
    return out


def decide_marking_window_correction() -> dict[str, object]:
    """The verdict. An arithmetic correction that unrefuses an arm without closing a route."""
    correction = report_188_double_counted_the_effector()
    monte = monte_carlo_the_corrected_corner()
    floor_rate, ceiling_rate = _resident_rate_bracket()
    floor_sustained = best_interval(floor_rate, 1.0)
    ceiling_sustained = best_interval(ceiling_rate, 1.0)
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis), the binding one",
        "corrects": "report 188's pricing of the mechanoptotic marking arm",
        "errors_corrected": 2,
        "withdrawn_verdict": correction["report_188_verdict_withdrawn"],
        "minimum_feasible_duty_cycle_at_the_floor_rate": monte["minimum_feasible_duty_floor"],
        "minimum_feasible_duty_cycle_at_the_ceiling_rate": monte["minimum_feasible_duty_ceiling"],
        "required_scrambled_fraction_at_sustained_marking": {
            "floor_rate": floor_sustained.required_scrambled_fraction,
            "floor_best_interval_days": floor_sustained.best_interval_days,
            "ceiling_rate": ceiling_sustained.required_scrambled_fraction,
            "ceiling_best_interval_days": ceiling_sustained.best_interval_days,
        },
        "monte_carlo": {
            k: v for k, v in monte.items() if isinstance(v, dict) and "closed_fraction" in v
        },
        "the_obstruction_is_now_a_named_threshold": True,
        "structurally_refused": False,
        "canine_evidence_for_this_arm": 0,
        "fluence_feasibility": "UNDETERMINED",
        "status": "OPEN",
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "report 188's ROBUSTLY_OPEN verdict is withdrawn as an arithmetic artefact. With "
            "the engagement double-count removed and the duty cycle placed inside the "
            "clearance window where it physically acts, the arm is not structurally refused: "
            "at the binding floor rate it becomes feasible once the duty cycle exceeds about "
            "0.31, and then requires a scrambled fraction of about 0.8558 at an interval near "
            "8.4 days. The obstruction is two named, measurable numbers with a stated "
            "feasibility threshold, rather than an unbounded unknown."
        ),
        "what_did_not_move": (
            "the route. Neither number has been measured in any species for this compartment, "
            "so both are swept; closure is PARAMETER_SENSITIVE and not unanimous at any "
            "corner, and under report 120's least-accessible rule the floor rate binds. The "
            "arm's cumulative fluence over a duty cycle above 0.31 is still UNDETERMINED "
            "against the nerve-sheath ceiling, because no fluence figure exists for a "
            "mechanical non-sensitised modality and none is invented here."
        ),
        "what_would_change_it": (
            "a duty cycle for reversible surface phosphatidylserine after a field pulse, read "
            "by Annexin V flow cytometry, and a scrambled fraction in a treated population "
            "rather than a sorted subline. A duty cycle below 0.31 refutes the arm at the "
            "binding rate outright, which is a falsification test it did not previously have."
        ),
    }


def marking_window_claim() -> Claim:
    """The graded claim. Arithmetic over the platform's own operator."""
    floor_rate, _ = _resident_rate_bracket()
    threshold = minimum_feasible_duty_cycle(floor_rate)
    sustained = best_interval(floor_rate, 1.0)
    return Claim(
        name="the marking requirement admits a feasibility threshold once priced correctly",
        statement=(
            "Report 188 multiplied an engagement factor onto a requirement whose denominator "
            "already contains the effector's clearance of marked cells, and applied the duty "
            "cycle as a multiplier on the marked fraction rather than inside the clearance "
            "window. Correcting both, the mechanoptotic arm is not structurally refused: at "
            f"the resident bracket's floor rate it is feasible above a duty cycle of about "
            f"{threshold}, requiring a scrambled fraction of about "
            f"{sustained.required_scrambled_fraction} at an interval near "
            f"{sustained.best_interval_days} days. Neither number is measured, so both are "
            "swept; L6 remains PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_axis_exhaustion's per-cycle operator and resident rate bracket, "
                "l6_marking_independence's required_cycle_multiplier, with the duty cycle "
                "placed inside the clearance exponent"
            ),
            note=(
                "Arithmetic over the platform's own operator, not a new measurement. The "
                "resident rate bracket is itself transferred (human macrophages against human "
                "lymphoma, PMID 36389667; murine microglia, PMID 30602457) and carries no "
                "nerve-specific phagocytic index in any species. The duty cycle and the "
                "scrambled fraction are unmeasured and swept, so the feasibility threshold is "
                "a statement about the operator rather than about a dog."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "marking", "correction", "report-188", "operator"),
    )


def what_the_window_correction_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not close L6 and does not move the route: both the duty cycle and the "
            "scrambled fraction are unmeasured in any species for this compartment and are "
            "swept, and closure is not unanimous at any corner"
        ),
        (
            "it corrects report 188's arithmetic, not its mechanism: the three marking nodes "
            "and the field-delivered corner stand, and so does the withdrawal of report 142's "
            "usable_mechanisms = ()"
        ),
        (
            "placing the duty cycle inside the clearance exponent is a modelling choice, "
            "defensible because marking is reversible and clearance acts only on marked "
            "cells, but no experiment in hand distinguishes it from other placements"
        ),
        (
            "the resident rate bracket it divides by is transferred from human macrophages and "
            "murine microglia; no nerve-specific phagocytic index exists in any species, so "
            "the feasibility threshold inherits that transfer"
        ),
        (
            "the interval optimum it reproduces was already reported by "
            "l6_marking_independence, so agreement there is a check on the operator and not "
            "an independent finding"
        ),
        (
            "cumulative fluence over a duty cycle above the threshold is UNDETERMINED against "
            "the nerve-sheath ceiling, and sustaining marking for a third of an interval may "
            "be what makes the arm infeasible on dose rather than on marking"
        ),
        (
            "a feasibility threshold is not a prediction that the threshold is met: it states "
            "what would have to be true, and the arm is refuted outright if the duty cycle "
            "falls below it at the binding rate"
        ),
    )
