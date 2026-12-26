"""Thyroid and pheochromocytoma anchored, a fifth bar contradicted, and CTVT alone (report 357b).

Report 357 left three diseases without a median progression window and, following its own rule,
recorded them as unfinished work rather than impossibility. Two are now anchored. The rule held.

Two more median windows
-----------------------
  - thyroid_carcinoma, PMID 34476889 (Jegatheeson 2022, Vet Comp Oncol): 66 dogs treated with
    radioiodine across two institutions, 18 of them after prior therapy, with a KAPLAN-MEIER
    ESTIMATED MEDIAN PROGRESSION-FREE INTERVAL OF 301 DAYS (95% CI 217 to 578) and overall survival
    564 days. The overall response rate was 35.3%. This is the explicit median the earlier searches
    never reached: PMID 10844970 (Theon 2000), a prospective trial in 25 dogs with UNRESECTABLE
    disease given 48 Gy, reports progression-free survival RATES of 80% at one year and 72% at three
    -- the median is not reached there, which is why that paper cannot serve as the anchor.
  - pheochromocytoma, PMID 39973216 (Chalfon 2025, J Small Anim Pract): 16 dogs with high-risk
    adrenal tumours of which TEN WERE PHEOCHROMOCYTOMAS, all treated with toceranib in the
    MACROSCOPIC setting, meaning inoperable or metastatic disease. MEDIAN PROGRESSION-FREE SURVIVAL
    TIME FOR THE PHEOCHROMOCYTOMA DOGS WAS 112 DAYS, with clinical benefit in 80% and a median time
    to progression of 176.5 days among the four with stable disease. PMID 30176869 (Musser 2018)
    corroborates in 5 dogs with inoperable, metastatic or recurrent disease, reporting individual
    progression-free intervals of 61, 36 and 28 weeks plus two of at least 11 and 18 weeks, but
    individual values rather than a median.

A fifth contradicted growth bar
-------------------------------
The pheochromocytoma window is short enough to contradict the disease's assumed growth bar. A
112-day median progression-free survival implies a net progression rate of up to 0.04/day, against
an assumed bar of 0.02/day -- a factor of two. This joins histiocytic sarcoma (report 348, 2.11x),
gastric intestinal carcinoma (report 352) and the others as a bar the literature does not support.
The verdict survives the contradiction: pheochromocytoma closes on its own program with zero open
routes at every bar from 0.02 to 0.06, with and without the forward layer. Thyroid carcinoma's
301-day window implies net <= 0.01/day against a bar of 0.03 and contradicts nothing.

Why CTVT alone remains, and why it is still not impossible
----------------------------------------------------------
The cohort that progresses EXISTS, which settles the question of principle. PMID 2366223 (Amber
1990, J Vet Intern Med) is a comparative trial in 48 dogs in Zaria, Nigeria, with five arms:

  - 6 UNTREATED CONTROLS in which no spontaneous remission occurred and TUMOUR PROGRESSION WAS NOTED
  - 8 dogs on oral methotrexate with NO therapeutic response in any of the eight
  - 4 dogs on oral cyclophosphamide with NO therapeutic response in any of the four
  - 10 dogs on intravenous cyclophosphamide, 2 of whom reached partial remission
  - 20 dogs on weekly intravenous vincristine, ALL of whom reached complete remission, 1 recurring
    within twelve months

Eighteen dogs across three arms progressed or failed to respond, and the untreated arm progressed
entirely. So a majority-progressing CTVT population is documented. What is missing is the ENDPOINT
SHAPE: the paper reports response at a fixed six-week horizon, not time to an event, so no median can
be extracted from it. PMID 32414469 (Ferreira Bulhosa 2020, Anim Reprod Sci), a prospective trial of
41 characterised dogs with 20 randomised between vincristine and vincristine with ivermectin, has the
same shape -- it reports weeks and sessions until REMISSION, and records that no tumour resistance
developed. PMID 9826280 (Rogers 1998) covers 29 cases including 6 extragenital and 5 metastatic, and
concludes the tumour is often curable even then.

That is the honest residue: for CTVT the population exists and the measurement shape does not. It
remains unfinished work under report 357's rule, not a demonstrated impossibility.

Limitations
-----------
The pheochromocytoma anchor is 10 dogs in a 16-dog study, and its 112-day median is a
progression-free SURVIVAL time, which includes death from any cause. The thyroid anchor mixes
treatment-naive dogs with 18 who had prior therapy, and the paper reports that prior therapy was
associated with a LOWER hazard for progression, so the pooled median is not a clean
treatment-naive figure. Abstracts were read, not full texts. Nothing here changes a closure verdict
or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "A_FIFTH_BAR_IS_CONTRADICTED",
    "THE_PROGRESSING_COHORT_EXISTS_FOR_CTVT",
    "TWO_MORE_MEDIANS",
    "WHY_CTVT_ALONE_REMAINS",
    "LateMedianAnchor",
    "twenty_one_of_twenty_two",
]


@dataclass(frozen=True)
class LateMedianAnchor:
    """A median progression window found in the aggressive or refractory population."""

    disease: str
    pmid: str
    n_dogs: int
    window_days: float
    endpoint: str

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")

    @property
    def net_rate_upper_bound(self) -> float:
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)

    @property
    def contradicts_its_bar(self) -> bool:
        """True when the window implies a net rate the disease's assumed bar cannot accommodate."""
        return self.net_rate_upper_bound > growth_bar_for(self.disease)


