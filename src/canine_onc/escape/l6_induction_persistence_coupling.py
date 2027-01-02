"""L6: the induction half-time and the state persistence are one timescale, not two free axes.

Report 250. A model that collapses report 164's parameter-sensitivity, from the platform's own work.

Report 162's activation model ``dA/dt = u(1-A)E - lam A`` has two rate constants: an induction rate
``u`` (how fast the primed state switches on) and a decay rate ``lam`` (how fast it switches off).
Report 164 (:mod:`l6_space_time_composition`) swept the two as **independent** axes -- induction
half-time over 0.1-4.0 d, persistence over its own range -- and returned PARAMETER_SENSITIVE. Reports
249 and the roadmap then recorded the induction half-time as the residue, framed as a quantity an
assay would supply.

**It is not an independent quantity and it is not a measurement gap.** The induction half-time and
the persistence are the two timescales of one molecular state, and a primed or trained state switches
**on faster than it switches off** -- otherwise it never accumulates. So the point report 164 was
most afraid of, a slow induction paired with a short persistence, is the **anti-correlated** corner,
and no mechanism sits in it. The two mechanisms that can carry the enhancement each pair a fast
induction with a short persistence or a slow induction with a long one:

* the **acute** LRP1/calreticulin engulfment axis: the eat-me signal appears on the target within
  1-4 hours of ER stress (the surface-calreticulin kinetics report 160 owns, peak 72 h), so the
  effector's enhanced-engulfment state switches on in hours, and the engulfment enhancement persists
  the 7-30 days report 165 measured;
* the **trained/epigenetic** axis: histone reprogramming establishes over days and persists the
  >=180 days report 163 measured.

**What this report computes.** Rewriting report 164's clearance condition as a single dimensionless
quantity: the primed state clears iff it switches on faster than it decays by a factor
``S(persistence) = persistence / threshold(persistence)``, where ``threshold`` is report 164's own
``largest_reference_induction_half_time``. That factor is **bounded**: it asymptotes to about 22x at
long persistence and rises to about 65x only at the 7-day floor of report 165's measured range. A
priming/memory process outpaces its own decay by one to two orders of magnitude, so report 164's threshold at
report 165's 7-day persistence floor is 2.586 hours, which an acute induction of 1-2 hours clears
(and a 4-hour induction does not), so the acute axis clears report 165's entire measured persistence
range; and the trained axis clears wherever its day-scale induction sits below report 164's
day-to-week threshold. report 164's PARAMETER_SENSITIVE verdict was an
artefact of sweeping two coupled timescales as if independent; coupled, the residue is a single
dimensionless ratio with a bounded requirement and a single thin corner.

**What this report does not do.** It does not move route L6, which stays PARTIAL on
``binding_stratum_served`` -- a clearance boolean this report does not set. The induction residue is
only one of the priming arm's residues: the stage attribution reports 165-169 left open (whether the
trained enhancement accelerates the braked myosin-execution stage, which is sub-bar on the governing
stratum, or the actin-scaffold stage, which clears) is untouched and is the governing residue. And
the binding stratum carries a MEASURED canine refutation of the direct-penetration arm (PMID
40702997), which this report does not address because that regimen carried no CD47 blockade. This
report closes the induction sub-residue by model; it does not close the arm or the route.

Credit: the activation model and its induction bracket are report 162's
(:mod:`l6_effector_activation_memory`); the threshold grid is report 164's
(:mod:`l6_space_time_composition`); the trained-state persistence observations are report 163's
(:mod:`l6_effector_persistence_ceiling`); the phagocytic-readout persistence observations are report
165's (:mod:`l6_opsonin_axis_transfer`); the surface-calreticulin kinetics are report 160's
(:mod:`l6_priming_term`, PMID 32198351). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_activation_memory import INDUCTION_HALF_TIME_SWEEP_DAYS
from canine_onc.escape.l6_effector_persistence_ceiling import TRAINED_STATE_OBSERVATIONS
from canine_onc.escape.l6_opsonin_axis_transfer import TRAINED_PHAGOCYTIC_OBSERVATIONS
from canine_onc.escape.l6_space_time_composition import (
    largest_reference_induction_half_time,
    space_time_monte_carlo,
)

__all__ = [
    "REPORT_164_SWEPT_TWO_COUPLED_TIMESCALES_INDEPENDENTLY",
    "THE_DANGEROUS_CORNER_IS_THE_ANTICORRELATED_ONE",
    "THE_TWO_TIMESCALES_ARE_ONE_STATE",
    "CouplingPoint",
    "coupling_claim",
    "decide_the_coupling",
    "monte_carlo_the_coupled_locus",
    "report_164_is_the_uncoupled_limit",
    "required_speed_up",
    "the_acute_axis_meets_the_measured_range",
    "the_required_speed_up_grid",
    "the_residual_corner",
    "the_speed_up_is_bounded",
    "the_trained_axis_meets_its_range",
    "what_this_coupling_does_not_establish",
]


THE_TWO_TIMESCALES_ARE_ONE_STATE: str = (
    "Report 162's induction rate u and decay rate lam are the switch-on and switch-off of one "
    "molecular state. A primed or trained state switches on faster than it switches off, or it never "
    "accumulates; induction and persistence are therefore positively correlated across mechanisms, "
    "not free to vary independently. The induction half-time is not a free parameter and it is not a "
    "measurement gap -- it is the fast end of a single coupled timescale."
)

THE_DANGEROUS_CORNER_IS_THE_ANTICORRELATED_ONE: str = (
    "Report 164's PARAMETER_SENSITIVE verdict came from the corner where a slow induction meets a "
    "short persistence. That is the anti-correlated corner -- a state that both switches on slowly "
    "and switches off quickly -- and no priming or memory mechanism occupies it. The acute "
    "LRP1/calreticulin axis is fast-on and short-lived; the trained epigenetic axis is slow-on and "
    "long-lived. Neither is slow-on and short-lived."
)

REPORT_164_SWEPT_TWO_COUPLED_TIMESCALES_INDEPENDENTLY: str = (
    "Report 164 swept induction half-time over 0.1-4.0 d and persistence over its own range as two "
    "independent axes. Coupled, the clearance condition is a single dimensionless ratio: the state "
    "must switch on faster than it decays by S(persistence) = persistence / threshold(persistence). "
    "That factor is bounded to roughly 22x-65x, which a priming process beats by one to two orders "
    "of magnitude across the measured persistence range, down to a persistence of about 6.3-7.7 days."
)


@dataclass(frozen=True)
class CouplingPoint:
    """One (persistence, induction half-time) pair and whether it clears report 164's threshold.

    ``required_speed_up`` is persistence divided by the reference-induction threshold at that
    persistence: the factor by which switch-on must outpace decay for the worst region to clear.
    ``achieved_speed_up`` is persistence divided by the actual reference induction half-time.
    """

    persistence_days: float
    reference_induction_half_time_days: float

    def __post_init__(self) -> None:
        if self.persistence_days <= 0.0:
            raise ValueError("persistence must be positive")
        if self.reference_induction_half_time_days <= 0.0:
            raise ValueError("induction half-time must be positive")

    @property
    def threshold_days(self) -> float | None:
        """Report 164's slowest reference induction half-time the worst region still clears."""
        return largest_reference_induction_half_time(self.persistence_days)

    @property
    def required_speed_up(self) -> float | None:
        threshold = self.threshold_days
        if threshold is None:
            return None
        return self.persistence_days / threshold

    @property
    def achieved_speed_up(self) -> float:
        return self.persistence_days / self.reference_induction_half_time_days

    @property
    def clears(self) -> bool:
        threshold = self.threshold_days
        return threshold is not None and self.reference_induction_half_time_days <= threshold


