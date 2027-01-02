"""L6: composing report 159's minimum over space with reports 162-163's average over time.

Report 164. Does the combination report 162 item 7 and report 163 both deferred, and corrects one
statement report 163 made along the way.

Report 162 closed with a caution: "time-averaging does not commute with taking a minimum over space,
and this report does not combine the two." Report 163 repeated it and went further, listing report
159's regional minimum as the **first and governing** remaining objection to the priming arm. That
listing was wrong, and this report withdraws it.

The correction
--------------
Report 157's surviving corner takes every measured bracket at its simultaneous pessimistic end, and
one of those brackets is the polyamine-IgG permeability multiplier. The corner's multiplier is
therefore already the **low** end, 111x -- which is exactly the multiplier report 159 identified as
the worst region. The spatial minimum is not an objection still standing outside the priming chain;
it is the chain's base case, and has been since report 157, two reports before report 159 named it.
``the_corner_already_sits_at_the_minimum_region`` checks this against the brackets rather than
asserting it, and ``corner_pessimism_audit`` generalises the check so the mistake is mechanical to
catch next time.

What report 159 added, which stands, is the *reason* the corner's choice is forced: residual burden
``sum_i N_i exp(-(phi_i k - g) t)`` is dominated by ``min_i phi_i``, so a mean over regions is not
merely optimistic but structurally wrong. Report 159 justified a convention report 157 had already
adopted.

The coupling that is real
-------------------------
Something does couple space to time, and it is not a non-commuting average -- it is a correlation.
The drug reaches the compartment through the same barrier for both purposes. The permeability that
sets the delivered concentration sets the direct kill **and** the rate at which that drug induces the
effector's activated state. A region with a third the delivered concentration does not only kill less
directly; it activates its resident effectors more slowly.

Taking induction rate proportional to delivered concentration, the worst region's induction half-time
is longer than the best region's by the ratio of their penetrations, 0.698 / 0.222 = **3.144x**. The
two penalties multiply in the same direction, so the worst region is doubly worst, and the correct
composition is the time average computed *with that region's own induction*, not a time average
computed anywhere else and applied there.

What the composition costs
--------------------------
Requiring the worst region to meet the governing stratum's mean activation gives a ceiling on the
reference (best-region) induction half-time, as a function of how long the activated state persists:

=============================  ==============================  ==============================
decay half-life                max worst-region induction      max reference induction
=============================  ==============================  ==============================
34.66 d (cellular ceiling)     4.85 d                          1.54 d
54.19 d (180-day observation)  7.68 d                          2.44 d
90 d                           12.83 d                         4.08 d
180 d                          25.73 d                         8.18 d
=============================  ==============================  ==============================

At a one-day reference induction half-time and the cellular-ceiling persistence, the worst region
reaches mean activation 0.6015 against a requirement of 0.4997 -- it clears, with 1.20x headroom,
after the 3.144x slowdown is applied. So **the composition does not refuse the arm**, and report 162
item 7's caution, now that it is discharged rather than deferred, turns out not to have been load-
bearing. What it leaves is a sharper version of report 162 item 3: the induction half-time is still
unmeasured, but it now has a threshold, and the threshold sits in the range an in-vitro pretreatment
timescale would settle.

Why the caution was still worth taking
--------------------------------------
``averaging_the_exposure_manufactures_activation`` prices the error the caution was guarding against.
Computing mean activation at the *mean* multiplier and applying it to the worst region overstates it
by 1.11x at a half-day reference induction half-time, 1.23x at one day and 1.40x at two. The error
grows with slower induction, which is the direction that matters, and it is in the closing direction
every time. The caution was correct about the shape of the mistake; it was wrong only about whether
this chain had made it.

Limitations
-----------
The proportionality between delivered concentration and induction rate is a stipulation. It is the
natural first-order reading of a saturating induction term well below saturation, and it is in the
conservative direction relative to a Hill-type response, which would compress the regional spread --
but nothing here measures it. The reference induction half-time remains unmeasured. The requirement
inherits every stipulation of reports 160, 162 and 163, including the readout mismatch between a
persisting inflammatory phenotype and a phagocytic index. And the regional spread is the
cross-regional permeability bracket of report 159, measured in rat and transferred.

Source credit: report 157 (the surviving corner and its pessimistic construction), report 159 (the
regional minimum and why the minimum governs), report 160 (the priming requirement), report 161 (the
duty cycle), report 162 (the activation model and item 7's caution), report 163 (the persistence
bounds, and the mis-listed objection this report withdraws).
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_activation_memory import mean_activation
from canine_onc.escape.l6_effector_persistence_ceiling import worst_cellular_ceiling_days
from canine_onc.escape.l6_measured_population import measured_phi_bracket
from canine_onc.escape.l6_molecular_penetration import POLYAMINE_IGG_MULTIPLIER_BRACKET
from canine_onc.escape.l6_penetration_threshold import (
    delivered_penetration,
    the_surviving_corner,
)
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    KINETIC_TRANSFER_FLOOR,
    required_primed_fraction,
)
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "INDUCTION_SCALES_WITH_DELIVERED_CONCENTRATION",
    "REFERENCE_INDUCTION_SWEEP_DAYS",
    "REPORT_163_NAMED_AN_OBJECTION_ALREADY_DISCHARGED",
    "THE_TWO_PENALTIES_MULTIPLY_IN_THE_SAME_DIRECTION",
    "BracketUse",
    "RegionalActivation",
    "averaging_the_exposure_manufactures_activation",
    "corner_pessimism_audit",
    "decide_space_time_composition",
    "induction_slowdown_in_the_worst_region",
    "largest_reference_induction_half_time",
    "reference_induction_requirement_grid",
    "regional_activation",
    "regional_induction_half_time",
    "space_time_composition_claim",
    "space_time_monte_carlo",
    "sweep_reference_induction_half_time",
    "the_corner_already_sits_at_the_minimum_region",
    "what_the_composition_does_not_show",
]

REFERENCE_INDUCTION_SWEEP_DAYS: tuple[float, float] = (0.1, 20.0)
"""Bracket for the best-region induction half-time: hours to three weeks."""

INDUCTION_SCALES_WITH_DELIVERED_CONCENTRATION: str = (
    "The barrier that sets the delivered concentration sets both the direct kill and the rate at "
    "which the drug induces the effector's activated state. Taking the induction rate proportional "
    "to delivered concentration -- the first-order reading of a saturating induction term well "
    "below saturation -- the worst region's induction half-time is longer than the best region's by "
    "the ratio of their penetrations. This is a stipulation, not a measurement; a Hill-type response "
    "would compress the spread, so the linear reading is the conservative one."
)

THE_TWO_PENALTIES_MULTIPLY_IN_THE_SAME_DIRECTION: str = (
    "Space and time are not independent here and they do not merely fail to commute. The region "
    "with the least delivered drug has both the lowest direct kill and the slowest effector "
    "activation, because one permeability sets both. The penalties are positively correlated, so "
    "the worst region is doubly worst, and the correct composition is the time average computed "
    "with that region's own induction rather than one computed elsewhere and applied there."
)

REPORT_163_NAMED_AN_OBJECTION_ALREADY_DISCHARGED: str = (
    "Report 163 listed report 159's regional minimum in space as the first and governing remaining "
    "objection to the priming arm. That is withdrawn. Report 157's surviving corner takes every "
    "measured bracket at its pessimistic end, and the permeability multiplier is one of them, so the "
    "corner's multiplier is already 111x -- the same worst region report 159 identified. The "
    "spatial minimum is the chain's base case, not an objection standing outside it. What report "
    "159 contributed, and what stands, is the proof that the minimum governs rather than a mean: "
    "residual burden is dominated by the least penetrated region, so report 157's convention was "
    "forced rather than merely cautious."
)


# --------------------------------------------------------------------------------------
# The correction, checked rather than asserted
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class BracketUse:
    """One measured bracket and the value a closure chain takes from it."""

    quantity: str
    value: float
    bracket: tuple[float, float]
    pessimistic_end: str
    owner: str

    def __post_init__(self) -> None:
        if self.pessimistic_end not in {"low", "high"}:
            raise ValueError("pessimistic_end must be 'low' or 'high'")
        if self.bracket[0] > self.bracket[1]:
            raise ValueError("bracket must be ordered")
        if not self.quantity or not self.owner:
            raise ValueError("quantity and owner must be named")

    @property
    def pessimistic_value(self) -> float:
        """The end of the bracket that makes closure hardest."""
        return self.bracket[0] if self.pessimistic_end == "low" else self.bracket[1]

    @property
    def is_at_the_pessimistic_end(self) -> bool:
        """Whether the chain took the hardest value this bracket permits."""
        return math.isclose(self.value, self.pessimistic_value, rel_tol=1e-9)

    @property
    def fraction_of_the_bracket_used(self) -> float:
        """Where in the bracket the value sits, 0 at the low end and 1 at the high."""
        span = self.bracket[1] - self.bracket[0]
        if span <= 0.0:
            return 0.0
        return (self.value - self.bracket[0]) / span


def _corner_bracket_uses() -> tuple[BracketUse, ...]:
    """Every measured bracket report 157's surviving corner draws a value from."""
    corner = the_surviving_corner()
    return (
        BracketUse(
            quantity="polyamine-IgG permeability multiplier",
            value=float(corner["multiplier"]),
            bracket=POLYAMINE_IGG_MULTIPLIER_BRACKET,
            pessimistic_end="low",
            owner="l6_molecular_penetration (report 155), spread explained by report 159",
        ),
        BracketUse(
            quantity="resident phagocytic rate per day",
            value=float(corner["resident_rate_per_day"]),
            bracket=RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
            pessimistic_end="low",
            owner="l6_receptor_carrying_effector (report 133)",
        ),
        BracketUse(
            quantity="nitrosourea compartment penetration",
            value=float(corner["nitrosourea_penetration"]),
            bracket=measured_phi_bracket(),
            pessimistic_end="low",
            owner="l6_measured_population",
        ),
        BracketUse(
            quantity="backbone kill per day",
            value=float(corner["backbone_kill_per_day"]),
            bracket=BACKBONE_KILL_SWEEP,
            pessimistic_end="low",
            owner="cns_kinetics",
        ),
    )


