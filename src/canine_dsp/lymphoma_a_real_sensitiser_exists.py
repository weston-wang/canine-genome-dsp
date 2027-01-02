"""M.232: A REAL AGENT FOR M.231's FIELD -- licensed, oral, in the right lineage, and carrying a conditional that
may decide it. NOT SCORED.

Row open at M.147, open now. M.231 built the mechanic and showed what the model would do with a selective
immune-effector sensitiser (kill reaching the binding lineage 0.2033 -> 0.6099 at x3). That is a statement about the
model. This is the search for a real one, and it found a candidate that is NOT theoretical -- but no usable fold, and
two reasons the fold may not transfer.
"""

from __future__ import annotations

#: THE CANDIDATE. According to PubMed. Tier: EXISTS-TODAY for the drug, NEAR-FUTURE for this use in a dog.
THE_CANDIDATE = {
    "agent": "lenalidomide, an oral immunomodulatory drug (cereblon E3-ligase modulator), licensed in humans.",
    "why_it_is_the_right_SHAPE": "its documented contribution is raising the per-cell killing of the NK cells and "
        "monocytes that execute antibody-dependent cytotoxicity -- i.e. it multiplies an effector this programme "
        "already gives, rather than adding a kill of its own. That is precisely the object M.231's census found the "
        "model could not hold, and M.217's finding that 95% of the antigen-directed kill sits in one killing step "
        "is why such an agent is worth more here than a sixth route.",
    "PMID 18628480": {
        "doi": "10.1158/1078-0432.CCR-07-4405",
        "what": "Lenalidomide enhanced NK-cell- and monocyte-mediated ADCC of rituximab-treated CD20+ NHL lines, and "
            "enhanced NK killing of PRIMARY B-CLL cells from three previously-treated patients. Mechanism traced: "
            "raised granzyme B and Fas ligand, blocked by a granzyme B inhibitor and partially by anti-FasL; "
            "enhanced Fc-gamma-receptor signalling via phospho-ERK.",
        "lineage": "B-lymphoid, CD20-directed, with primary patient cells -- the same antigen and effector this "
            "row's anti-CD20 antibody and CD20-targeting constructs use.",
    },
    "PMID 17995965": {
        "doi": "10.1111/j.1365-2141.2007.06841.x",
        "what": "In vivo in a human-lymphoma SCID model: significant increase in NK recruitment TO TUMOUR SITES, via "
            "dendritic-cell stimulation and a changed cytokine milieu (MCP-1, TNF-alpha, IFN-gamma up), plus an "
            "anti-angiogenic effect; synergistic anti-tumour activity with rituximab.",
        "grade": "mouse xenograft, so indirect for the dog, and it measures RECRUITMENT rather than per-cell kill.",
    },
    "DEPTH, stated because it bounds everything below": "ALL ABSTRACT_ONLY. Neither paper has a PMC record, checked "
        "by id conversion rather than guessed, so the bodies are not reachable from here. **NO FOLD FIGURE HAS BEEN "
        "READ**, and under rule 21(b) nothing derived from these can be graded above ABSTRACT_ONLY.",
}

#: THE CONDITIONAL, AND IT IS IN THE ABSTRACT'S OWN WORDS. This is the load-bearing item.
THE_ENHANCEMENT_IS_CONDITIONAL_ON_A_CYTOKINE = {
    "the_quote": "the ADCC enhancement was 'an effect that was DEPENDENT ON THE PRESENCE OF ANTIBODY AND EITHER "
        "INTERLEUKIN-2 OR INTERLEUKIN-12'.",
    "the_antibody_half_is_satisfied": "this programme already gives an intraventricular anti-CD20 antibody and two "
        "CD20-directed constructs, so the antibody requirement is met by construction.",
    "THE_CYTOKINE_HALF_MAY_BE_FATAL, and it is decidable rather than a worry": "if the enhancement needs exogenous "
        "IL-2 or IL-12, the programme must add a cytokine, and a cytokine's harm lands on IMMUNE_MEDIATED -- **the "
        "axis M.229 measured as the binding one on this row, already at 0.9560 of its allowance, with a bar of a "
        "4.0-5.0% serious-event rate.** M.203 already refused IL-12 on this exact filter. So the conditional does "
        "not merely weaken the candidate; it points it at the one axis that cannot pay.",
    "WHAT_IS_NOT_YET_KNOWN_AND_DECIDES_IT": "whether the IL-2/IL-12 requirement is an artefact of an in-vitro ADCC "
        "assay, which supplies cytokines because a dish has no dendritic cells to make them, or a real requirement "
        "in vivo. **PMID 17995965 is evidence for the first reading** -- in a live animal the drug itself changed "
        "the cytokine milieu, raising IFN-gamma among others, which is the cytokine the other paper says it induces "
        "via Fc-gamma signalling. If the drug supplies its own cytokine signal in vivo, no exogenous cytokine is "
        "needed and the immune axis is not charged twice. That reading is PLAUSIBLE AND UNPROVEN; it rests on two "
        "abstracts and a mouse.",
}

