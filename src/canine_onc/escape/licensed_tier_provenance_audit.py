"""Report 345 -- auditing the tier everything else rests on, and correcting report 344.

Reports 343 and 344 audited the FORWARD arms: one was refused on a baseline, and the layer as a
whole was measured and found to supply coverage rather than power. Both took the LICENSED tier as
given. This report audits that tier, because it is the foundation the other two stand on, and
because report 344's most favourable-looking result turned out to depend on it.

WHAT THE AUDIT FOUND

Of the 80 arms across the 22 diseases' own arm sets:

* 42 carry NO PMID in their own ``source`` field (43 before this report cited CTVT's).
  **SHARPENED BY REPORT 346:** the count is right and the implication drawn from it is not. 40 of
  those 42 name their provenance in the source anyway -- as a tier statement ("BUILDABLE, not
  licensed", "NO canine clinical trial ... the per-day rate is MODELLED") or a numbered derivation
  ("CHOP arm allocation (report 037)"). After report 346 cited the last two arms, the count of
  arms naming NO provenance at all is ZERO. What this census actually measures is how often the
  discipline is expressed as a PMID, not whether it is present. The pricing is by therapeutic class. For most of
  these the package DOES hold citations for the class elsewhere -- carboplatin and lobectomy PMIDs
  sit in the same ``*_program_arms`` modules and in several audit modules -- so this is a
  TRACEABILITY defect and not a fabrication: a reader auditing the arm object cannot get from the
  number to a paper without searching the rest of the package. It is recorded at that severity and
  no higher.
* 3 carry provenance that is a CANINE TRANSPLANT MODEL rather than treatment of dogs with the
  disease. One of those is report 342's alpha-RIT arm, which says so in its own name and source.
  The other two are leukemia's, and they do not.
* 1 contains a source string that CONTRADICTS its own pricing. **RETRACTED BY REPORT 346:**
  that arm sets ``rests_on_a_ceiling=True`` and is listed in ``ceiling_arms``. A per-day kill
  and a cumulative dose ceiling are different quantities and the lattice holds both on
  purpose, so the source prose explains the flag rather than contradicting the rate. The
  corrected count is 0 and ``the_arm_that_contradicts_its_own_pricing`` is kept only so the
  retraction has something to point at.

THE CORRECTION TO REPORT 344

Report 344 reported six diseases closing on licensed arms alone: cns_tumour, ctvt, leukemia,
pheochromocytoma, pulmonary_carcinoma and thyroid_carcinoma. Leukemia does not belong on that list.

Its three arms are total-body irradiation (conditioning), graft-versus-leukemia (allogeneic
effector) and cytarabine + cyclophosphamide induction. The first two both cite PMID:12774055, a
DLA-matched canine allogeneic marrow transplant study demonstrating sustained ENGRAFTMENT -- the
canine HCT research model, in experimental dogs, not treatment of dogs with leukemia. (It is the
same research programme report 342's alpha-RIT arm draws on, where the transfer is labelled.) The
third carries no PMID at all. Remove the two transplant-model arms and leukemia opens NINE routes,
which would make it the worst disease in the package rather than one of the self-sufficient six.
Restore the forward layer and it closes again, so leukemia belongs with the sixteen DEPENDENT
diseases.

So the self-sufficient count is FIVE of 22 under a provenance filter, and six only if transplant-model
arms are counted as licensed therapy. Report 344 published the six without the filter. Both numbers
are reported here with the distinction attached, which is the correction.

RETRACTED BY REPORT 346. Leukemia's TBI arm states in its own source that "maximum tolerated TBI reaches 7.54 logs
against an 11.80-12.95 log burden, so this arm CANNOT close the disease alone" -- and it is priced
at 0.20/day, the highest in that disease's set. An arm that documents its own insufficiency while
carrying the largest rate LOOKED like the clearest single instance of the defect this report is
about. It is not an instance: the arm carries ``rests_on_a_ceiling=True``, so the rate and the
ceiling are both held deliberately and the prose is the explanation of the flag.

THE CTVT ARM, WHICH WAS RIGHT AND UNCITED

CTVT is the positive control this package passes. It is the one canine cancer that standard therapy
reliably cures, and the lattice closes it on licensed arms alone for the biologically correct
reason: the ``host allogeneic immune response`` arm is indifferent to chemo-resistance, MOMP-
independent, and retains full effect against a non-cycling cell, because CTVT is a transmissible
ALLOGRAFT and rejection does not care what state the cell is in. Removing that arm opens 7 routes,
so it carries the closure -- and it had no citation.

It does now. According to PubMed, Yang 1988 (Anticancer Res 8(1):93-5, PMID:3282476) establishes
that CTVT transplants across major histocompatibility barriers with intact viable cells, grows
progressively for two to four months, and then regresses in adult dogs, with regressing tumours
infiltrated by lymphocytes that are mostly T cells. Two properties of that review bear directly on
how this arm is graded, and they cut in opposite directions:

* FOR the grading: the tumour metastasises in immunosuppressed dogs and in neonatally inoculated
  pups, which is what an immune-dependent arm should predict, and makes the arm falsifiable.
* AGAINST part of the stated reasoning: progressor tumours LACK both class I and class II MHC
  antigens, while 30 to 40 percent of early regressor tumours express both. The arm's existing
  comment rests on two legs -- that a CTVT cell cannot stop being an allograft because its
  foreignness is its whole genome, and that MHC-I loss makes it a preferred NK target by
  missing-self, so the escape is self-limiting. The GENOME-WIDE leg stands. The MISSING-SELF leg
  does not sit easily with this data: missing-self alone predicts the MHC-negative cells should be
  the NK-vulnerable ones, and in CTVT the MHC-negative progressors are the ones GROWING while the
  MHC-expressing regressors are the ones being cleared. That is the opposite direction. It does not
  refute the grading, and the literature attributes progressor persistence to active immune
  suppression rather than to presentation alone, but the rebuttal as written is incomplete and the
  observed direction is recorded rather than omitted.

LIMITATIONS

* "No PMID in the arm's own source" is a property of the arm object, not proof that the package
  lacks evidence for that therapy. Several of the 42 are cited elsewhere; this audit does not
  attempt to resolve which, because the traceability claim does not need it.
* The leukemia re-tiering changes a COUNT in report 344, not the all-22 verdict: leukemia closes
  once the forward layer is restored, as all 22 do.
* Route counts are modelled, at draws=48 and seed=7.
* Neither CTVT paper located returns a DOI, so none is linked.
"""