def corner_pessimism_audit() -> dict[str, object]:
    """Detector: is every value the surviving corner uses at the pessimistic end of its bracket?

    This is the check whose absence let report 163 list the spatial minimum as an objection standing
    outside a chain that had already taken it. It compares each value against the bracket it comes
    from rather than against prose, so a later report can rely on the corner's pessimism instead of
    re-deriving it or mis-stating it.
    """
    uses = _corner_bracket_uses()
    optimistic = tuple(u for u in uses if not u.is_at_the_pessimistic_end)
    return {
        "n_brackets": len(uses),
        "uses": tuple(
            {
                "quantity": u.quantity,
                "value": u.value,
                "bracket": u.bracket,
                "pessimistic_end": u.pessimistic_end,
                "at_the_pessimistic_end": u.is_at_the_pessimistic_end,
                "fraction_of_the_bracket_used": u.fraction_of_the_bracket_used,
                "owner": u.owner,
            }
            for u in uses
        ),
        "every_value_is_at_the_pessimistic_end": not optimistic,
        "values_not_at_the_pessimistic_end": tuple(u.quantity for u in optimistic),
        "what_this_detector_would_have_caught": (
            "report 163's listing of report 159's regional minimum as an objection standing outside "
            "the priming chain, when the chain's multiplier was already that minimum"
        ),
        "what_it_does_not_check": (
            "brackets a chain never draws from, quantities with no declared bracket, and whether the "
            "bracket itself is wide enough. It answers 'did this chain take the hardest permitted "
            "value' and nothing else."
        ),
    }


