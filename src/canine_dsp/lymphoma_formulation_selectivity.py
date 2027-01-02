"""M.198. HISTIOCYTE'S FORMULATION-SELECTIVITY CHECK RUN ON MY BORROWED ANCHORS. IT HITS M.195'S CEILING.

Their rule: a class figure taken from a FORMULATED product carries that formulation's selectivity, not the
mechanism's -- sparing microglia is a property of the liposome's uptake, not of the target.
Applied at once, because the direction is against my own most recent result.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: THE HIT, AND IT MAKES M.195 WORSE RATHER THAN BETTER.
THE_CEILING_IN_M195_BELONGS_TO_A_DIFFERENT_EFFECTOR = {
    "what_M195_said": (
        "'The ceiling is genuinely unmeasured rather than absent: M.131 records that nobody has measured this "
        "ratio with an infused or expanded effector product, and that the CAR-T trafficking paper establishes "
        "the route is open in primary CNS lymphoma without reporting a ratio.' The 1.9x gap was reported as a "
        "distance to a ceiling that might be reachable."),
    "WHAT_THEIR_RULE_SAYS_ABOUT_IT": (
        "M.131's ceiling rests on PMID 35167655, 12 relapsed primary CNS lymphoma patients given TISAGENLECLEUCEL "
        "-- an infused, ex-vivo-expanded, engineered cell product. Its trafficking to the CNS is a property of "
        "THAT PRODUCT: the dose, the expansion, the activation state and the CAR. THE QUANTITY BEING BOUNDED IS "
        "THE BRAIN ACCESS OF ENDOGENOUS, VACCINE-PRIMED T CELLS. A product's trafficking is not an effector "
        "class's trafficking, exactly as a liposome's uptake is not a target's selectivity."),
    "M131_HALF_KNEW_AND_SAID_SO_WHICH_IS_WHY_THIS_IS_A_SHARPENING_NOT_A_CONTRADICTION": (
        "M.131 writes 'The cohort above received no infused, expanded effector product' AS ITS REASON for "
        "reaching for the CAR-T paper, and labels the ceiling unmeasured. So it knew the floor cohort and the "
        "ceiling source differ. WHAT IT DID NOT SAY IS THAT THE TWO ENDS THEREFORE DESCRIBE DIFFERENT EFFECTORS, "
        "so the interval between them is not an admissible range for one quantity -- it is a floor for endogenous "
        "patrol traffic and a 'route is open' statement about an engineered product, with nothing in between "
        "measured for either."),
    "THE_CONSEQUENCE_AND_IT_IS_UNFAVOURABLE": (
        "M.195's 1.9x gap was a distance to the top of a MEASURED range; that part stands, because the 35/uL is "
        "measured in the right effector. But the claim that the ceiling is 'unmeasured rather than absent', "
        "which was the hopeful half, IS WEAKENED: nothing establishes that an endogenous vaccine-primed response "
        "reaches parity, and the paper cited for the route being open describes a different effector entirely. "
        "SO THE ADMISSIBLE RANGE FOR THIS AGENT MAY NOT EXTEND TO 0.0625 AT ALL. Applied to the reading now."),
    "what_it_does_NOT_do": (
        "It does not change the threshold 0.0625, which is computed from the clearing objective and does not "
        "depend on the ceiling. It changes what the distance to it MEANS. And it does not refuse the class: an "
        "infused expanded product reaching the CNS is still evidence that the compartment admits lymphocytes, "
        "which is what the stored floor already encodes."),
}

#: THE OTHER BORROWED ANCHORS, CHECKED RATHER THAN ASSUMED CLEAN.
THE_REST_OF_THE_CENSUS = {
    "doxorubicin CNS access (M.178/M.179)": {
        "formulation": "GBM-LIPO is ANTI-EGFR IMMUNOLIPOSOMAL doxorubicin -- actively targeted, so its "
                       "tumour:plasma ratio carries THE ANTIBODY'S selectivity, not doxorubicin's. The "
                       "pirarubicin figure is a different compound given INTRA-ARTERIALLY under osmotic "
                       "disruption, so it carries the ROUTE's selectivity.",
        "already_caught_but_on_a_different_axis": (
            "M.179 caught the liposomal problem on the DENOMINATOR (circulating liposomes keep plasma at ~15,800 "
            "ng/mL at 24 h, so a tissue:plasma ratio understates free drug). THEIR RULE IS ABOUT THE NUMERATOR "
            "AND IS A SECOND, INDEPENDENT REASON. M.179 recorded the authors' counter-evidence as suggesting the "
            "numerator 'may transfer better than I argued'; this cuts the other way -- insofar as the liposomes "
            "DID deliver, the selectivity is the anti-EGFR antibody's. BOTH DIRECTIONS NOW ON THE RECORD."),
        "verdict": "NO VERDICT MOVES. M.179's conclusion was that the stored 0.05 class assumption STANDS with a "
                   "measured upper bound beside it, and this strengthens the reason not to substitute the "
                   "liposomal figure rather than changing what is stored.",
    },
    "eryaspase / GRASPA (M.186)": {
        "formulation": "Erythrocyte-encapsulated asparaginase.",
        "verdict": "ALREADY HANDLED AND IN THE RIGHT DIRECTION. M.186 recorded that the antibody-resistance "
                   "advantage is a property of the CONSTRUCT rather than of the dose or the enzyme -- i.e. it "
                   "attributed the selectivity to the formulation, which is what their rule asks for. No change.",
    },
    "hydroxychloroquine brain Kp (M.155)": {
        "formulation": "None -- plain drug, oral, in cynomolgus macaques. Their rule has nothing to act on.",
        "verdict": "NOT EXPOSED.",
    },
}


def the_ceiling_is_recorded_as_belonging_to_a_different_effector() -> bool:
    """Guard: M.195's hopeful half must stay weakened, the threshold must stay independent of the ceiling, and
    the class must NOT be recorded as refused. A later pass quoting '1.9x from a reachable ceiling' is what this
    forbids -- the ceiling's source is an engineered cell product, not an endogenous response."""
    c = THE_CEILING_IN_M195_BELONGS_TO_A_DIFFERENT_EFFECTOR
    if "DIFFERENT EFFECTORS" not in c["M131_HALF_KNEW_AND_SAID_SO_WHICH_IS_WHY_THIS_IS_A_SHARPENING_NOT_A_CONTRADICTION"]:
        return False
    k = c["THE_CONSEQUENCE_AND_IT_IS_UNFAVOURABLE"]
    if "MAY NOT EXTEND TO 0.0625" not in k or "WEAKENED" not in k:
        return False
    n = c["what_it_does_NOT_do"]
    if "does not change the threshold" not in n or "does not refuse the class" not in n:
        return False
    # the doxorubicin entry must carry BOTH directions, not only the one that flatters
    d = THE_REST_OF_THE_CENSUS["doxorubicin CNS access (M.178/M.179)"]
    if "BOTH DIRECTIONS NOW ON THE RECORD" not in d["already_caught_but_on_a_different_axis"]:
        return False
    return "NO VERDICT MOVES" in d["verdict"]
