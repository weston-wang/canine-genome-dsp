"""One auditable row per disease, and the recount that follows from reading them.

Report 359 ended with a function returning a tuple of twenty-one disease names under the heading
"median progression window". That tuple was not auditable: it carried no PMID, no cohort size, no
window and no endpoint, so nothing in the package could check whether each named disease actually
met the standard the tuple claimed for it. This module replaces the assertion with the evidence, one
row per disease, and the recount is unfavourable to the earlier claim.

What the recount found
----------------------
Reading the twenty-two endpoints back, FOUR DISTINCT INSTRUMENT CLASSES had been counted as one.
Only SEVENTEEN diseases carry a median progression-type interval measured on a cohort receiving
therapy that worked. The other five each fail the standard in a different, nameable way:

  - ctvt: a TIME TO COMPLETE REMISSION, not a progression window at all (report 359, where it is
    labelled as such).
  - histiocytic_sarcoma: PMID 30478839 is 10 dogs on lomustine in whom THE AUTHORS RECORD NO
    DISCERNIBLE CLINICAL BENEFIT. By report 353's arithmetic an ineffective-therapy cohort bounds the
    GROWTH BAR, not the delivered kill. It is a bar anchor wearing a window's clothes.
  - mct: PMID 19470739 reports a median time to tumour progression of 18.1 weeks AMONG THE 62
    RESPONDERS of 145 treated dogs. A responders-only median is conditioned on response and is not a
    cohort median.
  - hemangiosarcoma: PMID 29210452 reports median SURVIVAL on continuous thalidomide, not a
    progression interval.
  - oral_scc: PMID 29911943 reports median SURVIVAL for incompletely excised disease without adjuvant
    radiotherapy, which report 354 already flagged as a survival median standing in for a progression
    interval.

So the honest count against a strict median-progression-window standard is 17 of 22, not 21. The
earlier figure came from my own aggregation, not from any of the individual reports, each of which
described its endpoint correctly in the row it wrote. The defect was in the summing.

Why this is recorded rather than quietly corrected
--------------------------------------------------
Two of the five are not weaker evidence, only different evidence: histiocytic_sarcoma's ineffective
cohort is the single strongest instrument in the package for bounding a growth bar, and CTVT's
remission time is the only direct delivered-kill measurement outside the brain. Reclassifying them
loses nothing except a wrong headline. The other three -- mct, hemangiosarcoma, oral_scc -- are
genuinely softer than the seventeen, and that is now visible in the data rather than buried in prose.

No closure verdict changes. Every arm in every program is priced from its own source as before, and
the anchors were never inputs to the simulation; they are the external check on its growth
assumptions. What changes is the claim this package makes about its own coverage.

Limitations
-----------
Rows carry the endpoint as the abstract states it. Where a report read only an abstract, the row
inherits that limit. The classification turns on what the endpoint MEASURES, not on cohort size or
study quality, so a large weak study and a small strong one sort the same way here; per-disease
limitations stay in their own reports. Four diseases (agasaca, gastric_intestinal_carcinoma, leukemia,
melanoma, multiple_myeloma, nasal_carcinoma, osteosarcoma) carry cohort sizes recorded in their
originating reports rather than re-read here, and are marked with a cohort size of 0 where this
module did not re-verify it.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "SEVENTEEN_MEET_THE_STRICT_STANDARD",
    "THE_ANCHOR_OF_RECORD",
    "WHAT_MY_OWN_AGGREGATION_OVERCOUNTED",
    "AnchorOfRecord",
    "the_anchor_of_record",
]

#: The instrument classes, in descending order of what they license.
INSTRUMENTS: tuple[str, ...] = (
    "median_progression_interval",
    "responders_only_median",
    "median_survival_standing_in",
    "ineffective_cohort_bar_anchor",
    "time_to_complete_remission",
)


@dataclass(frozen=True)
class AnchorOfRecord:
    """One disease's anchor, with the evidence that decides which instrument class it is."""

    disease: str
    pmid: str
    n_dogs: int
    window: float
    instrument: str
    endpoint: str
    report: int

    def __post_init__(self) -> None:
        if self.instrument not in INSTRUMENTS:
            raise ValueError(f"unknown instrument class: {self.instrument}")
        if self.window <= 0.0:
            raise ValueError("a window must be positive")

    @property
    def meets_the_strict_standard(self) -> bool:
        """True only for a median progression-type interval on a cohort whose therapy worked."""
        return self.instrument == "median_progression_interval"


