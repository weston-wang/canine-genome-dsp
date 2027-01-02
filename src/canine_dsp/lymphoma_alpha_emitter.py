"""M.189. THE ALPHA-EMITTER CANDIDATE, AND THE TUMOUR-VERSUS-CELL SUBSTITUTION CHECKED ON MY OWN CATALOGUE.

From the histiocyte line's particle-type result. According to PubMed; DOIs below.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: PART ONE. The substitution check they asked for. IT DOES NOT BITE RETROSPECTIVELY, AND THE REASON TRANSFERS.
THE_SUBSTITUTION_DOES_NOT_REACH_MY_STRATA = {
    "their_caution": "canine staining reported as 50 of 50 TUMOURS positive is not 50 of 50 CELLS positive, and "
                     "a range requirement needs cells. They flagged my both-markers-lost stratum as resting on "
                     "expression figures of that kind.",
    "CHECKED_AND_IT_DOES_NOT": (
        "lymphoma_antigen_loss.py read in full. The strata are NOT SIZED BY AN EXPRESSION FRACTION AT ALL: each "
        "row is a required kill per day, a share of the transfer prior and a clear day, computed for a dog "
        "ALREADY IN that stratum ('nothing lost', 'CD20 lost', 'both lost'). No figure of the form 'x% of "
        "tumours express CD20' enters any of them, and the both-lost closer is hydroxychloroquine, which is "
        "target-free by mechanism and carries vulnerable_to=(). A grep of the catalogue and the escape ledger "
        "for positivity or expression figures returns NOTHING on CD19, CD20, CD5 or CD7."),
    "WHY_THE_LINE_IS_IMMUNE_AND_THIS_IS_THE_TRANSFERABLE_PART": (
        "THE STANDING RULE THAT FORBIDS A VERDICT FROM BEING A SHARE OF DOGS IS WHAT PROTECTS IT. Because a "
        "share of dogs had to be replaced by a NAMED STRATUM with its own route-by-site verdict, the antigen "
        "question became a property the dog either has or does not, and a property needs no prevalence. A line "
        "that still priced antigen loss as a percentage WOULD carry this defect. So the rule written against "
        "one failure mode turns out to close another -- worth telling the lines that have not finished "
        "de-percentaging their strata."),
    "BUT_IT_IS_CONFIRMED_FOR_THE_CANINE_LITERATURE_GENERALLY": (
        "Every canine CD20 source found reports PER-CASE calls and never a per-cell fraction: 153 T-cell "
        "lymphomas scored 46/66, 17/66, 32/42 and so on (PMID 43235866, doi 10.1177/03009858261514075, "
        "University of Tokyo + Yamaguchi); 27 T-zone lymphomas 'negative for CD20' as a case call (PMID "
        "33208032, doi 10.1177/0300985820974078); 28 neoplasms scored by double-staining as 'moderate to "
        "strong immunoreaction' (PMID 42575081, doi 10.1016/j.rvsc.2026.106358). It is SYSTEMATIC rather than "
        "accidental, because FFPE immunohistochemistry is scored per case by design. SO THE CAUTION IS RIGHT "
        "ABOUT THE SOURCES AND WRONG ABOUT WHERE MY LINE USES THEM."),
}

#: PART TWO. Where the requirement DOES need a cell fraction, it is bracketed and the threshold sits inside it.
THE_CELL_FRACTION_IS_BRACKETED = {
    "the_requirement": "their figure: the isotope's range decides what share of CELLS must carry the target -- "
                       "10% at the long end (50-100 um), 94% at the short. Crossfire is already inside that, "
                       "which is why the labelled fraction may be below the killed fraction.",
    "what_can_be_bounded": (
        "A per-case positive call has a SCORING THRESHOLD, and that threshold is the LOWER BOUND on the cell "
        "fraction. None of the three sources states its threshold, so the bracket is [threshold, 100%] with the "
        "threshold unread. THE 10-94% REQUIREMENT SITS INSIDE ANY PLAUSIBLE BRACKET, so per-case positivity "
        "cannot decide the candidate either way. Same shape as M.187's allergy rate: a bracket with the "
        "deciding threshold inside it."),
    "graded": "Whatever is built on this is ABSTRACT_ONLY at best and the derived quantity inherits it (rule 21).",
}

#: PART THREE. THE CANDIDATE FAILS ON THIS ROW, AND FOR A DIFFERENT REASON FROM THE ONE THAT PRUNES BETA.
WHY_IT_STILL_DOES_NOT_FIT_HERE = {
    "what_is_genuinely_attractive": (
        "Their proof prunes the beta half of the class outright: a beta construct carries the SAME "
        "DNA-repair dependence as an external field, so it can never be an independent backup at any dose with "
        "any carrier. An alpha emitter escapes that because clustered damage resolves through neither repair "
        "pathway. ITS KILL CARRIES NO EXPONENT AND NO ACCESS RATIO, which is exactly what M.181's shape-free "
        "enumeration was short of -- it found only five candidates, three radiation and two refuted."),
    "THE_AXIS_CENSUS_FIRST_LOOKED_FAVOURABLE": (
        "Computed from the store: the B CNS programme loads only FOUR axes -- MARROW 1.200, CNS_LOCAL 0.700, "
        "GI 0.550, IMMUNE_MEDIATED 0.350 -- and ELEVEN carry zero, RENAL among them. Renal is the classic "
        "dose-limiting organ for targeted alpha therapy, so a fresh axis appeared to be available, which is "
        "the same shape that kept the M.182 metabolic candidate alive."),
    "IT_IS_NOT_AVAILABLE_BY_EITHER_ROUTE_AND_THIS_IS_THE_REFUSAL": (
        "SYSTEMIC: renal is free but MARROW is at 1.200, already the binding axis, and a systemically delivered "
        "radioconjugate loads marrow heavily. INTRAVENTRICULAR: marrow is bypassed, which is why this row "
        "already gives an intraventricular anti-CD20 -- but the harm then lands on CNS_LOCAL, which M.157 "
        "measured at 97% spent AND showed is the construct's OWN ON-TARGET MECHANISM, because CD19 and CD20 are "
        "pan-B and the agent kills normal B cells in the compartment. SO THE RENAL ADVANTAGE EXISTS ONLY ON THE "
        "ROUTE WHERE MARROW BINDS, AND THE ROUTE THAT AVOIDS MARROW LANDS ON THE SPENT AXIS. That is M.157's "
        "wall restated, and the alpha emitter does not clear it."),
    "THE_ON_TARGET_READING_IS_NOW_CONFIRMED_BY_STAINING_RATHER_THAN_ARGUED": (
        "PMID 42575081 states that 'residual NON-NEOPLASTIC T and B-cells were also immunolabeled'. So an "
        "anti-CD20 alpha conjugate deposits dose on normal B cells wherever they sit, and at 50-100 um their "
        "neighbours too. The on-target CNS_LOCAL load is therefore a property of the TARGET, not of the "
        "payload, and cannot be engineered away at CD20 -- which the standing rule requires to be said "
        "expressly."),
    "WHAT_WOULD_MAKE_IT_WORK_AND_IT_IS_A_REAL_FORWARD_ITEM": (
        "A target that is NOT on normal B cells, so the on-target CNS_LOCAL load disappears and the alpha range "
        "argument starts to pay. That is a different search from a better isotope, and it is the one this row "
        "needs. NOT a reason to keep the alpha class on the forward list under CD20: under the standing rule a "
        "dropped candidate carries its reason, and this one's reason is the target, not the particle."),
}


def the_substitution_is_scoped_and_the_candidate_carries_its_reason() -> bool:
    """Guard: the substitution must stay scoped (confirmed in the sources, absent from this line's strata) and
    the alpha candidate must stay refused ON THE TARGET rather than on the particle -- because the particle
    argument is the attractive half and is what a later pass would re-raise."""
    s = THE_SUBSTITUTION_DOES_NOT_REACH_MY_STRATA
    if "NOT SIZED BY AN EXPRESSION FRACTION" not in s["CHECKED_AND_IT_DOES_NOT"]:
        return False
    if "share of dogs" not in s["WHY_THE_LINE_IS_IMMUNE_AND_THIS_IS_THE_TRANSFERABLE_PART"]:
        return False
    if "SYSTEMATIC" not in s["BUT_IT_IS_CONFIRMED_FOR_THE_CANINE_LITERATURE_GENERALLY"]:
        return False
    w = WHY_IT_STILL_DOES_NOT_FIT_HERE
    if "cannot be engineered away" not in w["THE_ON_TARGET_READING_IS_NOW_CONFIRMED_BY_STAINING_RATHER_THAN_ARGUED"]:
        return False
    if "the target, not the particle" not in w["WHAT_WOULD_MAKE_IT_WORK_AND_IT_IS_A_REAL_FORWARD_ITEM"]:
        return False
    return "sits inside any plausible bracket" in THE_CELL_FRACTION_IS_BRACKETED["what_can_be_bounded"].lower()


# M.190. THE FORWARD ITEM NAMED, WITH TWO CANDIDATE TARGET CLASSES, AND NEITHER IS SCORED.
# The standing rule: an option filed out for having no measurement is NOT excluded, it is UNSCORED. So the
# target M.189 asks for is written down with what exists behind each candidate, rather than left as a wish.
A_TARGET_NOT_CARRIED_BY_NORMAL_B_CELLS = {
    "why_this_is_the_right_search": (
        "The whole of M.189's refusal is that CD19 and CD20 are pan-B, so the intraventricular agent's "
        "CNS_LOCAL load is its own on-target mechanism and survives any payload. A target absent from normal B "
        "cells removes that load rather than reducing it, which would free the axis M.157 measured at 97% spent "
        "-- and the alpha emitter's no-exponent, no-access-ratio kill then becomes usable on this row."),
    "candidate_1_ROR1": {
        "premise": "an oncofetal receptor tyrosine kinase, expressed on human CLL and mantle-cell lymphoma and "
                   "ABSENT from normal adult B cells, which is exactly the property required.",
        "THE_CANINE_EVIDENCE_IS_NIL": "A PubMed search for ROR1 with dog or canine returns ONE record, PMID "
                                      "3032205 from 1987, which predates the gene's characterisation and is "
                                      "not about it. SO NOBODY HAS LOOKED IN THE DOG -- not a negative result, "
                                      "an absent one.",
        "status": "UNSCORED, not excluded. What it needs is a transfer argument for conservation of the "
                  "expression pattern across mammals, which is a weaker thing to transfer than a rate because "
                  "it is a presence/absence claim about a lineage marker. NOT ATTEMPTED HERE.",
    },
    "candidate_2_THE_CLONAL_IDIOTYPE_and_it_is_stronger_on_availability": {
        "premise": "the tumour's own rearranged immunoglobulin is BY DEFINITION unique to the clone, so it is "
                   "carried by no normal B cell at all. The pan-B problem cannot arise, by construction rather "
                   "than by measurement -- which is the form of argument the proof standard asks for.",
        "it_is_already_identifiable_in_dogs_today": (
            "PCR for antigen receptor rearrangement (PARR) is routine canine diagnostics and appears as a "
            "confirmatory method in PMID 42575081. So the sequence that defines the target is obtainable per "
            "dog with an existing assay."),
        "THE_COST_IS_PER_DOG_MANUFACTURE": (
            "An idiotype-directed binder must be made for each patient. That is the SAME position this line "
            "already accepts for its tandem CAR-T (canine binder, [buildable]), so it is not a new class of "
            "objection here -- but it is a real one and it is stated.",),
        "status": "UNSCORED, not excluded. No kill rate, no load, no canine construct.",
    },
    "WHAT_IS_NOT_CLAIMED": (
        "Neither candidate is on the forward track as a closer. Nothing here changes the B CNS row, which was "
        "open at M.147 and is open now. What M.189 and M.190 together produce is a REASON the alpha class was "
        "dropped and a NAMED direction that would revive it -- which under the standing rule is what a dropped "
        "candidate must carry, and is not the same thing as progress in the medicine."),
}


def the_forward_targets_are_recorded_as_unscored_rather_than_excluded_or_claimed() -> bool:
    """Guard: both candidates must stay UNSCORED -- neither quietly promoted to the forward track as a closer,
    nor dropped for lacking canine data, which rule 13 forbids."""
    d = A_TARGET_NOT_CARRIED_BY_NORMAL_B_CELLS
    for k in ("candidate_1_ROR1", "candidate_2_THE_CLONAL_IDIOTYPE_and_it_is_stronger_on_availability"):
        if "UNSCORED, not excluded" not in d[k]["status"]:
            return False
    if "an absent one" not in d["candidate_1_ROR1"]["THE_CANINE_EVIDENCE_IS_NIL"]:
        return False
    return "is not the same thing as progress in the medicine" in d["WHAT_IS_NOT_CLAIMED"]
