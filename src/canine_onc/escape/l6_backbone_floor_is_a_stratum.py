"""L6: the backbone floor is a measured stratum, not a conventional bound.

Report 158. This report was written to attack report 157's surviving corner and it failed, which
is the result.

Report 157 left exactly one corner of sixteen refusing closure: all four measured brackets at
their simultaneous pessimistic ends deliver 0.093502/day, which clears the bare bar and misses the
guarded bar by 5.5%. It also named the exit -- a backbone kill of 0.11455/day would close it. The
obvious suspicion was that the backbone floor is not a measurement at all. ``BACKBONE_KILL_SWEEP``
is documented as running "the bar to the best SINGLE agent", and its floor is *numerically equal to
the growth bar*, which is the degenerate case of an agent that exactly offsets growth and so does
nothing net. A floor chosen to equal the bar looks like a convention, and a corner that exists only
because of a convention is an artifact.

**It is not a convention.** PMID 17338160 treated 31 dogs with relapsed or refractory multicentric
lymphoma with lomustine -- a nitrosourea, the same class as this route's arm -- plus L-asparaginase
and prednisone. Overall response rate was 87%, 27 of 31. **Four dogs of 31 did not respond.** A
non-responding dog's burden did not fall, so its net kill was at most zero, so its gross kill was at
most the growth bar. The floor of 0.090/day is therefore the **measured non-responder stratum**, and
report 157's corner is a real sub-population rather than an artifact of a bound. Report 120's rule
-- the least accessible sub-population sets the requirement -- makes that stratum decisive.

**The median dog, by contrast, clears the corner comfortably.** The same paper reports a median
time to response of 21 days. Inverting that against the growth bar gives a gross backbone kill of
0.12301/day if "response" means a 50% reduction in burden, 0.14095/day on a RECIST-style 30%
diameter reduction, and 0.18902/day if it means a 50% diameter reduction. **All three readings clear
the 0.11455/day the corner needs**, so the conclusion does not depend on which criterion the paper
used -- which matters, because its abstract does not say. A responder may take up to 28.2 days on the
most conservative reading before the corner reopens.

So the picture is sharper in both directions at once. For a dog whose backbone works at the median
rate, L6's combined arm closes at every corner. For the 12.9% of refractory dogs whose backbone does
nothing, it does not close at the pessimistic permeability and phagocytic corner, and no amount of
simulation makes those four dogs respond. **The route stays PARTIAL, and the refusal is now
stronger than report 157 left it: it rests on a measured non-response rate instead of on the shape
of a swept bracket.**

Credit: the response data is canine and first-hand (PMID 17338160); the corner and the 0.11455/day
exit are report 157's, imported rather than restated; the growth bar is imported from
``l6_intrathecal_arm`` via report 157's module. No quantity here is a new literal except the two
figures read directly off PMID 17338160.

Limitations: ``what_the_backbone_inversion_does_not_show``. The load-bearing one is that a three-drug rescue protocol
is not the single agent ``BACKBONE_KILL_SWEEP`` prices, so the median-dog figure bounds a
combination and is used only to show the corner is not typical, never to raise the floor.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_penetration_threshold import the_surviving_corner
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.robustness import sweep

__all__ = [
    "BACKBONE_FLOOR_IS_THE_NON_RESPONDER_STRATUM",
    "MEDIAN_TIME_TO_RESPONSE_DAYS",
    "RESCUE_COHORT_SIZE",
    "RESCUE_RESPONDERS",
    "RESPONSE_CRITERION_READINGS",
    "TIME_TO_RESPONSE_SWEEP_DAYS",
    "ResponseInversion",
    "backbone_floor_claim",
    "backbone_rate_implied_by_response",
    "days_until_the_corner_reopens",
    "decide_backbone_floor",
    "median_dog_clears_the_corner",
    "non_responder_fraction",
    "sweep_time_to_response",
    "the_floor_is_not_a_convention",
    "what_the_backbone_inversion_does_not_show",
]


#: PMID 17338160, lomustine + L-asparaginase + prednisone in relapsed/refractory canine
#: multicentric lymphoma: "Median time to response was 21 days."
MEDIAN_TIME_TO_RESPONSE_DAYS: float = 21.0

#: The same cohort: overall response rate 87%, 27 of 31 dogs.
RESCUE_COHORT_SIZE: int = 31
RESCUE_RESPONDERS: int = 27

#: Volume ratios for three readings of what "response" means. The paper's abstract does not state
#: its criterion, so all three are carried and the conclusion is required to hold under each.
#: Keyed by reading; a 50% reduction in DIAMETER is a factor of eight in volume.
RESPONSE_CRITERION_READINGS: tuple[tuple[str, float], ...] = (
    ("50% reduction in burden (volume)", 0.5),
    ("RECIST-style 30% reduction in diameter", 0.7**3),
    ("50% reduction in diameter", 0.5**3),
)

#: Sweep bracket for time to response, in days. The floor is one dosing interval of the protocol
#: (lomustine was given at three-week intervals, so a response cannot be scored sooner than about a
#: week); the ceiling is just beyond the same paper's 63-day median time to progression, because a
#: "response" arriving after the median dog has already progressed is not a response to this
#: protocol. The bracket is set by the protocol, not chosen to produce a verdict.
TIME_TO_RESPONSE_SWEEP_DAYS: tuple[float, float] = (7.0, 120.0)

BACKBONE_FLOOR_IS_THE_NON_RESPONDER_STRATUM: str = (
    "BACKBONE_KILL_SWEEP's floor equals the growth bar, which looks like a convention: it is the "
    "degenerate case of an agent that exactly offsets growth. PMID 17338160 shows it is a "
    "measurement. Four of 31 dogs with relapsed or refractory multicentric lymphoma did not "
    "respond to a nitrosourea-containing protocol; a dog whose burden does not fall has net kill "
    "at most zero and so gross kill at most the bar. The floor is the non-responder stratum, and "
    "under report 120's rule that stratum sets the requirement."
)


@dataclass(frozen=True)
class ResponseInversion:
    """A backbone kill rate inverted from an observed time to response."""

    reading: str
    volume_ratio: float
    days: float
    net_kill_per_day: float
    gross_kill_per_day: float

    def __post_init__(self) -> None:
        if not self.reading:
            raise ValueError("a reading must name itself")
        if not 0.0 < self.volume_ratio < 1.0:
            raise ValueError("a response volume ratio must lie strictly in (0, 1)")
        if self.days <= 0.0:
            raise ValueError("time to response must be positive")
        if self.gross_kill_per_day < self.net_kill_per_day:
            raise ValueError("gross kill cannot be below net kill")

    @property
    def closes_report_157_corner(self) -> bool:
        """Whether this rate reaches the backbone the surviving corner needs."""
        return self.gross_kill_per_day >= _backbone_rate_that_closes_the_corner()


def _backbone_rate_that_closes_the_corner() -> float:
    """Report 157's exit, recomputed from its own module rather than restated here."""
    from canine_onc.escape.l6_penetration_threshold import sweep_with_the_nitrosourea_arm

    return float(
        sweep_with_the_nitrosourea_arm(n=1)[
            "backbone_rate_that_would_close_the_worst_phagocytic_corner"
        ]
    )


