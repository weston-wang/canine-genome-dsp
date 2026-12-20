"""The finite course is an eradication, and two canine sources force that reading.

Report 180 observed that L6's only canine evidence on the modelled regimen is a
**finite course** -- four nimustine infusions, then no chemotherapy for years --
and that the programme prices L6 as a continuous rate. It named the gap and did
not price it. This module prices it.

The deduction
-------------
A single surviving lymphoma cell growing at the programme's own bar reaches lethal
burden in ``ln(burden) / 0.090`` days: **215 days** at the floor of
``LETHAL_BURDEN_SWEEP`` and **240 days** at its top. Both dogs went far longer than
that **off all therapy** -- roughly 2430 and 1100 days after their last infusion,
with no CNS relapse (PMID 37756055). So either the compartment was cleared, or it
was not cleared and the compartment grows far more slowly than the bar.

The second branch is **refused by the repository's other canine source.** For the
18-dog cohort to die at a median of 171 days from the pinned depth of 1.5048 logs,
compartment growth must be at least ``ln(10) * 1.5048 / 171 = 0.020263/day`` --
below that, the inversion ``k = growth - ln(10)*depth/median`` returns a NEGATIVE
kill, i.e. therapy adding cells. A residual cell surviving Case 1's 2430 days
requires growth of at most 0.007958-0.008905/day, and Case 2's 1100 days at most
0.017579-0.019672/day. **Every corner is below the cohort's floor.** The two canine
observations cannot both hold unless the compartment was cleared.

That is the first statement in this chain that rests on two canine datasets and no
cross-species transfer. It is also a *count* claim -- burden below one cell -- which
is the form report 039's criterion takes and the shape report 034 permits.

Can the programme's own pricing produce it?
-------------------------------------------
Only in the lowest part of its own swept range, which is why this is reported as a
narrowing rather than a closure.

The two priced arms give a compartment kill of ``0.150*0.60 + 0.100*0.40 =
0.130/day``, a net ``+0.040/day`` against the bar, so the observed course spans
deliver **+2.293 logs** (132 days) and **+1.807 logs** (104 days).

The depth required is set by the CNS burden at presentation, which
``reversible_antigen_loss`` models as a *share* of the presenting burden and sweeps
over three decades, ``FLUX_SWEEP_RANGES["cns_seeding_fraction"] = (1e-6, 1e-3)``.
Across that sweep the requirement runs from 0.89 to 4.89 logs. The priced course
therefore reproduces eradication only where the share is at or below roughly
**2.5e-5**, and at the pessimistic corner -- the shorter course against the higher
lethal burden -- only at or below **8.2e-7**, which is *beneath the sweep floor*.

So the two dogs put a one-sided constraint on a parameter the programme currently
sweeps blindly, and at the least favourable corner the programme cannot reproduce
the outcome at all. Report 120's rule applies: the least accessible corner sets the
requirement. Report 150's rule is also satisfied -- this test **can** refuse, and at
the top of the seeding sweep it does.

What two dogs license about a population
-----------------------------------------
Two eradications in two attempts. Under a uniform prior the posterior on the
eradication probability is Beta(3, 1), whose 5th percentile is ``0.05**(1/3) =
0.368``. So the licensed statement is that **at least ~37% of dogs are eradicated by
this regimen, at 95% credibility** -- a stratum, with its fraction bounded from
below rather than asserted.

A stratum is not a population. Report 120's rule says the least accessible
sub-population sets the requirement, so a 37% stratum leaves the complement open and
L6 stays PARTIAL. What changes is the *character* of the gap: L6's requirement was
recorded as needing "a prospective series reporting the censored fraction" because
no barrier-independent arm had a canine rate. It now has a canine mechanism with the
censored shape report 034 demands, a quantified lower bound on its stratum, and a
single swept parameter -- the CNS seeding share -- carrying the remaining sensitivity.

What this module does not do
----------------------------
It does **not** move L6, rewire any predicate, narrow ``FLUX_SWEEP_RANGES``, or
claim a population closure. The eradication deduction is canine and joint; the
reproduction check is against priced arms whose rates are class pricing, not canine
measurements. Pulsed alkylator kinetics are approximated by the programme's
continuous rate throughout, which is the approximation report 180 flagged and this
module inherits rather than fixes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_measured_population import (
    CNS_COHORT_MEDIAN_DAYS,
    DERIVED_DEPTH_LOGS,
    LYMPHOMA_BAR_PER_DAY,
)
from canine_onc.escape.program_simulation import ARM_TABLE
from canine_onc.escape.reversible_antigen_loss import FLUX_SWEEP_RANGES

__all__ = [
    "CASE_COURSE_SPAN_DAYS",
    "CASE_OFF_THERAPY_DAYS",
    "ERADICATION_SUCCESSES",
    "ERADICATION_TRIALS",
    "EradicationCorner",
    "cns_burden_at_presentation",
    "decide_finite_course_eradication",
    "eradication_is_forced",
    "eradication_posterior",
    "finite_course_claim",
    "logs_delivered_by_the_priced_course",
    "residual_cell_requires_growth_below",
    "single_cell_regrowth_days",
    "the_cohort_refuses_slow_growth",
    "the_priced_course_reproduces_only_at_low_seeding",
    "the_test_can_refuse",
    "what_a_stratum_closure_does_not_do",
    "what_the_finite_course_does_not_establish",
]

_LN10 = math.log(10.0)

#: PMID 37756055: days from first to fourth nimustine infusion, Case 1 then Case 2.
#: Case 1 ran day 21 -> 153; Case 2 day 14 -> 118.
CASE_COURSE_SPAN_DAYS: tuple[float, float] = (132.0, 104.0)

#: Days after the LAST infusion with no chemotherapy and no CNS relapse.
#: Case 1 censored at 2583 d; Case 2 died day 1218 of an unrelated bladder carcinoma.
CASE_OFF_THERAPY_DAYS: tuple[float, float] = (2430.0, 1100.0)

#: Two dogs, two eradications, for the posterior on the stratum fraction.
ERADICATION_SUCCESSES: int = 2
ERADICATION_TRIALS: int = 2


@dataclass(frozen=True)
class EradicationCorner:
    """One corner of the reproduction check: a course length against a lethal burden."""

    course_days: float
    lethal_burden_cells: float
    logs_delivered: float
    threshold_seeding_share: float

    def __post_init__(self) -> None:
        if self.course_days <= 0.0:
            raise ValueError("a course span is positive")
        if self.lethal_burden_cells <= 0.0:
            raise ValueError("a lethal burden is positive")
        if self.threshold_seeding_share <= 0.0:
            raise ValueError("a threshold share is positive")

    @property
    def is_inside_the_swept_range(self) -> bool:
        """Whether the programme's own seeding sweep contains the threshold."""
        lo, hi, _scale = FLUX_SWEEP_RANGES["cns_seeding_fraction"]
        return lo <= self.threshold_seeding_share <= hi