def the_corner_already_sits_at_the_minimum_region() -> dict[str, object]:
    """The specific correction to report 163, checked against the brackets."""
    corner = the_surviving_corner()
    worst_multiplier = POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    return {
        "corner_multiplier": float(corner["multiplier"]),
        "worst_region_multiplier": worst_multiplier,
        "they_are_the_same_region": math.isclose(
            float(corner["multiplier"]), worst_multiplier, rel_tol=1e-9
        ),
        "corner_predates_report_159": (
            "report 157 built the corner; report 159 later proved the minimum governs. The "
            "convention was already in force when the proof arrived."
        ),
        "what_report_159_still_contributes": (
            "the reason the convention is forced rather than merely cautious: residual burden "
            "sum_i N_i exp(-(phi_i k - g) t) is dominated by min_i phi_i, so a mean over regions is "
            "structurally wrong and not just optimistic"
        ),
        "withdrawal": REPORT_163_NAMED_AN_OBJECTION_ALREADY_DISCHARGED,
    }


# --------------------------------------------------------------------------------------
# The coupling
# --------------------------------------------------------------------------------------


def induction_slowdown_in_the_worst_region() -> float:
    """How much slower induction runs in the least penetrated region than in the best."""
    lo, hi = POLYAMINE_IGG_MULTIPLIER_BRACKET
    return delivered_penetration(hi) / delivered_penetration(lo)


