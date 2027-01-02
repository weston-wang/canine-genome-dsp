"""M.199. THE SEARCH M.198 REFRAMED: NOT A STRONGER VACCINE, BUT ANYTHING THAT RAISES ENDOGENOUS EFFECTOR
DENSITY IN THE CNS. A LEAD WITH A MEASURED NEGATIVE AGAINST IT. NOTHING SCORED, NOTHING RULED OUT.

Rule 18(a): no agent counts toward a closure, and NONE IS RULED OUT, on an abstract alone. Everything below is
abstract-depth and is therefore a LEAD AND A CAUTION, not a verdict either way.
B CNS row open at M.147, open now.
"""

#: THE QUANTITY. M.195: the row closes iff vaccine brain access >= 0.0625, where access is an effector-density
#: ratio (M.131). M.198: the ceiling anchored on an infused expanded product does not bound an endogenous one.
#: So the question is whether any intervention RAISES endogenous effector density in this compartment.
THE_MECHANISM_IS_REAL_AND_THE_DIRECTION_IS_RIGHT = {
    "axis": "DELIVERY / barrier opening, which the project instruction names expressly and which the histiocyte "
            "line already uses (transcranial focused ultrasound, no implant, obtainable today).",
    "PMID 42619679": {
        "what": "FUS + microbubbles in a genetically engineered (Nf1/Tp53/Pten, in utero electroporation) mouse "
                "glioma model: 'robust increases in tumor-infiltrating CD4+ helper and CD8+ effector T cells "
                "three days post-FUS', confirmed by immunofluorescence, WITHOUT altering the CD8/Treg ratio.",
        "the_half_that_makes_it_relevant": "Ki67 analysis indicated the increase was NOT driven by local "
                                           "proliferation -- so it is genuine INFLUX, which is the quantity at "
                                           "issue rather than expansion in situ.",
        "GRADE_CAUTION_STATED_FIRST": "THIS IS A bioRxiv PREPRINT, not peer-reviewed. It sits below "
                                      "ABSTRACT_ONLY on any reading-depth scale this project uses, and rule "
                                      "21(b) propagates the shallowest depth to anything derived from it.",
        "AND_IT_IS_TRANSIENT": "'By seven days post-treatment, immune differences were no longer observed.' So "
                               "the gain is a ~3-day window, not a standing elevation -- which on this model is "
                               "a DUTY question, not an access question, and duty is where M.134 found this "
                               "line duration-blind.",
    },
    "PMID 39217852": {
        "what": "FUS + microbubbles in C6 glioma rats promoted CD4+ infiltration (p<0.01), and combined with a "
                "PD-1 inhibitor raised CD4+ (p<0.05) and CD8+ (p<0.05) infiltration, smaller tumours, longer "
                "survival.",
        "caution": "C6 glioma IN SITU -- a bulky implanted tumour with a disrupted blood-TUMOUR barrier. Same "
                   "compartment objection as M.194.",
    },
}

#: THE MEASURED NEGATIVE, AND IT IS IN THE COMPARTMENT NEAREST MINE. This is why nothing is scored.
THE_NEGATIVE_SITS_IN_THE_RIGHT_COMPARTMENT = {
    "source": "PMID 25784614 / PMC4369363, doi 10.1186/s12967-015-0451-y, Chen et al., Chang-Gung Memorial "
              "Hospital and colleagues (Taiwan, so the non-English-literature instruction is met in sourcing).",
    "THE_STATEMENT": ("'FUS-induced BBB opening had no obvious effect on the T lymphocytes population in NORMAL "
                      "ANIMALS, either in the brain or systemically. Yet, it triggered MILD changes in the "
                      "tumour-infiltrating lymphocyte population, particularly CD3+CD8+ CTLs in the tumour "
                      "region.'"),
    "WHY_IT_IS_THE_DECIDING_SHAPE": (
        "My row is the INTACT-BARRIER CNS SANCTUARY after debulking -- micrometastatic disease behind an intact "
        "barrier, which is nearer to NORMAL BRAIN than to a bulky glioma. The one arm measured in normal brain "
        "reports NO OBVIOUS EFFECT on T-lymphocyte populations, and the positive arms are all in bulky tumour "
        "with a broken blood-tumour barrier. Under rule 14 a negative reported for one arm is EVIDENCE ABOUT "
        "THAT ARM, not a missing number -- so this is evidence against FUS raising effector density in the "
        "compartment I need, not an absence of evidence."),
    "WHAT_WOULD_OVERTURN_IT_AND_WHY_I_CANNOT_SAY_YET": (
        "Whether 'the T lymphocytes population' means BULK counts or ANTIGEN-SPECIFIC effectors. A bulk count in "
        "normal brain could be flat while a specific population rose, and the quantity my model needs is "
        "effector density AT THE TUMOUR, not bulk lymphocytes in normal parenchyma. THE ABSTRACT DOES NOT SAY "
        "WHICH. Rule 18(a) forbids ruling the agent out on this, exactly as it forbids scoring it in."),
    "and_the_same_paper_carries_the_more_interesting_combination": (
        "IL-12 administration 'triggered a profound increase in ALL TIL populations', and FUS + IL-12 gave the "
        "largest CTL increase AND the largest CTL/Treg ratio increase. So the candidate worth reading is not "
        "FUS alone -- which is the arm with the negative -- but FUS AS A DELIVERY ROUTE FOR A RECRUITING "
        "CYTOKINE. That is a different agent with its own harm profile and is not scored here."),
}

READS_OWED_BEFORE_ANYTHING_IS_SCORED_OR_RULED_OUT = (
    "PMC4369363 in full -- whether the normal-animal negative is a bulk or an antigen-specific measurement, and "
    "what the IL-12 arm's systemic immunotoxicity was, since IL-12's dose is limited by exactly that.",
    "PMC13483883 in full -- but it is a preprint and cannot be load-bearing whatever it says.",
    "Whether a barrier-opening route EARNS ITS KEEP here at all: the project instruction says it does so only "
    "for an agent that does not already cross and can be given at each session. A vaccine's effector DOES "
    "already cross (the patrol traffic is measured, M.131) but at ~1/1100 of blood, so 'already crosses' is "
    "satisfied in kind and not in degree. THE INSTRUCTION DOES NOT SETTLE THAT CASE and I am not reading it in "
    "my own favour.",
)


def the_lead_is_recorded_with_its_negative_and_neither_is_scored() -> bool:
    """Guard: the preprint grade must be stated before its result, the normal-brain negative must stay recorded
    as evidence about that arm, and NEITHER direction may be scored on an abstract. A later pass reporting FUS
    as a closer, or as refused, is what this forbids."""
    m = THE_MECHANISM_IS_REAL_AND_THE_DIRECTION_IS_RIGHT["PMID 42619679"]
    if "PREPRINT" not in m["GRADE_CAUTION_STATED_FIRST"]:
        return False
    if "no longer observed" not in m["AND_IT_IS_TRANSIENT"]:
        return False
    n = THE_NEGATIVE_SITS_IN_THE_RIGHT_COMPARTMENT
    if "EVIDENCE ABOUT" not in n["WHY_IT_IS_THE_DECIDING_SHAPE"]:
        return False
    if "forbids ruling the agent out" not in n["WHAT_WOULD_OVERTURN_IT_AND_WHY_I_CANNOT_SAY_YET"]:
        return False
    # the instruction's barrier-opening test must stay unresolved rather than read favourably
    return any("does not settle that case" in r.lower() for r in READS_OWED_BEFORE_ANYTHING_IS_SCORED_OR_RULED_OUT)