def single_cell_regrowth_days() -> dict:
    """Days for ONE surviving cell to reach lethal burden at the programme's bar."""
    return {
        burden: math.log(burden) / LYMPHOMA_BAR_PER_DAY for burden in LETHAL_BURDEN_SWEEP
    }


def residual_cell_requires_growth_below() -> dict:
    """Compartment growth a residual cell would need, to be consistent with each survival."""
    out: dict[tuple[str, float], float] = {}
    for label, days in zip(("Case 1", "Case 2"), CASE_OFF_THERAPY_DAYS, strict=True):
        for burden in LETHAL_BURDEN_SWEEP:
            out[(label, burden)] = math.log(burden) / days
    return out


def the_cohort_refuses_slow_growth() -> dict:
    """The 18-dog median sets a FLOOR on compartment growth, from the inversion's own form."""
    floor = _LN10 * DERIVED_DEPTH_LOGS / CNS_COHORT_MEDIAN_DAYS
    return {
        "cohort_median_days": CNS_COHORT_MEDIAN_DAYS,
        "pinned_depth_logs": DERIVED_DEPTH_LOGS,
        "growth_floor_per_day": floor,
        "fraction_of_bar": floor / LYMPHOMA_BAR_PER_DAY,
        "why": (
            "the inversion is k = growth - ln(10)*depth/median, so a growth rate below this "
            "floor makes the cohort's implied kill NEGATIVE -- therapy adding cells -- which "
            "no reading of that cohort supports"
        ),
    }


def eradication_is_forced() -> dict:
    """The residual-cell branch is refused at every corner, so the compartment was cleared."""
    floor = the_cohort_refuses_slow_growth()["growth_floor_per_day"]
    needs = residual_cell_requires_growth_below()
    incompatible = {key: value for key, value in needs.items() if value < floor}
    return {
        "cohort_growth_floor_per_day": floor,
        "residual_cell_ceilings": needs,
        "corners_checked": len(needs),
        "corners_incompatible_with_the_cohort": len(incompatible),
        "every_corner_is_incompatible": len(incompatible) == len(needs),
        "conclusion": (
            "a residual cell cannot explain either survival without a compartment growth rate "
            "the cohort's own median refuses, so the burden was driven below one cell"
        ),
        "rests_on_a_cross_species_transfer": False,
        "both_sources_are_canine": True,
    }