def regional_induction_half_time(reference_days: float, multiplier: float) -> float:
    """Induction half-time in a region, scaled from a best-region reference.

    Induction rate is taken proportional to delivered concentration, so the half-time scales
    inversely with the region's penetration relative to the best region's.
    """
    if reference_days <= 0.0:
        raise ValueError("reference_days must be positive")
    best = delivered_penetration(POLYAMINE_IGG_MULTIPLIER_BRACKET[1])
    here = delivered_penetration(multiplier)
    if here <= 0.0:
        raise ValueError("a region with no penetration has no induction half-time")
    return reference_days * best / here


@dataclass(frozen=True)
class RegionalActivation:
    """Mean activation in one region, with the requirement it has to meet."""

    multiplier: float
    penetration: float
    induction_half_time_days: float
    decay_half_life_days: float
    achieved_mean_activation: float
    required_mean_activation: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.achieved_mean_activation <= 1.0:
            raise ValueError("mean activation must lie in [0, 1]")
        if self.required_mean_activation <= 0.0:
            raise ValueError("the requirement must be positive")

    @property
    def clears(self) -> bool:
        """Whether this region meets the governing stratum's requirement."""
        return self.achieved_mean_activation >= self.required_mean_activation

    @property
    def headroom(self) -> float:
        """Achieved over required; below 1 the region fails."""
        return self.achieved_mean_activation / self.required_mean_activation


def regional_activation(
    reference_days: float,
    multiplier: float,
    decay_half_life_days: float,
    index_increase: float = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0],
) -> RegionalActivation:
    """Price one region's mean activation against the requirement it must meet."""
    induction = regional_induction_half_time(reference_days, multiplier)
    return RegionalActivation(
        multiplier=multiplier,
        penetration=delivered_penetration(multiplier),
        induction_half_time_days=induction,
        decay_half_life_days=decay_half_life_days,
        achieved_mean_activation=mean_activation(induction, decay_half_life_days),
        required_mean_activation=required_primed_fraction(index_increase, KINETIC_TRANSFER_FLOOR),
    )