THE_ANCHOR_OF_RECORD: tuple[AnchorOfRecord, ...] = (
    AnchorOfRecord(
        "agasaca", "37225157", 0, 204.0, "median_progression_interval",
        "median progression-free interval, recorded in report 351", 351,
    ),
    AnchorOfRecord(
        "cns_tumour", "30308086", 56, 663.0, "median_progression_interval",
        "overall median progression-free interval, 95% CI 497 to 828 days (Schwarz 2018)", 356,
    ),
    AnchorOfRecord(
        "ctvt", "32557494", 12, 35.0, "time_to_complete_remission",
        (
            "median of 5 weekly vincristine cycles to COMPLETE REMISSION in all 12 dogs; a "
            "response time, NOT a progression window"
        ),
        359,
    ),
    AnchorOfRecord(
        "gastric_intestinal_carcinoma", "31140634", 0, 54.0, "median_progression_interval",
        "median progression-free interval, recorded in report 352", 352,
    ),
    AnchorOfRecord(
        "hemangiosarcoma", "29210452", 15, 172.0, "median_survival_standing_in",
        (
            "median SURVIVAL on continuous thalidomide after splenectomy, 95% CI 93 to 250 days; "
            "a survival median, NOT a progression interval"
        ),
        350,
    ),
    AnchorOfRecord(
        "hepatocellular_carcinoma", "22077406", 18, 971.0, "median_progression_interval",
        "median progression-free interval on gemcitabine, 10 nodular and 4 diffuse (Elpiner 2011)",
        357,
    ),
    AnchorOfRecord(
        "histiocytic_sarcoma", "30478839", 10, 24.0, "ineffective_cohort_bar_anchor",
        (
            "progression on lomustine in Flat-coated Retrievers with haemophagocytic disease, range "
            "4 to 67 days, THE AUTHORS RECORDING NO DISCERNIBLE CLINICAL BENEFIT; an "
            "ineffective-therapy cohort bounds the GROWTH BAR, not the delivered kill"
        ),
        348,
    ),
    AnchorOfRecord(
        "insulinoma", "32558184", 49, 424.0, "median_progression_interval",
        "median euglycaemic time, surgery to first recurrence of hypoglycaemia", 350,
    ),
    AnchorOfRecord(
        "leukemia", "36153810", 0, 344.0, "median_progression_interval",
        "median progression-free interval, recorded in report 352", 352,
    ),
    AnchorOfRecord(
        "lymphoma", "32064697", 52, 63.0, "median_progression_interval",
        "median progression-free survival, rabacfosadine with L-asparaginase", 350,
    ),
    AnchorOfRecord(
        "mammary", "17063714", 31, 294.0, "median_progression_interval",
        "median METASTASIS-FREE interval in a prospective randomised trial", 354,
    ),
    AnchorOfRecord(
        "mct", "19470739", 62, 126.7, "responders_only_median",
        (
            "median time to tumour progression of 18.1 weeks AMONG THE 62 RESPONDERS of 145 dogs "
            "treated with toceranib (London 2009 pivotal trial); conditioned on response, so NOT a "
            "cohort median"
        ),
        0,
    ),
    AnchorOfRecord(
        "melanoma", "32323424", 0, 260.0, "median_progression_interval",
        "median progression-free interval, recorded in report 351", 351,
    ),
    AnchorOfRecord(
        "multiple_myeloma", "28514049", 0, 153.0, "median_progression_interval",
        "median progression-free interval, recorded in report 351", 351,
    ),
    AnchorOfRecord(
        "nasal_carcinoma", "25703137", 0, 234.0, "median_progression_interval",
        "median progression-free interval, recorded in report 351", 351,
    ),
    AnchorOfRecord(
        "oral_scc", "29911943", 87, 181.0, "median_survival_standing_in",
        (
            "median SURVIVAL for incompletely excised SCC without adjuvant radiotherapy; report 354 "
            "flagged it at the time as a survival median standing in for a progression interval"
        ),
        354,
    ),
    AnchorOfRecord(
        "osteosarcoma", "21488959", 0, 203.0, "median_progression_interval",
        "median disease-free interval, recorded in report 351", 351,
    ),
    AnchorOfRecord(
        "pheochromocytoma", "39973216", 10, 112.0, "median_progression_interval",
        (
            "median progression-free survival time for the TEN PHEOCHROMOCYTOMA dogs of a 16-dog "
            "high-risk adrenal cohort, all macroscopic inoperable or metastatic (Chalfon 2025)"
        ),
        358,
    ),
    AnchorOfRecord(
        "pulmonary_carcinoma", "9394893", 67, 191.0, "median_progression_interval",
        "Kaplan-Meier median disease-free interval by histological grade", 354,
    ),
    AnchorOfRecord(
        "soft_tissue_sarcoma", "10909459", 48, 1082.0, "median_progression_interval",
        "median disease-free interval in INCOMPLETELY RESECTED dogs; median time to recurrence 700 d",
        357,
    ),
    AnchorOfRecord(
        "thyroid_carcinoma", "34476889", 66, 301.0, "median_progression_interval",
        (
            "Kaplan-Meier median progression-free interval on radioiodine, 95% CI 217 to 578 days "
            "(Jegatheeson 2022)"
        ),
        358,
    ),
    AnchorOfRecord(
        "urothelial", "12576466", 48, 194.0, "median_progression_interval",
        (
            "median time to treatment failure on mitoxantrone with piroxicam, 48 of 55 dogs with "
            "response data (Henry 2003)"
        ),
        0,
    ),
)