#: SELECTIVITY, WHICH UNDER M.231's DEFAULT IS THE EXPENSIVE QUESTION.
SELECTIVITY_IS_DOUBTFUL_SO_IT_DEFAULTS_TO_CHARGING = {
    "the_problem": "lenalidomide activates NK cells, monocytes and dendritic cells SYSTEMICALLY. Nothing in either "
        "source restricts the effect to effectors engaging tumour. So it must enter with "
        "`enhancement_is_selective=False` and scale the enhanced agents' organ loads, which is M.231's default "
        "precisely so this case is not waved through.",
    "AND_THE_WINDOW_IS_ALREADY_MEASURED": "M.231's control 2 priced exactly this: a NON-SELECTIVE immune-effector "
        "enhancement at x2.0 PASSES the budget (phase-2 IMMUNE_MEDIATED 0.9550) and at x3.0 is REFUSED (1.0395). "
        "**So a non-selective enhancer is affordable up to somewhere between two- and three-fold, which is a wider "
        "window than the 4-5% harm bar made me expect.** The agent does not need to be selective; it needs its fold "
        "to be under that window.",
    "so_the_question_is_now_a_number": "what fold does lenalidomide actually deliver on NK/monocyte ADCC? Under "
        "x2 it is affordable even non-selectively. Over x3 it refuses on its own enhancement. **THE FOLD IS THE "
        "WHOLE QUESTION AND IT IS UNREAD.**",
}

#: PROVENANCE AND ONE MORE THING THAT RUNS AGAINST IT.
PROVENANCE_AND_THE_SECOND_HAND_WARNING = (
    "PMID 18628480's authors are at Celgene, which develops the drug -- recorded as the M.222 vaccine-paper "
    "provenance item was, not as a disqualification. And the orienting source here, PMID 26195701 (doi "
    "10.1200/JCO.2014.59.5363, Gribben, JCO 2015), is a REVIEW: under rule 20(f) a figure quoted through a review is "
    "SECOND_HAND, graded BELOW abstract-only, because a citation sweep on it reads the review's PMID and not the "
    "original's. It is used here for orientation only and no number is taken from it. It does supply one item worth "
    "checking later: cereblon loss both attenuates the effect AND confers resistance, which would be a resistance "
    "mechanism attached to the sensitiser itself -- an escape against a multiplier, which this ledger has no entry "
    "for and which M.231's field does not model."
)

NOT_CLAIMED = (
    "That lenalidomide is in the catalogue, scored, or affordable. No entry was made, no fold was entered, and the "
    "row's verdict is untouched. "
    "That the cytokine conditional is resolved. One abstract states it as a requirement and one mouse study "
    "suggests the drug supplies its own; both readings are recorded and neither is adopted. "
    "That a 2-fold enhancement exists. M.231's window says what would be affordable; it says nothing about what is "
    "deliverable, and confusing the two would be reading a trade-off at its free end, the M.221 defect."
)


def a_real_sensitiser_exists_and_the_fold_is_the_whole_question() -> bool:
    """Guard. Asserts the candidate is recorded with its lineage and its ABSTRACT_ONLY depth; that the cytokine
    conditional is quoted and its consequence named (it points at the one axis that cannot pay, and IL-12 was
    already refused on that filter); that the counter-reading is recorded as plausible and unproven; that
    selectivity defaults to charging and the measured affordability window is carried; that the fold is named as
    unread; and that the review is graded SECOND_HAND with nothing taken from it. A later pass entering a fold
    figure without reading a body, or granting selectivity, is what this forbids."""
    c = THE_CANDIDATE
    if "B-lymphoid" not in c["PMID 18628480"]["lineage"]:
        return False
    if "NO FOLD FIGURE HAS BEEN" not in c["DEPTH, stated because it bounds everything below"]:
        return False
    t = THE_ENHANCEMENT_IS_CONDITIONAL_ON_A_CYTOKINE
    if "INTERLEUKIN-2 OR INTERLEUKIN-12" not in t["the_quote"]:
        return False
    k = "THE_CYTOKINE_HALF_MAY_BE_FATAL, and it is decidable rather than a worry"
    if "0.9560" not in t[k] or "cannot pay" not in t[k]:
        return False
    if "PLAUSIBLE AND UNPROVEN" not in t["WHAT_IS_NOT_YET_KNOWN_AND_DECIDES_IT"]:
        return False
    s = SELECTIVITY_IS_DOUBTFUL_SO_IT_DEFAULTS_TO_CHARGING
    if "selective=False" not in s["the_problem"]:
        return False
    if "1.0395" not in s["AND_THE_WINDOW_IS_ALREADY_MEASURED"]:
        return False
    if "UNREAD" not in s["so_the_question_is_now_a_number"]:
        return False
    if "SECOND_HAND" not in PROVENANCE_AND_THE_SECOND_HAND_WARNING:
        return False
    if "cereblon" not in PROVENANCE_AND_THE_SECOND_HAND_WARNING:
        return False
    return "free end" in NOT_CLAIMED
