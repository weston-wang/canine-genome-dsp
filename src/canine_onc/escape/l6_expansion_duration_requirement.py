"""L6: report 206's arm needs sustained expansion for a stated number of days. It never said so.

Report 207. A two-sided correction to report 206, this session's own work.

Report 206 priced an effector that expands in the host and showed the delivered seed enters
inside a logarithm, which dissolves the manufacturing gap that refuses a delivery arm. It
computed times to killing stoichiometry of 33 to 116 days. It never asked whether the effector
**sustains expansion that long**, and that is a requirement, not a detail: the time-to-
stoichiometry calculation assumes continuous exponential expansion throughout. If expansion stops
at day D the effector population plateaus while the targets keep growing at the guarded bar, so
the ratio turns over and falls. A duration requirement is therefore implicit in report 206 and
was left unstated.

**Correction one, against report 206 and in the therapy's favour.**

Report 206 measured the requirement as the time to reach the lowest effector-to-target ratio at
which canine cytotoxicity has been measured. That is one-sidedly conservative: it credits no
killing at all during the expansion itself, when in fact the arm is killing throughout. Replacing
it with this repository's own effector-limited rate law -- kill flux is ``capacity * E``, from
``effector_burden_coupling``, whose capacity sweep is derived from the canine assays and declared
a LOWER bound -- gives a linear ODE with an exact solution::

    dT/dt = g*T - c*E0*exp(rho_e*t)
    T(t)  = exp(g*t) * [T0 - c*E0*(exp((rho_e - g)*t) - 1)/(rho_e - g)]

Solving ``T(t) < 1`` gives a clearance time strictly shorter than the time to stoichiometry at
every corner, because the arm does not wait to start working. So report 206 overstated the
requirement.

**Correction two, against report 206 and against the therapy.**

Report 206 swept the expansion fold over ``effector_burden_coupling``'s mean +/- 2 SD convention.
That convention is a bracket on the **manufactured dose** -- how many cells a 14-day run yields.
Report 206 applied it to the **in-vivo expansion rate** -- how fast an infused product
proliferates in a host. Those are different random variables, and a fold of 1.8 over 14 days
describes a manufacturing run that would not release a dose at all, not a product expanding
slowly in a dog.

**New defect form: a quantity-class transfer** -- a dispersion measured on one quantity applied
as the dispersion on another. It is the fourth in this program's transfer family, after report
193's endpoint-class, report 197's arm-class and report 205's regimen-class errors.

Naming it does not close anything. Removing the span leaves the in-vivo expansion rate with *no*
owned dispersion at all, which is a worse epistemic position than a mis-specified one, and the
same situation report 204's finding 3 described: removing a transfer yields an unmeasured factor
to sweep, not a closure.

**The countervailing evidence, recorded because it cuts against this session's own arm.**

According to PubMed, PMID 42905522 (Lupo et al., J Clin Invest 2026) reports that "CAR NK
therapeutics, while not associated with CRS, have limited in vivo persistence". That is murine
xenograft work on a different platform and it reports no canine number, so it cannot decide a
route. It is carried here as an untriggered ``RefutationTest``-shaped finding with its trigger
condition stated, because it bears directly on the one requirement report 206 left unstated, and
it bears against it.

**What this leaves.**

L6's residue is now a **duration in days**: how long an infused effector product must sustain
expansion in the endoneurium. That is the most directly measurable form the route's residue has
taken in ninety-seven reports -- a single serial measurement on an infused product would own it.
It is not owned here, the sweep over the joint space is not unanimous, and **L6 stays PARTIAL**.

Sources credited: the expansion rate, the seed logarithm and the guarded bar are report 206's via
``l6_in_situ_expansion``; the effector-limited rate law and the serial capacity sweep are
``effector_burden_coupling``'s (PMIDs 41761154, 42526683, 29254507); the compartment burden is
``l6_intrathecal_arm``'s; the persistence finding is PMID 42905522.

Limitations: the capacity sweep is derived and not measured, and is a lower bound, so the
clearance times here are upper bounds on the requirement. The model keeps report 206's pure
exponential expansion with no contraction term -- it prices how long expansion must last without
modelling what ends it. Clearance to below one cell in a modelled compartment is not eradication
in an animal. Nothing here closes L6.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.effector_burden_coupling import (
    CAPACITY_SWEEP_PER_DAY,
    MANUFACTURED_DOSE_MEAN_CELLS,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_in_situ_expansion import (
    MEASURED_CANINE_EXPANSION_FOLD,
    days_to_stoichiometry,
    expansion_rate_per_day,
    guarded_bar_per_day,
)
from canine_onc.escape.l6_intrathecal_arm import CNS_BURDEN_CELLS
from canine_onc.escape.robustness import RobustnessResult, sweep

# --------------------------------------------------------------------------------------
# The two corrections, named
# --------------------------------------------------------------------------------------

QUANTITY_CLASS_TRANSFER = (
    "A dispersion measured on one quantity applied as the dispersion on another. Report 206 "
    "swept the in-vivo expansion RATE over effector_burden_coupling's mean +/- 2 SD bracket, "
    "which is a bracket on the manufactured DOSE. A 1.8-fold 14-day yield describes a "
    "manufacturing run that would not release a dose, not a product expanding slowly in a dog. "
    "Fourth in this program's transfer family, after report 193's endpoint-class, report 197's "
    "arm-class and report 205's regimen-class errors."
)

LIMITED_IN_VIVO_PERSISTENCE = (
    "PMID 42905522 (Lupo et al., J Clin Invest 2026) reports that CAR NK therapeutics, while not "
    "associated with CRS, have limited in vivo persistence. Murine xenograft, a different "
    "platform, and no canine number, so it cannot decide a route. It bears directly against the "
    "duration requirement report 206 left unstated and is recorded for that reason."
)

#: Days clearance is required within, from report 206's governing censored canine horizon.
GOVERNING_HORIZON_DAYS: float = 1218.0


# --------------------------------------------------------------------------------------
# The integrated model
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class DurationRequirement:
    """How long expansion must be sustained, under the effector-limited rate law."""

    __slots__ = ("capacity_per_day", "clearance_days", "delivered_fraction", "stoichiometry_days")

    delivered_fraction: float
    capacity_per_day: float
    clearance_days: float | None
    stoichiometry_days: float | None

    def __post_init__(self) -> None:
        if not 0.0 < self.delivered_fraction <= 1.0:
            raise ValueError("a delivered fraction lies in (0, 1]")
        if self.capacity_per_day <= 0.0:
            raise ValueError("a serial killing capacity is positive")

    @property
    def integrating_the_kill_shortens_the_requirement(self) -> bool:
        """Report 206 credited no killing during expansion; doing so can only help."""
        if self.clearance_days is None or self.stoichiometry_days is None:
            return False
        return self.clearance_days < self.stoichiometry_days

    @property
    def inside_the_governing_horizon(self) -> bool:
        return self.clearance_days is not None and self.clearance_days < GOVERNING_HORIZON_DAYS


def clearance_day_under_expansion(
    delivered_fraction: float,
    capacity_per_day: float,
    *,
    fold: float = MEASURED_CANINE_EXPANSION_FOLD[0],
    burden_cells: float = CNS_BURDEN_CELLS,
    dose_cells: float = MANUFACTURED_DOSE_MEAN_CELLS,
    max_days: float = GOVERNING_HORIZON_DAYS,
) -> float | None:
    """First whole day on which the exact solution puts the compartment below one cell.

    Exact solution of ``dT/dt = g*T - c*E0*exp(rho_e*t)``, which is this repository's own
    effector-limited regime: the kill flux is ``capacity * E`` and does not depend on the burden.
    Returns None if the compartment never clears inside ``max_days``.
    """
    if not 0.0 < delivered_fraction <= 1.0:
        raise ValueError("a delivered fraction lies in (0, 1]")
    if capacity_per_day <= 0.0:
        raise ValueError("a serial killing capacity is positive")
    growth = guarded_bar_per_day()
    rate = expansion_rate_per_day(fold)
    net = rate - growth
    if net <= 0.0:
        return None
    seed = delivered_fraction * dose_cells
    for day in range(1, int(max_days) + 1):
        t = float(day)
        bracket = burden_cells - capacity_per_day * seed * (math.exp(net * t) - 1.0) / net
        if bracket * math.exp(growth * t) < 1.0:
            return t
    return None


def duration_requirement_table() -> tuple[DurationRequirement, ...]:
    """The duration requirement across delivery fractions and both ends of the capacity sweep."""
    rows: list[DurationRequirement] = []
    for fraction in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        for capacity in CAPACITY_SWEEP_PER_DAY:
            rows.append(
                DurationRequirement(
                    delivered_fraction=fraction,
                    capacity_per_day=capacity,
                    clearance_days=clearance_day_under_expansion(fraction, capacity),
                    stoichiometry_days=days_to_stoichiometry(fraction),
                )
            )
    return tuple(rows)


def report_206_was_conservative_about_kill_during_expansion() -> dict[str, object]:
    """Correction one: integrating the kill shortens the requirement at every corner."""
    rows = duration_requirement_table()
    shortened = [r for r in rows if r.integrating_the_kill_shortens_the_requirement]
    finite = [r.clearance_days for r in rows if r.clearance_days is not None]
    return {
        "n_corners": len(rows),
        "n_corners_where_integrating_the_kill_shortens_it": len(shortened),
        "it_shortens_it_everywhere": len(shortened) == len(rows),
        "shortest_requirement_days": min(finite) if finite else None,
        "longest_requirement_days": max(finite) if finite else None,
        "what_report_206_measured": (
            "the time to reach the lowest effector-to-target ratio at which canine cytotoxicity "
            "has been measured, crediting no killing during the expansion itself"
        ),
        "what_this_measures": (
            "the time for the compartment to fall below one cell under the repository's own "
            "effector-limited rate law, which credits the killing that happens throughout"
        ),
        "direction": "report 206 OVERSTATED the requirement",
        "the_capacity_is_a_lower_bound": (
            "effector_burden_coupling derives the serial capacity from the canine assays and "
            "declares it a lower bound, because idle effectors deflate the quotient. So these "
            "clearance times are themselves UPPER bounds on the requirement."
        ),
    }


def report_206_stated_no_duration_requirement() -> dict[str, object]:
    """The gap: continuous expansion was assumed and never stated as a requirement."""
    rows = duration_requirement_table()
    finite = [r.clearance_days for r in rows if r.clearance_days is not None]
    return {
        "what_report_206_assumed": (
            "continuous exponential expansion throughout the time to stoichiometry, which its "
            "own table reports as 33 to 116 days"
        ),
        "why_it_is_a_requirement_and_not_a_detail": (
            "if expansion stops at day D the effector population plateaus while the targets keep "
            "growing at the guarded bar, so the effector-to-target ratio turns over and falls. "
            "Expansion must be sustained for the whole clearance time, not merely begun."
        ),
        "the_requirement_in_days": (min(finite), max(finite)) if finite else None,
        "all_corners_inside_the_governing_horizon": all(r.inside_the_governing_horizon for r in rows),
        "governing_horizon_days": GOVERNING_HORIZON_DAYS,
        "this_is_the_most_measurable_form_the_residue_has_taken": (
            "a single serial measurement of an infused canine product's persistence and "
            "proliferation would own it"
        ),
        "it_is_not_owned_here": True,
    }


def the_span_was_a_quantity_class_transfer() -> dict[str, object]:
    """Correction two: the dispersion report 206 swept belongs to a different quantity."""
    mean, sd = MEASURED_CANINE_EXPANSION_FOLD
    return {
        "what_report_206_swept": "the in-vivo expansion rate",
        "whose_dispersion_it_used": (
            "effector_burden_coupling's mean +/- 2 SD bracket on the manufactured dose"
        ),
        "the_two_are_different_random_variables": True,
        "span_low_end_fold": mean - 2.0 * sd,
        "what_that_low_end_describes": (
            "a 14-day manufacturing run that would not release a dose at all, not a product "
            "expanding slowly in a dog"
        ),
        "defect_form": QUANTITY_CLASS_TRANSFER,
        "naming_it_does_not_close_anything": (
            "removing the span leaves the in-vivo expansion rate with no owned dispersion at "
            "all, which is worse than a mis-specified one. The same situation report 204's "
            "finding 3 described: removing a transfer yields an unmeasured factor to sweep, not "
            "a closure."
        ),
        "report_206s_sweep_is_therefore_not_withdrawn": (
            "it is annotated. A sweep over a mis-specified dispersion is better evidence than no "
            "sweep, provided the mis-specification is recorded, which it now is."
        ),
    }


def the_persistence_refutation() -> dict[str, object]:
    """The countervailing finding, with its trigger stated. It does not decide the route."""
    return {
        "statement": LIMITED_IN_VIVO_PERSISTENCE,
        "pmid": "42905522",
        "species": "mouse xenograft",
        "platform": "CAR NK, a different platform from the arm report 206 priced",
        "reports_a_canine_number": False,
        "triggered": False,
        "what_would_trigger_it": (
            "a canine measurement showing an infused effector product's expansion ceasing before "
            "the clearance time this module computes. That would refute the arm outright, not "
            "merely weaken it."
        ),
        "why_it_is_recorded_anyway": (
            "it bears directly against the one requirement report 206 left unstated, and a "
            "finding that cuts against this session's own arm is recorded for that reason rather "
            "than despite it."
        ),
        "it_cannot_decide_the_route": (
            "direction-only evidence from another species and another platform does not meet the "
            "bar to close or refuse a route"
        ),
    }


# --------------------------------------------------------------------------------------
# The sweep
# --------------------------------------------------------------------------------------


def _duration_closes(capacity: float) -> bool:
    worst_fraction = 1e-6
    day = clearance_day_under_expansion(worst_fraction, capacity)
    return day is not None


def sweep_expansion_duration(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """The serial killing capacity, at the worst delivery fraction in report 206's span.

    Swept over ``effector_burden_coupling``'s own derived capacity bracket. The question is
    whether the compartment clears inside the governing censored canine horizon at the pessimistic
    delivery corner.
    """
    return sweep(
        "serial killing capacity, targets per effector per day",
        CAPACITY_SWEEP_PER_DAY[0],
        CAPACITY_SWEEP_PER_DAY[1],
        _duration_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "report 206's ex-vivo expansion fold applied in vivo, which this report annotates "
                "as a quantity-class transfer and does not repair"
            ),
            (
                "pure exponential expansion with no contraction term: this module prices how long "
                "expansion must last, not what ends it"
            ),
            (
                "a serial killing capacity that effector_burden_coupling derives rather than "
                "measures and declares a lower bound"
            ),
            (
                "the effector-limited regime, in which kill flux is capacity times effector "
                "number and does not depend on the burden"
            ),
        ),
    )


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_expansion_duration_requirement() -> dict[str, object]:
    """What report 207 settles. L6 stays PARTIAL."""
    gap = report_206_stated_no_duration_requirement()
    conservative = report_206_was_conservative_about_kill_during_expansion()
    span = the_span_was_a_quantity_class_transfer()
    refutation = the_persistence_refutation()
    result = sweep_expansion_duration()
    lo, hi = gap["the_requirement_in_days"]  # type: ignore[misc]
    return {
        "correction_one_direction": conservative["direction"],
        "correction_one_shortens_every_corner": conservative[
            "n_corners_where_integrating_the_kill_shortens_it"
        ],
        "correction_two_defect_form": span["defect_form"],
        "correction_two_closes_nothing": bool(span["naming_it_does_not_close_anything"]),
        "correction_two_span_low_end_fold": span["span_low_end_fold"],
        "report_206s_sweep_is_annotated_not_withdrawn": span[
            "report_206s_sweep_is_therefore_not_withdrawn"
        ],
        "the_requirement_in_days": (lo, hi),
        "refutation_triggered": refutation["triggered"],
        "sweep_verdict": result.verdict.name,
        "closed_fraction": result.closed_fraction,
        "route_status": "PARTIAL",
        "status": (
            f"Report 206 priced an effector that expands in the host and never stated the "
            f"requirement that makes its arithmetic work: expansion must be SUSTAINED for the "
            f"whole clearance time, because if it stops the effector plateaus while the targets "
            f"keep growing at the guarded bar. Priced with this repository's own effector-limited "
            f"rate law and derived capacity sweep, that requirement is {lo:.0f} to {hi:.0f} days "
            f"of sustained expansion, every corner inside the governing "
            f"{GOVERNING_HORIZON_DAYS:.0f}-day horizon. Two corrections to report 206 run in "
            f"opposite directions: it overstated the requirement by crediting no killing during "
            f"expansion, and it swept the in-vivo expansion rate over a dispersion belonging to "
            f"the manufactured dose, a quantity-class transfer whose low end describes a "
            f"manufacturing failure rather than slow in-vivo growth. Neither correction closes "
            f"anything, and PMID 42905522's report of limited in-vivo persistence for CAR NK "
            f"products cuts against the arm without being able to decide it. The residue is now a "
            f"duration in days, the most directly measurable form it has taken, and it is not "
            f"owned. The capacity sweep is {result.verdict.name} at "
            f"{result.closed_fraction:.4f}. L6 stays PARTIAL."
        ),
    }


def what_the_duration_requirement_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6. The duration requirement is computed, not owned: no canine "
            "measurement of an infused product's sustained expansion is cited."
        ),
        (
            "It does not repair report 206's sweep span. It annotates it as a quantity-class "
            "transfer and leaves it, because removing it would leave the rate with no owned "
            "dispersion at all."
        ),
        (
            "The serial capacity is derived by effector_burden_coupling rather than measured, and "
            "is declared a lower bound, so the clearance times here are upper bounds on the "
            "requirement rather than estimates of it."
        ),
        (
            "The model keeps report 206's pure exponential expansion with no contraction term. It "
            "prices how long expansion must last; it does not model what ends it."
        ),
        (
            "The effector-limited regime is assumed throughout. effector_burden_coupling's "
            "target-limited regime caps the per-capita rate at low burden and is not applied here."
        ),
        (
            "Falling below one cell in a modelled compartment is not eradication in an animal, and "
            "the compartment burden is the program's partition rather than a measured endoneurial "
            "burden."
        ),
        (
            "PMID 42905522 is murine xenograft work on a different platform reporting no canine "
            "number. It is recorded as direction-only evidence and cannot refuse the route."
        ),
        (
            "Correcting report 206 in the therapy's favour on one axis does not license reading "
            "the result as closer to closure overall; the two corrections run in opposite "
            "directions and neither is decisive."
        ),
    )


def expansion_duration_claim() -> Claim:
    """The claim, graded at what the derivation supports and no higher."""
    decided = decide_expansion_duration_requirement()
    return Claim(
        name="l6_expansion_duration_requirement",
        statement=str(decided["status"]),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "Derived in report 207 from report 206's expansion rate and seed logarithm via "
                "l6_in_situ_expansion, effector_burden_coupling's effector-limited rate law and "
                "derived serial capacity sweep (PMIDs 41761154, 42526683, 29254507), and "
                "l6_intrathecal_arm's compartment burden and growth bar. The countervailing "
                "persistence finding is PMID 42905522 (Lupo et al., J Clin Invest 2026)."
            ),
            note=(
                "Corrects report 206 in both directions: it overstated the requirement by "
                "crediting no killing during expansion, and it swept a dispersion belonging to "
                "another quantity. Neither correction closes the route, and the duration "
                "requirement it states is computed rather than owned."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "report 206's ex-vivo expansion fold applied in vivo, annotated here and not "
                    "repaired"
                ),
                "pure exponential expansion with no contraction term",
                (
                    "a serial killing capacity derived rather than measured, and declared a lower "
                    "bound"
                ),
                "the effector-limited regime throughout, with no target-limited cap",
                "the program's partition of the systemic burden as the compartment burden",
            ),
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "report_207", "self_correction"),
    )


__all__ = [
    "GOVERNING_HORIZON_DAYS",
    "LIMITED_IN_VIVO_PERSISTENCE",
    "QUANTITY_CLASS_TRANSFER",
    "DurationRequirement",
    "clearance_day_under_expansion",
    "decide_expansion_duration_requirement",
    "duration_requirement_table",
    "expansion_duration_claim",
    "report_206_stated_no_duration_requirement",
    "report_206_was_conservative_about_kill_during_expansion",
    "sweep_expansion_duration",
    "the_persistence_refutation",
    "the_span_was_a_quantity_class_transfer",
    "what_the_duration_requirement_does_not_establish",
]
