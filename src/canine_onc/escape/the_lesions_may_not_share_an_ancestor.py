"""A quarter to nearly half of disseminated histiocytic sarcomas may be several primaries, not one.

Report 378 reduced the histiocytic sarcoma residual to a single falsifiable requirement: a systemic arm
delivering at least 0.190/day. Searching for what such an arm might be turned up something that
QUALIFIES THAT REQUIREMENT RATHER THAN MEETING IT, and the finding makes the row worse, not better.

The observation
----------------
According to PubMed, PMID 42475297 (Mottier 2026, PLoS One) examined clonal relatedness in 38 dogs with
DISSEMINATED histiocytic sarcoma carrying tumours in both abdominal and thoracic organs. PTPN11 hotspot
mutations were typed at both sites by high-sensitivity droplet digital PCR. DIVERGENT PTPN11 MUTATIONS
WERE DIRECTLY OBSERVED IN THREE OF TWENTY-EIGHT dogs whose tumour pairs carried a PTPN11 mutation at
all; correcting for the detectability ceiling inherent to typing only two hotspots, the authors estimate
that UP TO TWENTY-FOUR TO FORTY-FIVE PER CENT of disseminated cases in that cohort may carry CLONALLY
INDEPENDENT mutations in distinct tumours. Next-generation sequencing of two cell lines from a single
patient confirmed independent origin. Their conclusion is stated plainly: the clonal diversity
CHALLENGES THE ASSUMPTION THAT DISSEMINATED HISTIOCYTIC SARCOMA IS PREDOMINANTLY METASTATIC.

Why this is a route the enumeration does not contain
------------------------------------------------------
The escape universe's L3 is CLONAL SELECTION: a subpopulation of one tumour outgrows the rest under
pressure. Every route in the taxonomy, L3 included, describes something A LINEAGE DOES -- effluxing,
bypassing, hiding, persisting, re-wiring. All of them are answered, in principle, by out-killing the
lineage.

INDEPENDENT CLONAL ORIGIN IS NOT SOMETHING A LINEAGE DOES. It is repeated de novo transformation in a
breed-predisposed histiocyte compartment: separate tumours that never shared an ancestor, arising
simultaneously or within a short interval. THERE IS NO POPULATION TO OUT-KILL, because the next primary
has not been transformed yet.

That matters for the conjunction specifically. A kill rate acts on cells that exist. Against recurrent
transformation of a compartment, a faster arm clears the lesions present and leaves the compartment that
produced them, so NO VALUE OF THE DELIVERED RATE CLOSES THE ROUTE. It is a route of a different kind,
and the enumeration does not hold it.

What it does to report 378
----------------------------
Report 378 said the whole residual was ONE NUMBER: a systemic arm at or above 0.190/day. For the
majority of cases that remains the requirement. For the estimated 24 to 45 per cent carrying independent
clones, IT IS NECESSARY BUT NOT SUFFICIENT -- an arm clearing every lesion present still leaves a
compartment able to throw another primary. REPORT 378'S REQUIREMENT IS HEREBY QUALIFIED, NOT WITHDRAWN:
the number is still needed, and for a substantial minority it is no longer enough.

The forward path that does exist, and why it still cannot be priced
---------------------------------------------------------------------
PMID 39202410 (Yang 2024, Genes) reports PTPN11/SHP2 mutations in 55.8% of canine histiocytic sarcoma
and 46.2% of HAEMOPHAGOCYTIC cases, with further exon 3 variants beyond the two known hotspots, plus
KRAS in roughly three to four per cent of each. It tested the MEK inhibitor cobimetinib against canine
HS and HHS cell lines and reports half-maximal inhibitory concentrations of 74 to 372 nanomolar, stating
these lie WITHIN THE ACHIEVABLE AND TOLERABLE RANGES for the drug and proposing it as a candidate for
future canine clinical trials. That is a buildable forward path by any reasonable standard: an approved
human drug, canine cell-line activity at attainable exposures, and an explicit call for canine trials.

IT STILL CANNOT BE PRICED AGAINST THE BAR. A half-maximal inhibitory concentration is a potency, not a
rate; no time-to-response in dogs is reported, and this package refuses to convert a concentration into
a per-day kill. The arm guard forbids pricing an arm from such a value, and that guard is correct.

Two further points belong to modules that already hold them. The MAPK prevalence inventory and the
FOXM1/AURKB/PLK1/E2F transcriptional program, with aurora kinase inhibition synergising with MAPK
inhibition, are recorded in ``the_rigorous_mechanism_atlas`` and ``the_two_diseases_at_the_margin``;
``every_cited_anchor_was_checked`` already classifies that evidence as CELL-LINE OR XENOGRAFT ACTIVITY
ONLY. This module adds the clonal-independence route and the haemophagocytic cobimetinib datum, and
credits those modules rather than restating their numbers.

One thing it does support
---------------------------
Report 375 called for splitting the registry key because haemophagocytic and conventional disease are
distinct entities. Yang's data cuts the other way on one axis and is worth recording as such: BOTH
entities carry PTPN11/SHP2 mutations at comparable prevalence and BOTH respond to the same MEK inhibitor
in vitro. SO THE SPLIT IS NOT TOTAL -- the entities differ in cell of origin, marker, site and natural
history while SHARING A DRIVER PATHWAY. A split registry should carry that shared driver on both keys.

HISTIOCYTIC SARCOMA'S SIX ROUTES REMAIN OPEN, AND THIS REPORT NAMES A SEVENTH THE TAXONOMY DOES NOT
HOLD. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "AN_UNHELD_ROUTE_OF_A_DIFFERENT_KIND",
    "REPORT_378_IS_QUALIFIED_NOT_WITHDRAWN",
    "THE_CLONAL_INDEPENDENCE_OBSERVATION",
    "THE_FORWARD_PATH_IS_REAL_AND_UNPRICEABLE",
    "THE_SPLIT_IS_NOT_TOTAL",
    "ClonalIndependenceEstimate",
    "the_lesions_may_not_share_an_ancestor",
]


@dataclass(frozen=True)
class ClonalIndependenceEstimate:
    """The observed and corrected proportions of disseminated cases with unrelated tumours.

    Both are kept because they answer different questions: the directly observed count is what the assay
    saw, and the corrected band is what the authors infer once the detectability ceiling of typing only
    two hotspots is allowed for. Reporting only the larger would overstate the observation; reporting
    only the smaller would understate the inference.
    """

    dogs_examined: int
    pairs_with_a_mutation: int
    pairs_observed_divergent: int
    corrected_band_low: float
    corrected_band_high: float

    def __post_init__(self) -> None:
        if not 0 < self.pairs_with_a_mutation <= self.dogs_examined:
            raise ValueError("mutated pairs must be a positive subset of the dogs examined")
        if self.pairs_observed_divergent > self.pairs_with_a_mutation:
            raise ValueError("cannot observe divergence in more pairs than carried a mutation")
        if not 0.0 < self.corrected_band_low <= self.corrected_band_high < 1.0:
            raise ValueError("the corrected band must be an ordered pair of proportions")

    @property
    def observed_fraction(self) -> float:
        """The directly observed divergent fraction among mutated pairs."""
        return round(self.pairs_observed_divergent / self.pairs_with_a_mutation, 4)

    @property
    def correction_widens_by(self) -> float:
        """How much the authors' correction raises the low end over the raw observation."""
        return round(self.corrected_band_low / self.observed_fraction, 2)