TWO_MORE_MEDIANS: tuple[LateMedianAnchor, ...] = (
    LateMedianAnchor(
        "thyroid_carcinoma",
        "34476889",
        66,
        301.0,
        (
            "KAPLAN-MEIER ESTIMATED MEDIAN PROGRESSION-FREE INTERVAL on radioiodine across two "
            "institutions (95% CI 217 to 578), overall survival 564 days, response rate 35.3%; "
            "PMID 10844970 reports progression-free survival RATES of 80% at one year and 72% at "
            "three in 25 unresectable dogs, where the median is NOT reached"
        ),
    ),
    LateMedianAnchor(
        "pheochromocytoma",
        "39973216",
        10,
        112.0,
        (
            "MEDIAN PROGRESSION-FREE SURVIVAL TIME for the TEN PHEOCHROMOCYTOMA dogs of a 16-dog "
            "high-risk adrenal study, all treated with toceranib in the MACROSCOPIC inoperable or "
            "metastatic setting; clinical benefit in 80%, median time to progression 176.5 days "
            "among the four with stable disease; PMID 30176869 corroborates with individual "
            "intervals of 61, 36 and 28 weeks in 5 inoperable or metastatic dogs"
        ),
    ),
)

A_FIFTH_BAR_IS_CONTRADICTED: str = (
    "The pheochromocytoma window is short enough to contradict its own disease's assumed growth bar: "
    "a 112-day median progression-free survival implies a net progression rate of up to 0.04/day "
    "against an assumed bar of 0.02/day, a factor of two. This joins histiocytic sarcoma (report 348, "
    "2.11x) and gastric intestinal carcinoma (report 352) as a bar the literature does not support. "
    "The verdict survives it: pheochromocytoma closes on its own program with zero open routes at "
    "every bar from 0.02 to 0.06, with and without the forward layer. Thyroid carcinoma's 301-day "
    "window implies net at most 0.01/day against a bar of 0.03 and contradicts nothing."
)

#: The question of principle, settled: a majority-progressing CTVT population is documented.
THE_PROGRESSING_COHORT_EXISTS_FOR_CTVT: tuple[str, ...] = (
    (
        "PMID 2366223 (Amber 1990, J Vet Intern Med), a comparative trial in 48 dogs in Zaria, "
        "Nigeria, includes 6 UNTREATED CONTROLS in which no spontaneous remission occurred and "
        "TUMOUR PROGRESSION WAS NOTED, 8 dogs on oral methotrexate with NO therapeutic response in "
        "any of the eight, and 4 on oral cyclophosphamide with NO response in any of the four."
    ),
    (
        "Against those, 10 dogs on intravenous cyclophosphamide gave 2 partial remissions and 20 on "
        "weekly intravenous vincristine ALL reached complete remission, 1 recurring within twelve "
        "months. So eighteen dogs across three arms progressed or failed to respond."
    ),
    (
        "What is missing is the ENDPOINT SHAPE, not the population: the paper reports response at a "
        "fixed six-week horizon rather than time to an event, so no median can be extracted. PMID "
        "32414469 (Ferreira Bulhosa 2020) has the same shape in a prospective trial of 41 "
        "characterised dogs, reporting weeks until REMISSION and recording that no tumour resistance "
        "developed. PMID 9826280 (Rogers 1998) covers 29 cases including 6 extragenital and 5 "
        "metastatic and concludes the tumour is often curable even then."
    ),
)

WHY_CTVT_ALONE_REMAINS: str = (
    "For CTVT the majority-progressing population EXISTS and the measurement shape does not. That "
    "settles the question of principle report 356 got wrong: nothing about the disease forbids a "
    "median, and the untreated arm of PMID 2366223 progressed entirely. The published endpoints are "
    "fixed-horizon response rates and time to REMISSION. Under report 357's rule this is unfinished "
    "work, not a demonstrated impossibility, and it is recorded as the single remaining gap in 22."
)


def twenty_one_of_twenty_two() -> dict:
    """Twenty-one anchored by median progression window; CTVT alone remains."""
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
        "pheochromocytoma",
        "pulmonary_carcinoma",
        "soft_tissue_sarcoma",
        "thyroid_carcinoma",
        "urothelial",
    )
    return {
        "anchored_by_median_window": window,
        "unfinished": ("ctvt",),
        "n_window": len(window),
        "n_unfinished": 1,
        "total": len(window) + 1,
        "newly_anchored_here": tuple(a.disease for a in TWO_MORE_MEDIANS),
        "bars_contradicted_here": tuple(
            a.disease for a in TWO_MORE_MEDIANS if a.contradicts_its_bar
        ),
        "the_finding": (
            "Twenty-one of twenty-two carry a median progression-window anchor. Thyroid carcinoma "
            "(301 days on radioiodine, 66 dogs) and pheochromocytoma (112 days on toceranib in the "
            "macroscopic setting, 10 dogs) were found by searching the refractory population, which "
            "is the move report 357 established. The pheochromocytoma window contradicts that "
            "disease's assumed growth bar twofold, a fifth such contradiction, and the verdict "
            "survives it. CTVT alone remains: its majority-progressing population is documented but "
            "its published endpoints are fixed-horizon response rates, not time to an event."
        ),
    }