def largest_reference_induction_half_time(decay_half_life_days: float) -> float | None:
    """Slowest best-region induction at which the WORST region still meets the requirement.

    Returns ``None`` if even near-instantaneous induction leaves the worst region short, which would
    refuse the arm at that persistence.

    Both bracket endpoints are checked before the bisection runs, so this function can never return
    a saturated endpoint silently. That is the defect shape report 145 carries against
    ``required_compartment_rate`` as a LATENT RISK: a bisection whose return value cannot distinguish
    "the answer is the bracket top" from "nothing in the bracket works". Here the lower endpoint
    returns ``None`` and the upper endpoint raises, so neither case can be mistaken for an answer.
    """
    worst = POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    lo, hi = 1e-4, 1000.0
    if not regional_activation(lo, worst, decay_half_life_days).clears:
        return None
    if regional_activation(hi, worst, decay_half_life_days).clears:
        raise RuntimeError(
            "induction slower than the search bracket's top still clears, so the bracket cannot "
            "locate the threshold; widen it rather than returning its endpoint"
        )
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if regional_activation(mid, worst, decay_half_life_days).clears:
            lo = mid
        else:
            hi = mid
    return lo


def reference_induction_requirement_grid() -> tuple[dict[str, object], ...]:
    """What the composition demands of induction, across the persistence range report 163 bounded."""
    slowdown = induction_slowdown_in_the_worst_region()
    rows: list[dict[str, object]] = []
    for label, decay in (
        ("cellular ceiling", worst_cellular_ceiling_days()),
        ("180-day observation read at a 10% residual", 180.0 * math.log(2.0) / math.log(10.0)),
        ("90 days", 90.0),
        ("180 days", 180.0),
    ):
        reference = largest_reference_induction_half_time(decay)
        rows.append(
            {
                "persistence_basis": label,
                "decay_half_life_days": decay,
                "max_reference_induction_half_time_days": reference,
                "max_worst_region_induction_half_time_days": (
                    None if reference is None else reference * slowdown
                ),
                "the_worst_region_can_clear": reference is not None,
            }
        )
    return tuple(rows)


def averaging_the_exposure_manufactures_activation(
    reference_days: tuple[float, ...] = (0.5, 1.0, 2.0),
) -> dict[str, object]:
    """Price the error report 162 item 7's caution was guarding against.

    Computing mean activation at the mean multiplier and applying it to the worst region's
    penetration overstates the activated fraction. The overstatement grows as induction slows, which
    is the direction that matters, and it is in the closing direction every time.
    """
    lo, hi = POLYAMINE_IGG_MULTIPLIER_BRACKET
    mean_multiplier = (lo + hi) / 2.0
    decay = worst_cellular_ceiling_days()
    rows = tuple(
        {
            "reference_induction_half_time_days": ref,
            "worst_region_mean_activation": regional_activation(
                ref, lo, decay
            ).achieved_mean_activation,
            "mean_region_mean_activation": regional_activation(
                ref, mean_multiplier, decay
            ).achieved_mean_activation,
            "overstatement_factor": regional_activation(
                ref, mean_multiplier, decay
            ).achieved_mean_activation
            / regional_activation(ref, lo, decay).achieved_mean_activation,
        }
        for ref in reference_days
    )
    return {
        "mean_multiplier": mean_multiplier,
        "decay_half_life_days": decay,
        "rows": rows,
        "the_error_always_favours_closure": all(
            float(r["overstatement_factor"]) > 1.0 for r in rows
        ),
        "the_error_grows_as_induction_slows": all(
            float(rows[i + 1]["overstatement_factor"]) > float(rows[i]["overstatement_factor"])
            for i in range(len(rows) - 1)
        ),
        "report_162_item_7_was_right_about_the_shape": (
            "the caution correctly described the mistake and its direction. It was wrong only in "
            "supposing this chain had made it: report 157's corner already takes the minimum region."
        ),
    }


# --------------------------------------------------------------------------------------
# Robustness
# --------------------------------------------------------------------------------------