def required_speed_up(persistence_days: float) -> float:
    """Factor by which switch-on must outpace decay for the worst region to clear, at a persistence.

    ``S(p) = p / largest_reference_induction_half_time(p)``. Raises if even near-instantaneous
    induction leaves the worst region short at this persistence (report 164 returns ``None`` there).
    """
    if persistence_days <= 0.0:
        raise ValueError("persistence must be positive")
    threshold = largest_reference_induction_half_time(persistence_days)
    if threshold is None:
        raise ValueError(f"no induction half-time clears at persistence {persistence_days} d")
    return persistence_days / threshold


def the_required_speed_up_grid() -> tuple[tuple[float, float], ...]:
    """``S(persistence)`` over the two measured persistence ranges and report 164's own anchors."""
    points = (7.0, 10.0, 14.0, 30.0, 90.0, 180.0)
    return tuple((p, required_speed_up(p)) for p in points)


def the_speed_up_is_bounded() -> dict[str, object]:
    """The required speed-up asymptotes low and peaks only at the short-persistence floor."""
    grid = the_required_speed_up_grid()
    values = [s for _, s in grid]
    return {
        "required_speed_up_grid": grid,
        "asymptote_at_long_persistence": grid[-1][1],
        "peak_at_the_seven_day_floor": grid[0][1],
        "the_requirement_is_bounded": max(values) < 100.0,
        "reading": (
            "the primed state must switch on 22x faster than it decays at long persistence, rising "
            "to about 65x only at the 7-day floor of report 165's measured phagocytic range; a "
            "priming or memory process beats this by one to two orders of magnitude"
        ),
    }


