"""Every CTVT therapeutic series reports response; none reports progression. That is systematic.

Report 372 corrected report 371's impossibility claim and diagnosed the missing CTVT anchor as an
ENDPOINT-SHAPE gap: cohorts exist, but they report response at a fixed horizon rather than time to an
event. It called the number RECOVERABLE, since it might sit in Amber's tables.

A seventeenth search angle was tried and the diagnosis now looks stronger than "these particular papers
chose that endpoint". IT IS WHAT THE LITERATURE OF A CURABLE DISEASE LOOKS LIKE.

The seventeenth angle, and how it failed
-----------------------------------------
``find_related_articles`` on the Amber trial (PMID 2366223) returns 100 similar records. The tool offers
no cited-in link, only word-weighted similarity -- and on a 1990 CTVT CHEMOTHERAPY paper that similarity
keys on THE DRUG REGIMEN rather than the disease. Of six records sampled from the list, FOUR WERE HUMAN
ONCOLOGY TRIALS matched on vincristine, cyclophosphamide and methotrexate: bronchogenic carcinoma,
metastatic breast cancer, small-cell lung cancer, and a transplanted canine lymphoma. THE INSTRUMENT
RETRIEVES CO-PRESCRIBED DRUGS, NOT CO-DIAGNOSED DISEASES, which is worth recording because it means a
similarity sweep on any chemotherapy paper will dilute with other diseases on the same regimen.

One genuinely new CTVT record came back
----------------------------------------
PMID 7380719 (Brown 1980, J Am Vet Med Assoc): 30 dogs at two institutions treated with vincristine,
cyclophosphamide and methotrexate, EVALUATED AFTER A MEAN INTERVAL OF 533 DAYS, with 28 of 30 in
COMPLETE REGRESSION, one partial and one minimal. A year and a half of follow-up -- and still a RESPONSE
endpoint. No time to progression.

The pattern, which is the finding
----------------------------------
Five CTVT therapeutic series are now inventoried and EVERY ONE reports response:

  PMID 2366223  (1990) 48 dogs, five arms          response at a fixed six-week horizon
  PMID 7380719  (1980) 30 dogs, two institutions   complete regression at a mean 533 days
  PMID 31620453 (2019) 24 dogs, randomized         weeks to complete response
  PMID 30117719 (2018) 21 dogs, three arms         weeks to complete regression, Kaplan-Meier
  PMID 32414469 (2020) 41 dogs, 20 randomized      weeks and sessions until remission

NOT ONE REPORTS TIME TO PROGRESSION. That is not five independent editorial choices. A CURABLE DISEASE
GENERATES A RESPONSE-SHAPED LITERATURE: investigators measure time to remission because remission is
what happens, and time to progression is measured in diseases that progress. The missing anchor is
therefore a SYSTEMATIC property of the literature of a disease that vincristine cures, not a gap that
any single unread paper is likely to fill.

This does not retract report 372. The number may still sit in Amber's tables, and those tables remain
unreadable from here. What changes is the expected yield of looking: LOW, and for a reason that is
structural rather than accidental.

What would actually settle it
-------------------------------
Only one of two things. Reading Amber's tables, which requires full text this session cannot obtain. Or
the cohort study PMID 39805316 calls for -- prospective, with a time-to-event endpoint, in a population
where some dogs do not receive vincristine. The second is a study design, not a literature search, and
nothing in this package can substitute for it.

CTVT'S ROW STAYS OPEN. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "A_CURABLE_DISEASE_GENERATES_THIS_LITERATURE",
    "ONLY_TWO_THINGS_WOULD_SETTLE_IT",
    "THE_FIVE_THERAPEUTIC_SERIES",
    "THE_SIMILARITY_SEARCH_RETRIEVES_REGIMENS",
    "TherapeuticSeries",
    "a_curable_disease_has_a_response_shaped_literature",
]


@dataclass(frozen=True)
class TherapeuticSeries:
    """One CTVT therapeutic series and the SHAPE of the endpoint it reports.

    The endpoint shape is the field that matters: a series can be large, prospective and randomized and
    still not answer a progression question if it measured response.
    """

    pmid: str
    year: int
    dogs: int
    design: str
    endpoint_shape: str

    def __post_init__(self) -> None:
        if self.dogs <= 0:
            raise ValueError(f"{self.pmid}: a series needs dogs")
        if not self.endpoint_shape.strip():
            raise ValueError(f"{self.pmid}: the endpoint shape is the point; state it")

    @property
    def reports_progression(self) -> bool:
        """Whether the series reports a progression endpoint rather than a response endpoint."""
        return "progression" in self.endpoint_shape.lower()


#: Every CTVT therapeutic series this package has inventoried, with its endpoint shape.
THE_FIVE_THERAPEUTIC_SERIES: tuple[TherapeuticSeries, ...] = (
    TherapeuticSeries(
        pmid="7380719",
        year=1980,
        dogs=30,
        design="two institutions, vincristine with cyclophosphamide and methotrexate",
        endpoint_shape="complete regression assessed at a mean interval of 533 days",
    ),
    TherapeuticSeries(
        pmid="2366223",
        year=1990,
        dogs=48,
        design="five arms including six untreated controls",
        endpoint_shape="response at a fixed six-week horizon",
    ),
    TherapeuticSeries(
        pmid="30117719",
        year=2018,
        dogs=21,
        design="three arms, interferon and vincristine, Kaplan-Meier with Breslow",
        endpoint_shape="weeks to complete regression",
    ),
    TherapeuticSeries(
        pmid="31620453",
        year=2019,
        dogs=24,
        design="randomized, double-blinded, placebo-controlled",
        endpoint_shape="weeks to complete response",
    ),
    TherapeuticSeries(
        pmid="32414469",
        year=2020,
        dogs=41,
        design="prospective, 20 randomized between vincristine and vincristine with ivermectin",
        endpoint_shape="weeks and sessions until remission",
    ),
)

#: What the seventeenth angle actually retrieved.
THE_SIMILARITY_SEARCH_RETRIEVES_REGIMENS: str = (
    "The seventeenth angle was ``find_related_articles`` on the Amber trial. The tool offers NO CITED-IN "
    "LINK, only word-weighted similarity, and on a 1990 CTVT CHEMOTHERAPY paper that similarity keys on "
    "THE DRUG REGIMEN rather than the disease. Of six records sampled from the 100 returned, FOUR WERE "
    "HUMAN ONCOLOGY TRIALS matched on vincristine, cyclophosphamide and methotrexate -- bronchogenic "
    "carcinoma, metastatic breast cancer, small-cell lung cancer -- plus a transplanted canine lymphoma. "
    "THE INSTRUMENT RETRIEVES CO-PRESCRIBED DRUGS, NOT CO-DIAGNOSED DISEASES, so a similarity sweep on "
    "any chemotherapy paper dilutes with other diseases sharing the regimen. One genuinely new CTVT "
    "record did come back: PMID 7380719 (Brown 1980), 30 dogs evaluated after a MEAN INTERVAL OF 533 "
    "DAYS with 28 of 30 in complete regression -- a year and a half of follow-up and STILL A RESPONSE "
    "ENDPOINT."
)

#: The finding itself.
A_CURABLE_DISEASE_GENERATES_THIS_LITERATURE: str = (
    "Five CTVT therapeutic series are now inventoried and EVERY ONE REPORTS RESPONSE: response at a "
    "fixed six-week horizon, complete regression at a mean 533 days, weeks to complete regression, weeks "
    "to complete response, weeks and sessions until remission. NOT ONE REPORTS TIME TO PROGRESSION, and "
    "that is not five independent editorial choices. A CURABLE DISEASE GENERATES A RESPONSE-SHAPED "
    "LITERATURE: investigators measure time to remission because remission is what happens, and time to "
    "progression is measured in diseases that progress. The missing anchor is therefore a SYSTEMATIC "
    "property of the literature of a disease vincristine cures, NOT a gap any single unread paper is "
    "likely to fill. This does not retract report 372 -- the number may still sit in Amber's tables, "
    "which remain unreadable here -- but it lowers the expected yield of looking, FOR A STRUCTURAL "
    "REASON RATHER THAN AN ACCIDENTAL ONE."
)

#: The two things that would settle it, neither available here.
ONLY_TWO_THINGS_WOULD_SETTLE_IT: str = (
    "Only one of two things. READING AMBER'S TABLES, which requires full text this session cannot "
    "obtain. Or THE COHORT STUDY PMID 39805316 CALLS FOR -- prospective, with a time-to-event endpoint, "
    "in a population where some dogs do not receive vincristine. The second is A STUDY DESIGN, NOT A "
    "LITERATURE SEARCH, and nothing in this package can substitute for it. CTVT'S ROW STAYS OPEN at 21 "
    "of 22."
)


def a_curable_disease_has_a_response_shaped_literature() -> dict[str, object]:
    """Report the endpoint-shape inventory and the unchanged row."""
    return {
        "series_inventoried": len(THE_FIVE_THERAPEUTIC_SERIES),
        "dogs_across_the_series": sum(s.dogs for s in THE_FIVE_THERAPEUTIC_SERIES),
        "span_of_years": (
            min(s.year for s in THE_FIVE_THERAPEUTIC_SERIES),
            max(s.year for s in THE_FIVE_THERAPEUTIC_SERIES),
        ),
        "series_reporting_progression": sum(
            1 for s in THE_FIVE_THERAPEUTIC_SERIES if s.reports_progression
        ),
        "every_series_reports_response": not any(
            s.reports_progression for s in THE_FIVE_THERAPEUTIC_SERIES
        ),
        "search_angles_tried": 17,
        "a_cohort_median_was_obtained": False,
        "open_rows": ("ctvt",),
    }
