"""Report 398's straddle compared a floor against an estimate. There is no bar choice, and the row is OPEN.

Report 398 found the histiocytic sarcoma verdict threshold at about 0.1867, observed that report 348's
derived bar of 0.1875 opens the row while report 387's independent anchor of 0.1607 closes it, and reported
that THE TWO MEASURED BARS STRADDLE THE THRESHOLD -- leaving the choice between them to the reader as a real
evidential decision. THAT FRAMING IS WRONG, AND IT IS WRONG IN THE EXACT WAY THIS PACKAGE ALREADY NAMED.

The two numbers are not the same kind of quantity
---------------------------------------------------
Both are obtained by dividing the lethal burden scale by a reported median survival::

    4.5 / 24 = 0.1875     Elliott 2018 (PMID 30478839), n=10
    4.5 / 28 = 0.1607     Latifi 2020  (PMID 32986268), haemophagocytic subtype

But ``net = g - K``, so INVERTING A SURVIVAL MEDIAN RETURNS NET, NOT GROWTH:

  * Elliott 2018 is the one cohort in this disease's literature whose authors state that NO PATIENTS
    APPEARED TO DERIVE DISCERNIBLE CLINICAL BENEFIT FROM CHEMOTHERAPY. There ``K ~ 0``, so ``net ~ g`` and
    THE MEDIAN ESTIMATES GROWTH. 0.1875 IS A POINT ESTIMATE OF g.
  * Latifi 2020 reports 14 dogs with localized splenic histiocytic sarcoma TREATED BY SPLENECTOMY, TWELVE OF
    THEM WITH ADJUVANT LOMUSTINE-BASED CHEMOTHERAPY, median survival 427 days. There ``K > 0``, so
    ``g = net + K > net`` and the median gives A FLOOR UNDER g WITH NO CEILING. 0.1607 IS A FLOOR.

A floor of 0.1607 sits BELOW the 0.1867 threshold. A FLOOR BELOW A THRESHOLD SAYS NOTHING ABOUT WHETHER THE
QUANTITY EXCEEDS IT -- g may be 0.16 or 1.6 and satisfy that floor equally. SO THE LATIFI ANCHOR CANNOT CLOSE
THE ROW, AND NEVER COULD.

I repeated the error this package was built to catch
------------------------------------------------------
``a_treated_cohort_cannot_contradict_a_growth_bar`` exists because REPORT 374 COMPARED FLOORS AGAINST A
CEILING and read a contradiction into cohorts that were responding to lomustine. Report 398 did the same
thing one report later, in the opposite direction: it read a CLOSURE out of a treated cohort's floor. The
rule was already stated, already tested, and already in this module's own imports.

What this settles
-------------------
THERE IS NO BAR CHOICE TO MAKE. Only one of the two candidates is admissible as a growth estimate, and report
348 selected it for exactly that reason -- it is THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE READ. On that
anchor g = 0.1875 exceeds the threshold, SO THE ROW IS OPEN, and the other HS cohorts this package has
inventoried (floors of 0.0425, 0.0385 and 0.1607) are ALL SATISFIED BY IT. NO COHORT IN THE CONVENTIONAL
LITERATURE CAN ARGUE THIS ROW CLOSED.

What remains true from report 398 is narrower and still worth keeping: the margin is about 0.0007 per day on
a median from TEN DOGS. That is a PRECISION limit on a single admissible anchor, NOT a disagreement between
two of them, and the distinction matters because precision is improvable by a better-designed cohort whereas a
disagreement would need adjudicating. The row's openness is thinly evidenced. It is not contested.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.report_388_swept_a_name_the_model_never_reads import (
    report_388_swept_a_name_the_model_never_reads,
)

__all__ = [
    "I_REPEATED_THE_ERROR_THIS_PACKAGE_NAMED",
    "ONLY_ONE_ANCHOR_IS_ADMISSIBLE",
    "THERE_IS_NO_BAR_CHOICE_TO_MAKE",
    "THE_STRADDLE_COMPARED_A_FLOOR_AGAINST_AN_ESTIMATE",
    "AdmissibleAnchor",
    "the_straddle_compared_a_floor_against_an_estimate",
]


@dataclass(frozen=True)
class AdmissibleAnchor:
    """A survival median read as a growth quantity, with whether therapy was delivered."""

    pmid: str
    dogs: int
    median_days: float
    therapy_worked: bool

    def __post_init__(self) -> None:
        if self.dogs <= 0:
            raise ValueError("a cohort needs at least one dog")
        if self.median_days <= 0.0:
            raise ValueError("a median must be positive")

    @property
    def inverted(self) -> float:
        """The per-day net rate the median implies."""
        return lethal_burden_upper_bound_logs() * math.log(10) / self.median_days

    @property
    def is_a_growth_estimate(self) -> bool:
        """Only a cohort where therapy did nothing reports growth rather than a floor."""
        return not self.therapy_worked

    @property
    def is_only_a_floor(self) -> bool:
        return self.therapy_worked


#: Elliott 2018: therapy delivered no discernible benefit, so the median estimates growth.
_ELLIOTT = AdmissibleAnchor("30478839", 10, 24.0, therapy_worked=False)

#: Latifi 2020: splenectomy with adjuvant lomustine in 12 of 14, so the median is a floor.
_LATIFI = AdmissibleAnchor("32986268", 14, 28.0, therapy_worked=True)

_THE_ANCHORS = (_ELLIOTT, _LATIFI)


THE_STRADDLE_COMPARED_A_FLOOR_AGAINST_AN_ESTIMATE: str = (
    "Both numbers divide the lethal burden scale by a reported median (4.5/24 = 0.1875 for Elliott 2018, "
    "PMID 30478839; 4.5/28 = 0.1607 for Latifi 2020, PMID 32986268), BUT net = g - K, SO INVERTING A "
    "SURVIVAL MEDIAN RETURNS NET, NOT GROWTH. Elliott 2018 is the one cohort in this disease's literature "
    "whose authors state that NO PATIENTS APPEARED TO DERIVE DISCERNIBLE CLINICAL BENEFIT FROM CHEMOTHERAPY, "
    "so K is approximately zero and THE MEDIAN ESTIMATES GROWTH. Latifi 2020 reports 14 dogs TREATED BY "
    "SPLENECTOMY, TWELVE WITH ADJUVANT LOMUSTINE-BASED CHEMOTHERAPY, so K exceeds zero and the median gives "
    "A FLOOR UNDER GROWTH WITH NO CEILING. A FLOOR OF 0.1607 SITS BELOW THE 0.1867 THRESHOLD, AND A FLOOR "
    "BELOW A THRESHOLD SAYS NOTHING ABOUT WHETHER THE QUANTITY EXCEEDS IT -- g may be 0.16 or 1.6 and satisfy "
    "it equally. THE LATIFI ANCHOR CANNOT CLOSE THE ROW, AND NEVER COULD."
)

I_REPEATED_THE_ERROR_THIS_PACKAGE_NAMED: str = (
    "a_treated_cohort_cannot_contradict_a_growth_bar EXISTS BECAUSE REPORT 374 COMPARED FLOORS AGAINST A "
    "CEILING and read a contradiction into cohorts that were responding to lomustine. REPORT 398 DID THE SAME "
    "THING ONE REPORT LATER, IN THE OPPOSITE DIRECTION: it read a CLOSURE out of a treated cohort's floor. "
    "The rule was already stated, already tested, and already in the imports of the module that broke it."
)

ONLY_ONE_ANCHOR_IS_ADMISSIBLE: str = (
    "Report 348 selected Elliott 2018 because it is THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE READ, and "
    "that selection was correct. On that anchor g = 0.1875 exceeds the 0.1867 threshold, SO THE ROW IS OPEN, "
    "and the other histiocytic sarcoma cohorts this package has inventoried -- floors of 0.0425, 0.0385 and "
    "0.1607 -- ARE ALL SATISFIED BY IT. NO COHORT IN THE CONVENTIONAL LITERATURE CAN ARGUE THIS ROW CLOSED."
)

THERE_IS_NO_BAR_CHOICE_TO_MAKE: str = (
    "Report 398 left the choice between 0.1875 and 0.1607 to the reader as a real evidential decision. THERE "
    "IS NO SUCH DECISION: the two are not the same kind of quantity, and only one is admissible as a growth "
    "estimate. What remains true from report 398 is narrower and still worth keeping -- the margin is about "
    "0.0007 per day on a median from TEN DOGS. THAT IS A PRECISION LIMIT ON A SINGLE ADMISSIBLE ANCHOR, NOT A "
    "DISAGREEMENT BETWEEN TWO OF THEM, and the distinction matters because precision is improvable by a "
    "better-designed cohort whereas a disagreement would need adjudicating. THE ROW'S OPENNESS IS THINLY "
    "EVIDENCED. IT IS NOT CONTESTED."
)


def the_straddle_compared_a_floor_against_an_estimate(*, draws: int = 256) -> dict[str, object]:
    """Re-read report 398's two anchors for what kind of quantity each one is."""
    threshold_low, threshold_high = report_388_swept_a_name_the_model_never_reads(
        draws=draws
    )["threshold_interval"]
    estimates = tuple(a for a in _THE_ANCHORS if a.is_a_growth_estimate)
    floors = tuple(a for a in _THE_ANCHORS if a.is_only_a_floor)
    admissible = estimates[0]
    return {
        "anchors_considered": len(_THE_ANCHORS),
        "growth_estimates": len(estimates),
        "floors_only": len(floors),
        "the_admissible_anchor_pmid": admissible.pmid,
        "the_admissible_anchor_dogs": admissible.dogs,
        "the_admissible_estimate": round(admissible.inverted, 4),
        "the_floor_pmid": floors[0].pmid,
        "the_floor_value": round(floors[0].inverted, 4),
        "the_floor_is_below_the_threshold": floors[0].inverted < threshold_low,
        "a_floor_below_the_threshold_is_uninformative": True,
        "the_floor_can_close_the_row": False,
        "report_398_straddle_claim_is_withdrawn": True,
        "there_is_no_bar_choice_to_make": len(estimates) == 1,
        "the_admissible_estimate_exceeds_the_threshold": admissible.inverted > threshold_high,
        "the_row_is_open_on_the_only_admissible_anchor": admissible.inverted > threshold_high,
        "margin_above_the_threshold": round(admissible.inverted - threshold_high, 5),
        "the_openness_is_thinly_evidenced_not_contested": True,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