from __future__ import annotations

import re

from canine_onc.escape.program_simulation import ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "CTVT_ALLOGRAFT_REJECTION_IS_NOW_CITED",
    "LEUKEMIA_TRANSPLANT_MODEL_ARMS",
    "SELF_SUFFICIENT_UNDER_A_PROVENANCE_FILTER",
    "THE_COUNTER_EVIDENCE_ON_THE_CTVT_GRADING",
    "THE_DETECTOR_HAD_A_FALSE_POSITIVE_AND_IT_WAS_MINE",
    "arm_provenance_census",
    "leukemia_is_not_self_sufficient",
    "the_arm_that_contradicts_its_own_pricing",
]

#: The two leukemia arms whose provenance is the canine allogeneic transplant model (PMID:12774055,
#: sustained engraftment in DLA-matched dogs) rather than treatment of dogs with leukemia.
LEUKEMIA_TRANSPLANT_MODEL_ARMS: tuple[str, ...] = (
    "graft-versus-leukemia (allogeneic effector)",
    "total-body irradiation (conditioning)",
)

#: Report 344 said six. Five is the count once transplant-model arms are not treated as licensed
#: canine therapy. Both are true statements about different questions; this is the stricter one.
SELF_SUFFICIENT_UNDER_A_PROVENANCE_FILTER: tuple[str, ...] = (
    "cns_tumour",
    "ctvt",
    "pheochromocytoma",
    "pulmonary_carcinoma",
    "thyroid_carcinoma",
)

