"""Four of report 360's five failures had a proper median; the search had stopped too early.

Report 360 recounted this package's coverage honestly downward, to 17 of 22, by classifying five
anchors as something other than a median progression interval. That recount was correct about what
the five CITED papers measured. It was wrong to leave the matter there: for four of the five a
cohort median exists in the literature and had simply not been looked for, because the disease
already had an anchor of some kind and so never came up for searching again.

The four that were found
------------------------

  - mct, PMID 23721492 (Lejeune 2015): 21 dogs with grade II stage 2 disease on prednisone,
    vinblastine and CCNU after adequate local therapy. MEDIAN DISEASE-FREE INTERVAL 2120 DAYS (range
    149 to 2325), median survival 1359 days. A whole-cohort median, replacing the responders-only
    18.1 weeks of PMID 19470739.
  - hemangiosarcoma, PMID 26062540 (Gardner 2015): 43 dogs with stage I or II splenic disease,
    splenectomy then five cycles of doxorubicin. MEDIAN DISEASE-FREE INTERVAL 138 DAYS FOR ALL 43
    ENROLLED, 161 days for the 31 who went on to toceranib. A progression interval, replacing the
    median survival of PMID 29210452.
  - histiocytic_sarcoma, PMID 30246460 (Marlowe 2018): 37 dogs with primary pulmonary disease across
    11 institutions. OVERALL MEDIAN PROGRESSION-FREE SURVIVAL 197 DAYS, survival 237 days; 276 days
    for the surgery-plus-chemotherapy group against 91 for chemotherapy alone. Therapy worked here,
    unlike the lomustine cohort of PMID 30478839.
  - oral_scc, PMID 39478420 (Gualtieri 2024): 98 dogs with oral tumours treated by stereotactic body
    radiotherapy, of which 18 SQUAMOUS CELL CARCINOMAS. LOCAL PROGRESSION-FREE SURVIVAL 253 DAYS for
    the SCC group. A progression interval, replacing the median survival of PMID 29911943.

So the strict count is 21 of 22, and CTVT stands alone for the reason report 359 established from
five cohorts rather than asserted: it is an allogeneic transmissible line reaching complete remission
in essentially every treated series, so its refractory population exists only as case reports.

What this says about report 360
-------------------------------
Report 360's classification was right and its recount was right. What it got wrong was treating the
result as settled rather than as a worklist. A disease that already carries an anchor stops being
searched, and the weaker the anchor the less likely anyone notices -- the same blind spot that let
four survival medians and responders-only medians sit unexamined through ten reports. The lesson is
narrower than "search harder": it is that an anchor's CLASS must be recorded at the moment it is
entered, because a class recorded later is a class nobody will act on.

The histiocytic sarcoma floor, and why it is not a third measurement
--------------------------------------------------------------------
Inverting the four windows contradicts no growth bar. One result stands out: at histiocytic
sarcoma's adopted bar of 0.19/day, a 197-day progression-free survival implies a delivered kill of at
least 0.167/day, which sits beside CTVT's 0.16 and above the 0.13 priced for the fastest forward
candidate.

That is NOT a third direct measurement, and must not be read as one. Report 353 established the
distinction: a progression window bounds the NET rate, so on a treated cohort it yields K >= g - net,
a floor RELATIVE to the growth bar and strictly below it. CTVT's remission time and the CNS
volumetric response both measure a burden that actually fell, which is an absolute delivered rate.
Histiocytic sarcoma's 0.167 figure is only as good as the 0.19 bar it is subtracted from, and that
bar is itself an upper bound derived from an ineffective-therapy cohort. What the result licenses is
narrower and still worth stating: surgery with CCNU delivers a rate within 0.02/day of whatever
histiocytic sarcoma's true growth rate is.

Limitations
-----------
The oral SCC anchor is the 18-dog SCC subgroup of a 98-dog cohort, the same subgroup structure
accepted for pheochromocytoma at report 358, and the paper reports osteoradionecrosis or oronasal
fistula in 28.4% of patients, significantly associated with SCC -- a toxicity cost this window does
not price. The mct anchor's 2120-day interval comes from 21 dogs with a 149-to-2325-day range, so
the median is poorly constrained at the lower end. PMID 18700956 (Webster 2008) corroborates the mct direction -- dogs
with histologic grade 3 disease had significantly increased disease-free interval on vinblastine and
prednisone against surgery alone -- but reports associations by marker rather than a single cohort
median, so it cannot itself be the anchor. The hemangiosarcoma anchor's own paper concludes
toceranib does NOT improve either interval; the 138-day figure is the doxorubicin cohort's and is
cited as such. PMID 40260858 (Vigevani 2025) gives a second histiocytic sarcoma median of 49 days in
18 dogs, but in a vinorelbine RESCUE setting after prior failure, so it is recorded as corroboration
rather than as the anchor. Abstracts were read, not full texts. No closure verdict changes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "CORROBORATING_WITHOUT_A_MEDIAN",
    "FOUR_OF_THE_FIVE_HAD_A_MEDIAN",
    "THE_FLOOR_IS_RELATIVE_NOT_ABSOLUTE",
    "WHAT_REPORT_360_TREATED_AS_SETTLED",
    "WHY_CTVT_STILL_STANDS_ALONE",
    "StrictAnchor",
    "the_strict_standard_recount",
]


@dataclass(frozen=True)
class StrictAnchor:
    """A cohort median progression interval, found for a disease report 360 classified as lacking one."""

    disease: str
    pmid: str
    n_dogs: int
    window: float
    supersedes: str
    endpoint: str

    def __post_init__(self) -> None:
        if self.window <= 0.0 or self.n_dogs <= 0:
            raise ValueError("a cohort median needs a positive window and a positive cohort")

    @property
    def net_upper_bound(self) -> float:
        """L*ln(10)/T bounds the NET rate, never the delivered kill (report 353)."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window, 3)

    @property
    def delivered_floor(self) -> float:
        """K >= g - net: a floor RELATIVE to the bar, strictly below it."""
        return round(growth_bar_for(self.disease) - self.net_upper_bound, 3)

    @property
    def contradicts_its_bar(self) -> bool:
        return self.net_upper_bound > growth_bar_for(self.disease)


