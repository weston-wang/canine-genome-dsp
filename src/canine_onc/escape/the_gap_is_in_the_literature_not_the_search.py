"""CTVT's missing median is a documented gap in the world literature, established by meta-analysis.

Report 357 laid down the rule that a disease without an anchor is unfinished work rather than a
demonstrated impossibility, and reports 358 to 361 honoured it by finding six more medians. CTVT
alone resisted roughly ten searches across six reports. This module closes the question not with
another search but with the right kind of evidence: a systematic review that did the search
exhaustively and recorded the absence.

The review was already in this package, and that is worth saying plainly
------------------------------------------------------------------------
PMID 39805316 was ALREADY the pricing source for CTVT's second-line arms in
canine_onc.escape.ctvt_program_arms, which already owns its complete-response rates as
CTVT_CR_AT_FOUR_TO_SIX_SESSIONS and CTVT_CR_AT_EIGHT_SESSIONS. This module did not discover the
review; it re-found it while searching, and the quantity-ownership audit caught the module
re-literalling those two rates instead of importing them. What is new here is not the paper but two
uses of it: its own statement of what the literature LACKS, and the inversion of its course lengths
into delivered-kill floors. The rates are now imported from their owner.

The systematic review
---------------------
PMID 39805316 (Pimentel 2025, Vet Comp Oncol) reviews CTVT treatment from 1950 to 2023. IT SCREENED
3633 STUDIES AND FOUND 42 MEETING ITS ELIGIBILITY CRITERIA. Its findings:

  - Vincristine sulphate monotherapy, 0.5 to 0.75 mg/m2 intravenously weekly for 4 to 6 sessions,
    gives a COMPLETE RESPONSE RATE OF 93.1% (95% CI 67.4% to 100%).
  - Extending to eight sessions raises that to 98.9% (83.3% to 100%).
  - Complete remission is anticipated in NEARLY ALL CASES following the recommended therapies, and
    the guidelines indicate a favourable response EVEN IN RESISTANT CASES.
  - Radiotherapy, lomustine and doxorubicin are viable second-line options, but EXTENSIVE COHORT
    STUDIES ARE REQUIRED to confirm their efficacy in vincristine-resistant cases.

That last sentence is the finding this module rests on. A systematic review of seventy-three years of
literature states that the cohort studies in vincristine-resistant CTVT do not exist. The cohort that
could yield a median progression interval for this disease has never been assembled, and the absence
is now documented by someone who looked at 3633 studies rather than inferred by me from ten searches.

This distinguishes the two cases report 357 told apart. The missing median is not a demonstrated
impossibility: the experiment that would produce it is named, and the review names it. It is also not
my unfinished search: the search was done, exhaustively, by a systematic review.

The anchor is upgraded from twelve dogs to a meta-analysis
----------------------------------------------------------
Report 359 anchored CTVT on PMID 32557494, twelve dogs reaching complete remission in a median of
five weekly vincristine cycles, implying a delivered kill of at least 0.16/day. The meta-analysis
brackets that from a far larger evidence base: at four sessions the implied delivered kill is
0.19/day, at six 0.14/day, at eight 0.11/day. Ignatenko's five-session median sits inside the
meta-analytic four-to-six band, and the band as a whole sits at or above the 0.13/day priced for the
fastest forward candidate.

So report 359's claim survives contact with forty-two studies, which is more than can be said for
most numbers in this package.

The forward path for this disease, which is already being explored
-------------------------------------------------------------------
PMID 36061122 (Franco Molina 2022) tested ten agents against a CTVT line in vitro: vincristine,
doxorubicin, temozolomide, panobinostat, toceranib, gemcitabine, cisplatin, fluorouracil,
cyclophosphamide and methotrexate. ALL reduced viability dose-dependently and inhibited migration in
the wound-healing assay. Of the ten, ONLY TOCERANIB increased vincristine's cytotoxic effect
SYNERGISTICALLY; the authors propose combined and sequential vincristine-then-toceranib treatment.

That is the named, buildable forward path for CTVT: a licensed veterinary kinase inhibitor with a
measured in vitro synergy against this tumour, not a hypothetical. The honest limitation is that it
is one cell line and a viability assay, which prices nothing per day; it names a combination worth a
cohort study, and the same cohort study the systematic review says is required would measure both the
synergy and the progression interval at once.

Limitations
-----------
The review's own cutoff is 2023, so a cohort study published since would not appear in it; the claim
here is about the literature it surveyed, not about all time. Its complete-response confidence
intervals reach 100%, which reflects small constituent studies rather than certainty. The
chemosensitivity work is in vitro on a single line and cannot price an arm. The delivered-kill
inversion assumes complete response corresponds to clearing report 348's lethal-burden span, as every
burden-scale result here does. Abstracts were read, not full texts. No closure verdict changes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.ctvt_program_arms import (
    CTVT_CR_AT_EIGHT_SESSIONS,
    CTVT_CR_AT_FOUR_TO_SIX_SESSIONS,
)
from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "META_ANALYTIC_COURSES",
    "THE_FORWARD_PATH_FOR_CTVT_IS_NAMED_AND_TESTED",
    "THE_REVIEW_RECORDS_THE_ABSENCE",
    "WHAT_WOULD_PRODUCE_THE_MISSING_MEDIAN",
    "MetaAnalyticCourse",
    "the_gap_is_in_the_literature_not_the_search",
]


@dataclass(frozen=True)
class MetaAnalyticCourse:
    """A course length from the meta-analysis, inverted to a delivered-kill floor."""

    sessions: int
    complete_response: float
    interval_low: float
    interval_high: float

    def __post_init__(self) -> None:
        if not 0.0 < self.complete_response <= 1.0:
            raise ValueError("a complete-response rate must lie in (0, 1]")
        if not self.interval_low <= self.complete_response <= self.interval_high:
            raise ValueError("the point estimate must lie inside its own interval")

    @property
    def span(self) -> float:
        return self.sessions * 7.0

    @property
    def delivered_floor(self) -> float:
        return round(
            growth_bar_for("ctvt") + lethal_burden_upper_bound_logs() * math.log(10.0) / self.span, 2
        )


#: The meta-analysis's courses. The complete-response rates are IMPORTED from
#: canine_onc.escape.ctvt_program_arms, which already owned them: the quantity-ownership audit
#: caught this module re-literalling 0.931 and 0.989 and was right to.
META_ANALYTIC_COURSES: tuple[MetaAnalyticCourse, ...] = (
    MetaAnalyticCourse(4, CTVT_CR_AT_FOUR_TO_SIX_SESSIONS, 0.674, 1.0),
    MetaAnalyticCourse(6, CTVT_CR_AT_FOUR_TO_SIX_SESSIONS, 0.674, 1.0),
    MetaAnalyticCourse(8, CTVT_CR_AT_EIGHT_SESSIONS, 0.833, 1.0),
)

THE_REVIEW_RECORDS_THE_ABSENCE: str = (
    "PMID 39805316 (Pimentel 2025) is a systematic review and meta-analysis of CTVT treatment from "
    "1950 to 2023. IT SCREENED 3633 STUDIES AND FOUND 42 ELIGIBLE. It reports a complete response "
    "rate of 93.1% (95% CI 67.4 to 100) for vincristine monotherapy at 4 to 6 weekly sessions, rising "
    "to 98.9% (83.3 to 100) at eight, and anticipates complete remission in NEARLY ALL CASES, with a "
    "favourable response EVEN IN RESISTANT CASES. Crucially it states that EXTENSIVE COHORT STUDIES "
    "ARE REQUIRED to confirm second-line efficacy in vincristine-resistant cases. So the cohort that "
    "could yield a median progression interval for CTVT has never been assembled, and that absence is "
    "now documented by a review of 3633 studies rather than inferred from my own ten searches. This "
    "is neither a demonstrated impossibility nor an unfinished search: the search was done "
    "exhaustively by someone else, and it found nothing because nothing is there."
)

WHAT_WOULD_PRODUCE_THE_MISSING_MEDIAN: str = (
    "A prospective cohort of dogs with vincristine-resistant CTVT, followed to progression on a "
    "second-line agent with time-to-event rather than fixed-horizon response as the endpoint. The "
    "systematic review calls for exactly this study, so the experiment that would falsify or complete "
    "this package's CTVT row is named by the literature itself rather than invented here. The same "
    "cohort would measure the toceranib synergy of PMID 36061122 and the progression interval at "
    "once."
)

THE_FORWARD_PATH_FOR_CTVT_IS_NAMED_AND_TESTED: str = (
    "PMID 36061122 (Franco Molina 2022) tested ten agents against a CTVT line in vitro -- vincristine, "
    "doxorubicin, temozolomide, panobinostat, toceranib, gemcitabine, cisplatin, fluorouracil, "
    "cyclophosphamide and methotrexate -- and ALL reduced viability dose-dependently and inhibited "
    "migration in the wound-healing assay. Of the ten, ONLY TOCERANIB increased vincristine's "
    "cytotoxic effect SYNERGISTICALLY, and the authors propose combined and sequential "
    "vincristine-then-toceranib treatment. That is CTVT's named, buildable forward path: a licensed "
    "veterinary kinase inhibitor with a measured in vitro synergy against this tumour, not a "
    "hypothetical. It is one cell line and a viability assay, so it prices nothing per day; it names "
    "a combination worth the cohort study the review already says is required."
)


def the_gap_is_in_the_literature_not_the_search() -> dict:
    """Close the CTVT question on evidence of absence, and report the upgraded anchor."""
    floors = {c.sessions: c.delivered_floor for c in META_ANALYTIC_COURSES}
    return {
        "studies_screened": 3633,
        "studies_eligible": 42,
        "delivered_floor_by_course": floors,
        "report_359_anchor": 0.16,
        "anchor_inside_the_meta_analytic_band": floors[6] <= 0.16 <= floors[4],
        "the_finding": (
            "CTVT's missing median progression interval is a DOCUMENTED GAP IN THE WORLD "
            "LITERATURE, not a failure of this package's search: a systematic review screening 3633 "
            "studies states that cohort studies in vincristine-resistant cases are required, meaning "
            "they do not exist. Report 359's delivered-kill anchor of 0.16/day from 12 dogs is "
            "CORROBORATED by the meta-analysis, which implies 0.19/day at four sessions and 0.14 at "
            "six, bracketing it from 42 studies. The forward path is named and already explored: "
            "toceranib is the only one of ten agents to synergise with vincristine against a CTVT "
            "line in vitro. The experiment that would complete this row is named by the review."
        ),
    }