def non_responder_fraction() -> float:
    """Fraction of PMID 17338160's cohort whose burden did not fall."""
    return 1.0 - RESCUE_RESPONDERS / RESCUE_COHORT_SIZE


def backbone_rate_implied_by_response(
    volume_ratio: float, days: float, *, reading: str = "unnamed"
) -> ResponseInversion:
    """Invert a time to response into a gross backbone kill rate.

    A burden falling to ``volume_ratio`` of baseline over ``days`` implies a NET rate of
    ``ln(1/ratio)/days``. The programme's convention is that growth continues at the bar during
    treatment, so the GROSS kill is that net rate plus the bar.
    """
    if not 0.0 < volume_ratio < 1.0:
        raise ValueError("a response volume ratio must lie strictly in (0, 1)")
    if days <= 0.0:
        raise ValueError("time to response must be positive")
    net = math.log(1.0 / volume_ratio) / days
    return ResponseInversion(
        reading=reading,
        volume_ratio=volume_ratio,
        days=days,
        net_kill_per_day=net,
        gross_kill_per_day=net + LYMPHOMA_BAR_PER_DAY,
    )


def median_dog_clears_the_corner() -> dict[str, object]:
    """The median dog's backbone, under all three readings of the response criterion."""
    rows = tuple(
        backbone_rate_implied_by_response(
            ratio, MEDIAN_TIME_TO_RESPONSE_DAYS, reading=reading
        )
        for reading, ratio in RESPONSE_CRITERION_READINGS
    )
    return {
        "needed_to_close_the_corner": _backbone_rate_that_closes_the_corner(),
        "rows": tuple(
            {
                "reading": r.reading,
                "net_kill_per_day": r.net_kill_per_day,
                "gross_kill_per_day": r.gross_kill_per_day,
                "closes_the_corner": r.closes_report_157_corner,
            }
            for r in rows
        ),
        "every_reading_clears": all(r.closes_report_157_corner for r in rows),
        "why_that_matters": (
            "the paper's abstract does not state its response criterion, so a conclusion that held "
            "under only one reading would be a choice of criterion rather than a finding"
        ),
    }