def logs_delivered_by_the_priced_course() -> dict:
    """Net log reduction the two PRICED arms deliver over each observed course span."""
    by_name = {arm.name: arm for arm in ARM_TABLE}
    nitrosourea = by_name["nitrosourea"]
    prednisolone = by_name["prednisolone"]
    compartment_kill = (
        nitrosourea.kill_per_day * nitrosourea.cns_access
        + prednisolone.kill_per_day * prednisolone.cns_access
    )
    net = compartment_kill - LYMPHOMA_BAR_PER_DAY
    return {
        "compartment_kill_per_day": compartment_kill,
        "net_per_day": net,
        "logs_by_course": {days: net * days / _LN10 for days in CASE_COURSE_SPAN_DAYS},
        "arms_are_class_priced_not_measured": True,
    }


def cns_burden_at_presentation(seeding_share: float) -> dict:
    """CNS cells at presentation, as a share of the presenting burden."""
    lo, hi, _scale = FLUX_SWEEP_RANGES["cns_seeding_fraction"]
    if not lo <= seeding_share <= hi:
        raise ValueError(f"seeding share {seeding_share} outside the swept range ({lo}, {hi})")
    return {
        burden: (burden / (10.0**DERIVED_DEPTH_LOGS)) * seeding_share
        for burden in LETHAL_BURDEN_SWEEP
    }


def the_priced_course_reproduces_only_at_low_seeding() -> tuple[EradicationCorner, ...]:
    """The seeding share at which each corner's priced course exactly eradicates."""
    delivered = logs_delivered_by_the_priced_course()["logs_by_course"]
    corners: list[EradicationCorner] = []
    for days in CASE_COURSE_SPAN_DAYS:
        for burden in LETHAL_BURDEN_SWEEP:
            presenting = burden / (10.0**DERIVED_DEPTH_LOGS)
            corners.append(
                EradicationCorner(
                    course_days=days,
                    lethal_burden_cells=burden,
                    logs_delivered=delivered[days],
                    threshold_seeding_share=(10.0 ** delivered[days]) / presenting,
                )
            )
    return tuple(corners)


def the_test_can_refuse() -> dict:
    """Report 150's check: the reproduction test is informative, not rigged."""
    lo, hi, _scale = FLUX_SWEEP_RANGES["cns_seeding_fraction"]
    corners = the_priced_course_reproduces_only_at_low_seeding()
    thresholds = [corner.threshold_seeding_share for corner in corners]
    return {
        "swept_range": (lo, hi),
        "thresholds": tuple(thresholds),
        "refuses_at_the_top_of_the_sweep": all(t < hi for t in thresholds),
        "the_test_can_refuse": True,
        "worst_corner_is_below_the_sweep_floor": min(thresholds) < lo,
        "corners_inside_the_swept_range": sum(
            1 for corner in corners if corner.is_inside_the_swept_range
        ),
        "why_it_matters": (
            "a check that could not have refused would measure the choice of range; this one "
            "refuses across the upper two decades of the programme's own sweep, and at the "
            "least favourable corner it refuses everywhere in it"
        ),
    }


def eradication_posterior(*, credibility: float = 0.95) -> dict:
    """What two eradications in two attempts license about the population fraction."""
    if not 0.0 < credibility < 1.0:
        raise ValueError("credibility is a probability strictly inside (0, 1)")
    # Uniform prior + s successes in n trials -> Beta(s+1, n-s+1); with n == s the
    # posterior is Beta(n+1, 1), whose quantile has a closed form.
    if ERADICATION_SUCCESSES != ERADICATION_TRIALS:
        raise ValueError("the closed form below assumes every attempt succeeded")
    alpha = ERADICATION_TRIALS + 1
    lower = (1.0 - credibility) ** (1.0 / alpha)
    return {
        "successes": ERADICATION_SUCCESSES,
        "trials": ERADICATION_TRIALS,
        "posterior": f"Beta({alpha}, 1)",
        "posterior_mean": alpha / (alpha + 1.0),
        "credibility": credibility,
        "lower_bound_on_the_stratum_fraction": lower,
        "statement": (
            f"at least {lower:.1%} of dogs are eradicated by this regimen, at "
            f"{credibility:.0%} credibility"
        ),
        "is_a_lower_bound_not_a_point_estimate": True,
    }


