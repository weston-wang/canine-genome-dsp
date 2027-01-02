"""M.193. THE VACCINE CLASS, WHICH WES FLAGGED TWICE, AND IT IS A RULE-9 GAP OF THE SAME KIND AS M.182.

NOTHING SCORED. B CNS row open at M.147, open now. The second candidate (Marconato) is UNREAD and nothing
below is a verdict on it.
"""

#: WES ASKED ABOUT THIS TWICE AND I HAD NOT ENUMERATED IT: "Are you weighing vaccines properly? I worry some of
#: the conditions you set are ruling out vaccines" and "I'm pretty sure an original strategy in these repos were
#: clear the cells, then hold it with something like vaccine. Is that discarded altogether".
WHY_THE_CLASS_BELONGS_HERE = {
    "the_structural_reason_it_was_missed": (
        "M.176 recorded that this line scores every row on ROUTE 1 only -- burden to zero inside every agent's "
        "own window -- and gave routes 2 and 3 an explicit zero because nothing had ever been scored on them. "
        "That zero was reasoned, not refuted. A vaccine's whole value is on ROUTE 2 (a mechanism that keeps "
        "killing after dosing stops), so a line that scores only route 1 cannot see the class AT ALL. Same "
        "shape as M.182: the catalogue is organised around agents that reach things, and this is not one."),
    "and_it_has_the_one_property_the_row_needs": (
        "M.181's filter is non-myelosuppressive AND non-immune-mediated AND non-CNS-local. A therapeutic "
        "vaccine is the only class that is natively all three."),
    "search_languages": "English and Italian (Pisa, Bologna, Milan, Padova, Turin; Istituto Nazionale Tumori "
                        "Pascale and Regina Elena). The canine lymphoma vaccine literature is substantially "
                        "Italian, which is why an English-only search under-returns it.",
}

#: TEL-EVAX, READ IN FULL. PMID 30537967 / PMC6290499, doi 10.1186/s12967-018-1738-6 (2018, 17 dogs, CHOP) and
#: its predecessor PMID 23902422, doi 10.1089/hum.2013.112 (double-arm, COP, 3.5-year follow-up).
THE_FIRST_VACCINE_IS_A_HOLDING_AGENT_AND_ITS_OWN_AUTHORS_SAY_SO = {
    "what_the_abstract_carries": "OS 64.5 weeks (2018); '>76.1 vs 29.3 weeks, p<0.0001' (2013); no adverse "
                                 "effects; antibodies induced.",
    "FOUR_THINGS_IN_THE_BODY_THAT_THE_ABSTRACT_DOES_NOT": {
        "1_NO_CONTROL_ARM_IN_2018": (
            "Stated outright: 'The absence of control arm is of course a limitation of our study and therefore "
            "we cannot determine whether the nature of the combination is synergistic and additive.' The 452 "
            "days is compared INDIRECTLY to a historical northern-US cohort at 244 days."),
        "2_THE_SPECTACULAR_COMPARISON_USES_THE_WEAKER_COMPARATOR": (
            "The 2013 p<0.0001 is vaccine/COP against COP-only, and the SAME BODY says 'COP chemotherapy "
            "regimen can be considered less effective, as CHOP has shown superior efficacy' and gives CHOP "
            "median survival as 275-397 days = 39-57 weeks. Against the right comparator the 76.1 weeks is a "
            "much smaller margin than against 29.3. Rule 18(b): which end, and against what."),
        "3_THE_VACCINE_ALONE_DOES_NOT_WORK_AND_THIS_IS_DECISIVE_FOR_ROUTE_2": (
            "'we know that the vaccine without chemotherapy does not work [33]', attributed by the authors to "
            "the immune response needing time and a minimal-residual-disease setting. ROUTE 2 REQUIRES A "
            "MECHANISM THAT KEEPS KILLING AFTER DOSING STOPS. An agent its own authors report as ineffective "
            "without concurrent cytoreduction is not that mechanism. This is the finding, and it is adverse."),
        "4_EVERY_DOG_RELAPSED": (
            "Over 277 weeks of follow-up, '94% deaths in the group, mostly attributable to DLBCL relapse'. In "
            "the longest-followed canine lymphoma vaccine cohort that exists, essentially the whole cohort died "
            "of the lymphoma. Under rule 17 that is HOLDING and it earns nothing."),
    },
    "THE_TOXICITY_IS_NOT_ZERO_AND_THE_REASON_IS_A_PROCEDURE": (
        "Haematologically it is as clean as the abstract says -- no significant changes, no adverse clinical "
        "signs. BUT the DNA boost is delivered by electroporation under GENERAL ANAESTHESIA (propofol "
        "induction, isoflurane or sevoflurane, ~10 minutes) at EVERY administration, and the schedule is two Ad "
        "injections plus three-or-more DNA-EGT per cycle. Under the standing rule that a local route is charged "
        "exactly as a drug, that is three-plus anaesthetic episodes on the PROCEDURAL axis, not nothing. The "
        "Ad prime needs no anaesthesia; the boost does."),
    "the_immunogenicity_is_weak_read_at_its_own_numbers": (
        "8 of 12 dogs seroconverted, 'a low but detectable' signal against ONE of four peptide pools (the "
        "N-terminal pool A), nothing against B, C, D or against LTB. The authors offer two explanations "
        "including that the assay sees only linear epitopes, so this understates cell-mediated response -- but "
        "the cell-mediated figure is in the 2013 paper, not this one, and is not quoted here on that account."),
    "one_direction_that_favours_this_patient": (
        "The 2018 cohort is median 36 kg, range 5.9-45.0, and mostly large breeds (4 Golden Retrievers, 2 "
        "German Shepherds, a Giant Schnauzer). The same body names 'high body weight' as a negative prognostic "
        "factor. Wes's patient is NON-LARGE-BREED, so the cohort is enriched for a negative prognostic factor "
        "relative to this dog and the transfer direction is favourable. Recorded, NOT credited -- a favourable "
        "direction on a class whose route is refuted is worth nothing."),
    "VERDICT_ON_THIS_AGENT": (
        "REFUSED ON ROUTE 2, on its own authors' statement rather than on an absent canine measurement, which "
        "is what rule 13 requires. It is not refused on toxicity and not refused for want of data."),
}