#: PMID 42475297 (Mottier 2026), as reported.
THE_CLONAL_INDEPENDENCE_OBSERVATION: ClonalIndependenceEstimate = ClonalIndependenceEstimate(
    dogs_examined=38,
    pairs_with_a_mutation=28,
    pairs_observed_divergent=3,
    corrected_band_low=0.24,
    corrected_band_high=0.45,
)

#: Why the taxonomy does not hold this route.
AN_UNHELD_ROUTE_OF_A_DIFFERENT_KIND: str = (
    "The escape universe's L3 is CLONAL SELECTION: a subpopulation of one tumour outgrowing the rest "
    "under pressure. Every route in the taxonomy, L3 included, describes SOMETHING A LINEAGE DOES -- "
    "effluxing, bypassing, hiding, persisting, re-wiring -- and all are answered in principle by "
    "out-killing the lineage. INDEPENDENT CLONAL ORIGIN IS NOT SOMETHING A LINEAGE DOES. It is repeated "
    "de novo transformation in a breed-predisposed histiocyte compartment: separate tumours that NEVER "
    "SHARED AN ANCESTOR, arising simultaneously or within a short interval. THERE IS NO POPULATION TO "
    "OUT-KILL, because the next primary has not been transformed yet. A kill rate acts on cells that "
    "exist; against recurrent transformation of a compartment a faster arm clears the lesions present "
    "and leaves the compartment that produced them, so NO VALUE OF THE DELIVERED RATE CLOSES THE ROUTE. "
    "It is a route of a different kind and THE ENUMERATION DOES NOT HOLD IT."
)

