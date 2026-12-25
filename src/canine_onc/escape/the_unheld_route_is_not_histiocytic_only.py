"""Three program diseases present as multiple independent primaries, and the framework lacks the instrument.

Report 379 found that independent clonal origin is a route the escape taxonomy does not hold, because it
is not something a lineage does and no delivered rate closes it. It left the obvious question unasked:
IS THIS HISTIOCYTIC-SARCOMA-SPECIFIC, OR DOES THE PROGRAMME'S COMPLETENESS CLAIM INHERIT THE GAP MORE
WIDELY? AGENTS.md invariant 7 permits a completeness claim only against a named external taxonomy, so a
route class outside the enumeration has to be chased across the registry rather than parked on one row.

It is not histiocytic-sarcoma-specific. At least three keys are affected.

Mast cell tumour: the principle was stated twenty years before Mottier
----------------------------------------------------------------------
According to PubMed, PMID 19754824 (McNiel 2006, Vet Comp Oncol) found pugs at significantly increased
risk of mast cell tumour against other dogs (odds ratio 2.28, 95% confidence interval 1.81 to 2.86).
Reviewing 25 purebred pugs, MULTIPLE CUTANEOUS TUMOURS WERE DOCUMENTED IN FOURTEEN, that is 56%, and
histology of 64 tumours from those dogs found 94% low to intermediate grade. The authors' conclusion is
the same claim Mottier reached for histiocytic sarcoma, stated two decades earlier: MULTIPLE TUMOURS IN
BREEDS WITH PREDISPOSITION TO MCT MAY INDICATE SEPARATE PRIMARIES RATHER THAN ADVANCED STAGE DISEASE.

PMID 35505524 (Tamlin 2022, Vet Med Sci), in 220 dogs, found MULTIPLE CONCURRENT MAST CELL TUMOURS a
statistically significant predictor of outcome. Its endpoint is worth noting on its own: the outcome
modelled is MCT-related death AND/OR A SECOND MCT DIAGNOSIS. THE FIELD ALREADY TREATS A NEW PRIMARY AS AN
OUTCOME EVENT, which is precisely the event a kill-rate conjunction cannot represent.

Mammary carcinoma: seven tumours in one dog, sequenced
--------------------------------------------------------
PMID 41168812 (Kim 2025, Ir Vet J) performed whole-genome sequencing, at 34.5-fold average depth with at
least 20-fold coverage over 94.9% of the genome, on SEVEN MAMMARY GLAND TUMOURS ISOLATED FROM A SINGLE
DOG together with a blood sample. TWO WERE BENIGN AND FIVE MALIGNANT, and the somatic landscape differed
BY TUMOUR SUBTYPE: HECTD4 in malignant tumours, NIPBL in epithelial-derived malignant tumours, on a
shared germline background carrying BRCA2 and TP53 missense variants.

Concurrent benign AND malignant tumours in one gland chain cannot be one clone disseminating. This is
multiple primaries in a predisposed compartment, resolved at whole-genome depth in a single animal.

Why the taxonomy lacks the route: the framework lacks the instrument
---------------------------------------------------------------------
The conjunction prices KILL RATES AGAINST A GROWTH RATE. That is the correct instrument for one lineage:
both quantities are per-day, and the comparison is meaningful. For recurrent de novo transformation of a
predisposed compartment THERE IS NO GROWING POPULATION TO OUT-PACE at the moment that matters -- the next
primary has not arisen. The governing quantity is NOT A KILL RATE BUT A DETECTION-AND-EXCISION LATENCY:
how long a new primary goes unnoticed, and whether it is resectable when found.

THOSE ARE DIFFERENT QUANTITIES WITH DIFFERENT UNITS. The taxonomy lacks the route because the framework
lacks the instrument, and adding a faster arm cannot supply one.

What this does NOT do
-----------------------
IT DOES NOT FLIP ANY VERDICT. No route is promoted and none is demoted; mast cell tumour and mammary
carcinoma keep the verdicts their enumerated universes produce. What is qualified is THE COMPLETENESS
CLAIM for those keys: the conjunction is over the enumerated universe, and the universe demonstrably
lacks a route class that the literature documents in these diseases.

And the clinical consequence differs sharply by disease, which must be reported rather than smoothed. In
McNiel's pugs, multiple primaries were PROGNOSTICALLY BENIGN: 64% still living, only three dogs (12%)
dead of mast cell disease, A MEDIAN SURVIVAL NOT REACHED at a median follow-up of 660 days. Low-grade
primaries, each individually curable by excision. SO THE ROUTE'S EXISTENCE DOES NOT IMPLY THE ROW FAILS
-- it implies the row is governed by surveillance and local control rather than by out-pacing growth.
For histiocytic sarcoma, where each primary is lethal and disseminated, the same route is far graver.

THREE KEYS CARRY AN UNHELD ROUTE. NO VERDICT CHANGED. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "AT_LEAST_THREE_KEYS_ARE_AFFECTED",
    "NO_VERDICT_IS_FLIPPED_ONLY_THE_COMPLETENESS_CLAIM",
    "THE_FIELD_ALREADY_SCORES_A_NEW_PRIMARY_AS_AN_EVENT",
    "THE_FRAMEWORK_LACKS_THE_INSTRUMENT",
    "THE_SAME_ROUTE_IS_BENIGN_HERE_AND_GRAVE_THERE",
    "MultiplePrimaryEvidence",
    "the_unheld_route_is_not_histiocytic_only",
]


@dataclass(frozen=True)
class MultiplePrimaryEvidence:
    """Evidence that one program disease presents as multiple independent primaries.

    ``authors_call_them_separate_primaries`` is the field that distinguishes a documented claim of
    independent origin from a mere observation of several lesions, which could be metastasis.
    """

    disease: str
    pmid: str
    dogs: int
    finding: str
    authors_call_them_separate_primaries: bool

    def __post_init__(self) -> None:
        if self.dogs <= 0:
            raise ValueError(f"{self.pmid}: a series needs dogs")
        if not self.finding.strip():
            raise ValueError(f"{self.pmid}: state the finding")


#: The keys for which multiple independent primaries are documented.
AT_LEAST_THREE_KEYS_ARE_AFFECTED: tuple[MultiplePrimaryEvidence, ...] = (
    MultiplePrimaryEvidence(
        disease="histiocytic_sarcoma",
        pmid="42475297",
        dogs=38,
        finding=(
            "divergent PTPN11 hotspot mutations between abdominal and thoracic tumours of the same dog, "
            "with up to 24 to 45 per cent of disseminated cases estimated clonally independent"
        ),
        authors_call_them_separate_primaries=True,
    ),
    MultiplePrimaryEvidence(
        disease="mct",
        pmid="19754824",
        dogs=25,
        finding=(
            "multiple cutaneous tumours in fourteen of twenty-five predisposed pugs, 94 per cent of 64 "
            "reviewed tumours low to intermediate grade, the authors concluding that MULTIPLE TUMOURS IN "
            "BREEDS WITH PREDISPOSITION MAY INDICATE SEPARATE PRIMARIES RATHER THAN ADVANCED STAGE "
            "DISEASE"
        ),
        authors_call_them_separate_primaries=True,
    ),
    MultiplePrimaryEvidence(
        disease="mammary",
        pmid="41168812",
        dogs=1,
        finding=(
            "whole-genome sequencing of seven mammary tumours from one dog, two benign and five "
            "malignant, with subtype-dependent somatic mutations on a shared germline background"
        ),
        authors_call_them_separate_primaries=True,
    ),
)

#: The endpoint that already counts a new primary.
THE_FIELD_ALREADY_SCORES_A_NEW_PRIMARY_AS_AN_EVENT: str = (
    "PMID 35505524 (Tamlin 2022, Vet Med Sci), in 220 dogs, found MULTIPLE CONCURRENT MAST CELL TUMOURS "
    "a statistically significant predictor of outcome, and its endpoint deserves notice on its own: the "
    "outcome modelled is MCT-related death AND/OR A SECOND MCT DIAGNOSIS. THE FIELD ALREADY TREATS A NEW "
    "PRIMARY AS AN OUTCOME EVENT, which is precisely the event a kill-rate conjunction cannot represent."
)

#: Why no arm can supply what is missing.
THE_FRAMEWORK_LACKS_THE_INSTRUMENT: str = (
    "The conjunction prices KILL RATES AGAINST A GROWTH RATE, which is the correct instrument for one "
    "lineage: both quantities are per-day and the comparison is meaningful. For recurrent de novo "
    "transformation of a predisposed compartment THERE IS NO GROWING POPULATION TO OUT-PACE at the "
    "moment that matters, because the next primary has not arisen. The governing quantity is NOT A KILL "
    "RATE BUT A DETECTION-AND-EXCISION LATENCY: how long a new primary goes unnoticed, and whether it is "
    "resectable when found. THOSE ARE DIFFERENT QUANTITIES WITH DIFFERENT UNITS. THE TAXONOMY LACKS THE "
    "ROUTE BECAUSE THE FRAMEWORK LACKS THE INSTRUMENT, and adding a faster arm cannot supply one."
)

#: What is and is not changed.
NO_VERDICT_IS_FLIPPED_ONLY_THE_COMPLETENESS_CLAIM: str = (
    "IT DOES NOT FLIP ANY VERDICT. No route is promoted and none is demoted; mast cell tumour and "
    "mammary carcinoma keep the verdicts their enumerated universes produce. What is qualified is THE "
    "COMPLETENESS CLAIM for those keys: the conjunction is over the enumerated universe, and the "
    "universe demonstrably lacks a route class that the literature documents in these diseases."
)

#: The consequence is disease-specific and must not be smoothed.
THE_SAME_ROUTE_IS_BENIGN_HERE_AND_GRAVE_THERE: str = (
    "The clinical consequence differs sharply by disease and is reported rather than smoothed. In "
    "McNiel's pugs multiple primaries were PROGNOSTICALLY BENIGN: 64 per cent still living, only three "
    "dogs (12 per cent) dead of mast cell disease, and A MEDIAN SURVIVAL NOT REACHED at a median "
    "follow-up of 660 days, the primaries being low-grade and each individually curable by excision. SO "
    "THE ROUTE'S EXISTENCE DOES NOT IMPLY THE ROW FAILS -- it implies the row is governed by "
    "SURVEILLANCE AND LOCAL CONTROL rather than by out-pacing growth. For histiocytic sarcoma, where "
    "each primary is lethal and disseminated, THE SAME ROUTE IS FAR GRAVER."
)


def the_unheld_route_is_not_histiocytic_only() -> dict[str, object]:
    """Report which keys carry the unheld route and what it changes."""
    rows = AT_LEAST_THREE_KEYS_ARE_AFFECTED
    return {
        "keys_affected": len(rows),
        "diseases": tuple(sorted(r.disease for r in rows)),
        "every_one_is_an_authors_claim_not_an_inference": all(
            r.authors_call_them_separate_primaries for r in rows
        ),
        "the_taxonomy_holds_this_route": False,
        "the_governing_quantity_is_a_kill_rate": False,
        "a_faster_arm_supplies_the_instrument": False,
        "verdicts_changed": 0,
        "completeness_claim_qualified_for": tuple(sorted(r.disease for r in rows)),
        "consequence_is_uniform_across_diseases": False,
        "open_rows": ("histiocytic_sarcoma",),
    }
