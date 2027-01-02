"""Twenty-one of twenty-two is a FORWARD-tier claim. With licensed agents alone it is six of twenty-two.

Report 392 found that against histiocytic sarcoma's surviving state the licensed arms deliver less kill than
the growth bar, so 69.2% of the killing comes from agents that do not exist as canine therapeutics. THAT
RAISED A QUESTION ABOUT THE OTHER TWENTY-ONE DISEASES THAT NOBODY HAD ASKED: are they closed with deliverable
agents, or only once the forward candidates are added? Running the same decomposition across the whole
registry answers it, and the answer changes the programme's headline.

The tier audit
----------------
Deciding every disease twice -- once on its licensed arm set, once extended with the forward candidates --
gives:

    closed in the LICENSED tier          6 of 22
    closed in the FORWARD tier          21 of 22
    closed ONLY by forward arms         15 of 22

The six that hold with licensed agents are the CNS tumour, CTVT, leukemia, pheochromocytoma, pulmonary
carcinoma and thyroid carcinoma rows. EVERY OTHER CLOSURE IN THIS PROGRAMME DEPENDS ON AN ARM THAT IS NOT A
CANINE THERAPEUTIC. So the "twenty-one of twenty-two" this programme has been reporting is a FORWARD-TIER
NUMBER, and the deliverable-tier number is SIX.

That is not a defect in the simulation; it is the two-tier design working. Report 333 required
``licensed_only`` and ``with_forward_candidates`` to be reported side by side and never merged, precisely so
this distinction stays visible. WHAT WAS MISSING WAS THE PROGRAMME-WIDE TALLY, and reporting a closure count
without naming its tier let the friendlier tier speak for the pair -- the exact failure report 310 described
between the dynamics and the asserted ledger, repeated one level up.

The same seven routes close everywhere
----------------------------------------
TWELVE diseases share an IDENTICAL open-route signature in the licensed tier -- L1, L3, L5, L6, L7, L8 and
L10 -- eleven of them forward-only closures and the twelfth HISTIOCYTIC SARCOMA ITSELF. All fifteen
forward-only rows fall to zero once the forward layer is added. A uniform signature across twelve
biologically distinct diseases is the pattern this repository already learned to distrust: report 333 recorded that a forward GPX4 arm specified with no vulnerability closed all 119 open
routes across 16 diseases, and the fix was to represent its documented resistance. THE RESIDUAL UNIFORMITY
SAYS THE FORWARD LAYER IS STILL DOING NEARLY ALL THE WORK, UNIFORMLY, AND THAT ITS VULNERABILITY MODELLING
DESERVES THE SAME SCRUTINY THE GPX4 ARM RECEIVED. This report records that as an open methodological concern
rather than resolving it.

Why histiocytic sarcoma is the only row the forward layer cannot close
-----------------------------------------------------------------------
It is not special in kind. ITS LICENSED TIER CARRIES THE SAME SEVEN-ROUTE SIGNATURE as the eleven diseases
the forward layer does close. It is special in MAGNITUDE: its bar is 0.190 per day against a programme median of
0.030, between two and nine times every other row. The forward layer supplies a fixed band of kill, and that
band clears a 0.030 bar comfortably and a 0.190 bar not at all. SO THE LAST OPEN ROW IS THE ROW WITH THE
HIGHEST BAR, WHICH IS WHAT ONE SHOULD EXPECT, AND NOT EVIDENCE OF A DISTINCT BIOLOGY.

No bar is changed, no arm is added, no verdict is flipped, and no route is closed. One headline is corrected.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "THE_HARDEST_ROW_IS_THE_ONE_WITH_THE_HIGHEST_BAR",
    "THE_HEADLINE_IS_A_FORWARD_TIER_CLAIM",
    "THE_LICENSED_TIER_HOLDS_SIX_OF_TWENTY_TWO",
    "THE_SAME_SEVEN_ROUTES_CLOSE_EVERYWHERE",
    "TierVerdict",
    "the_headline_is_a_forward_tier_claim",
]

#: The signature eleven forward-only closures share in the licensed tier.
_THE_UNIFORM_SIGNATURE = ("L1", "L10", "L3", "L5", "L6", "L7", "L8")


@dataclass(frozen=True)
class TierVerdict:
    """One disease decided twice: on licensed arms alone, and with the forward candidates."""

    disease: str
    bar: float
    open_on_licensed: tuple[str, ...]
    open_with_forward: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.disease.strip():
            raise ValueError("a tier verdict must name its disease")
        if self.bar <= 0.0:
            raise ValueError(f"{self.disease}: a bar must be positive")

    @property
    def closed_on_licensed(self) -> bool:
        """Closed with agents that exist as canine therapeutics."""
        return not self.open_on_licensed

    @property
    def closed_with_forward(self) -> bool:
        """Closed once unbuilt proposals are added."""
        return not self.open_with_forward

    @property
    def closed_only_by_forward_arms(self) -> bool:
        """The case this report exists to count."""
        return self.closed_with_forward and not self.closed_on_licensed

    @property
    def carries_the_uniform_signature(self) -> bool:
        """Whether its licensed-tier open set is the one eleven diseases share."""
        return tuple(sorted(self.open_on_licensed)) == tuple(sorted(_THE_UNIFORM_SIGNATURE))


def _audit(draws: int) -> tuple[TierVerdict, ...]:
    out: list[TierVerdict] = []
    for disease in sorted(PROGRAM_ARM_SETS):
        licensed = PROGRAM_ARM_SETS[disease]()
        extended = extend_with_forward_candidates(licensed)
        out.append(
            TierVerdict(
                disease=disease,
                bar=growth_bar_for(disease),
                open_on_licensed=tuple(
                    sorted(
                        k
                        for k, v in derived_route_status(
                            licensed, draws=draws, disease=disease
                        ).items()
                        if v.traversed_in_simulation
                    )
                ),
                open_with_forward=tuple(
                    sorted(
                        k
                        for k, v in derived_route_status(
                            extended, draws=draws, disease=disease
                        ).items()
                        if v.traversed_in_simulation
                    )
                ),
            )
        )
    return tuple(out)


#: The correction to the programme's headline.
THE_HEADLINE_IS_A_FORWARD_TIER_CLAIM: str = (
    "Deciding every disease twice -- once on its licensed arm set, once extended with the forward candidates "
    "-- gives SIX of 22 closed in the LICENSED tier, 21 of 22 closed in the FORWARD tier, and 15 of 22 CLOSED "
    "ONLY BY FORWARD ARMS. So the 'twenty-one of twenty-two' this programme has been reporting is a "
    "FORWARD-TIER NUMBER, AND THE DELIVERABLE-TIER NUMBER IS SIX. EVERY CLOSURE OUTSIDE THOSE SIX DEPENDS ON "
    "AN ARM THAT IS NOT A CANINE THERAPEUTIC."
)

#: Which rows hold without a proposal, and why the gap was invisible.
THE_LICENSED_TIER_HOLDS_SIX_OF_TWENTY_TWO: str = (
    "The six that hold with licensed agents are the CNS tumour, CTVT, leukemia, pheochromocytoma, pulmonary "
    "carcinoma and thyroid carcinoma rows. This is NOT A DEFECT IN THE SIMULATION but the two-tier design "
    "working: report 333 required licensed_only and with_forward_candidates to be reported side by side and "
    "never merged, precisely so the distinction stays visible. WHAT WAS MISSING WAS THE PROGRAMME-WIDE TALLY, "
    "and reporting a closure count without naming its tier let THE FRIENDLIER TIER SPEAK FOR THE PAIR -- the "
    "exact failure report 310 described between the dynamics and the asserted ledger, REPEATED ONE LEVEL UP."
)

#: The methodological concern this audit surfaces and does not resolve.
THE_SAME_SEVEN_ROUTES_CLOSE_EVERYWHERE: str = (
    "TWELVE diseases share an IDENTICAL licensed-tier open-route signature -- L1, L3, L5, L6, L7, L8 and L10 "
    "-- eleven of them forward-only closures and THE TWELFTH HISTIOCYTIC SARCOMA ITSELF. All fifteen "
    "forward-only rows fall to zero once the forward layer is added. A uniform signature across twelve "
    "biologically distinct diseases is the pattern this repository already learned to distrust: report 333 recorded that a forward GPX4 arm specified with no vulnerability closed ALL 119 "
    "OPEN ROUTES ACROSS 16 DISEASES, and the fix was to represent its documented resistance. THE RESIDUAL "
    "UNIFORMITY SAYS THE FORWARD LAYER IS STILL DOING NEARLY ALL THE WORK, UNIFORMLY, AND THAT ITS "
    "VULNERABILITY MODELLING DESERVES THE SAME SCRUTINY THE GPX4 ARM RECEIVED. Recorded here as AN OPEN "
    "METHODOLOGICAL CONCERN RATHER THAN RESOLVED."
)

#: Why the last row is last.
THE_HARDEST_ROW_IS_THE_ONE_WITH_THE_HIGHEST_BAR: str = (
    "Histiocytic sarcoma is NOT SPECIAL IN KIND: ITS LICENSED TIER CARRIES THE SAME SEVEN-ROUTE SIGNATURE as "
    "the eleven diseases the forward layer does close. It is special in MAGNITUDE -- its bar is 0.190 per day "
    "against a programme median of 0.030, between two and nine times every other row. The forward layer "
    "supplies a FIXED BAND of kill, and that band clears a 0.030 bar comfortably and a 0.190 bar not at all. "
    "SO THE LAST OPEN ROW IS THE ROW WITH THE HIGHEST BAR, WHICH IS WHAT ONE SHOULD EXPECT, AND NOT EVIDENCE "
    "OF A DISTINCT BIOLOGY."
)


def the_headline_is_a_forward_tier_claim(*, draws: int = 256) -> dict[str, object]:
    """Decide all 22 diseases in both tiers and report the counts the headline omitted."""
    verdicts = _audit(draws)
    licensed = tuple(v.disease for v in verdicts if v.closed_on_licensed)
    forward = tuple(v.disease for v in verdicts if v.closed_with_forward)
    only_forward = tuple(v.disease for v in verdicts if v.closed_only_by_forward_arms)
    uniform = tuple(v.disease for v in verdicts if v.carries_the_uniform_signature)
    still_open = tuple(v.disease for v in verdicts if not v.closed_with_forward)
    bars = sorted(v.bar for v in verdicts)
    return {
        "diseases_decided": len(verdicts),
        "closed_on_licensed_arms": len(licensed),
        "closed_with_forward_arms": len(forward),
        "closed_only_by_forward_arms": len(only_forward),
        "the_licensed_tier_rows": licensed,
        "the_headline_is_a_forward_tier_number": len(forward) > len(licensed),
        "diseases_sharing_the_uniform_signature": len(uniform),
        "the_uniform_signature": _THE_UNIFORM_SIGNATURE,
        "uniformity_is_resolved_here": False,
        "still_open_in_both_tiers": still_open,
        "the_last_row_has_the_highest_bar": (
            max(verdicts, key=lambda v: v.bar).disease == still_open[0] if still_open else False
        ),
        "highest_bar": bars[-1],
        "median_bar": bars[len(bars) // 2],
        "routes_closed_by_this_report": 0,
        "open_rows": still_open,
    }