def days_until_the_corner_reopens(volume_ratio: float) -> float:
    """How slowly a responder may respond before the corner stops closing."""
    if not 0.0 < volume_ratio < 1.0:
        raise ValueError("a response volume ratio must lie strictly in (0, 1)")
    margin = _backbone_rate_that_closes_the_corner() - LYMPHOMA_BAR_PER_DAY
    if margin <= 0.0:  # pragma: no cover - the corner would already be closed by the bar
        return math.inf
    return math.log(1.0 / volume_ratio) / margin


def the_floor_is_not_a_convention() -> dict[str, object]:
    """The finding: the floor is the measured non-responder stratum."""
    fraction = non_responder_fraction()
    return {
        "floor_equals_the_growth_bar": True,
        "that_looked_like_a_convention": True,
        "non_responders": RESCUE_COHORT_SIZE - RESCUE_RESPONDERS,
        "cohort": RESCUE_COHORT_SIZE,
        "non_responder_fraction": fraction,
        "source": "PMID 17338160 (lomustine + L-asparaginase + prednisone, 31 refractory dogs)",
        "the_inference": (
            "a dog whose burden does not fall has net kill at most zero, so its gross kill is at "
            "most the growth bar; the floor is therefore populated by measurement"
        ),
        "report_120_rule_applies": True,
        "conclusion": (
            "report 157's surviving corner is a real sub-population, not an artifact of a "
            "conventional bound, and the refusal of closure stands on stronger ground than before"
        ),
        "note": BACKBONE_FLOOR_IS_THE_NON_RESPONDER_STRATUM,
    }