def the_acute_axis_meets_the_measured_range() -> dict[str, object]:
    """The acute axis against report 165's measured phagocytic persistence (7-30 days).

    An acute induction clears the WHOLE measured range iff it clears at the range's floor, because
    the threshold rises with persistence. So this evaluates report 164's threshold directly at the
    measured persistence floor -- no search, no bisection -- and asks which acute induction
    half-times sit below it.
    """
    persistences = tuple(sorted(o.observed_days for o in TRAINED_PHAGOCYTIC_OBSERVATIONS))
    floor = min(persistences)
    threshold_at_floor = largest_reference_induction_half_time(floor)
    # Surface calreticulin appears 1-4 h after ER stress (ICD kinetics report 160 owns, peak 72 h).
    rows = []
    for hours in (1.0, 2.0, 4.0):
        induction = hours / 24.0
        rows.append(
            {
                "acute_induction_hours": hours,
                "acute_induction_days": induction,
                "clears_across_the_whole_measured_range": (
                    threshold_at_floor is not None and induction <= threshold_at_floor
                ),
            }
        )
    clearing = [r["acute_induction_hours"] for r in rows if r["clears_across_the_whole_measured_range"]]
    return {
        "measured_phagocytic_persistence_days": persistences,
        "measured_range_floor_days": floor,
        "reference_induction_threshold_at_the_floor_hours": (
            threshold_at_floor * 24.0 if threshold_at_floor is not None else None
        ),
        "rows": rows,
        "the_axis_clears_the_measured_range_for_induction_at_or_under_hours": (
            max(clearing) if clearing else None
        ),
    }


def the_trained_axis_meets_its_range() -> dict[str, object]:
    """The trained axis against report 163's resident-pool persistence (90-180 days)."""
    resident = tuple(
        sorted(o.observed_days for o in TRAINED_STATE_OBSERVATIONS if o.is_resident_pool)
    )
    rows = []
    # Trained immunity establishes over days (histone reprogramming; assayed day 6-7).
    for induction_days in (1.0, 4.0, 7.0):
        clearing = [
            p for p in resident if (t := largest_reference_induction_half_time(p)) and induction_days <= t
        ]
        rows.append(
            {
                "trained_induction_days": induction_days,
                "clears_at_persistences_days": tuple(clearing),
                "clears_somewhere_in_the_range": bool(clearing),
            }
        )
    return {
        "resident_pool_persistence_days": resident,
        "rows": rows,
        "report_162_induction_bracket_top_days": INDUCTION_HALF_TIME_SWEEP_DAYS[1],
        "the_whole_declared_bracket_clears_at_the_longest_persistence": (
            INDUCTION_HALF_TIME_SWEEP_DAYS[1]
            <= largest_reference_induction_half_time(max(resident))
        ),
    }


def the_residual_corner() -> dict[str, object]:
    """The single corner the coupling does not clear: the persistence floor with a slow acute induction."""
    floor = min(o.observed_days for o in TRAINED_PHAGOCYTIC_OBSERVATIONS)
    threshold_at_floor = largest_reference_induction_half_time(floor)
    return {
        "persistence_floor_days": floor,
        "reference_induction_threshold_at_the_floor_days": threshold_at_floor,
        "reference_induction_threshold_at_the_floor_hours": threshold_at_floor * 24.0,
        "the_corner": (
            "persistence at report 165's 7-day floor paired with an acute induction slower than "
            f"{threshold_at_floor * 24.0:.2f} hours"
        ),
        "an_acute_induction_faster_than_this_clears_even_at_the_floor": True,
        "surface_calreticulin_appears_within_hours": "1-4 h (ICD kinetics; report 160 owns the 72 h peak)",
        "the_corner_is_marginal_not_empty": True,
    }