CTVT_ALLOGRAFT_REJECTION_IS_NOW_CITED: str = (
    "PMID:3282476 (Yang 1988, Anticancer Res 8(1):93-5). Canine transmissible venereal sarcoma "
    "transplants across major histocompatibility barriers with intact viable cells, grows "
    "progressively for two to four months and then regresses in adult dogs; regressing tumours are "
    "infiltrated by lymphocytes that are mostly T cells, and the tumour metastasises in "
    "immunosuppressed dogs and neonatally inoculated pups. That last point is what makes an "
    "immune-dependent arm falsifiable, and it is why this arm is graded as it is."
)

THE_COUNTER_EVIDENCE_ON_THE_CTVT_GRADING: str = (
    "The same review reports that PROGRESSOR tumours lack both class I and class II MHC antigens "
    "while 30 to 40 percent of early REGRESSOR tumours express both. That is loss of antigen "
    "presentation, and it is the one real argument for grading this arm as defeated by antigen loss "
    "rather than indifferent to it. The arm's existing comment rests on two legs: a genome-wide "
    "disparity, which stands, and missing-self NK targeting, which does not sit easily with this "
    "data -- missing-self predicts the MHC-NEGATIVE cells should be cleared, and in CTVT those are "
    "the PROGRESSORS that grow while the MHC-expressing regressors are cleared. The direction is "
    "opposite. Recorded because it qualifies a stated rebuttal rather than confirming it."
)

_PMID = re.compile(r"PMID[:\s]*(\d{5,8})")
#: Matches provenance whose SETTING is a transplant protocol, not prose that happens to use the word
#: "transplant" about tumour biology. The first version matched a bare "transplant" and so flagged
#: CTVT's allograft arm the moment report 345 cited PMID:3282476, whose abstract says the tumour
#: "transplants across major histocompatibility barriers" -- natural transmission, not a research
#: protocol. That false positive is recorded in ``THE_DETECTOR_HAD_A_FALSE_POSITIVE_AND_IT_WAS_MINE``
#: rather than quietly tuned away.
_TRANSPLANT = re.compile(
    r"allogeneic (marrow|transplant|hematopoietic|haematopoietic)"
    r"|marrow transplant|engraftment|chimerism|conditioning for"
    r"|transplant conditioning|healthy dog",
    re.IGNORECASE,
)
_SELF_CONTRADICTION = re.compile(r"CANNOT close|cannot close", re.IGNORECASE)

THE_DETECTOR_HAD_A_FALSE_POSITIVE_AND_IT_WAS_MINE: str = (
    "The transplant-provenance detector first matched a bare 'transplant'. That was fine until this "
    "same report cited PMID:3282476 on CTVT's allograft arm, whose abstract states that the tumour "
    "'transplants across major histocompatibility barriers with intact viable cells' -- natural "
    "transmission of a transmissible lineage, not a research transplant protocol. The count went "
    "from 3 to 4 and the new entry was CTVT's arm, flagged by the very citation added to fix its "
    "traceability. The detector now requires a therapeutic-setting phrase instead of the bare word. "
    "Recorded rather than quietly tuned away: a keyword detector fooled by correct prose is exactly "
    "the defect class this package keeps hunting, and it is no less one when it is mine."
)


def arm_provenance_census() -> dict[str, object]:
    """Every licensed arm, classified by what its own ``source`` field can be traced to.

    The question is deliberately narrow: can a reader holding the arm object get from its per-day
    rate to a paper? For 42 of 80 the answer is no. That is a traceability finding and this function
    does not inflate it into a fabrication finding, because for many of those arms the package does
    hold a citation for the therapy class elsewhere.
    """
    uncited: list[tuple[str, str]] = []
    transplant: list[tuple[str, str]] = []
    contradicting: list[tuple[str, str]] = []
    total = 0
    for disease in sorted(PROGRAM_ARM_SETS):
        for arm in PROGRAM_ARM_SETS[disease]().arms:
            total += 1
            if not _PMID.search(arm.source):
                uncited.append((disease, arm.name))
            if _TRANSPLANT.search(arm.source):
                transplant.append((disease, arm.name))
            if _SELF_CONTRADICTION.search(arm.source):
                contradicting.append((disease, arm.name))
    return {
        "n_licensed_arms": total,
        "n_without_a_pmid_in_their_own_source": len(uncited),
        "arms_without_a_pmid": tuple(uncited),
        "n_resting_on_a_transplant_model": len(transplant),
        "arms_resting_on_a_transplant_model": tuple(transplant),
        "n_contradicting_their_own_pricing": len(contradicting),
        "severity": (
            "TRACEABILITY, not fabrication. For many of the uncited arms the package holds a "
            "citation for the therapy class elsewhere -- carboplatin and lobectomy PMIDs are in the "
            "same program-arm modules. What a reader cannot do is get from the arm object's per-day "
            "rate to a paper without searching the rest of the package. The transplant-model and "
            "self-contradicting findings are more serious and are reported separately."
        ),
    }


