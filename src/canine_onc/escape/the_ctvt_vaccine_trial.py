"""A web-search lead was chased and rejected; the paper behind it is a real forward path.

Report 363 left CTVT's row open and enumerated twelve search angles. A thirteenth was tried here: a
web search, which is a different instrument from PubMed and had not been used for this disease. It
returned what looked like the missing anchor, and that lead FAILED VERIFICATION. The rejection is
recorded first because it is the more useful finding.

The lead that failed
--------------------
A web search returned a snippet attributing to PMID 21051091 a "median progression-free survival of
146.5 days", with subgroup medians of 214, 100 and 42 days in three groups. That would have been
exactly the cohort median this package has been looking for.

IT IS NOT IN THE PAPER'S RECORD. PMID 21051091's abstract describes a 2.5-month vaccination study and
reports no median progression-free survival, no subgroup medians and no such figures. The same search
response also attributed a median survival of 214 days in 21 CATS WITH LYMPHOMA to the CTVT systematic
review, which is plainly a different paper, so that response demonstrably mixed sources. A second lead
from the same response, a 93-dog vincristine study stratified by Karnofsky score, returns no PubMed
match at all.

So two leads from one web search both failed verification, and the figures are NOT recorded anywhere
in this package. A search-result snippet is not evidence: it is a pointer to a record that must then
be read. This is the defect class AGENTS.md invariant 1 exists to prevent, and it nearly entered here
through a route the previous twelve searches had not used.

What the paper actually is, and why it matters anyway
-----------------------------------------------------
PMID 21051091 (Pai 2011, Vet Immunol Immunopathol) is indexed as a CONTROLLED CLINICAL TRIAL. Mature
allogeneic dendritic cells were prepared from bone marrow, phenotyped (CD80, CD83, CD86, CD1a, CD11c,
CD40, MHC II), fused with CTVT cells, and the hybrids given as a vaccine THREE TIMES AT TWO-WEEK
INTERVALS by subcutaneous injection near the bilateral axillary and inguinal lymph nodes. Against
unvaccinated dogs over 2.5 months, vaccination SUBSTANTIALLY INHIBITED TUMOUR PROGRESSION (p < 0.05)
and ACCELERATED REGRESSION (p < 0.001) by amplifying tumour-specific adaptive immunity and NK
cytotoxicity. Pathology showed early massive lymphocyte infiltration ending in tumour necrosis. No
detectable effect on physical examination, body temperature or blood chemistry.

That upgrades CTVT's forward path. Report 362's path was toceranib's in vitro synergy with vincristine
on a single cell line. This is an IN VIVO CONTROLLED TRIAL of a cell-based vaccine in the disease
itself, with a mechanism measured rather than assumed, which is a stronger kind of evidence for a
forward path even though it is older.

What it does not do
-------------------
It prices nothing per day. "Substantially inhibited progression" with a p-value is a comparison, not a
rate, and the trial ran 2.5 months without reporting time-to-event endpoints. It cannot become an arm
in the simulation and it cannot become CTVT's missing median. Its comparator is the unvaccinated
"spontaneous regressed group", so it inherits exactly the experimental-regression framing report 363
found contested for natural disease by PMID 35240476: the control arm regresses by design here.

CTVT's row stays OPEN. Twenty-one of twenty-two diseases carry a cohort median progression interval.

Limitations
-----------
The trial's cohort size is not stated in its abstract, so this module does not record one; the
web-search snippet claimed six dogs and that number is NOT adopted, having come from the same response
that failed verification twice. Allogeneic dendritic cells fused with tumour cells is a 2011 protocol
and no canine manufacturing pathway for it is established. The comparator regresses spontaneously by
design, which limits what the progression-inhibition result transfers to natural disease. Abstracts
were read, not full texts. No closure verdict changes.
"""

from __future__ import annotations

__all__ = [
    "THE_CTVT_FORWARD_PATH_AFTER_THIS_REPORT",
    "THE_VACCINE_TRIAL_IS_IN_VIVO_AND_CONTROLLED",
    "THE_WEB_LEADS_FAILED_VERIFICATION",
    "WHAT_THE_VACCINE_TRIAL_DOES_NOT_PRICE",
    "the_immunotherapy_forward_path",
]

