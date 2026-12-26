"""Report 374's four-way contradiction was a category error. The bar stays, and now for a reason.

Report 374 reported the histiocytic sarcoma bar as CONTRADICTED FOUR WAYS by cohorts bounding net
progression near 0.04 against an assigned 0.19, and declined to change it on grounds of convenience.
Report 375 found two derivational defects in the bar's own source. Taken together they left the bar
standing on caution rather than on argument.

CHECKING WHETHER REPORT 374'S COHORTS CAN BOUND A GROWTH RATE AT ALL REVERSES ITS CENTRAL CLAIM.

What report 353 established about treated cohorts
--------------------------------------------------
Net rate is growth minus delivered kill: ``net = g - K``. Inverting a survival median returns NET.

  * On a cohort where therapy did nothing, ``K ~ 0``, so ``net ~ g``. The median estimates GROWTH.
  * On a cohort where therapy worked, ``K > 0``, so ``g = net + K > net``. The median gives a FLOOR
    UNDER g, and NO CEILING, because nothing in the median bounds K from above.

The bar is a CEILING REQUIREMENT -- an arm must out-kill it. A floor under g cannot contradict a
ceiling. It cannot even constrain it.

What report 374's cohorts actually report
-------------------------------------------
Read for delivered kill rather than for survival, the three cohorts separate completely:

  PMID 17338159 (Skorupski 2007)  n=59, 8 institutions, median 106 days
      CCNU gave AN OVERALL RESPONSE RATE OF 46% in the 56 dogs with gross measurable disease, and the
      authors conclude CCNU IS ACTIVE AGAINST CANINE HISTIOCYTIC SARCOMA. K is substantially above zero.

  PMID 32323304 (Purzycka 2020)   n=30, 2 referral centres, median 117 days
      Lomustine as sole therapy gave PARTIAL RESPONSES IN FIVE OF SIX DOGS IMAGED and clinical
      improvement in ELEVEN OF THIRTEEN, the authors stating RESPONSES TO TREATMENT WERE COMMON. K is
      above zero.

  PMID 30478839 (Elliott 2018)    n=10, median 24 days
      NO PATIENTS APPEARED TO DERIVE DISCERNIBLE CLINICAL BENEFIT FROM CHEMOTHERAPY, and lomustine was
      UNSUCCESSFUL in significantly improving outcome. K is approximately zero.

So two of report 374's three cohorts are ACTIVELY TREATED and supply floors of 0.0425 and 0.0385. BOTH
ARE SATISFIED BY g = 0.19. There is no contradiction, and there never was: a cohort responding to
chemotherapy at 46% cannot report its tumour's untreated growth rate.

The consequence, which runs the other way
-------------------------------------------
Report 348 chose the ONLY cohort of the three in which the authors state the treatment did nothing. That
was not an accident of availability. IT IS THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE READ, and
report 348's description of it as the rarest and most useful of its anchors was exactly right.

It also means THE CONVENTIONAL HISTIOCYTIC SARCOMA LITERATURE CONTAINS NO COHORT THAT COULD REPLACE THE
BAR. Every conventional series this package has inventoried reports responses to lomustine. A
replacement anchor needs an ineffective-therapy or untreated cohort of CD18+ disease, and none is in
hand.

What survives of report 375
-----------------------------
Its ENTITY CONFLATION stands: the bar's cohort is CD11d+ haemophagocytic disease and the key is used for
CD18+ conventional disease. Its LATE-CLOCK defect stands: corticosteroids in all cases before diagnosis.
Both remain reasons the number is imperfect for this key.

What does NOT survive is the numerical support report 374 appeared to give them. The ~0.04 figures were
never evidence that 0.19 is too high. THE DEFECTS ARE REAL AND THE PURPORTED CONTRADICTION IS NOT.

Why the bar is still 0.19, now on argument rather than caution
----------------------------------------------------------------
Lowering it to the 0.04 class would mean READING A GROWTH RATE OFF A COHORT IN WHICH CCNU PRODUCED A 46%
RESPONSE RATE. That is not a conservative choice or a cautious one; it is an arithmetic error. The bar
stays because the only alternative on offer is wrong, not because changing it would be convenient.

HISTIOCYTIC SARCOMA'S SIX ROUTES REMAIN OPEN AT THE ASSIGNED BAR. Twenty-one of twenty-two.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "A_FLOOR_CANNOT_CONTRADICT_A_CEILING",
    "NO_CONVENTIONAL_COHORT_COULD_REPLACE_THE_BAR",
    "REPORT_374_COMPARED_FLOORS_AGAINST_A_CEILING",
    "THE_COHORTS_READ_FOR_DELIVERED_KILL",
    "WHAT_SURVIVES_OF_REPORT_375",
    "CohortReadForKill",
    "a_treated_cohort_cannot_contradict_a_growth_bar",
]


@dataclass(frozen=True)
class CohortReadForKill:
    """One histiocytic sarcoma cohort, read for DELIVERED KILL rather than for survival.

    The decisive field is ``therapy_worked``. A median from a cohort whose therapy worked inverts to a
    net rate strictly below growth, so it floors the growth rate and cannot cap it. A median from a
    cohort whose authors state the therapy did nothing inverts to approximately the growth rate itself.
    """

    pmid: str
    n_dogs: int
    median_days: float
    response_evidence: str
    therapy_worked: bool

    def __post_init__(self) -> None:
        if self.median_days <= 0:
            raise ValueError(f"{self.pmid}: a median must be positive")
        if not self.response_evidence.strip():
            raise ValueError(
                f"{self.pmid}: state the response evidence; it decides what the median means"
            )

    @property
    def inverted_net_rate(self) -> float:
        """What inverting this cohort's median returns: a NET rate, always."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.median_days, 4)

    @property
    def bounds_growth_from(self) -> str:
        """Which side of the growth rate this cohort constrains, if either."""
        return "below, as a floor" if self.therapy_worked else "approximately, as an estimate"

    @property
    def consistent_with_the_assigned_bar(self) -> bool:
        """Whether this cohort is compatible with the assigned bar.

        A floor is compatible whenever it sits at or below the bar; an ineffective-therapy estimate is
        compatible when it lands near it.
        """
        bar = growth_bar_for("histiocytic_sarcoma")
        if self.therapy_worked:
            return self.inverted_net_rate <= bar
        return abs(self.inverted_net_rate - bar) <= 0.01