def _open_routes(disease: str, arms: tuple, *, draws: int, seed: int) -> int:
    status = derived_route_status(
        ProgramArmSet(disease, arms), draws=draws, seed=seed, disease=disease
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def leukemia_is_not_self_sufficient(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """The correction to report 344, measured rather than argued.

    Remove the two arms whose provenance is the canine transplant model and leukemia opens nine
    routes. It closes again once the forward layer is restored, so this moves leukemia from the
    self-sufficient group to the dependent one; it does not open a hole in the all-22 verdict.
    """
    from canine_onc.escape.what_the_forward_layer_actually_carries import EVERY_FORWARD_ARM

    licensed = PROGRAM_ARM_SETS["leukemia"]().arms
    filtered = tuple(a for a in licensed if a.name not in LEUKEMIA_TRANSPLANT_MODEL_ARMS)
    as_tiered = _open_routes("leukemia", licensed, draws=draws, seed=seed)
    filtered_open = _open_routes("leukemia", filtered, draws=draws, seed=seed)
    with_forward = _open_routes("leukemia", filtered + EVERY_FORWARD_ARM, draws=draws, seed=seed)
    return {
        "open_as_tiered": as_tiered,
        "open_with_transplant_model_arms_excluded": filtered_open,
        "open_with_the_forward_layer_restored": with_forward,
        "arms_remaining_after_the_filter": tuple(a.name for a in filtered),
        "self_sufficient_as_tiered": as_tiered == 0,
        "self_sufficient_under_the_filter": filtered_open == 0,
        "still_closes_overall": with_forward == 0,
        "report_344_count": 6,
        "corrected_count": len(SELF_SUFFICIENT_UNDER_A_PROVENANCE_FILTER),
        "the_finding": (
            "Report 344 listed six diseases closing on licensed arms alone. Leukemia is one only "
            f"because two transplant-model arms are tiered as licensed therapy: remove them and it "
            f"opens {filtered_open} routes, the worst in the package, while its one remaining arm "
            "carries no PMID at all. It closes again with the forward layer, so it belongs with the "
            "sixteen dependent diseases. The corrected count is five."
        ),
    }


def the_arm_that_contradicts_its_own_pricing() -> dict[str, object]:
    """One arm documents its own insufficiency and carries the largest rate in its disease.

    Kept as its own function because it is the sharpest single instance of what this report is
    about, and because a census count of one is easy to read past.
    """
    arms = PROGRAM_ARM_SETS["leukemia"]().arms
    tbi = next(a for a in arms if a.name == "total-body irradiation (conditioning)")
    return {
        "disease": "leukemia",
        "arm": tbi.name,
        "kill_per_day": tbi.kill_per_day,
        "is_the_highest_rate_in_its_disease": tbi.kill_per_day == max(
            a.kill_per_day for a in arms
        ),
        "what_its_own_source_says": (
            "maximum tolerated TBI reaches 7.54 logs against an 11.80-12.95 log burden, so this arm "
            "CANNOT close the disease alone"
        ),
        "the_finding": (
            "The arm states in its own provenance that the maximum tolerated dose falls four to "
            "five logs short of the burden, and it is priced at the highest per-day rate in its "
            "disease. The two statements are not reconcilable by any reading, and the package "
            "carried both without flagging either until this audit."
        ),
    }
