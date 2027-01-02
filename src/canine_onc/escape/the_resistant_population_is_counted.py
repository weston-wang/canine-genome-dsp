"""The CTVT resistant population is counted, and its resistance is M-phase kinetic.

Reports 358 to 364 searched fifteen angles for a CTVT cohort median and closed the list, saying the
accessible instruments were exhausted. That was wrong in one respect worth recording plainly: the
sixteenth angle, PubMed's own RELATED-ARTICLE link from the systematic review, had not been tried.
It returned a hundred CTVT papers, three of them new to this package, and ONE OF THEM IS OPEN ACCESS
AND CONTAINS IN ITS FULL TEXT WHAT EIGHT REPORTS OF ABSTRACT-READING MISSED.

The lesson is narrower than "keep searching": an abstract is a lossy projection of a paper. PMID
40564228's abstract says only that "the number of sessions required for a complete response was not
associated with clinical presentation, breed or size" -- a null result about covariates. Its full
text states the number itself. No amount of re-reading the abstract would have produced it.

What the 131-dog series gives
------------------------------
PMID 40564228 (Pimentel 2025, Animals, PMC12189747) is a retrospective series of 131 CTVT cases at a
Brazilian teaching hospital over 2012 to 2022, of which 85 were treated with weekly vincristine at
0.75 mg/m2 (reduced on grade II to IV neutropenia). Response was scored against the Veterinary
Comparative Oncology Group consensus criteria, and the outcome distribution is reported with
denominators:

  - complete remission in 78 of 85
  - partial remission in 5 of 85
  - stable disease in 2 of 85

THE MEDIAN NUMBER OF SESSIONS TO RESPONSE WAS FOUR (mean 4.5, SD 0.97). At weekly dosing that is a
28-day clearance span, which is the same instrument report 359 used on 12 dogs and a SEVENFOLD LARGER
COHORT. It is still a response-time instrument and not a progression interval, so it does not change
CTVT's standing against the strict standard; it changes the power behind the anchor.

The resistant population, previously named, is now counted
-----------------------------------------------------------
Report 363 named the progressing population properly -- puppies and immunosuppressed dogs -- but
could not count it. This series defines chemoresistance A PRIORI, before looking at outcomes: failure
to achieve complete response after six sessions, or stable disease after four. Against that
definition SEVEN OF 85 DOGS (8.2%) did not reach complete remission on vincristine alone. That is the
refractory denominator the package has lacked.

Every one of them reached complete remission on second line: surgical excision in five (three from
partial remission, two from stable disease), lomustine monotherapy in one, doxorubicin monotherapy in
one. One dog on vincristine plus lomustine RECURRED AT EIGHT MONTHS and reached complete remission
again on retreatment with the same protocol. A single case is not a median, and is reported as one.

The mechanism: a mitotic poison needs mitosis
----------------------------------------------
PMID 40159428 (Pimentel 2025, Vet Comp Oncol) scored 40 CTVT cases for cytological predictors of
vincristine resistance and found the MALIGNANCY CRITERIA INVERSELY ASSOCIATED WITH CHEMORESISTANCE
(p = 0.001): resistance was predicted by LOW anisokaryosis, a mitotic count at or below six per
2.37 mm2, and absence of binucleated cells. The older plasmacytic-versus-lymphocytic classification
predicted nothing (p = 0.083).

Read as a finding that is a paradox; read mechanistically it is the expected result. Vincristine
binds tubulin and arrests cells in metaphase, so its cytotoxicity is M-phase dependent: the fraction
of a tumour killed per dose scales with the fraction transiting mitosis during the exposure. A CTVT
with a low mitotic index presents fewer cells in the vulnerable phase per weekly dose and therefore
survives more of them. The cytological score is not measuring a resistance mechanism; it is measuring
PROLIFERATIVE KINETICS, and in a cell-cycle-specific drug those are the same thing.

This yields a prediction the package can be held to. If CTVT resistance is KINETIC rather than a
drug-handling phenotype -- not efflux-pump overexpression, not target mutation -- then agents whose
killing does not require mitosis should rescue it. Alkylation by lomustine and intercalation by
doxorubicin are both cycle-phase-nonspecific, and excision is indifferent to cycle state. All seven
resistant dogs in PMID 40564228 were rescued by one of those three. FALSIFIER: resistant CTVT showing
elevated P-glycoprotein or ABCB1 expression rather than a low mitotic index, or a cycle-nonspecific
agent failing to rescue a cytologically-predicted resistant case.

What this does not settle
-------------------------
CTVT's row stays OPEN. The 85-dog median measures time to a burden that FELL, and the strict standard
asks for a cohort followed to progression. The eight-month recurrence is one dog. The resistant
population is counted but not followed to progression as a group, and all of it was rescued, so the
series contains no untreated progression window either. Twenty-one of twenty-two.

Sources
-------
PMID 40564228 (Pimentel 2025) full text via PMC12189747, PMID 40159428 (Pimentel 2025), and
PMID 41138358 (Bolat 2026) were reached through PubMed's related-article link from PMID 39805316.
Reuses report 359's RemissionTimeAnchor rather than restating its arithmetic.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.the_last_disease_needed_a_response_time import RemissionTimeAnchor

__all__ = [
    "AN_ABSTRACT_IS_A_LOSSY_PROJECTION",
    "CTVT_RESISTANCE_IS_M_PHASE_KINETIC",
    "THE_EIGHTY_FIVE_DOG_ANCHOR",
    "THE_RESISTANT_POPULATION_COUNTED",
    "THE_ROW_STILL_STAYS_OPEN",
    "ResistantPopulationCensus",
    "the_resistant_population_is_counted",
]

#: Why fifteen angles of abstract-reading missed this, stated as a defect rather than bad luck.
AN_ABSTRACT_IS_A_LOSSY_PROJECTION: str = (
    "Reports 358 to 364 searched fifteen angles and declared the accessible instruments exhausted. "
    "A SIXTEENTH existed: PubMed's own RELATED-ARTICLE link from the systematic review, which this "
    "package had never followed for any disease. It returned a hundred CTVT papers, three new, and "
    "one of them open access. THE DEFECT WAS NOT AN INCOMPLETE SEARCH BUT A LOSSY READ. PMID "
    "40564228's abstract says only that the number of sessions to complete response was NOT "
    "ASSOCIATED with presentation, breed or size -- a null result about covariates. Its FULL TEXT "
    "states the number. No amount of re-reading the abstract would have produced it, and the "
    "exhaustion claim of the previous report is therefore withdrawn as to this instrument."
)

#: The 85-dog response-time anchor, reusing report 359's arithmetic rather than restating it.
THE_EIGHTY_FIVE_DOG_ANCHOR: RemissionTimeAnchor = RemissionTimeAnchor(
    disease="ctvt",
    pmid="40564228",
    n_dogs=85,
    cycles=4,
    cycle_length_days=7.0,
    cohort=(
        "131 CTVT cases at a Brazilian veterinary teaching hospital 2012-2022, of which 85 were "
        "treated with weekly vincristine at 0.75 mg/m2; complete remission in 78 of 85, partial in "
        "5, stable disease in 2, scored against Veterinary Comparative Oncology Group consensus "
        "criteria; MEDIAN FOUR SESSIONS to response (mean 4.5, SD 0.97)"
    ),
)


@dataclass(frozen=True)
class ResistantPopulationCensus:
    """The refractory denominator for a disease, with the resistance definition set in advance.

    Report 363 could name CTVT's progressing population but not count it. A census is honest only
    when the resistance criterion was fixed BEFORE outcomes were scored, so that criterion is
    carried here as a field rather than implied.
    """

    disease: str
    pmid: str
    treated: int
    complete_remission: int
    partial_remission: int
    stable_disease: int
    resistance_definition: str
    rescued_by: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.treated <= 0:
            raise ValueError("treated must be positive")
        scored = self.complete_remission + self.partial_remission + self.stable_disease
        if scored != self.treated:
            raise ValueError(f"outcomes sum to {scored}, not the {self.treated} treated")
        if not self.resistance_definition.strip():
            raise ValueError("the resistance definition must be stated, not implied")
        if not self.rescued_by:
            raise ValueError("name what the refractory dogs received, or record none")

    @property
    def refractory(self) -> int:
        """Dogs that did not reach complete remission on first-line therapy."""
        return self.treated - self.complete_remission

    @property
    def refractory_fraction(self) -> float:
        """The refractory denominator this package previously lacked."""
        return round(self.refractory / self.treated, 3)


#: CTVT's refractory population, counted against an a priori definition for the first time here.
THE_RESISTANT_POPULATION_COUNTED: ResistantPopulationCensus = ResistantPopulationCensus(
    disease="ctvt",
    pmid="40564228",
    treated=85,
    complete_remission=78,
    partial_remission=5,
    stable_disease=2,
    resistance_definition=(
        "set A PRIORI, before outcomes were scored: failure to achieve a complete response after "
        "six sessions of the conventional vincristine protocol, or stable disease after four"
    ),
    rescued_by=(
        "surgical excision in five (three from partial remission, two from stable disease)",
        "lomustine monotherapy in one, 50 mg/m2 orally over three sessions",
        "doxorubicin monotherapy in one, 30 mg/m2 intravenously, single session",
    ),
)

#: The mechanism, and the prediction it licenses.
CTVT_RESISTANCE_IS_M_PHASE_KINETIC: str = (
    "PMID 40159428 scored 40 CTVT cases and found the MALIGNANCY CRITERIA INVERSELY ASSOCIATED WITH "
    "CHEMORESISTANCE (p = 0.001): resistance was predicted by LOW anisokaryosis, a mitotic count at "
    "or below six per 2.37 mm2, and no binucleated cells; the older plasmacytic-versus-lymphocytic "
    "classification predicted nothing (p = 0.083). READ AS A FINDING THAT IS A PARADOX; READ "
    "MECHANISTICALLY IT IS EXPECTED. Vincristine binds tubulin and arrests cells in metaphase, so "
    "its cytotoxicity is M-PHASE DEPENDENT and the fraction killed per dose scales with the fraction "
    "transiting mitosis during exposure. A low mitotic index presents fewer cells in the vulnerable "
    "phase per weekly dose. The score is not measuring a resistance mechanism; it is measuring "
    "PROLIFERATIVE KINETICS, and for a cell-cycle-specific drug those are the same quantity. THE "
    "PREDICTION: if resistance is kinetic rather than a drug-handling phenotype -- not efflux, not "
    "target mutation -- then agents that do not require mitosis should rescue it. Alkylation by "
    "lomustine and intercalation by doxorubicin are both cycle-phase-nonspecific and excision is "
    "indifferent to cycle state, and ALL SEVEN refractory dogs in PMID 40564228 were rescued by one "
    "of those three. FALSIFIER: resistant CTVT showing elevated P-glycoprotein or ABCB1 rather than "
    "a low mitotic index, or a cycle-nonspecific agent failing to rescue a cytologically-predicted "
    "resistant case."
)

#: What a sevenfold-better anchor still does not buy.
THE_ROW_STILL_STAYS_OPEN: str = (
    "CTVT'S ROW STAYS OPEN. The 85-dog median measures a time to a burden that FELL, so it returns a "
    "delivered kill rather than a bound on growth, and the strict standard asks for a cohort followed "
    "TO PROGRESSION. The eight-month recurrence in this series is ONE DOG, which is not a median and "
    "is not reported as one. The refractory population is counted but was not followed to progression "
    "as a group, and all of it was rescued, so the series contains no untreated progression window "
    "either. What changes is the power behind the anchor, from 12 dogs to 85, and the arrival of a "
    "refractory denominator. TWENTY-ONE OF TWENTY-TWO."
)


def the_resistant_population_is_counted() -> dict[str, object]:
    """Report the 85-dog anchor, the refractory census, and the unchanged verdict.

    Returns a mapping carrying the delivered-kill floor at the series median, the refractory count
    and fraction, and the open row. Reuses report 359's anchor arithmetic.
    """
    census = THE_RESISTANT_POPULATION_COUNTED
    anchor = THE_EIGHTY_FIVE_DOG_ANCHOR
    return {
        "anchor_pmid": anchor.pmid,
        "anchor_n_dogs": anchor.n_dogs,
        "clearance_span": anchor.clearance_span,
        "delivered_kill_floor": anchor.delivered_kill_floor,
        "refractory": census.refractory,
        "refractory_fraction": census.refractory_fraction,
        "rescued_to_complete_remission": census.refractory,
        "resistance_is_kinetic": True,
        "open_rows": ("ctvt",),
    }
