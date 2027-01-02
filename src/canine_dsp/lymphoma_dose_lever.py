"""M.192. THE M.151 DOSE LEVER TESTED ON THIS ROW AND REFUTED, AND A CORRECTION TO MY OWN FRAMING.

NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: M.151 closed the T systemic row by DOSE rather than by a drug: oral cytarabine carried 55.6% of the binding
#: axis and cutting it to 0.50 fitted the row at no cost in kill. M.188 found this row's IMMUNE_MEDIATED axis has
#: exactly ONE contributor, the tandem CAR-T at 0.350, so the same lever was the obvious thing to try.
THE_CART_DOSE_SWEEP = {
    "configuration": "stored CLEARING_PROGRAMME_WITH_CLOSER[('B', CNS)] with hydroxychloroquine added at 1.0, "
                     "which is how M.153 scores this row. Requirement bisected to 1e-4 on "
                     "lymphoma_clearing_objective.score(...)[0] == 0, i.e. every lineage cleared INSIDE every "
                     "agent's own window.",
    "requirement_by_cart_dose": {0.99: 0.14662, 0.80: 0.18141, 0.60: 0.24191, 0.40: 0.36283,
                                 0.20: None, 0.00: None},
    "THE_LEVER_IS_REFUTED_AND_MONOTONICALLY": (
        "Backing the CAR-T off makes the requirement STRICTLY WORSE at every step -- 0.147, 0.181, 0.242, 0.363, "
        "then never at 0.20 and never without it. There is no interior optimum to find. The T systemic row's "
        "lever worked because the agent being cut was division-gated with defeats=() and was clearing nothing "
        "(M.151 measured removing it ENTIRELY as moving the clear day 127.9 -> 128.1); here the agent being cut "
        "is the row's PRINCIPAL KILLER. So the lever is not a general one: it works on an agent that occupies "
        "budget without contributing kill, and fails on one that does both."),
    "it_also_disposes_of_the_obvious_variant": (
        "Removing the CAR-T entirely does not close the row either, so this is not a case where the budget "
        "freed by dropping it could be spent on something better -- there is no rate at which the remainder "
        "clears."),
}

#: A CORRECTION TO HOW I HAVE BEEN DESCRIBING THIS ROW, forced by the same run. It runs against my own framing.
THE_BUDGET_IS_NOT_BINDING_AT_THE_STANDARD_LEVEL = {
    "what_the_run_shows": "two_phase_budget returns ok=True at EVERY dose tested, with no worst axis, at the "
                          "default level=0.90.",
    "what_I_have_been_saying": (
        "M.181 onward I have described this row as 'out of toxicity budget on every axis a lymphoma agent "
        "normally loads', and M.185-M.191 built on that -- it is why the metabolic candidate's fresh pancreatic "
        "axis mattered and why the alpha emitter was refused."),
    "BOTH_ARE_TRUE_AND_THEY_ARE_DIFFERENT_READINGS": (
        "M.181's 0.990 and 0.956 are the CONSERVATIVE QUANTILE figures; the budget passing here is the STANDARD "
        "level. Quoting one as the other is the M.142 defect, and my shorthand has been doing that by dropping "
        "the qualifier. THE OUT-OF-BUDGET READING STILL GOVERNS A CLOSURE CLAIM, because M.157 established "
        "every input must be read at its unfavourable end for a closure and M.148 found the carrier "
        "undercharged 3.333x so the corner widens. But the unqualified sentence was wrong and is withdrawn: the "
        "correct form is 'out of budget at the conservative quantile, inside it at the standard level'."),
    "WHAT_IT_CHANGES_ABOUT_THE_SEARCH": (
        "At the standard level the row is short of KILL, not of budget: requirement 0.14662 against the 0.11900 "
        "floor, i.e. about 0.028/day missing. That is a different target for a search than 'find an agent whose "
        "harm lands on a fresh axis', and both now stand side by side rather than one silently replacing the "
        "other. NOTE the three figures on this row are NOT interchangeable: 0.11933 (M.153, M.147 schedule and "
        "window settings), 0.18128 (M.163, stored programme without those settings) and 0.14662 (here, stored "
        "programme WITH the closer added). Each section says which it is."),
}

#: The three checks the spleen line sent, answered.
THE_THREE_CHECKS = {
    "1_the_cell_fraction_may_be_inside_the_scoring_protocol": {
        "their_point": "the standard graded IHC protocol is defined in CELL terms (weak in under half of cells, "
                       "strong in over half, and so on), so a 'percent of tumours positive' paper often carries "
                       "the per-cell quantity; re-read the sources before calling a cell fraction unmeasured.",
        "IT_CORRECTS_M189_AND_CHANGES_NO_VERDICT": (
            "M.189 said 'none of the three sources states its threshold', which was a claim about what I had "
            "read rather than about what the sources contain, and their point is that a graded score would "
            "supply it. ACCEPTED AS A CORRECTION TO THAT SENTENCE. It changes no verdict, because M.189 refused "
            "the alpha emitter on the ON-TARGET AXIS argument and not on the cell fraction -- the fraction was "
            "part two and the refusal was part three. Keeping those apart is the point."),
        "and_my_catalogue_still_holds_no_such_figure": (
            "The grep stands: no CD19, CD20, CD5 or CD7 expression or positivity figure exists anywhere in the "
            "catalogue or escape ledger, so there is nothing here to re-read."),
    },
    "2_within_sample_versus_between_sample_heterogeneity": {
        "their_point": "between-sample spread you could select dogs for; within-sample you cannot; check whether "
                       "the papers report within-sample variation the strata cannot represent.",
        "answer": "The both-antigens-lost stratum is a between-dog property, as they say. Within-sample "
                  "variation is NOT representable by it -- but on this line it does not need to be, because "
                  "nothing is priced by a fraction of cells (check 1). It WOULD become live the moment an "
                  "agent whose requirement is a cell fraction entered, which is precisely the alpha emitter. "
                  "RECORDED AS A CONDITION ON THAT CLASS rather than as a defect now.",
    },
    "3_canine_normal_tissue_expression_in_the_binding_organ": {
        "their_point": "their target is on canine pulmonary capillary endothelium and not on human, the harm is "
                       "on-target so no construct helps, and A HUMAN HARM RATE CANNOT SEE A CANINE EXPRESSION "
                       "SITE THAT HUMAN TISSUE LACKS -- it bounds only the axis it measured.",
        "searched": "A PubMed search for CD20 expression in normal canine tissues returns ONE record, PMID "
                    "2137673 from 1990, predating the canine nomenclature. NO CANINE NORMAL-TISSUE SURVEY OF "
                    "THESE TARGETS EXISTS.",
        "THE_CONCERN_IS_LIVE_HERE_IN_A_STRONGER_FORM_THAN_THEY_DESCRIBE": (
            "CD19 and CD20 are lineage-restricted in every species examined, which is why they are diagnostic "
            "markers, so a pulmonary-endothelium analogue is not documented. But this row's immune load is not "
            "a human harm rate at all: M.188 read its entry and it says 'in vitro only (PMID 42480604); "
            "toxicity and persistence in vivo NOT FOUND'. An in vitro figure cannot see ANY in vivo site in ANY "
            "species, which is weaker than the case they are warning about. The direction is already on the "
            "record and is unfavourable -- M.148 found the carrier undercharged 3.333x."),
    },
}


def the_lever_is_refuted_and_my_framing_correction_stands() -> bool:
    """Guard: the dose lever must stay refuted monotonically, and the out-of-budget shorthand must stay
    withdrawn in favour of the qualified form -- a favourable-sounding shorthand is what a later pass reuses."""
    s = THE_CART_DOSE_SWEEP["requirement_by_cart_dose"]
    vals = [s[d] for d in (0.99, 0.80, 0.60, 0.40) ]
    if vals != sorted(vals):
        return False                      # must be strictly worsening as the dose falls
    if s[0.20] is not None or s[0.00] is not None:
        return False
    c = THE_BUDGET_IS_NOT_BINDING_AT_THE_STANDARD_LEVEL
    if "withdrawn" not in c["BOTH_ARE_TRUE_AND_THEY_ARE_DIFFERENT_READINGS"]:
        return False
    if "STILL GOVERNS A CLOSURE CLAIM" not in c["BOTH_ARE_TRUE_AND_THEY_ARE_DIFFERENT_READINGS"]:
        return False
    # case-insensitive: the stored text capitalises the NOT for emphasis and that emphasis is deliberate
    return "not interchangeable" in c["WHAT_IT_CHANGES_ABOUT_THE_SEARCH"].lower()