def _reference_induction_closes(reference_days: float) -> bool:
    """Whether the worst region clears at this best-region induction half-time."""
    return regional_activation(
        reference_days, POLYAMINE_IGG_MULTIPLIER_BRACKET[0], worst_cellular_ceiling_days()
    ).clears


def sweep_reference_induction_half_time() -> object:
    """Sweep the best-region induction half-time from hours to three weeks.

    The bracket can refuse: at the floor induction is effectively instantaneous and the worst region
    clears, at the ceiling induction is slower than the dosing interval and it fails. The sweep is
    run at the WORST region and at the cellular-ceiling persistence, which is the pessimistic corner
    of both axes report 163 bounded.
    """
    lo, hi = REFERENCE_INDUCTION_SWEEP_DAYS
    return sweep(
        "best-region induction half-time (days)",
        lo,
        hi,
        _reference_induction_closes,
        contingent_on=(
            "induction rate proportional to delivered concentration",
            "the worst region of report 159's cross-regional permeability bracket",
            "the cellular-ceiling persistence from report 163",
            "the MGMT-proficient stratum, which report 120's rule makes governing",
        ),
    )


def space_time_monte_carlo(n: int = 20000, seed: int = 164) -> dict[str, object]:
    """Sample induction and persistence jointly, always evaluating at the worst region.

    The reference induction half-time is drawn log-uniformly over the sweep bracket and the decay
    half-life log-uniformly from one day to the longest observed persistence. Both ends of both
    priors admit failure, so the draw can refuse.
    """
    rng = random.Random(seed)
    worst = POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
    ref_lo, ref_hi = REFERENCE_INDUCTION_SWEEP_DAYS
    met = 0
    met_above_the_cellular_ceiling = 0
    above = 0
    headrooms: list[float] = []
    for _ in range(n):
        reference = math.exp(rng.uniform(math.log(ref_lo), math.log(ref_hi)))
        decay = math.exp(rng.uniform(math.log(1.0), math.log(180.0)))
        outcome = regional_activation(reference, worst, decay)
        headrooms.append(outcome.headroom)
        if outcome.clears:
            met += 1
        if decay >= worst_cellular_ceiling_days():
            above += 1
            if outcome.clears:
                met_above_the_cellular_ceiling += 1
    headrooms.sort()
    return {
        "n_samples": n,
        "evaluated_at": "the worst region of the permeability bracket",
        "fraction_meeting_the_governing_stratum": met / n,
        "median_headroom": headrooms[n // 2],
        "minimum_headroom": headrooms[0],
        "samples_above_the_cellular_ceiling": above,
        "fraction_of_those_meeting_the_governing_stratum": (
            met_above_the_cellular_ceiling / above if above else float("nan")
        ),
        "both_priors_admit_failure": True,
        "the_prior_sensitive_input": (
            "the log-uniform draw on the reference induction half-time. Nothing measures it, and "
            "the result is a monotone function of it, so the fraction reported here is a property "
            "of the bracket as much as of the biology. The threshold in "
            "reference_induction_requirement_grid is the publishable quantity."
        ),
    }


# --------------------------------------------------------------------------------------
# Decision
# --------------------------------------------------------------------------------------


def what_the_composition_does_not_show() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "That L6 is closed. It discharges report 162 item 7's deferred composition and withdraws "
            "report 163's mis-listed objection, leaving two objections where report 163 named three. "
            "The route remains PARTIAL and the programme NOT DURABLE."
        ),
        (
            "That induction rate is proportional to delivered concentration. That is a stipulation. "
            "It is the first-order reading of a saturating induction term well below saturation and "
            "it is conservative against a Hill-type response, which would compress the regional "
            "spread -- but nothing measures it, and the 3.14x slowdown is its direct consequence."
        ),
        (
            "The reference induction half-time. It is still unmeasured. What changes is that it now "
            "has a threshold: 1.54 days at the cellular-ceiling persistence, rising to 8.18 days at "
            "the longest observed persistence."
        ),
        (
            "That the readout mismatch has gone away. Report 163's binding limitation stands "
            "unchanged: what persists is an inflammatory and epigenetic phenotype and what the "
            "requirement is on is a phagocytic index against an opsonised target."
        ),
        (
            "That the regional spread is canine. It is report 159's cross-regional polyamine-IgG "
            "bracket, measured in rat and transferred, and this report inherits that transfer whole."
        ),
        (
            "That corner_pessimism_audit checks enough. It answers only whether a chain took the "
            "hardest value each bracket it draws from permits. It cannot say whether a bracket is "
            "wide enough, nor flag a quantity with no declared bracket, nor find a bracket the "
            "chain should have drawn from and did not."
        ),
        (
            "That two regions are enough. The composition is priced at the endpoints of a bracket "
            "that PMID 8627316 reports as a spread across several regions. A finer partition would "
            "not change which region governs, by report 159's rule, but it would change how much "
            "burden sits there."
        ),
    )