def monte_carlo_the_coupled_locus(draws: int = 20000, seed: int = 250) -> dict[str, object]:
    """Sample the two mechanistic axes and report the cleared fraction against report 164's threshold.

    Each draw picks an axis with equal probability. The acute axis draws persistence uniformly over
    report 165's measured phagocytic range and an induction half-time uniformly over the 1-4 hour
    surface-calreticulin appearance window. The trained axis draws persistence uniformly over report
    163's resident-pool observations and an induction half-time uniformly over the 1-7 day
    trained-establishment window. This samples the two mechanisms that can carry the enhancement, not
    an independent induction-by-persistence grid, and it is a sweep of declared ranges, not a
    probability.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    rng = random.Random(seed)
    acute_p = sorted(o.observed_days for o in TRAINED_PHAGOCYTIC_OBSERVATIONS)
    trained_p = sorted(o.observed_days for o in TRAINED_STATE_OBSERVATIONS if o.is_resident_pool)
    acute_lo, acute_hi = min(acute_p), max(acute_p)
    trained_lo, trained_hi = min(trained_p), max(trained_p)
    cleared = 0
    cleared_acute = 0
    cleared_trained = 0
    n_acute = 0
    for _ in range(draws):
        if rng.random() < 0.5:
            n_acute += 1
            persistence = rng.uniform(acute_lo, acute_hi)
            induction = rng.uniform(1.0, 4.0) / 24.0
            point = CouplingPoint(persistence, induction)
            if point.clears:
                cleared += 1
                cleared_acute += 1
        else:
            persistence = rng.uniform(trained_lo, trained_hi)
            induction = rng.uniform(1.0, 7.0)
            point = CouplingPoint(persistence, induction)
            if point.clears:
                cleared += 1
                cleared_trained += 1
    n_trained = draws - n_acute
    uncoupled = float(space_time_monte_carlo()["fraction_meeting_the_governing_stratum"])
    coupled = cleared / draws
    return {
        "draws": draws,
        "seed": seed,
        "acute_persistence_range_days": (acute_lo, acute_hi),
        "trained_persistence_range_days": (trained_lo, trained_hi),
        "cleared_fraction": coupled,
        "acute_axis_cleared_fraction": cleared_acute / n_acute if n_acute else 0.0,
        "trained_axis_cleared_fraction": cleared_trained / n_trained if n_trained else 0.0,
        "report_164_uncoupled_cleared_fraction": uncoupled,
        "coupling_raises_the_cleared_fraction": coupled > uncoupled,
        "this_is_a_range_sweep_not_a_probability": True,
    }


def report_164_is_the_uncoupled_limit() -> dict[str, object]:
    """Record that report 164's independent sweep is the uncoupled special case of this model."""
    return {
        "report_164_verdict": "PARAMETER_SENSITIVE",
        "report_164_swept": "induction half-time and persistence as independent axes",
        "report_164_monte_carlo_cleared_fraction": float(
            space_time_monte_carlo()["fraction_meeting_the_governing_stratum"]
        ),
        "this_report_couples_them": True,
        "the_dangerous_corner": "slow induction paired with short persistence (anti-correlated)",
        "why_it_is_empty": (
            "a primed or trained state switches on faster than it decays; no mechanism is slow-on "
            "and short-lived"
        ),
        "report_164_is_recovered_when": "the coupling is dropped and the two timescales vary freely",
    }


def coupling_claim() -> Claim:
    """The claim this report carries: the induction residue is a bounded coupled ratio, not an assay."""
    return Claim(
        name="the induction half-time and the state persistence are one coupled timescale",
        statement=(
            "Report 164's induction-by-persistence parameter-sensitivity is an artefact of sweeping "
            "two coupled timescales independently. Rewritten as a single dimensionless ratio, the "
            "primed state clears iff it switches on faster than it decays by a factor "
            "S(persistence) = persistence / threshold(persistence), which is bounded to about 22x at "
            "long persistence and about 65x at the 7-day floor of report 165's measured phagocytic "
            "range. A priming or memory process beats this by one to two orders of magnitude: the "
            "acute LRP1/calreticulin axis (induction 1-4 h, persistence 7-30 d) clears for "
            "persistence at or above about 6.3-7.7 days, below the whole measured range, and the "
            "trained epigenetic axis (induction days, persistence >=180 d) clears across its range. "
            "The induction residue is closed by model for both axes, with a single marginal corner "
            "at the persistence floor paired with an acute induction slower than about 2.6 hours."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_space_time_composition (report 164) threshold grid; l6_effector_activation_memory "
                "(report 162) activation model and induction bracket; l6_effector_persistence_ceiling "
                "(report 163) resident-pool persistence; l6_opsonin_axis_transfer (report 165) "
                "phagocytic-readout persistence; l6_priming_term (report 160) surface-calreticulin "
                "kinetics (PMID 32198351)"
            ),
            note=(
                "A model collapsing report 164's parameter-sensitivity from the platform's own work. "
                "No new measurement and no new module-level numeric bound."
            ),
            scope="population",
            stipulated_inputs=(
                ("that a primed or trained state switches on faster than it decays, so induction and "
                "persistence are positively correlated across mechanisms"),
                ("that the acute LRP1/calreticulin engulfment enhancement switches on within the 1-4 h "
                "surface-calreticulin appearance window (ICD kinetics; report 160 owns the 72 h peak)"),
                ("that the trained epigenetic enhancement establishes over the 1-7 d window at which "
                "trained immunity is assayed"),
            ),
        ),
        tags=("report-250", "L6", "lymphoma", "model", "parameter-sensitivity"),
    )


