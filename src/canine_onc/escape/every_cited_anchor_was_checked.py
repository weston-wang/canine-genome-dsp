"""Every cited anchor read, not counted (report 350).

Report 347 reported that four arms of eighty carry an anchor with a progression window, and
report 349 measured those four and found the repricing not load-bearing. Both treated "four" as a
fact. It was not established: report 347 FOUND four, and nothing had checked the other arms. This
report reads all 34 distinct PMIDs the 80 program arms cite and records what each actually reports.

What the reading found
----------------------
**Three more usable windows**, taking the testable set from four arms to seven:

  - insulinoma, PMID 32558184 (Cleland 2021, Vet Comp Oncol): 49 dogs, surgical series, median
    overall euglycaemic time -- surgery to first recurrence of hypoglycaemia -- of 424 days.
  - hemangiosarcoma, PMID 29210452 (Bray 2018, J Small Anim Pract): 15 dogs on continuous
    thalidomide after splenectomy, median survival 172 days (95% CI 93-250).
  - lymphoma, PMID 32064697 (Cawley 2020, J Vet Intern Med): 52 dogs, rabacfosadine with
    L-asparaginase, median progression-free survival 63 days, 144 days in the complete-response
    subgroup.

Most of the rest genuinely carry no window, and now that is a measured statement rather than an
assumption: they report response or clinical-benefit rates (PMID 34580111, PMID 39805316), a
median that was NOT REACHED (PMID 30663081, PMID 33772819, PMID 22126691), cell-line or xenograft
activity only (PMID 32212266, PMID 30135215, PMID 40988645), mutation prevalence (PMID 31277422),
pharmacodynamic depletion without an efficacy endpoint (PMID 38662527), or patterns of failure
without a time (PMID 33660342).

Three arms described an anchor the paper is not
-----------------------------------------------
This is the defect class report 345 could not reach. That report counted arms with no PMID in
their source. The sharper question is whether an arm's cited paper SUPPORTS what the source says
about it, which a presence check cannot ask. Three did not, and report 350 corrected all three in
place, together with the module docstrings that repeated them:

  - ``oral_scc / definitive radiation`` read "Sharma 2021 canine oral SCC RADIATION". PMID 33772819
    is a SURGERY-ALONE series in JUVENILE dogs -- 25 dogs under two years, no recurrences, median
    disease-specific survival NOT REACHED. Wrong modality and a population that must not be read
    across to adult oral SCC.
  - ``osteosarcoma / L-MTP-PE`` claimed an "improved metastasis-free interval". PMID 7529085
    measured MONOCYTE ACTIVITY IN NORMAL DOGS and reports no tumour outcome of any kind.
  - ``mammary / mastectomy`` read "canine mammary SURGICAL SERIES". PMID 29566609 is an ESR1
    DNA-METHYLATION study of 21 samples with no survival data.

None fabricates a measurement -- every rate was already declared MODELLED -- but each asserts
something about its own anchor that the anchor does not say, which is the citation-fidelity half of
AGENTS.md invariant 1.

The reach limit has no field
----------------------------
Surgical and radiation arms say "reaches only resected tissue" in prose while every trait field
sits at its most effective value: ``quiescent_retention`` and ``adherent_retention`` at 1.0, every
``defeated_by_*`` False, ``rests_on_a_ceiling`` False. The ``Arm`` dataclass has no locoregional
reach field at all -- ``cns_access`` is a sanctuary-specific exception, not a general one. A
therapy that touches only the excised or irradiated field is, in the object, indistinguishable from
one that reaches every cell in the animal. The limitation exists only as prose.

And none of it is load-bearing
------------------------------
Repriced to their anchor-implied bounds, flagged as resting on a ceiling, or cut to a retention of
0.2, these arms move NOTHING: the five diseases holding them open the same seven routes on their
own program and close with the forward layer either way. That is reports 344 and 349's structure
again -- the arms whose provenance is weakest are arms that were not deciding anything. The verdict
is untouched; what was wrong was what three sources said about their papers, and that is now fixed.

Limitations
-----------
Abstracts were read, not full texts, so a window reported only in a results table would have been
missed; where an abstract says a median was not reached, no full text can supply one. The 34 PMIDs
are those cited by program arms, so forward-arm and methodology citations elsewhere in the package
are outside this census. Seven arms of eighty now carry a testable window, which leaves 73 priced
against class or mechanism evidence with no progression endpoint to check them against.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs

__all__ = [
    "ANCHORS_WITHOUT_A_WINDOW",
    "NEWLY_READ_WINDOWS",
    "THE_REACH_LIMIT_HAS_NO_FIELD",
    "THE_SOURCES_THAT_DESCRIBED_ANOTHER_PAPER",
    "ReadAnchor",
    "anchor_implied_bound",
    "the_reading_found_three_more_windows",
]


@dataclass(frozen=True)
class ReadAnchor:
    """A cited paper read for a progression window, with what it actually reports."""

    disease: str
    arm: str
    pmid: str
    window_days: float
    endpoint: str

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")

    @property
    def implied_bound(self) -> float:
        """Delivered rate bounded above by ``L * ln(10) / T``, two-decimal convention."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)