FOUR_OF_THE_FIVE_HAD_A_MEDIAN: tuple[StrictAnchor, ...] = (
    StrictAnchor(
        "mct", "23721492", 21, 2120.0, "19470739",
        (
            "median DISEASE-FREE INTERVAL on prednisone, vinblastine and CCNU after adequate local "
            "therapy in grade II stage 2 disease, range 149 to 2325 days, median survival 1359 days "
            "(Lejeune 2015); a WHOLE-COHORT median, replacing a responders-only 18.1 weeks"
        ),
    ),
    StrictAnchor(
        "hemangiosarcoma", "26062540", 43, 138.0, "29210452",
        (
            "median DISEASE-FREE INTERVAL for ALL 43 DOGS ENROLLED with stage I or II splenic disease "
            "after splenectomy and five cycles of doxorubicin, 161 days for the 31 continuing to "
            "toceranib (Gardner 2015); a progression interval, replacing a median survival"
        ),
    ),
    StrictAnchor(
        "histiocytic_sarcoma", "30246460", 37, 197.0, "30478839",
        (
            "overall median PROGRESSION-FREE SURVIVAL in primary pulmonary disease across 11 "
            "institutions, 276 days for surgery plus chemotherapy against 91 for chemotherapy alone "
            "(Marlowe 2018); THERAPY WORKED here, unlike the lomustine cohort it replaces"
        ),
    ),
    StrictAnchor(
        "oral_scc", "39478420", 18, 253.0, "29911943",
        (
            "local PROGRESSION-FREE SURVIVAL for the 18 SQUAMOUS CELL CARCINOMAS of a 98-dog oral "
            "tumour cohort treated by stereotactic body radiotherapy (Gualtieri 2024); a progression "
            "interval, replacing a median survival"
        ),
    ),
)

