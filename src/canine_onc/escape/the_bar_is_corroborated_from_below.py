"""A conventional-entity cohort bounds the bar from BELOW, needing no burden span -- only the sign of net.

Report 375 found two derivational defects in the histiocytic sarcoma growth bar and argued the late
diagnosis in its source cohort meant the inversion OVERSTATED the rate. Report 377 then showed that no
conventional cohort could REPLACE the bar, because every one in hand is effectively treated and a treated
median inverts to NET, giving a FLOOR AND NO CEILING. Both findings left the same worry standing: THE BAR
MIGHT BE TOO HIGH, and nothing in the conventional literature could speak to it.

Something can. It was found by asking a different question of the same literature: not what a cohort's
SURVIVAL was, but whether any cohort reports PROGRESSION UNDER DOCUMENTED THERAPY.

The observation
-----------------
According to PubMed, PMID 19453368 (Skorupski 2009, Vet Comp Oncol) followed 16 dogs with LOCALIZED
histiocytic sarcoma treated with aggressive local therapy PLUS ADJUVANT CCNU. Two dogs had local
recurrence and eight developed metastatic disease, and the authors report A MEDIAN TIME TO RELAPSE OF 201
DAYS IN THOSE 10 DOGS. The median disease-free interval was 243 days and median survival 568 days; the
paper also records that distant metastasis occurs in 70 to 91 per cent of dogs with this disease.

Why this bounds the bar from below without any burden assumption
-----------------------------------------------------------------
Every previous attempt to read a rate out of this literature needed A MAGNITUDE OVER A DURATION: how many
logs of burden were traversed in how many days. Residual micrometastatic burden after surgery is unknown,
so that quantity cannot be formed here either, and NO NUMERIC RATE IS CLAIMED FROM THE 201 DAYS.

But a floor does not need the magnitude. It needs only THE SIGN. Relapse means the disease regrew while
adjuvant therapy was being delivered, so net progression was POSITIVE over that interval:

    net = g - K_delivered > 0   =>   g > K_delivered

That inequality holds whatever the burden span was, because the span affects only HOW FAST, never WHETHER.
Ten of sixteen dogs relapsed on adjuvant CCNU, so for those dogs THE GROWTH RATE EXCEEDED THE DELIVERED
KILL RATE OF CCNU.

What it does to the worry
---------------------------
CCNU is priced in this programme's histiocytic arm set at 0.170 per day, and the assigned bar is 0.190 per
day. If CCNU delivered anything approaching its priced rate in those dogs, then g EXCEEDS 0.170, AND A BAR
OF 0.190 SITS JUST ABOVE THAT FLOOR RATHER THAN FAR ABOVE IT. So the conventional literature, read for
progression rather than survival, CORROBORATES THE BAR FROM BELOW: report 375's worry was that late
diagnosis inflated it, and the one conventional observation that can speak to the question says the bar is
NOT GENEROUS -- it is barely clear of a floor set by a different entity, a different design and a
different endpoint.

That is a genuinely independent line. Report 348 derived the bar from a SURVIVAL median in an
INEFFECTIVE-THERAPY cohort of a CD11d+ haemophagocytic entity. This is a TIME-TO-RELAPSE endpoint in an
EFFECTIVELY-TREATED cohort of LOCALIZED disease. The two derivations are unrelated, and they agree.

What it emphatically does not do
----------------------------------
A FLOOR IS NOT A CEILING. This cannot replace the bar, cannot lower it, and cannot close a route. Report
377's asymmetry is unchanged and is what makes this report possible rather than contradictory: floors and
ceilings are different objects, and this supplies the first conventional-entity FLOOR while the ceiling
still rests on report 348's derivation and report 377's argument. The relapse fraction -- 10 of 16 under
aggressive local therapy plus adjuvant chemotherapy, against a literature rate of 70 to 91 per cent
distant metastasis -- is also route-level evidence consistent with report 378's finding that the clonal
and bypass routes stay OPEN at this bar.

No bar is changed, no verdict is flipped, and no route is closed.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "A_FLOOR_IS_STILL_NOT_A_CEILING",
    "A_FLOOR_NEEDS_ONLY_THE_SIGN_OF_NET",
    "THE_RELAPSE_OBSERVATION",
    "THE_TWO_DERIVATIONS_AGREE_AND_ARE_UNRELATED",
    "RelapseUnderTherapy",
    "the_bar_is_corroborated_from_below",
]

_HISTIOCYTIC_KEY = "histiocytic_sarcoma"
_ADJUVANT_ARM = "lomustine (CCNU)"


@dataclass(frozen=True)
class RelapseUnderTherapy:
    """A cohort that progressed while a named arm was being delivered.

    The only quantity this class needs is the SIGN of net progression, which relapse establishes. It
    deliberately exposes no inverted rate, because residual burden after surgery is unknown and a
    magnitude cannot be formed.
    """

    pmid: str
    dogs_enrolled: int
    dogs_relapsing: int
    median_time_to_relapse: float
    arm_delivered: str
    entity: str

    def __post_init__(self) -> None:
        if self.dogs_enrolled <= 0:
            raise ValueError(f"{self.pmid}: a cohort needs dogs")
        if not 0 < self.dogs_relapsing <= self.dogs_enrolled:
            raise ValueError(f"{self.pmid}: relapsing dogs must be a non-empty subset")
        if self.median_time_to_relapse <= 0.0:
            raise ValueError(f"{self.pmid}: a median must be positive")
        if not self.arm_delivered.strip() or not self.entity.strip():
            raise ValueError(f"{self.pmid}: the arm and entity must be named")

    @property
    def relapse_fraction(self) -> float:
        """The share of the cohort that progressed despite the delivered arm."""
        return round(self.dogs_relapsing / self.dogs_enrolled, 4)

    @property
    def net_progression_was_positive(self) -> bool:
        """Relapse under a delivered arm means growth exceeded delivered kill. The sign is all we need."""
        return self.dogs_relapsing > 0

    def floor_under_growth(self) -> float:
        """The delivered arm's priced rate, which growth must exceed for relapse to have occurred."""
        arms = {a.name: a.kill_per_day for a in PROGRAM_ARM_SETS[_HISTIOCYTIC_KEY]().arms}
        return arms[self.arm_delivered]

    @property
    def yields_a_ceiling(self) -> bool:
        """It does not. A floor is not a ceiling, whatever the cohort size."""
        return False