#: Report 374's three cohorts, re-read for what their therapy actually delivered.
THE_COHORTS_READ_FOR_DELIVERED_KILL: tuple[CohortReadForKill, ...] = (
    CohortReadForKill(
        pmid="17338159",
        n_dogs=59,
        median_days=106.0,
        response_evidence=(
            "CCNU gave AN OVERALL RESPONSE RATE OF 46% in the 56 dogs with gross measurable disease, "
            "and the authors conclude CCNU IS ACTIVE AGAINST CANINE HISTIOCYTIC SARCOMA"
        ),
        therapy_worked=True,
    ),
    CohortReadForKill(
        pmid="32323304",
        n_dogs=30,
        median_days=117.0,
        response_evidence=(
            "lomustine as sole therapy gave PARTIAL RESPONSES IN FIVE OF SIX DOGS IMAGED and clinical "
            "improvement in ELEVEN OF THIRTEEN, the authors stating RESPONSES TO TREATMENT WERE COMMON"
        ),
        therapy_worked=True,
    ),
    CohortReadForKill(
        pmid="30478839",
        n_dogs=10,
        median_days=24.0,
        response_evidence=(
            "NO PATIENTS APPEARED TO DERIVE DISCERNIBLE CLINICAL BENEFIT FROM CHEMOTHERAPY, and "
            "lomustine was UNSUCCESSFUL in significantly improving outcome"
        ),
        therapy_worked=False,
    ),
)

#: The arithmetic, from report 353.
A_FLOOR_CANNOT_CONTRADICT_A_CEILING: str = (
    "Net rate is growth minus delivered kill, so inverting a survival median returns NET. On a cohort "
    "where therapy did nothing, delivered kill is approximately zero and the median ESTIMATES GROWTH. On "
    "a cohort where therapy worked, growth equals net plus delivered kill and therefore EXCEEDS net, so "
    "the median gives A FLOOR UNDER GROWTH AND NO CEILING -- nothing in a survival median bounds the "
    "delivered kill from above. The bar is a CEILING REQUIREMENT, since an arm must out-kill it. A FLOOR "
    "UNDER GROWTH CANNOT CONTRADICT A CEILING ON IT, and cannot even constrain it."
)