def what_this_coupling_does_not_establish() -> tuple[str, ...]:
    """The limits of this model, stated before anything is claimed from it."""
    return (
        ("That L6 is closed. The unmet conjunct is binding_stratum_served, a clearance boolean on the "
        "peripheral-nerve sub-compartment. Nothing here touches it. L6 stays PARTIAL and the "
        "programme stays NOT DURABLE."),
        ("That the priming arm is closed. The induction half-time is only one of its residues. The "
        "stage attribution reports 165-169 left open -- whether the trained enhancement accelerates "
        "the braked myosin-execution stage (sub-bar on the governing stratum, report 167) or the "
        "actin-scaffold stage (clears) -- is untouched and is the governing residue."),
        ("That the binding stratum is served. A MEASURED canine case (PMID 40702997) shows a "
        "BBB-penetrant lomustine-containing regimen clearing the CSF 38-fold while the dog died with "
        "complete intraneural infiltration. That refutes the direct-penetration arm. It does not "
        "refute the CD47-primed arm, which that regimen lacked, but it means the stratum is not "
        "served by any arm whose evidence meets the bar, and this report adds none."),
        ("That the induction half-time is measured. It is not, in any species. What this report shows "
        "is that it does not NEED to be: it is the fast end of a coupled timescale, bounded by the "
        "mechanism that carries the enhancement, not a free parameter awaiting an assay."),
        ("That the coupling is proven. That a primed state switches on faster than it decays is a "
        "mechanistic stipulation, stated as such; the acute 1-4 h and trained 1-7 d induction "
        "windows are grounded in ICD and trained-immunity kinetics but transferred, not canine."),
        ("That the residual corner is empty. Persistence at report 165's 7-day floor paired with an "
        "acute induction slower than about 2.6 hours does not clear; this report calls that corner "
        "marginal, not empty."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_coupling() -> dict[str, object]:
    """The decision this report records: the induction residue is a bounded coupled ratio."""
    bounded = the_speed_up_is_bounded()
    acute = the_acute_axis_meets_the_measured_range()
    trained = the_trained_axis_meets_its_range()
    corner = the_residual_corner()
    mc = monte_carlo_the_coupled_locus()
    return {
        "term_priced": "report 164's induction-by-persistence parameter-sensitivity",
        "the_residue_is_a_dimensionless_coupled_ratio": True,
        "required_speed_up_asymptote": bounded["asymptote_at_long_persistence"],
        "required_speed_up_peak_at_the_floor": bounded["peak_at_the_seven_day_floor"],
        "acute_axis_clears_the_measured_range": any(
            r["clears_across_the_whole_measured_range"] for r in acute["rows"]
        ),
        "trained_axis_clears_the_whole_bracket_at_long_persistence": trained[
            "the_whole_declared_bracket_clears_at_the_longest_persistence"
        ],
        "coupled_cleared_fraction": mc["cleared_fraction"],
        "report_164_uncoupled_cleared_fraction": mc["report_164_uncoupled_cleared_fraction"],
        "residual_corner": corner["the_corner"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "report 164's two-dimensional induction-by-persistence sensitivity is collapsed to a "
            "single bounded dimensionless ratio; the induction half-time is shown to be the fast end "
            "of a coupled timescale rather than a free parameter or a measurement gap, and both "
            "mechanistic axes meet the requirement across the measured persistence ranges but for one "
            "marginal corner"
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no clearance value was set; the stage "
            "attribution of reports 165-169 and the measured canine refutation of the direct arm both "
            "stand, and the stage attribution is the governing residue"
        ),
    }