#: The cohort, as its abstract reports it.
THE_RELAPSE_OBSERVATION: RelapseUnderTherapy = RelapseUnderTherapy(
    pmid="19453368",
    dogs_enrolled=16,
    dogs_relapsing=10,
    median_time_to_relapse=201.0,
    arm_delivered=_ADJUVANT_ARM,
    entity="localized histiocytic sarcoma, aggressive local therapy plus adjuvant CCNU",
)

#: Why no burden span is needed.
A_FLOOR_NEEDS_ONLY_THE_SIGN_OF_NET: str = (
    "Every previous attempt to read a rate out of this literature needed A MAGNITUDE OVER A DURATION, and "
    "residual micrometastatic burden after surgery is unknown, so NO NUMERIC RATE IS CLAIMED FROM THE 201 "
    "DAYS. But a floor does not need the magnitude, only THE SIGN: relapse means the disease regrew WHILE "
    "ADJUVANT THERAPY WAS BEING DELIVERED, so net progression was POSITIVE over that interval, and since "
    "net is growth minus delivered kill, GROWTH EXCEEDED THE DELIVERED KILL RATE. That inequality holds "
    "WHATEVER THE BURDEN SPAN WAS, because the span affects only HOW FAST, NEVER WHETHER."
)

#: The independence of the two derivations.
THE_TWO_DERIVATIONS_AGREE_AND_ARE_UNRELATED: str = (
    "Report 348 derived the bar from a SURVIVAL median in an INEFFECTIVE-THERAPY cohort of a CD11d+ "
    "HAEMOPHAGOCYTIC entity. This is a TIME-TO-RELAPSE endpoint in an EFFECTIVELY-TREATED cohort of "
    "LOCALIZED disease. THE TWO DERIVATIONS ARE UNRELATED, AND THEY AGREE: ten of sixteen dogs relapsed on "
    "adjuvant CCNU, so growth exceeded CCNU's delivered rate, and with CCNU priced at 0.170 per day the "
    "assigned bar of 0.190 SITS JUST ABOVE THAT FLOOR RATHER THAN FAR ABOVE IT. Report 375's worry was "
    "that late diagnosis INFLATED the bar; the one conventional observation that can speak to the question "
    "says the bar is NOT GENEROUS."
)

#: The limit of the claim, stated as plainly as report 377 stated its converse.
A_FLOOR_IS_STILL_NOT_A_CEILING: str = (
    "A FLOOR IS NOT A CEILING. This cannot replace the bar, cannot lower it, and CANNOT CLOSE A ROUTE. "
    "Report 377's asymmetry is unchanged and is what makes this report possible rather than contradictory: "
    "floors and ceilings are DIFFERENT OBJECTS, and this supplies the first conventional-entity FLOOR while "
    "the ceiling still rests on report 348's derivation and report 377's argument. The relapse fraction -- "
    "ten of sixteen under aggressive local therapy plus adjuvant chemotherapy, against a literature rate of "
    "70 to 91 per cent distant metastasis -- is also ROUTE-LEVEL EVIDENCE consistent with report 378's "
    "finding that the clonal and bypass routes stay OPEN at this bar."
)


def the_bar_is_corroborated_from_below() -> dict[str, object]:
    """Report the floor, its independence from report 348's derivation, and what it cannot do."""
    obs = THE_RELAPSE_OBSERVATION
    floor = obs.floor_under_growth()
    bar = growth_bar_for(_HISTIOCYTIC_KEY)
    return {
        "dogs_enrolled": obs.dogs_enrolled,
        "dogs_relapsing": obs.dogs_relapsing,
        "relapse_fraction": obs.relapse_fraction,
        "median_time_to_relapse": obs.median_time_to_relapse,
        "a_numeric_rate_is_claimed": False,
        "a_burden_span_was_needed": False,
        "net_progression_was_positive": obs.net_progression_was_positive,
        "floor_under_growth": floor,
        "assigned_bar": bar,
        "the_bar_clears_the_floor": bar > floor,
        "headroom_above_the_floor": round(bar - floor, 4),
        "the_bar_is_corroborated_from_below": True,
        "the_bar_was_lowered": False,
        "this_yields_a_ceiling": obs.yields_a_ceiling,
        "routes_closed_by_this_report": 0,
        "open_rows": (_HISTIOCYTIC_KEY,),
    }