THE_WEB_LEADS_FAILED_VERIFICATION: str = (
    "A web search, the thirteenth angle and the first not using PubMed, returned a snippet "
    "attributing to PMID 21051091 a median progression-free survival of 146.5 days with subgroup "
    "medians of 214, 100 and 42 days. That would have been exactly the cohort median this package "
    "lacks. IT IS NOT IN THE PAPER'S RECORD: the abstract describes a 2.5-month vaccination study and "
    "reports no median progression-free survival and no subgroup medians. The same search response "
    "also attributed a median survival of 214 days in 21 CATS WITH LYMPHOMA to the CTVT systematic "
    "review, a plainly different paper, so it demonstrably mixed sources; and a second lead from it, a "
    "93-dog vincristine study stratified by Karnofsky score, returns no PubMed match at all. BOTH "
    "LEADS FAILED VERIFICATION AND NEITHER FIGURE IS RECORDED ANYWHERE IN THIS PACKAGE. A "
    "search-result snippet is not evidence; it is a pointer to a record that must then be read. This "
    "is the defect class AGENTS.md invariant 1 exists to prevent, and it nearly entered through a "
    "route the previous twelve searches had not used."
)

THE_VACCINE_TRIAL_IS_IN_VIVO_AND_CONTROLLED: str = (
    "PMID 21051091 (Pai 2011, Vet Immunol Immunopathol) is indexed as a CONTROLLED CLINICAL TRIAL. "
    "Mature allogeneic dendritic cells were prepared from bone marrow, phenotyped for CD80, CD83, "
    "CD86, CD1a, CD11c, CD40 and MHC II, fused with CTVT cells, and the hybrids given as a vaccine "
    "THREE TIMES AT TWO-WEEK INTERVALS by subcutaneous injection near the bilateral axillary and "
    "inguinal lymph nodes. Against unvaccinated dogs over 2.5 months, vaccination SUBSTANTIALLY "
    "INHIBITED TUMOUR PROGRESSION (p < 0.05) and ACCELERATED REGRESSION (p < 0.001) by amplifying "
    "tumour-specific adaptive immunity and NK cytotoxicity, with pathology showing early massive "
    "lymphocyte infiltration ending in tumour necrosis and no detectable effect on physical "
    "examination, body temperature or blood chemistry."
)

WHAT_THE_VACCINE_TRIAL_DOES_NOT_PRICE: str = (
    "It prices nothing per day. Substantially inhibited progression with a p-value is a COMPARISON, "
    "not a rate, and the trial ran 2.5 months without reporting time-to-event endpoints, so it cannot "
    "become an arm in the simulation and cannot become CTVT's missing median. Its comparator is the "
    "unvaccinated spontaneous-regressed group, so it inherits the experimental-regression framing that "
    "report 363 found contested for natural disease by PMID 35240476: the control arm regresses by "
    "design. The cohort size is not stated in the abstract and is NOT recorded here, the "
    "web-search snippet's claim of six dogs having come from the same response that failed "
    "verification twice."
)

THE_CTVT_FORWARD_PATH_AFTER_THIS_REPORT: tuple[str, ...] = (
    (
        "IN VIVO, CONTROLLED: a dendritic-cell/CTVT hybrid vaccine, three subcutaneous doses at "
        "two-week intervals near the axillary and inguinal nodes, which inhibited progression "
        "(p < 0.05) and accelerated regression (p < 0.001) through tumour-specific adaptive immunity "
        "and NK cytotoxicity (PMID 21051091). Prices nothing per day."
    ),
    (
        "IN VITRO: toceranib, the only one of ten agents to synergise with vincristine against a CTVT "
        "line, with the authors proposing sequential vincristine-then-toceranib treatment (PMID "
        "36061122). One cell line and a viability assay, so it prices nothing per day either."
    ),
    (
        "NAMED SECOND-LINE, UNQUANTIFIED IN COHORTS: radiotherapy, lomustine and doxorubicin, which "
        "the systematic review lists as viable while stating that extensive cohort studies are "
        "required to confirm their efficacy in vincristine-resistant cases (PMID 39805316)."
    ),
)


def the_immunotherapy_forward_path() -> dict:
    """Record the rejected leads and the verified trial, and leave the row open."""
    return {
        "leads_chased": 2,
        "leads_verified": 0,
        "figures_recorded_from_unverified_leads": 0,
        "forward_path_entries": len(THE_CTVT_FORWARD_PATH_AFTER_THIS_REPORT),
        "diseases_with_a_cohort_median": 21,
        "total": 22,
        "open_rows": ("ctvt",),
        "the_finding": (
            "A web search produced two leads that looked like CTVT's missing median and BOTH FAILED "
            "VERIFICATION against the PubMed record; neither figure is recorded. The paper behind the "
            "first is real and useful for a different reason: PMID 21051091 is a CONTROLLED CLINICAL "
            "TRIAL of a dendritic-cell/CTVT hybrid vaccine that inhibited progression and accelerated "
            "regression in vivo, which upgrades CTVT's forward path from an in vitro synergy to an "
            "in vivo controlled trial. It prices nothing per day and is not a median. CTVT's row "
            "stays OPEN at 21 of 22."
        ),
    }
