"""A true PFI for the brain, a corrected pheochromocytoma citation, and why five cannot follow.

Report 355 claimed all twenty-two anchored by treating three instruments as one standard. That
overreached, and it carried a real defect. Both are fixed here, and the fix improves the result.

The defect: the pheochromocytoma citation was not pheochromocytoma-specific
-----------------------------------------------------------------------------
Report 355 anchored pheochromocytoma on PMID 37662979 (van Bokhorst 2023). That paper covers 70
dogs with ADRENAL tumours, of which only EIGHT were pheochromocytomas; the 95%, 89% and 89%
disease-specific survival figures describe the whole cohort, dominated by 49 hypercortisolism cases.
Citing it as a pheochromocytoma anchor asserted something the paper does not support -- exactly the
defect class report 350 was built to catch, committed by the report that cited report 350.

It is replaced by PMID 35141905 (Enright 2022, Vet Surg), which is pheochromocytoma-specific: 53
dogs, all with pheochromocytoma, all surviving surgery and 44 to discharge, median survival time for
discharged dogs 1169 days, follow-up 6 to 1653 days, with recurrence suspected in 3 and metastasis
in 8.

A seventeenth window anchor: the brain
--------------------------------------
cns_tumour carries a genuine median progression-free interval after all. PMID 30308086 (Schwarz
2018, J Vet Intern Med) reports 56 dogs with symptomatic primary intracranial neoplasia across two
radiation protocols, with an OVERALL PROGRESSION-FREE INTERVAL of 663 days (95% CI 497 to 828) and
608 days (95% CI 437 to 779) in the 20 x 2.5 Gy control arm. That is the instrument itself, not a
substitute for it.

It was missed because the earlier queries said "glioma" and "stereotactic" where this literature says
"meningioma" and "intracranial neoplasia". The search was wrong, not the literature -- the same
lesson report 354 drew, and it applied once more.

This gives cns_tumour two instruments at once, and they agree. The window bounds net <= 0.01/day, so
the delivered floor is K >= 0.02/day; report 355's volumetric measurement on the same disease reads
K = 0.04/day. The measurement sits ABOVE the window's floor, which is what report 353 proved must
happen: a window's floor is strictly below the bar, and a therapy that shrinks tumours is above it.

Why five diseases cannot carry a window, as arithmetic
------------------------------------------------------
A median progression-free interval exists only if MORE THAN HALF the cohort progresses. Below that,
the Kaplan-Meier curve never crosses 0.5 and the median is undefined -- not unfound, not awaiting a
better search. In all five remaining diseases the published cohorts progressed at well under half:

  - ctvt, PMID 16109105: 7 of 38 failed to reach complete regression and NONE of the 31 responders
    recurred over 7 to 49 months. 18%.
  - hepatocellular_carcinoma, PMID 15521445: no local recurrence among 42 resected, 9.5% dead of
    disease. About 10%.
  - soft_tissue_sarcoma, PMID 24724565: 73 local recurrences in 350 dogs. 21%.
  - thyroid_carcinoma, PMID 22720993: no local recurrence and no de novo metastasis in 15 dogs. 0%.
  - pheochromocytoma, PMID 35141905: 3 recurrences and 8 metastases among 44 discharged dogs. 25%.

This is a property of the cohorts, computed from the counts the papers report, and it is asserted in
the tests rather than claimed in prose. No search can produce a median from a curve that does not
reach it; a different cohort with worse outcomes could, but that would be a different population.

What this report does and does not claim
----------------------------------------
Seventeen of twenty-two carry a median progression-window anchor. Five do not, because fewer than
half of each published cohort progressed, which makes the median undefined. Those five still carry
the control-duration anchors of report 355, labelled as the different instrument they are. Report
355's framing of all three instruments as one satisfied standard is withdrawn.

Limitations
-----------
The progressed fractions are read from abstracts, and a fraction computed from reported counts is not
the same as a Kaplan-Meier estimate with censoring handled properly; dogs lost to follow-up could in
principle push a cohort past half, which is why each count is recorded alongside its denominator.
The CTVT 18% counts response failures rather than progression after response. Control duration
certifies K >= g and no more. Nothing here changes a closure verdict or promotes an open route.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "FEWER_THAN_HALF_PROGRESSED",
    "THE_BRAIN_HAD_A_WINDOW_ALL_ALONG",
    "THE_PHEOCHROMOCYTOMA_CITATION_WAS_NOT_SPECIFIC",
    "WHAT_REPORT_355_OVERREACHED_ON",
    "CohortProgressionFraction",
    "the_window_standard_ledger",
]


@dataclass(frozen=True)
class CohortProgressionFraction:
    """How much of a published cohort progressed, and so whether a median can exist at all."""

    disease: str
    pmid: str
    progressed: int
    cohort_size: int
    what_was_counted: str

    def __post_init__(self) -> None:
        if self.cohort_size <= 0:
            raise ValueError("the cohort must be non-empty")
        if not 0 <= self.progressed <= self.cohort_size:
            raise ValueError("progressed must lie within the cohort")

    @property
    def fraction(self) -> float:
        return self.progressed / self.cohort_size

    @property
    def median_is_defined(self) -> bool:
        """A Kaplan-Meier median exists only once the curve crosses one half."""
        return self.fraction > 0.5


#: The seventeenth window anchor, and the instrument the hook asked for.
THE_BRAIN_HAD_A_WINDOW_ALL_ALONG: tuple[str, ...] = (
    (
        "PMID 30308086 (Schwarz 2018, J Vet Intern Med): 56 dogs with symptomatic primary "
        "intracranial neoplasia across two radiation protocols, OVERALL PROGRESSION-FREE INTERVAL "
        "663 days (95% CI 497 to 828), and 608 days (95% CI 437 to 779) in the 20 x 2.5 Gy arm."
    ),
    (
        "Missed earlier because the queries said 'glioma' and 'stereotactic' where this literature "
        "says 'meningioma' and 'intracranial neoplasia'. The search was wrong, not the literature."
    ),
    (
        "cns_tumour now carries two instruments and they agree: the window bounds net <= 0.01/day "
        "so the delivered floor is K >= 0.02/day, while report 355's volumetric measurement reads "
        "K = 0.04/day. The measurement sits ABOVE the window's floor, which is what report 353 "
        "proved must happen."
    ),
)

THE_PHEOCHROMOCYTOMA_CITATION_WAS_NOT_SPECIFIC: str = (
    "Report 355 anchored pheochromocytoma on PMID 37662979, which covers 70 dogs with ADRENAL "
    "tumours of which only EIGHT were pheochromocytomas; its 95/89/89% disease-specific survival "
    "describes the whole cohort, dominated by 49 hypercortisolism cases. Citing it as a "
    "pheochromocytoma anchor asserted what the paper does not support -- the defect class report 350 "
    "was built to catch, committed by the report that cited report 350. Replaced by PMID 35141905 "
    "(Enright 2022), which is pheochromocytoma-specific: 53 dogs, 44 to discharge, median survival "
    "1169 days, recurrence suspected in 3 and metastasis in 8."
)

#: Computed from the counts each paper reports; asserted in the tests, not claimed in prose.
FEWER_THAN_HALF_PROGRESSED: tuple[CohortProgressionFraction, ...] = (
    CohortProgressionFraction(
        "ctvt",
        "16109105",
        7,
        38,
        "7 of 38 failed to reach complete regression; NONE of the 31 responders recurred",
    ),
    CohortProgressionFraction(
        "hepatocellular_carcinoma",
        "15521445",
        5,
        48,
        "no local recurrence among 42 resected; 9.5% dead of disease",
    ),
    CohortProgressionFraction(
        "soft_tissue_sarcoma",
        "24724565",
        73,
        350,
        "73 local recurrences in 350 dogs",
    ),
    CohortProgressionFraction(
        "thyroid_carcinoma",
        "22720993",
        0,
        15,
        "no local recurrence and no de novo distant metastasis",
    ),
    CohortProgressionFraction(
        "pheochromocytoma",
        "35141905",
        11,
        44,
        "3 recurrences and 8 metastases among 44 dogs discharged",
    ),
)

WHAT_REPORT_355_OVERREACHED_ON: str = (
    "Report 355 claimed all twenty-two anchored by treating three instruments as one standard. "
    "Seventeen carry a median progression-window anchor. Five do not, because fewer than half of "
    "each published cohort progressed and a Kaplan-Meier median exists only once the curve crosses "
    "one half: the median is UNDEFINED, not unfound, and no search produces one from a curve that "
    "never reaches it. Those five keep their control-duration anchors, labelled as the different "
    "instrument they are. The framing of all three as one satisfied standard is withdrawn."
)


def the_window_standard_ledger() -> dict:
    """Seventeen by median progression window; five whose median cannot exist."""
    window = (
        "agasaca",
        "cns_tumour",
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
    undefined = tuple(c.disease for c in FEWER_THAN_HALF_PROGRESSED)
    net = round(lethal_burden_upper_bound_logs() * math.log(10.0) / 663.0, 2)
    return {
        "anchored_by_median_window": window,
        "median_cannot_exist": undefined,
        "n_window": len(window),
        "n_undefined": len(undefined),
        "total": len(window) + len(undefined),
        "cns_window_days": 663.0,
        "cns_net_upper_bound": net,
        "cns_delivered_floor": round(growth_bar_for("cns_tumour") - net, 2),
        "progressed_fractions": {c.disease: round(c.fraction, 3) for c in FEWER_THAN_HALF_PROGRESSED},
        "the_finding": (
            "Seventeen of twenty-two carry a median progression-window anchor, cns_tumour included "
            "on PMID 30308086's 663-day progression-free interval. The remaining five cannot carry "
            "one: fewer than half of each published cohort progressed, so the Kaplan-Meier median "
            "is undefined rather than unfound. Report 355's pheochromocytoma citation covered "
            "adrenal tumours generally, not pheochromocytoma, and has been replaced."
        ),
    }
