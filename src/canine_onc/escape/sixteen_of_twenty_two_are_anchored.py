"""Three more anchored, two reclassified, and two that resist (report 354).

Report 353 closed by declaring all twenty-two "accounted for". That quietly replaced the standard:
the work was to ANCHOR them, and thirteen anchored is not twenty-two examined. For most of the nine
I had run a single query apiece, so the failure was the search, not the literature. Searching
properly moves three into the anchored set and reclassifies two more.

Three more anchored
-------------------
  - pulmonary_carcinoma, PMID 9394893 (McNiel 1997, JAVMA): 67 dogs after thoracotomy and
    lobectomy, with Kaplan-Meier median disease-free interval reported BY HISTOLOGIC GRADE -- 493
    days well differentiated, 191 days moderately, 0 days poorly. The moderately differentiated
    figure is taken as the central estimate.
  - mammary, PMID 17063714 (Simon 2006, J Vet Intern Med): 31 dogs in a prospective randomised
    trial of adjuvant doxorubicin or docetaxel for stage II-III invasive disease. The
    recurrence-free interval did not reach a median, but the MEDIAN METASTASIS-FREE INTERVAL was
    294 days. That is the anchor the mammary arm never had; report 350 had to strip its source back
    to a methylation study with no outcome data at all.
  - oral_scc, PMID 29911943 (Riggs 2018, JAVMA): 87 dogs after maxillectomy or mandibulectomy.
    Survival was not reached for squamous cell carcinoma overall, but for INCOMPLETELY EXCISED SCC
    WITHOUT adjuvant radiotherapy the median survival time was 181 days. Read as a window on the
    same footing reports 348 and 351 used for hemangiosarcoma, where therapy fails and death
    follows progression closely. It is a survival median standing in for a progression interval,
    and is labelled as such.

None of the three contradicts its growth bar, and none changes a verdict: pulmonary carcinoma closes
on its own program, mammary and oral SCC open seven routes on theirs and close with the forward
layer, at the nominal bar and at the anchor-implied net rate alike.

Two reclassified: absent because the therapy works
--------------------------------------------------
Searching properly also showed that two of the "wrong shape" failures belong in report 353's other
category, with far better citations than the ones they had:

  - soft_tissue_sarcoma, PMID 24724565 (Bray 2014, Vet Surg): 350 dogs in first-opinion practice.
    Local recurrence in 73 of 350 (20.8%), MEDIAN SURVIVAL NOT REACHED, 70% proportional survival
    at five years. There is no median because most dogs do not progress. This replaces the
    dog-and-cat pooled mean report 351 had to reject.
  - thyroid_carcinoma, PMID 22720993 (Tuohy 2012, JAVMA): 15 dogs after simultaneous bilateral
    thyroid lobectomy. NO local recurrence and NO de novo distant metastasis at any dog's last
    follow-up, median survival 38.3 months, four dogs dead of unrelated causes. This replaces the
    n=1 case report.

Two that resist, with the endpoint named
----------------------------------------
Both were searched repeatedly. In each the published endpoint is simply not a progression interval:

  - cns_tumour. PMID 42043980 (Ruessli 2026, J Vet Intern Med) is the strongest available cohort --
    106 dogs across two randomised trials of ten-fraction definitive radiotherapy, median follow-up
    581 days -- and it reports VOLUMETRIC SHRINKAGE (-39%, -83% and -47% at six months by
    compartment) and neurodisability scores, naming progression-free survival only as the
    traditional measure it sets aside. PMID 32032456 (Monforte Monteiro 2020) reports FREEDOM FROM
    SEIZURES, as means rather than medians, which is a clinical proxy and not tumour progression.
  - pheochromocytoma. PMID 23725435 (Barrera 2013, JAVMA) covers 86 adrenalectomies including 27
    pheochromocytomas, but its endpoint is PERIOPERATIVE mortality -- death within fourteen days --
    and it reports only that long-term survival was possible regardless of tumour type. PMID
    27398811 (Oblak 2016) has nine dogs of mixed histopathology who died of unrelated causes.

Neither is a thin-literature problem and neither is unexamined. The canine literature for these two
measures response and operative risk, not time to progression.

The standard, restated
----------------------
Sixteen of twenty-two anchored. Four absent because the therapy controls the disease, which no
amount of searching can convert into a window. Two whose literature reports another endpoint. That
is the honest end state, and it is reported against the standard that was set rather than one
retrofitted to the result.

Limitations
-----------
Abstracts were read, not full texts. The oral SCC anchor is a survival median used as a progression
window and the pulmonary anchor is grade-stratified, so the single figure chosen for each is a
representative value and not the whole distribution. The mammary anchor is 31 dogs. Nothing here
changes a closure verdict or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs

__all__ = [
    "ANCHORED_AFTER_SEARCHING_PROPERLY",
    "RECLASSIFIED_AS_CONTROLLED",
    "THE_STANDARD_WAS_ANCHORING_NOT_EXAMINING",
    "THE_TWO_THAT_RESIST",
    "LateAnchor",
    "the_final_ledger",
]


@dataclass(frozen=True)
class LateAnchor:
    """A progression window found only after searching a disease properly."""

    disease: str
    pmid: str
    n_dogs: int
    window_days: float
    endpoint: str
    survival_stands_in_for_progression: bool = False

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")

    @property
    def net_rate_upper_bound(self) -> float:
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)


ANCHORED_AFTER_SEARCHING_PROPERLY: tuple[LateAnchor, ...] = (
    LateAnchor(
        "pulmonary_carcinoma",
        "9394893",
        67,
        191.0,
        (
            "Kaplan-Meier median disease-free interval BY HISTOLOGIC GRADE -- 493 d well "
            "differentiated, 191 d moderately, 0 d poorly; the moderately differentiated figure is "
            "the central estimate"
        ),
    ),
    LateAnchor(
        "mammary",
        "17063714",
        31,
        294.0,
        (
            "median METASTASIS-FREE interval in a prospective randomised trial of adjuvant "
            "doxorubicin or docetaxel, stage II-III invasive disease; the recurrence-free interval "
            "did not reach a median"
        ),
    ),
    LateAnchor(
        "oral_scc",
        "29911943",
        87,
        181.0,
        (
            "median SURVIVAL for INCOMPLETELY EXCISED SCC WITHOUT adjuvant radiotherapy, against "
            "2051 d with radiotherapy and a median not reached for SCC overall"
        ),
        survival_stands_in_for_progression=True,
    ),
)

#: Moved into report 353's "the therapy works" category, with better citations than they had.
RECLASSIFIED_AS_CONTROLLED: tuple[tuple[str, str, str], ...] = (
    (
        "soft_tissue_sarcoma",
        "24724565",
        (
            "Bray 2014: 350 dogs in first-opinion practice, local recurrence in 73 of 350 (20.8%), "
            "MEDIAN SURVIVAL NOT REACHED, 70% proportional survival at five years -- no median "
            "because most dogs do not progress; replaces the dog-and-cat pooled mean"
        ),
    ),
    (
        "thyroid_carcinoma",
        "22720993",
        (
            "Tuohy 2012: 15 dogs after simultaneous bilateral thyroid lobectomy, NO local "
            "recurrence and NO de novo distant metastasis at any dog's last follow-up, median "
            "survival 38.3 months, four dead of unrelated causes; replaces the n=1 case report"
        ),
    ),
)

#: Searched repeatedly; in each the published endpoint is not a progression interval.
THE_TWO_THAT_RESIST: tuple[tuple[str, tuple[str, ...], str], ...] = (
    (
        "cns_tumour",
        ("42043980", "32032456"),
        (
            "the strongest cohort, 106 dogs across two randomised radiotherapy trials with a median "
            "follow-up of 581 days, reports VOLUMETRIC SHRINKAGE and neurodisability scores and "
            "names progression-free survival only as the traditional measure it sets aside; the "
            "other reports FREEDOM FROM SEIZURES as means, a clinical proxy and not progression"
        ),
    ),
    (
        "pheochromocytoma",
        ("23725435", "27398811"),
        (
            "86 adrenalectomies including 27 pheochromocytomas, but the endpoint is PERIOPERATIVE "
            "mortality within fourteen days, with only the statement that long-term survival was "
            "possible regardless of tumour type; the other has nine dogs of mixed histopathology "
            "who died of unrelated causes"
        ),
    ),
)

THE_STANDARD_WAS_ANCHORING_NOT_EXAMINING: str = (
    "Report 353 closed by declaring all twenty-two 'accounted for', which replaced the standard: "
    "the work was to ANCHOR them, and thirteen anchored is not twenty-two examined. For most of the "
    "nine a single query had been run, so the failure was the search. Searching properly anchored "
    "three more and reclassified two. The end state is reported against the standard that was set."
)


def the_final_ledger() -> dict:
    """Sixteen anchored, four controlled, two whose literature reports another endpoint."""
    anchored = (
        "agasaca",
        "gastric_intestinal_carcinoma",
        "hemangiosarcoma",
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
        "urothelial",
    )
    controlled = ("ctvt", "hepatocellular_carcinoma", "soft_tissue_sarcoma", "thyroid_carcinoma")
    resist = tuple(d for d, _, _ in THE_TWO_THAT_RESIST)
    return {
        "anchored": anchored,
        "absent_because_the_therapy_works": controlled,
        "endpoint_is_not_a_progression_interval": resist,
        "n_anchored": len(anchored),
        "n_controlled": len(controlled),
        "n_resist": len(resist),
        "total": len(anchored) + len(controlled) + len(resist),
        "newly_anchored_here": tuple(a.disease for a in ANCHORED_AFTER_SEARCHING_PROPERLY),
        "the_finding": (
            "Sixteen of twenty-two anchored, up from thirteen. Four cannot be anchored because the "
            "therapy controls the disease and there is no progression to measure. Two have "
            "literatures that report volumetric response, seizure freedom or perioperative "
            "mortality instead of time to progression. No verdict changes."
        ),
    }