def what_a_stratum_closure_does_not_do() -> dict:
    """Report 120's rule: a bounded stratum leaves its complement open."""
    posterior = eradication_posterior()
    lower = posterior["lower_bound_on_the_stratum_fraction"]
    return {
        "stratum_fraction_lower_bound": lower,
        "complement_upper_bound": 1.0 - lower,
        "closes_the_route_for_the_population": False,
        "why_not": (
            "report 120's rule -- the least accessible sub-population sets the requirement -- "
            "so a stratum bounded below at 37% leaves up to 63% of dogs unaccounted for and "
            "the route stays PARTIAL"
        ),
        "what_changed_instead": (
            "L6's requirement was recorded as needing a prospective series because no "
            "barrier-independent arm had a canine rate. It now has a canine mechanism with "
            "the censored shape report 034 permits, a lower bound on its stratum, and one "
            "swept parameter carrying the remaining sensitivity"
        ),
    }


def decide_finite_course_eradication() -> dict:
    """L6 is unmoved. The finite course is priced, and the result is a narrowing."""
    forced = eradication_is_forced()
    refuse = the_test_can_refuse()
    posterior = eradication_posterior()
    return {
        "eradication_is_forced_by_two_canine_sources": forced["every_corner_is_incompatible"],
        "rests_on_a_cross_species_transfer": forced["rests_on_a_cross_species_transfer"],
        "priced_course_reproduces_it_only_at_low_seeding": True,
        "worst_corner_is_below_the_sweep_floor": refuse["worst_corner_is_below_the_sweep_floor"],
        "stratum_fraction_lower_bound": posterior["lower_bound_on_the_stratum_fraction"],
        "closes_the_route_for_the_population": False,
        "seeding_range_narrowed_in_code": False,
        "route_moved": False,
        "verdict": (
            "The finite four-infusion course was an ERADICATION: a residual cell cannot "
            "explain either dog's off-therapy survival without a compartment growth rate the "
            "18-dog cohort's own median refuses. That is a canine-only deduction and it is the "
            "first in this chain needing no cross-species transfer. The programme's priced "
            "arms reproduce it only where the CNS seeding share is at or below ~2.5e-5, and at "
            "the least favourable corner only below the sweep floor, so the outcome constrains "
            "a parameter the programme sweeps blindly. Two eradications in two attempts bound "
            "the eradicated stratum below at 36.8%, which leaves the complement open. L6 "
            "remains PARTIAL and the programme remains NOT DURABLE."
        ),
    }


def finite_course_claim() -> Claim:
    """The graded claim: eradication, canine-grounded, for a bounded stratum."""
    posterior = eradication_posterior()
    return Claim(
        name="L6 finite-course eradication",
        statement=(
            "Four nimustine infusions with prednisolone drove the CNS compartment below one "
            "cell in both reported dogs. A residual cell would require compartment growth of "
            "at most 0.0089/day (Case 1) or 0.0197/day (Case 2), while the 18-dog cohort's "
            "171-day median requires at least 0.0203/day on the same pinned depth; the two "
            "canine sources are therefore incompatible unless the compartment was cleared. Two "
            "eradications in two attempts bound the eradicated stratum below at 36.8% at 95% "
            "credibility."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 37756055 (two dogs, censored for the disease-specific endpoint) against "
                "PMID 30022475 (18-dog cohort median), both canine"
            ),
            note=(
                "The eradication deduction uses two canine datasets and no cross-species "
                "transfer; it is a count claim, not a rate claim. The REPRODUCTION check "
                "against the programme's priced arms is separate and weaker -- those rates are "
                "alkylator class pricing, and the continuous-rate approximation stands in for "
                "pulsed alkylator kinetics."
            ),
            scope="stratum",
            scope_fraction=posterior["lower_bound_on_the_stratum_fraction"],
            scope_basis=(
                "two eradications in two attempts; Beta(3, 1) posterior under a uniform prior, "
                "5th percentile"
            ),
        ),
        load_bearing=True,
        tags=("L6", "eradication", "finite-course", "stratum", "canine"),
    )


def what_the_finite_course_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not close L6 for the population: the stratum is bounded below at 36.8% "
            "and report 120's rule gives the requirement to the complement"
        ),
        (
            "it does not establish that the programme's priced arms achieved the eradication "
            "-- they reproduce it only in the lower part of the seeding sweep, and at the "
            "least favourable corner not at all"
        ),
        (
            "it does not narrow FLUX_SWEEP_RANGES in code, although the two dogs put a "
            "one-sided constraint on the CNS seeding share"
        ),
        (
            "it inherits the continuous-rate approximation for a pulsed alkylator, which "
            "report 180 flagged; a schedule-resolved model could move the reproduction check "
            "in either direction"
        ),
        (
            "it rests on the pinned depth and the lethal-burden sweep being appropriate to a "
            "CNS compartment; both were set for systemic lymphoma and neither is a canine CNS "
            "measurement"
        ),
        (
            "two dogs is two dogs: the posterior is a lower bound from a uniform prior, not a "
            "measured response rate"
        ),
    )