#: THE SECOND VACCINE IS A DIFFERENT AND STRONGER OBJECT AND IS UNREAD. NOTHING BELOW IS A VERDICT.
THE_CANDIDATE_STILL_TO_READ = {
    "what_it_is": "Autologous tumour-derived heat-shock-protein-peptide complexes on a hydroxyapatite adjuvant "
                  "(APAVAC), intradermal. Marconato et al., PMID 24300788, doi 10.1158/1078-0432.CCR-13-2283.",
    "why_it_outranks_tel_evax_on_evidence_tier": (
        "RANDOMISED, PLACEBO-CONTROLLED, DOUBLE-BLINDED, in canine DLBCL -- this lineage, this species. That is "
        "the strongest design on this whole line; every other canine figure here is single-arm, historical-"
        "control or transferred."),
    "the_figure_that_would_matter_if_the_body_supports_it": (
        "'Six vaccinated dogs achieved MOLECULAR REMISSION, as shown by clonal immunoglobulin H (IgH) "
        "rearrangement.' A molecular remission is a BURDEN statement, not a survival statement, and burden is "
        "what the bar is written in. Every other vaccine figure in this class is a time-to-event endpoint, "
        "which rule 17 says earns nothing. THIS is why the class is not closed out by Tel-eVax."),
    "WHAT_MUST_BE_READ_BEFORE_ANY_OF_IT_IS_USED": [
        "The control arm's 41-day median TTP is far short of the 234-244 days the Tel-eVax body gives for "
        "B-cell lymphoma on CHOP. A control arm running at a sixth of the literature's rate needs its "
        "denominator and its protocol read before the 304-day arm means anything.",
        "n is 19 across both arms, so roughly 9-10 per arm; the per-arm n is not in the abstract.",
        "Whether the six molecular remissions persisted after dosing stopped, which is the route-2 question "
        "and the only one that reaches this row.",
        "Whether any dog in any arm had CNS involvement. The row at issue is the CNS sanctuary and every trial "
        "in this class is multicentric systemic disease.",
    ],
    "THE_TRANSFER_THAT_WOULD_BE_NEEDED_AND_IS_NOT_YET_WRITTEN": (
        "Even a clearing result in multicentric disease does not reach the CNS row without a written transfer "
        "(rule 15). The mechanism is endogenous activated T cells rather than a delivered construct, and this "
        "line's own position is that a cell product needs intraventricular delivery for the CNS (M.157). "
        "Whether vaccine-primed endogenous T cells cross where an infused construct does not is a SEPARATE "
        "question from whether the vaccine clears, and it is unanswered. Do not collapse the two."),
    "retrieval": "Not in PMC (no PMC id on the record). Full text not yet obtained.",
}


def the_class_is_open_and_the_first_agent_is_refused_on_its_own_authors() -> bool:
    """Guard: Tel-eVax must stay refused on ROUTE 2 by the authors' own statement rather than by absent canine
    data (rule 13), the adverse body findings must stay present, and the second candidate must stay marked
    unread -- a later pass must not promote an abstract to a verdict."""
    t = THE_FIRST_VACCINE_IS_A_HOLDING_AGENT_AND_ITS_OWN_AUTHORS_SAY_SO
    b = t["FOUR_THINGS_IN_THE_BODY_THAT_THE_ABSTRACT_DOES_NOT"]
    if len(b) != 4:
        return False
    if "does not work" not in b["3_THE_VACCINE_ALONE_DOES_NOT_WORK_AND_THIS_IS_DECISIVE_FOR_ROUTE_2"]:
        return False
    if "relapse" not in b["4_EVERY_DOG_RELAPSED"]:
        return False
    if "ROUTE 2" not in t["VERDICT_ON_THIS_AGENT"] or "for want of data" not in t["VERDICT_ON_THIS_AGENT"]:
        return False
    # assert the REASON in the value, not the phrase in the key -- the M.183 slip, which was checking a key
    tox = t["THE_TOXICITY_IS_NOT_ZERO_AND_THE_REASON_IS_A_PROCEDURE"]
    if "GENERAL ANAESTHESIA" not in tox or "PROCEDURAL" not in tox:
        return False
    c = THE_CANDIDATE_STILL_TO_READ
    if "not yet obtained" not in c["retrieval"]:
        return False
    # the class must NOT be recorded as closed while a stronger member is unread
    return len(c["WHAT_MUST_BE_READ_BEFORE_ANY_OF_IT_IS_USED"]) >= 4