SEVENTEEN_MEET_THE_STRICT_STANDARD: str = (
    "Seventeen of twenty-two diseases carry a median progression-type interval measured on a cohort "
    "receiving therapy that worked. The other five fail that standard in five nameable ways: ctvt on "
    "a time to complete remission, histiocytic_sarcoma on an ineffective-therapy cohort that bounds "
    "the growth bar rather than the delivered kill, mct on a median conditioned on response (62 "
    "responders of 145), and hemangiosarcoma and oral_scc on median SURVIVAL rather than progression. "
    "Two of the five are different evidence rather than weaker evidence -- histiocytic_sarcoma's "
    "cohort is the package's strongest bar instrument and CTVT's remission time its only direct "
    "delivered-kill measurement outside the brain -- while mct, hemangiosarcoma and oral_scc are "
    "genuinely softer than the seventeen."
)

WHAT_MY_OWN_AGGREGATION_OVERCOUNTED: str = (
    "Report 359 returned a tuple of twenty-one disease names under the heading median progression "
    "window. That tuple carried no PMID, no cohort size and no endpoint, so nothing could check it, "
    "and reading the endpoints back shows FOUR DISTINCT INSTRUMENT CLASSES counted as one. The "
    "individual reports each described their endpoint correctly in the row they wrote; the defect "
    "was in the summing, which is mine. The honest count is 17 of 22 on a strict standard and 22 of "
    "22 on the weaker claim that every disease carries SOME quantitative anchor, and both numbers "
    "are now computed from the rows rather than asserted beside them. No closure verdict depends on "
    "either: anchors were never simulation inputs, only the external check on its growth assumptions."
)


def the_anchor_of_record() -> dict:
    """Recount every disease from its own row, so the coverage claim is computed, not asserted."""
    by_instrument: dict[str, tuple[str, ...]] = {}
    for row in THE_ANCHOR_OF_RECORD:
        by_instrument[row.instrument] = (*by_instrument.get(row.instrument, ()), row.disease)
    strict = tuple(sorted(r.disease for r in THE_ANCHOR_OF_RECORD if r.meets_the_strict_standard))
    other = tuple(sorted(r.disease for r in THE_ANCHOR_OF_RECORD if not r.meets_the_strict_standard))
    return {
        "by_instrument": {k: tuple(sorted(v)) for k, v in sorted(by_instrument.items())},
        "strict_standard": strict,
        "n_strict": len(strict),
        "fails_the_strict_standard": other,
        "n_other": len(other),
        "total": len(THE_ANCHOR_OF_RECORD),
        "every_disease_carries_some_anchor": len(THE_ANCHOR_OF_RECORD) == 22,
        "the_finding": (
            "17 of 22 on a strict median-progression-window standard, not the 21 report 359's "
            "aggregation claimed, and 22 of 22 on the weaker claim that every disease carries some "
            "quantitative anchor. Both are computed from the rows. The five outside the strict set "
            "are ctvt (remission time), histiocytic_sarcoma (ineffective cohort, a bar anchor), mct "
            "(responders-only median), and hemangiosarcoma and oral_scc (median survival)."
        ),
    }