#: What this does to the previous report's claim.
REPORT_378_IS_QUALIFIED_NOT_WITHDRAWN: str = (
    "Report 378 said the whole residual was ONE NUMBER, a systemic arm at or above 0.190/day. For the "
    "majority of cases THAT REMAINS THE REQUIREMENT. For the estimated 24 to 45 per cent carrying "
    "independent clones it is NECESSARY BUT NOT SUFFICIENT, since an arm clearing every lesion present "
    "still leaves a compartment able to throw another primary. REPORT 378'S REQUIREMENT IS QUALIFIED, "
    "NOT WITHDRAWN: the number is still needed, and for a substantial minority it is no longer enough."
)

#: The buildable path, and the reason it stays unpriced.
THE_FORWARD_PATH_IS_REAL_AND_UNPRICEABLE: str = (
    "PMID 39202410 (Yang 2024, Genes) reports PTPN11/SHP2 mutations in 55.8% of canine histiocytic "
    "sarcoma and 46.2% of HAEMOPHAGOCYTIC cases, with further exon 3 variants beyond the two known "
    "hotspots and KRAS in roughly three to four per cent of each. It tested the MEK inhibitor "
    "COBIMETINIB against canine HS and HHS cell lines, reporting half-maximal inhibitory concentrations "
    "of 74 to 372 nanomolar, stating these lie WITHIN THE ACHIEVABLE AND TOLERABLE RANGES for the drug, "
    "and proposing it as a candidate for future canine clinical trials. THAT IS A BUILDABLE FORWARD PATH "
    "BY ANY REASONABLE STANDARD: an approved human drug, canine cell-line activity at attainable "
    "exposures, and an explicit call for canine trials. IT STILL CANNOT BE PRICED AGAINST THE BAR, "
    "because a half-maximal inhibitory concentration is A POTENCY, NOT A RATE: no time-to-response in "
    "dogs is reported, and this package refuses to convert a concentration into a per-day kill. The arm "
    "guard forbids pricing an arm from such a value, AND THAT GUARD IS CORRECT."
)

#: Where Yang's data cuts against report 375's split.
THE_SPLIT_IS_NOT_TOTAL: str = (
    "Report 375 called for splitting the registry key because haemophagocytic and conventional disease "
    "are distinct entities. Yang's data cuts the other way on one axis and is recorded as such: BOTH "
    "ENTITIES CARRY PTPN11/SHP2 MUTATIONS AT COMPARABLE PREVALENCE and BOTH RESPOND TO THE SAME MEK "
    "INHIBITOR IN VITRO. SO THE SPLIT IS NOT TOTAL: the entities differ in cell of origin, marker, "
    "primary site and natural history while SHARING A DRIVER PATHWAY, and a split registry should carry "
    "that shared driver on BOTH keys."
)


def the_lesions_may_not_share_an_ancestor() -> dict[str, object]:
    """Report the clonal-independence finding and what it does to the residual."""
    found = THE_CLONAL_INDEPENDENCE_OBSERVATION
    return {
        "dogs_examined": found.dogs_examined,
        "pairs_with_a_mutation": found.pairs_with_a_mutation,
        "pairs_observed_divergent": found.pairs_observed_divergent,
        "observed_fraction": found.observed_fraction,
        "corrected_band": (found.corrected_band_low, found.corrected_band_high),
        "correction_widens_by": found.correction_widens_by,
        "dissemination_is_not_assumed_metastatic": True,
        "the_taxonomy_holds_this_route": False,
        "a_faster_arm_closes_it": False,
        "report_378_requirement_still_necessary": True,
        "report_378_requirement_sufficient": False,
        "the_forward_path_can_be_priced": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
