"""M.200. THE FUS PAPER READ IN FULL. IT CARRIES THE MEASUREMENT, THE NEGATIVE, AND A TEMPTING PRODUCT THAT
MUST NOT BE FORMED.

PMID 25784614 / PMC4369363, doi 10.1186/s12967-015-0451-y. Chen et al., Chang-Gung Memorial Hospital and
Chang-Gung University, Taoyuan, Taiwan -- so the non-English-literature instruction is met in sourcing rather
than claimed. C6 glioma in Sprague-Dawley rats, 0.5 MHz, 5 W, Sonovue microbubbles.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: WHAT FUS ALONE ACTUALLY DOES, READ FROM THE BODY WITH ITS n AND ITS p.
THE_MEASUREMENT = {
    "in_brain_TUMOUR_tissue": "CD3+CD8+ cytotoxic T lymphocytes rose ABOUT 2-FOLD, from 1.99 +/- 0.73% to "
                              "4.41 +/- 0.58%, p = 0.004, n = 12 per group. CTL/Treg ratio rose from "
                              "1.19 +/- 0.38 to 2.12 +/- 0.70, p = 0.035.",
    "IN_NORMAL_BRAIN_WHICH_IS_THE_COMPARTMENT_NEAREST_MINE": (
        "'Aside from a slight increase in Th cells (from 1.07 +/- 0.47% to 2.14 +/- 1.29% in 5 W exposure, but "
        "WITHOUT STATISTICAL SIGNIFICANCE (p = 0.12), THERE WERE NO CHANGES IN THE POPULATIONS OF EITHER CTL OR "
        "Treg CELLS after FUS exposure.' n = 7 per group, and the BBB opening itself was confirmed by Evans "
        "blue, so this is not a failure to open the barrier -- the barrier opened and the CTLs did not come."),
    "THE_AUTHORS_GIVE_THE_MECHANISTIC_REASON_AND_IT_IS_WHY_THIS_IS_AN_EXCLUSION_NOT_AN_ABSENCE": (
        "Their Discussion: FUS 'provides transient micro-vascular and micro-environmental changes IN THE TUMOR "
        "BED, leading to an increase in TUMOR cytokine/chemokine release and triggering TIL infiltration', and "
        "'simply changes in the micro-environment DID NOT enhance systemic or local immunological response IN "
        "NORMAL TISSUE, but did significantly induce the infiltration of CTLs INTO TUMORS'. SO THE RECRUITMENT "
        "IS DRIVEN BY CHEMOKINE RELEASE FROM A TUMOUR BED, NOT BY THE BARRIER BEING OPEN. Rule 13 requires a "
        "stated scientific reason rather than absent data, and this is one."),
}

#: THE HARDER LIMIT, AND IT IS THE ONE THAT BEARS ON A KILL RATE.
THE_TWO_FOLD_DID_NOT_CONVERT_INTO_ANYTHING = {
    "tumour_progression": "FUS alone did NOT suppress it -- p = 0.114 in week 1 and p = 0.345 in week 2 against "
                          "control.",
    "survival": "FUS alone: median 23 days against control 21, p = 0.116. NOT SIGNIFICANT.",
    "WHY_THIS_IS_DECISIVE_FOR_THIS_MODEL": (
        "On this line effector density enters as an ACCESS MULTIPLIER ON A KILL RATE. A measured 2-fold rise in "
        "intratumoural CTLs that produced NO tumour control and NO survival benefit is direct evidence that, in "
        "this system, the added cells did not kill. An access gain that does not convert into kill is not the "
        "quantity M.195's threshold is written in. THIS IS THE UNFAVOURABLE READING AND IT IS THE ONE TAKEN."),
    "what_DID_work_and_why_it_is_a_different_agent": (
        "IL-12 + FUS: median survival 30 days against 21, IST 42.9%, p < 0.001, with intratumoural IL-12 up "
        "2.87-fold and CTL/Treg up to 3.0 +/- 0.99. REAL, and it is the combination the paper is about. BUT "
        "IL-12 IS A NEW AGENT WITH ITS OWN HARM, and the paper's own premise is that its 'dosage has been "
        "limited by potential systemic immunotoxicity'. Its axis is IMMUNE_MEDIATED -- which M.188 measured as "
        "this row's spent axis, sole contributor 0.350 with 0.044 headroom, the same axis that refused "
        "asparaginase at M.187. So IL-12 is a candidate that must be priced on the axis least able to afford "
        "it. NOT SCORED, and named as the next thing to price rather than as a closer."),
}

#: THE PRODUCT THAT MUST NOT BE FORMED. Naming it because it is exactly what a later pass would reach for.
THE_ARITHMETIC_THAT_LOOKS_AVAILABLE_AND_IS_FORBIDDEN = {
    "the_temptation": (
        "M.195 found the row short by 1.9x at the top of the measured access range. This paper measures a 2-fold "
        "CTL increase from FUS. 2.0 >= 1.9, so it LOOKS as though FUS closes the gap exactly."),
    "WHY_IT_IS_WRONG_AND_THERE_ARE_FOUR_REASONS_EACH_SUFFICIENT": (
        "(1) DIFFERENT QUANTITIES: the 1.9x gap is in a CSF-lymphocyte-to-blood-lymphocyte ratio in human "
        "non-Hodgkin lymphoma patients (M.131); the 2-fold is a PERCENTAGE OF CELLS IN DISSOCIATED RAT GLIOMA "
        "TISSUE. A share of cells in a tumour digest is not a concentration ratio against blood, and rule 21(d)'s "
        "relative -- a fraction of one thing is not a fraction of another -- applies directly. "
        "(2) DIFFERENT COMPARTMENTS: the 2-fold is measured in bulky tumour with a broken blood-tumour barrier; "
        "the row's compartment is the intact-barrier sanctuary, where this same paper measured NO CTL CHANGE. "
        "(3) THE MECHANISM DOES NOT TRANSFER: the authors attribute the recruitment to tumour-bed chemokine "
        "release, which micrometastatic disease behind an intact barrier does not supply at that scale. "
        "(4) IT DID NOT CONVERT INTO KILL, so even taken at face value it multiplies an access term whose own "
        "trial shows no corresponding effect. MULTIPLYING A MEASURED ACCESS FLOOR BY A FOLD-CHANGE FROM A "
        "DIFFERENT QUANTITY IN A DIFFERENT COMPARTMENT IN A DIFFERENT SPECIES IS NOT A TRANSFER, IT IS A "
        "COINCIDENCE OF UNITS."),
}

#: Where this leaves the axis. Stated so the next pass does not re-search it.
WHERE_THE_DELIVERY_AXIS_STANDS = (
    "FUS ALONE IS REFUSED for this row, on a stated mechanism (recruitment needs a tumour bed) plus a measured "
    "negative in the nearest compartment (no CTL change in normal brain with the barrier confirmed open) plus a "
    "measured failure to convert (no progression or survival effect). That is rule 13's form, not an absence.",
    "The project instruction's test is also failed on its own terms: a barrier-opening route earns its keep only "
    "for an agent that DOES NOT ALREADY CROSS. A vaccine's effector already crosses -- and this paper shows "
    "that opening the barrier does not increase the crossing in normal brain, which is the cleanest possible "
    "demonstration that the barrier is not what limits lymphocyte entry. M.131 said the same thing from the "
    "other side: 'lymphoid migration into this compartment is not leak, it is a mechanism.' A MECHANISM IS NOT "
    "OPENED BY MAKING A HOLE.",
    "IL-12, or another recruiting cytokine, is the candidate that remains on this axis, and it must be priced "
    "on IMMUNE_MEDIATED where there is 0.044 of headroom. NOT YET PRICED.",
)


def fus_is_refused_on_mechanism_and_the_product_is_forbidden() -> bool:
    """Guard: FUS must stay refused on a stated mechanism plus a measured negative rather than on absent data,
    the non-conversion must stay recorded, and the 2.0-vs-1.9 product must stay named as forbidden with its
    reasons. A later pass forming that product is precisely what this exists to stop."""
    m = THE_MEASUREMENT
    if "NO CHANGES IN THE POPULATIONS OF EITHER CTL" not in m["IN_NORMAL_BRAIN_WHICH_IS_THE_COMPARTMENT_NEAREST_MINE"]:
        return False
    if "barrier opened and the CTLs did not come" not in m["IN_NORMAL_BRAIN_WHICH_IS_THE_COMPARTMENT_NEAREST_MINE"]:
        return False
    if "TUMOUR BED, NOT BY THE BARRIER BEING OPEN" not in m["THE_AUTHORS_GIVE_THE_MECHANISTIC_REASON_AND_IT_IS_WHY_THIS_IS_AN_EXCLUSION_NOT_AN_ABSENCE"]:
        return False
    c = THE_TWO_FOLD_DID_NOT_CONVERT_INTO_ANYTHING
    if "did not kill" not in c["WHY_THIS_IS_DECISIVE_FOR_THIS_MODEL"]:
        return False
    if "NOT SCORED" not in c["what_DID_work_and_why_it_is_a_different_agent"]:
        return False
    f = THE_ARITHMETIC_THAT_LOOKS_AVAILABLE_AND_IS_FORBIDDEN["WHY_IT_IS_WRONG_AND_THERE_ARE_FOUR_REASONS_EACH_SUFFICIENT"]
    if not all(k in f for k in ("(1)", "(2)", "(3)", "(4)")):
        return False
    return "COINCIDENCE OF UNITS" in f