NEWLY_READ_WINDOWS: tuple[ReadAnchor, ...] = (
    ReadAnchor(
        "insulinoma", "surgical partial pancreatectomy", "32558184", 424.0,
        "median overall euglycaemic time, surgery to first recurrence of hypoglycaemia, 49 dogs",
    ),
    ReadAnchor(
        "hemangiosarcoma", "anti-angiogenic therapy (thalidomide class)", "29210452", 172.0,
        "median survival on continuous thalidomide after splenectomy, 15 dogs, 95% CI 93-250 d",
    ),
    ReadAnchor(
        "lymphoma", "L-asparaginase + CB-839", "32064697", 63.0,
        "median progression-free survival, 52 dogs, rabacfosadine with L-asparaginase",
    ),
)

#: What the papers that carry no progression window report instead, by kind.
ANCHORS_WITHOUT_A_WINDOW: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("response or clinical-benefit rate only", ("34580111", "39805316")),
    ("median not reached", ("30663081", "33772819", "22126691")),
    ("cell-line or xenograft activity only", ("32212266", "30135215", "40988645")),
    ("mutation prevalence only", ("31277422",)),
    ("pharmacodynamic endpoint without efficacy", ("38662527",)),
    ("pattern of failure without a time", ("33660342",)),
)

THE_SOURCES_THAT_DESCRIBED_ANOTHER_PAPER: tuple[tuple[str, str, str, str], ...] = (
    (
        "oral_scc", "definitive radiation", "33772819",
        (
            "source read 'canine oral SCC RADIATION'; the paper is a SURGERY-ALONE series "
            "in JUVENILE dogs, 25 under two years, no recurrences, median disease-specific "
            "survival NOT REACHED"
        ),
    ),
    (
        "osteosarcoma", "L-MTP-PE", "7529085",
        (
            "source claimed an 'improved metastasis-free interval'; the paper measured "
            "MONOCYTE ACTIVITY IN NORMAL DOGS and reports no tumour outcome of any kind"
        ),
    ),
    (
        "mammary", "mastectomy / regional excision", "29566609",
        (
            "source read 'canine mammary SURGICAL SERIES'; the paper is an ESR1 "
            "DNA-METHYLATION study of 21 samples with no survival data"
        ),
    ),
)

THE_REACH_LIMIT_HAS_NO_FIELD: str = (
    "Surgical and radiation arms say 'reaches only resected tissue' in prose while every trait "
    "field sits at its most effective value and rests_on_a_ceiling is False. The Arm dataclass has "
    "no locoregional reach field; cns_access is a sanctuary-specific exception, not a general one. "
    "In the object, a therapy confined to the excised field is indistinguishable from one that "
    "reaches every cell. Measured consequence: none, because those arms decide nothing -- but the "
    "limitation is prose, not model, and a later arm priced on it would inherit that."
)


def anchor_implied_bound(pmid: str) -> float:
    """The delivered-rate bound implied by a newly read anchor."""
    for anchor in NEWLY_READ_WINDOWS:
        if anchor.pmid == pmid:
            return anchor.implied_bound
    raise KeyError(f"report 350 read no window for PMID {pmid!r}")


def the_reading_found_three_more_windows() -> dict:
    """The census: what reading every cited anchor added to report 347's four."""
    rows = tuple(
        {
            "disease": a.disease,
            "arm": a.arm,
            "pmid": a.pmid,
            "window_days": a.window_days,
            "implied_bound": a.implied_bound,
            "endpoint": a.endpoint,
        }
        for a in NEWLY_READ_WINDOWS
    )
    without = sum(len(p) for _, p in ANCHORS_WITHOUT_A_WINDOW)
    return {
        "rows": rows,
        "windows_report_347_found": 4,
        "windows_this_reading_added": len(NEWLY_READ_WINDOWS),
        "testable_arms_now": 4 + len(NEWLY_READ_WINDOWS),
        "anchors_without_a_window": without,
        "sources_that_described_another_paper": len(THE_SOURCES_THAT_DESCRIBED_ANOTHER_PAPER),
        "the_finding": (
            "Reading every cited anchor instead of counting them added three windows and found "
            "three sources describing a paper that is not the one they cite. The verdict moves on "
            "neither; the claim level on those three arms does."
        ),
    }