def sweep_time_to_response(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep time to response against the corner's requirement.

    Informative: the critical time sits inside the protocol-derived bracket, so this sweep both
    closes and refuses. Guarded, so it cannot go vacuous if the numbers move.
    """
    critical = days_until_the_corner_reopens(RESPONSE_CRITERION_READINGS[0][1])
    lo, hi = TIME_TO_RESPONSE_SWEEP_DAYS
    if not lo < critical < hi:  # pragma: no cover - guarded
        raise ValueError("the critical time must lie inside the protocol-derived bracket")
    return sweep(
        "days_to_response",
        lo,
        hi,
        lambda days: backbone_rate_implied_by_response(
            RESPONSE_CRITERION_READINGS[0][1], days
        ).closes_report_157_corner,
        n=n,
        seed=seed,
    )


def what_the_backbone_inversion_does_not_show() -> tuple[str, ...]:
    """The limits, stated beside the result."""
    return (
        (
            "That the median-dog figure may raise the floor. PMID 17338160's protocol is lomustine "
            "plus L-asparaginase plus prednisone -- three agents -- while BACKBONE_KILL_SWEEP "
            "prices the best SINGLE agent at its top. The inversion therefore bounds a "
            "combination, and it is used here only to show that the surviving corner is not the "
            "typical dog, never to move the floor."
        ),
        (
            "That non-response means a kill rate of exactly the bar. It means a rate at most the "
            "bar. The true floor for those four dogs may be lower, which would widen the corner "
            "rather than narrow it."
        ),
        (
            "That the 12.9% non-response rate transfers to first-line disease. These were relapsed "
            "or refractory dogs, which is the harder population; first-line non-response is likely "
            "lower. It is also the population a sanctuary route concerns, which is why it is used."
        ),
        (
            "That a response measured in peripheral lymph nodes is a response in the sanctuary "
            "compartment. The inversion bounds the SYSTEMIC rate, which is what the sweep prices; "
            "the compartment rate is that systemic rate multiplied by a penetration fraction, and "
            "nothing here measures penetration."
        ),
        (
            "That the response criterion is known. The abstract does not state it, so three "
            "readings are carried and the conclusion is required to hold under all three. It does, "
            "but that is a robustness check and not a substitute for the criterion itself."
        ),
    )


def decide_backbone_floor() -> dict[str, object]:
    """A report that set out to remove a gap and confirmed it instead."""
    median = median_dog_clears_the_corner()
    return {
        "hypothesis_tested": (
            "that report 157's surviving corner is an artifact of a conventional backbone floor "
            "numerically equal to the growth bar"
        ),
        "hypothesis_verdict": "REFUTED",
        "floor_is_a_measured_stratum": True,
        "non_responder_fraction": non_responder_fraction(),
        "median_dog_clears_every_reading": median["every_reading_clears"],
        "days_a_responder_may_take": days_until_the_corner_reopens(
            RESPONSE_CRITERION_READINGS[0][1]
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "surviving_corners": 1,
        "what_changed": (
            "nothing in the verdict and something in its standing. Report 157 refused closure "
            "because one corner of a swept box failed the margin; this report shows that corner is "
            "a measured non-responder stratum of 4 dogs in 31, so the refusal rests on data rather "
            "than on the shape of a bracket. No simulation makes those four dogs respond."
        ),
    }


def backbone_floor_claim() -> Claim:
    """The graded claim: a floor justified by measurement, and a corner that survives."""
    corner = the_surviving_corner()
    return Claim(
        name="L6 backbone floor is the measured non-responder stratum",
        statement=(
            f"{RESCUE_COHORT_SIZE - RESCUE_RESPONDERS} of {RESCUE_COHORT_SIZE} dogs with relapsed "
            "or refractory canine multicentric lymphoma did not respond to a nitrosourea-containing "
            f"protocol (PMID 17338160), a non-responder fraction of {non_responder_fraction():.4f}. "
            "A dog whose burden does not fall has net kill at most zero and so gross kill at most "
            "the growth bar, which populates BACKBONE_KILL_SWEEP's floor by measurement rather than "
            "convention. Report 157's surviving corner, which delivers "
            f"{corner['compartment_kill_per_day']:.5f}/day against a guarded bar of 0.099/day, is "
            "therefore a real sub-population and the refusal of closure stands. The median dog's "
            "backbone, inverted from a 21-day median time to response, is 0.12301-0.18902/day and "
            "clears the corner under every reading of the response criterion."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 17338160 (lomustine + L-asparaginase + prednisone, 31 relapsed or refractory "
                "dogs: 87% overall response, median time to response 21 days); report 157's "
                "surviving corner and its 0.11455/day exit"
            ),
            note=(
                "A hypothesis this report set out to confirm was refuted by its own evidence. The "
                "gap is reported as it stands, with the non-responder stratum named and sized."
            ),
            # No transfer: the response data is canine and first-hand, which is why this claim
            # is DERIVED rather than TRANSFERRED. transferred_value and transferred_from are
            # therefore absent rather than empty -- an empty transfer is still a transfer claim.
            scope="stratum",
            scope_fraction=0.1290322580645161,
            scope_basis=(
                "the 4 of 31 dogs in PMID 17338160 whose burden did not fall under a "
                "nitrosourea-containing protocol, which is the stratum the backbone floor "
                "represents"
            ),
            stipulated_inputs=(
                "that growth continues at the bar during treatment, so gross kill is net plus bar",
                "that a non-responder's net kill is at most zero over the observation interval",
                "that relapsed or refractory disease is the right population for a sanctuary route",
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "backbone", "negative-result", "report-158"),
    )