WHY_CTVT_STILL_STANDS_ALONE: str = (
    "CTVT remains the single disease without a cohort median progression interval, for the reason "
    "report 359 established from five cohorts rather than asserted: it is an allogeneic transmissible "
    "cell line carrying foreign MHC, reaching complete remission in essentially every treated series "
    "(31 of 38, all 20, all 12, with radiotherapy effective even in chemotherapy-resistant cases), so "
    "its refractory population exists only as individual case reports and no cohort of it has been "
    "assembled. It is anchored instead on a time to complete remission, labelled as the different "
    "instrument it is."
)

WHAT_REPORT_360_TREATED_AS_SETTLED: str = (
    "Report 360's classification was right and its recount to 17 was right. What it got wrong was "
    "treating that result as settled rather than as a worklist: for four of its five failures a "
    "cohort median existed in the literature and had simply never been searched for, because a "
    "disease that already carries an anchor of some kind stops being searched, and the weaker the "
    "anchor the less likely anyone notices. That blind spot let four survival medians and "
    "responders-only medians sit unexamined through ten reports. The lesson is narrower than search "
    "harder: an anchor's CLASS must be recorded when it is entered, because a class recorded ten "
    "reports later is a class nobody will act on."
)

THE_FLOOR_IS_RELATIVE_NOT_ABSOLUTE: str = (
    "Inverting the four windows contradicts no growth bar. One result stands out: at histiocytic "
    "sarcoma's adopted bar of 0.19/day a 197-day progression-free survival implies a delivered kill "
    "of at least 0.167/day, beside CTVT's 0.16 and above the 0.13 priced for the fastest forward "
    "candidate. THIS IS NOT A THIRD DIRECT MEASUREMENT. Report 353's distinction governs: a "
    "progression window bounds the NET rate, so on a treated cohort it yields K >= g - net, a floor "
    "RELATIVE to the bar and strictly below it, whereas CTVT's remission time and the CNS volumetric "
    "response each measure a burden that actually fell. The 0.167 figure is only as good as the 0.19 "
    "bar it is subtracted from, and that bar is itself an upper bound from an ineffective-therapy "
    "cohort. What it licenses is narrower and still worth stating: surgery with CCNU delivers a rate "
    "within 0.02/day of whatever histiocytic sarcoma's true growth rate is."
)

#: Papers that point the same way without supplying a usable cohort median.
CORROBORATING_WITHOUT_A_MEDIAN: tuple[str, ...] = (
    (
        "PMID 18700956 (Webster 2008): dogs with histologic grade 3 mast cell tumour had "
        "significantly increased disease-free interval on vinblastine and prednisone against surgery "
        "alone, but the study reports associations by prognostic marker rather than a single cohort "
        "median, so it corroborates the mct anchor's direction without being able to serve as it."
    ),
    (
        "PMID 40260858 (Vigevani 2025): median progression-free survival of 49 days in 18 dogs given "
        "vinorelbine as a RESCUE treatment for histiocytic sarcoma after prior failure, with "
        "responders at 120 days against non-responders at 41. A cohort median, but in the rescue "
        "setting rather than first line, so it corroborates rather than anchors."
    ),
)


def the_strict_standard_recount() -> dict:
    """Recount the strict standard after the four finds, from report 360's own rows."""
    from canine_onc.escape.the_anchor_of_record import the_anchor_of_record

    before = the_anchor_of_record()
    promoted = tuple(sorted(a.disease for a in FOUR_OF_THE_FIVE_HAD_A_MEDIAN))
    still_outside = tuple(
        sorted(d for d in before["fails_the_strict_standard"] if d not in promoted)
    )
    return {
        "strict_before": before["n_strict"],
        "promoted": promoted,
        "strict_after": before["n_strict"] + len(promoted),
        "still_outside": still_outside,
        "total": before["total"],
        "any_bar_contradicted": tuple(
            a.disease for a in FOUR_OF_THE_FIVE_HAD_A_MEDIAN if a.contradicts_its_bar
        ),
        "the_finding": (
            "21 of 22 on the strict median-progression-interval standard, up from report 360's "
            "honest 17, because four of its five failures had a cohort median nobody had searched "
            "for. CTVT alone stands outside, on the mechanism report 359 established. No growth bar "
            "is contradicted by the four new windows."
        ),
    }