#: What report 374 actually did.
REPORT_374_COMPARED_FLOORS_AGAINST_A_CEILING: str = (
    "Report 374 reported the bar CONTRADICTED FOUR WAYS by cohorts bounding net progression near 0.04 "
    "against an assigned 0.19. Two of its three cohorts were ACTIVELY TREATED -- a 46% overall response "
    "rate with the authors concluding the drug is active, and partial responses in five of six dogs "
    "imaged with responses called common -- so their medians supply FLOORS of 0.0425 and 0.0385, BOTH OF "
    "WHICH ARE SATISFIED BY A GROWTH RATE OF 0.19. THERE IS NO CONTRADICTION AND THERE NEVER WAS: a "
    "cohort responding to chemotherapy at 46% cannot report its tumour's untreated growth rate. Report "
    "374's four-way contradiction is WITHDRAWN as a category error."
)

#: The consequence, which runs against lowering the bar.
NO_CONVENTIONAL_COHORT_COULD_REPLACE_THE_BAR: str = (
    "Report 348 chose the ONLY cohort of the three whose authors state the treatment did nothing, and "
    "that was not an accident of availability: IT IS THE ONLY DESIGN FROM WHICH A GROWTH RATE CAN BE "
    "READ, so report 348's description of it as the rarest and most useful of its anchors was exactly "
    "right. It follows that THE CONVENTIONAL HISTIOCYTIC SARCOMA LITERATURE CONTAINS NO COHORT THAT "
    "COULD REPLACE THE BAR, since every conventional series this package has inventoried reports "
    "responses to lomustine. A replacement needs an INEFFECTIVE-THERAPY OR UNTREATED COHORT OF CD18+ "
    "DISEASE, and none is in hand. Lowering the bar to the 0.04 class would mean READING A GROWTH RATE "
    "OFF A COHORT IN WHICH CCNU PRODUCED A 46% RESPONSE RATE, which is not a conservative choice but AN "
    "ARITHMETIC ERROR."
)

#: Which of report 375's findings survive this.
WHAT_SURVIVES_OF_REPORT_375: str = (
    "Its ENTITY CONFLATION STANDS: the bar's cohort is CD11d+ haemophagocytic disease of macrophage "
    "origin while the key is used for CD18+ interstitial dendritic cell disease. Its LATE-CLOCK DEFECT "
    "STANDS: corticosteroids in all cases prior to diagnosis, for a provisional diagnosis of "
    "immune-mediated haemolytic anaemia, so the survival clock starts nearer the lethal burden than the "
    "inversion assumes. BOTH REMAIN REASONS THE NUMBER IS IMPERFECT FOR THIS KEY. What does NOT survive "
    "is the numerical support report 374 appeared to lend them: the 0.04 figures were never evidence "
    "that 0.19 is too high. THE DEFECTS ARE REAL AND THE PURPORTED CONTRADICTION IS NOT."
)


def a_treated_cohort_cannot_contradict_a_growth_bar() -> dict[str, object]:
    """Re-read report 374's cohorts for delivered kill and report what follows."""
    treated = tuple(c for c in THE_COHORTS_READ_FOR_DELIVERED_KILL if c.therapy_worked)
    ineffective = tuple(c for c in THE_COHORTS_READ_FOR_DELIVERED_KILL if not c.therapy_worked)
    return {
        "cohorts_re_read": len(THE_COHORTS_READ_FOR_DELIVERED_KILL),
        "actively_treated": len(treated),
        "therapy_ineffective": len(ineffective),
        "assigned_bar": growth_bar_for("histiocytic_sarcoma"),
        "treated_floors": tuple(c.inverted_net_rate for c in treated),
        "every_treated_cohort_is_consistent_with_the_bar": all(
            c.consistent_with_the_assigned_bar for c in treated
        ),
        "the_ineffective_cohort_estimates_the_bar": all(
            c.consistent_with_the_assigned_bar for c in ineffective
        ),
        "report_374_contradiction_withdrawn": True,
        "report_375_defects_retained": True,
        "bar_was_changed": False,
        "open_rows": ("histiocytic_sarcoma",),
    }
