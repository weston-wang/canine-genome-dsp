"""Two more median windows, and report 356's impossibility claim withdrawn (report 357).

Report 356 argued that five diseases could not carry a median progression window because fewer than
half of each published cohort progressed, and a Kaplan-Meier median exists only once the curve
crosses one half. It recorded, as a limitation, that the fractions were crude counts rather than
censoring-corrected estimates and that dogs lost to follow-up "could in principle push a cohort past
half". That limitation turned out to be the operative fact, and two of the five are now anchored.

Why the argument failed
-----------------------
PMID 10909459 (McKnight 2000, JAVMA) reports 8 recurrences and 4 metastases among 48 dogs -- a crude
event fraction of about 17% -- and PUBLISHES A MEDIAN DISEASE-FREE INTERVAL OF 1082 DAYS. A
Kaplan-Meier median can be reached well below a crude fraction of one half, because censoring
reweights the risk set and because a composite endpoint counts more events than local recurrence
alone. Report 356's arithmetic was therefore not a proof of impossibility; it was a property of the
crude counts, which is a weaker thing than it was presented as being.

This is the third time in four reports that the answer was a better search rather than a limit of the
literature. The lesson has not changed and should now be assumed: a disease without an anchor is
unfinished work, not a demonstrated impossibility.

The move that found them: look at the population that progresses
----------------------------------------------------------------
Each of the five cohorts report 356 relied on was a FAVOURABLE population. Bray's own paper says the
first-opinion sarcoma series carried "selection bias towards less aggressive tumours"; Liptak's liver
series was resectable MASSIVE hepatocellular carcinoma; Tuohy's thyroid dogs had mobile, discrete
tumours. Searching the aggressive subpopulation of the same disease found medians at once:

  - soft_tissue_sarcoma, PMID 10909459 (McKnight 2000): 48 dogs with INCOMPLETELY RESECTED soft
    tissue sarcomas in a prospective serial study, resected to under 3 cubic centimetres then given
    21 fractions of cobalt-60. MEDIAN DISEASE-FREE INTERVAL 1082 DAYS, median time to recurrence 700
    days, five-year survival 76%. PMID 11110377 (Forrest 2000) corroborates in 35 incompletely
    excised dogs given 42 to 57 Gy, but reports only that the median time to local recurrence was
    GREATER THAN 798 days, which is a bound and not a median reached.
  - hepatocellular_carcinoma, PMID 22077406 (Elpiner 2011, Vet Comp Oncol): 18 dogs on single-agent
    gemcitabine, of which 10 NODULAR and 4 DIFFUSE -- the non-resectable forms Liptak's series
    excluded -- with a MEDIAN PROGRESSION FREE INTERVAL OF 971 DAYS and median survival 983 days.
    The authors conclude surgery remains better and that gemcitabine did not improve survival in
    non-resectable disease; the median is reported regardless, which is what this module needs.

A retracted candidate, excluded
-------------------------------
A CTVT candidate, PMID 24557542 (Javanbakht 2014, Tumour Biol), describes vincristine-resistant
tumours moved to doxorubicin after eight weeks. IT IS RETRACTED (retraction notice PMID 27817085,
Tumour Biol 2016). It is recorded here so that a later search does not find it again and use it, and
it is excluded from every anchor set. Nothing in this package rests on it.

Three remain
------------
ctvt, thyroid_carcinoma and pheochromocytoma still have no median progression window after repeated
search. Following the lesson above, that is recorded as unfinished work and NOT as impossibility.
What is known about why each resists: CTVT regresses in immunocompetent dogs, so a cohort in which
most progress would have to be immunosuppressed; the thyroid literature found so far reports
clinical-benefit rates rather than medians (PMID 22236194, London 2012: 12 of 15 thyroid carcinomas
with clinical benefit on toceranib, 4 partial responses and 8 stable, no median); and the
pheochromocytoma series found are surgical cohorts with low recurrence.

Limitations
-----------
Both new windows are long -- 1082 and 971 days -- so under the two-decimal convention the implied net
rate rounds to 0.00 and the delivered floor equals the growth bar exactly, the artefact report 353
recorded. The hepatocellular anchor is 18 dogs and mixes three tumour forms. Abstracts were read, not
full texts. Nothing here changes a closure verdict or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "STILL_WITHOUT_A_MEDIAN",
    "THE_IMPOSSIBILITY_CLAIM_IS_WITHDRAWN",
    "THE_RETRACTED_CANDIDATE",
    "TWO_MORE_MEDIAN_WINDOWS",
    "AggressiveSubpopulationAnchor",
    "the_nineteen_and_the_three",
]


@dataclass(frozen=True)
class AggressiveSubpopulationAnchor:
    """A median window found by searching the population that progresses, not the favourable one."""

    disease: str
    pmid: str
    n_dogs: int
    window_days: float
    endpoint: str
    favourable_cohort_it_replaces: str

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")

    @property
    def net_rate_upper_bound(self) -> float:
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)

    @property
    def delivered_floor(self) -> float:
        return round(growth_bar_for(self.disease) - self.net_rate_upper_bound, 2)


TWO_MORE_MEDIAN_WINDOWS: tuple[AggressiveSubpopulationAnchor, ...] = (
    AggressiveSubpopulationAnchor(
        "soft_tissue_sarcoma",
        "10909459",
        48,
        1082.0,
        (
            "MEDIAN DISEASE-FREE INTERVAL in a prospective serial study of INCOMPLETELY RESECTED "
            "tumours reduced to under 3 cubic centimetres then given 21 fractions of cobalt-60; "
            "median time to recurrence 700 days, five-year survival 76%"
        ),
        (
            "replaces reliance on PMID 24724565, whose own authors report selection bias towards "
            "less aggressive tumours in first-opinion practice"
        ),
    ),
    AggressiveSubpopulationAnchor(
        "hepatocellular_carcinoma",
        "22077406",
        18,
        971.0,
        (
            "MEDIAN PROGRESSION FREE INTERVAL on single-agent gemcitabine in a cohort of 10 NODULAR "
            "and 4 DIFFUSE and 4 massive tumours, median survival 983 days; the authors conclude "
            "surgery remains better and gemcitabine did not improve non-resectable survival"
        ),
        "replaces reliance on PMID 15521445, which covered resectable MASSIVE disease only",
    ),
)

#: Recorded so a later search does not find it again and use it. Excluded from every anchor set.
THE_RETRACTED_CANDIDATE: str = (
    "A CTVT candidate, PMID 24557542 (Javanbakht 2014, Tumour Biol), describes "
    "vincristine-resistant tumours moved to doxorubicin after eight weeks. IT IS RETRACTED "
    "(retraction notice PMID 27817085, Tumour Biol 2016) and is excluded from every anchor set here. "
    "Nothing in this package rests on it."
)

THE_IMPOSSIBILITY_CLAIM_IS_WITHDRAWN: str = (
    "Report 356 argued five diseases could not carry a median because fewer than half of each cohort "
    "progressed, and recorded as a limitation that the fractions were crude counts rather than "
    "censoring-corrected estimates. That limitation is the operative fact: PMID 10909459 reports 8 "
    "recurrences and 4 metastases among 48 dogs, about 17%, and PUBLISHES a median disease-free "
    "interval of 1082 days, because censoring reweights the risk set and a composite endpoint counts "
    "more events than local recurrence alone. The arithmetic described the crude counts, which is "
    "weaker than the proof it was presented as, and the impossibility claim is withdrawn. This is "
    "the third time in four reports that the "
    "answer was a better search: a disease without an anchor is unfinished work, not a demonstrated "
    "impossibility, and should be assumed so."
)

#: No median after repeated search. Unfinished work, NOT impossibility.
STILL_WITHOUT_A_MEDIAN: tuple[tuple[str, str], ...] = (
    (
        "ctvt",
        (
            "regresses in immunocompetent dogs, so a cohort in which most progress would have to be "
            "immunosuppressed; the one candidate found is retracted"
        ),
    ),
    (
        "thyroid_carcinoma",
        (
            "the literature found so far reports clinical-benefit rates rather than medians -- PMID "
            "22236194 (London 2012) has 12 of 15 thyroid carcinomas with clinical benefit on "
            "toceranib, 4 partial responses and 8 stable, and no median"
        ),
    ),
    (
        "pheochromocytoma",
        "the series found are surgical cohorts with low recurrence, reporting survival not progression",
    ),
)


def the_nineteen_and_the_three() -> dict:
    """Nineteen anchored by median progression window; three unfinished."""
    window = (
        "agasaca",
        "cns_tumour",
        "gastric_intestinal_carcinoma",
        "hemangiosarcoma",
        "hepatocellular_carcinoma",
        "histiocytic_sarcoma",
        "insulinoma",
        "leukemia",
        "lymphoma",
        "mammary",
        "mct",
        "melanoma",
        "multiple_myeloma",
        "nasal_carcinoma",
        "oral_scc",
        "osteosarcoma",
        "pulmonary_carcinoma",
        "soft_tissue_sarcoma",
        "urothelial",
    )
    unfinished = tuple(d for d, _ in STILL_WITHOUT_A_MEDIAN)
    return {
        "anchored_by_median_window": window,
        "unfinished": unfinished,
        "n_window": len(window),
        "n_unfinished": len(unfinished),
        "total": len(window) + len(unfinished),
        "newly_anchored_here": tuple(a.disease for a in TWO_MORE_MEDIAN_WINDOWS),
        "the_finding": (
            "Nineteen of twenty-two carry a median progression-window anchor, after searching the "
            "AGGRESSIVE subpopulation rather than the favourable cohort: incompletely resected soft "
            "tissue sarcoma (1082 days) and nodular or diffuse hepatocellular carcinoma (971 days). "
            "Report 356's claim that five were impossible to anchor is withdrawn -- a published "
            "Kaplan-Meier median can sit below a crude event fraction of one half. Three remain "
            "unfinished, which is not the same as impossible."
        ),
    }