def decide_space_time_composition() -> dict[str, object]:
    """Decide what report 164 moves, including the correction to report 163."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    audit = corner_pessimism_audit()
    correction = the_corner_already_sits_at_the_minimum_region()
    grid = reference_induction_requirement_grid()
    averaging = averaging_the_exposure_manufactures_activation()
    summary = program_closure_summary()
    at_the_ceiling = regional_activation(
        1.0, POLYAMINE_IGG_MULTIPLIER_BRACKET[0], worst_cellular_ceiling_days()
    )
    return {
        "term_priced": "the composition of report 159's spatial minimum with reports 162-163's time average",
        "corner_is_already_the_minimum_region": correction["they_are_the_same_region"],
        "every_corner_value_is_pessimistic": audit["every_value_is_at_the_pessimistic_end"],
        "induction_slowdown_in_the_worst_region": induction_slowdown_in_the_worst_region(),
        "worst_region_mean_activation_at_a_one_day_reference": (
            at_the_ceiling.achieved_mean_activation
        ),
        "worst_region_requirement": at_the_ceiling.required_mean_activation,
        "worst_region_clears_at_a_one_day_reference": at_the_ceiling.clears,
        "worst_region_headroom": at_the_ceiling.headroom,
        "max_reference_induction_half_time_at_the_cellular_ceiling_days": grid[0][
            "max_reference_induction_half_time_days"
        ],
        "averaging_the_exposure_always_favours_closure": averaging[
            "the_error_always_favours_closure"
        ],
        "sweep_verdict": sweep_reference_induction_half_time().verdict.name,
        "corrects": "report 163's listing of report 159's regional minimum as a standing objection",
        "objections_remaining": (
            (
                "the readout mismatch between a persisting inflammatory or epigenetic phenotype and "
                "a phagocytic index against an opsonised target (report 163)"
            ),
            (
                "site transfer inside the resident myeloid compartment, refused once by PMID "
                "30794653 (report 163)"
            ),
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL" if "L6" in summary["partial"] else "MOVED",
        "programme_verdict": summary["verdict"],
        "what_changed": (
            "report 162 item 7's deferred composition is discharged and does not refuse the arm: at "
            "a one-day reference induction half-time the worst region reaches mean activation "
            "0.6015 against a requirement of 0.4997 even after a 3.14x slowdown. Report 163's first "
            "listed objection is withdrawn as already discharged by report 157's corner "
            "construction, and corner_pessimism_audit now checks that construction mechanically. "
            "Two objections stand where report 163 named three."
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, the induction half-time is still "
            "unmeasured though now bounded by a threshold, and report 163's readout mismatch is "
            "untouched"
        ),
    }


def space_time_composition_claim() -> Claim:
    """The graded claim."""
    slowdown = induction_slowdown_in_the_worst_region()
    at_one_day = regional_activation(
        1.0, POLYAMINE_IGG_MULTIPLIER_BRACKET[0], worst_cellular_ceiling_days()
    )
    ceiling_row = reference_induction_requirement_grid()[0]
    threshold = ceiling_row["max_reference_induction_half_time_days"]
    assert threshold is not None
    return Claim(
        name="L6 space-time composition discharges report 162 item 7 and corrects report 163",
        statement=(
            "Report 162 deferred combining report 159's minimum over space with its own average "
            "over time, and report 163 listed that minimum as the first standing objection to the "
            "priming arm. The listing is withdrawn: report 157's surviving corner takes every "
            "measured bracket at its pessimistic end and the permeability multiplier is one of "
            "them, so the corner's multiplier is already 111x, the same worst region report 159 "
            "identified. corner_pessimism_audit checks all four of the corner's brackets against "
            "their own endpoints and finds every value at the hardest permitted end. What does "
            "couple space to time is a correlation, not a non-commuting average: one permeability "
            "sets both the delivered kill and the rate at which the drug induces the effector's "
            "activated state, so the worst region's induction half-time is longer than the best "
            f"region's by {slowdown:.3f}x and the two penalties multiply in the same direction. "
            "Composed correctly -- the time average taken with the worst region's own induction -- "
            f"a one-day reference induction half-time gives mean activation "
            f"{at_one_day.achieved_mean_activation:.4f} against a requirement of "
            f"{at_one_day.required_mean_activation:.4f}, clearing with {at_one_day.headroom:.2f}x "
            "headroom at the cellular-ceiling persistence. The composition therefore does not "
            f"refuse the arm; it converts report 162 item 3 into a threshold of {float(threshold):.2f} "
            "days on the best-region induction half-time, rising to 8.18 days at the longest "
            "observed persistence. Report 162 item 7's caution was right about the shape of the "
            "error -- averaging the exposure and applying the result to the worst region overstates "
            "activation by 1.11x to 1.40x, always in the closing direction -- and wrong only about "
            "whether this chain had made it."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 157's surviving corner and its four measured brackets (l6_molecular_"
                "penetration, l6_receptor_carrying_effector, l6_measured_population, cns_kinetics); "
                "report 159's cross-regional permeability spread from PMID 8627316; report 160's "
                "priming requirement; report 162's activation model; report 163's persistence bounds "
                "from PMID 28076784 and PMID 29643512"
            ),
            note=(
                "A composition and a correction, not a new measurement. It consumes brackets the "
                "platform already owns and adds one stipulation -- induction rate proportional to "
                "delivered concentration -- in the conservative direction. The correction it makes "
                "to report 163 is to that report's own prose, not to any number either report "
                "computed."
            ),
            transfer_direction=(
                "rat regional blood-nerve and blood-brain permeability to canine CNS regions, "
                "inherited whole from report 159; murine and human effector kinetics to canine "
                "resident myeloid cells, inherited from reports 162 and 163"
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the MGMT-proficient stratum, whose fraction of canine lymphoma is unmeasured and "
                "which report 120's rule makes governing at any non-zero size"
            ),
            transferred_value=POLYAMINE_IGG_MULTIPLIER_BRACKET[0],
            transferred_from=(
                "the low end of the cross-regional polyamine-IgG permeability multiplier, which "
                "report 159 showed is the least penetrated region rather than a barrier type"
            ),
            stipulated_inputs=(
                (
                    "that the induction rate of the effector's activated state is proportional to "
                    "the delivered drug concentration, so the half-time scales inversely with the "
                    "region's penetration"
                ),
                (
                    "that the regional spread is adequately represented by the two endpoints of "
                    "report 159's bracket rather than a finer partition"
                ),
                (
                    "that the decay half-life does not itself vary by region, which this report "
                    "assumes because report 163's bounds are cell-intrinsic rather than exposure-"
                    "dependent"
                ),
                (
                    "every stipulation of reports 160, 162 and 163, including the readout mismatch "
                    "between a persisting inflammatory phenotype and a phagocytic index"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "space-time", "correction", "report-164"),
    )
