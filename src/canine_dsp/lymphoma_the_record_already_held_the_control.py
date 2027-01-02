"""M.226. THE M.138 SHAPE CHECKED AGAIN AND FOUND CLEAN THIS TIME -- and a measured CSF figure for a licensed
drug was already sitting on this branch as a control rather than as a candidate.

Row open at M.147, open now. Nothing scored. No correction is owed; the value of this section is that it closes
two questions a later pass would otherwise open.
"""

#: WHAT THE RECORD ALREADY HELD, found by grepping the branch rather than the literature. Rule 1.
THE_VIENNA_PANEL_IS_ALREADY_ON_THIS_BRANCH = {
    "where": "`core/lymphoma_universe.py` (the panobinostat entry's comment block), "
        "`lymphoma_panobinostat_access.py` (twice, as structured evidence), `docs/universe/SWEEP_outside_model.md` "
        "and `docs/LYMPH_NODE_STATUS.md`.",
    "what_it_says": "According to PubMed, PMID 32493453 (doi 10.1186/s40478-020-00953-2, Vienna): ventricular CSF "
        "via Ommaya reservoir in brain-tumour patients, HPLC-MS, LOD well under 1 ug/L. Panobinostat NOT "
        "DETECTED, while **in the same assay and cohort vorinostat 75.4 nM, ribociclib 44.1, imatinib 77.7, "
        "regorafenib 6.7 and dasatinib 1.2 WERE detected**.",
    "WHY_IT_MATTERS_THAT_IT_WAS_ALREADY_HERE": "The histiocyte line's rule-14 case, which CLAUDE.md records as "
        "failure 9, turns on ribociclib reaching gadolinium-non-enhancing tumour. **A second, independent "
        "ribociclib CSF measurement has been on THIS branch since M.136, carried as a CONTROL for the "
        "panobinostat negative and never read as anything else.** A later pass that 'discovers' it would be "
        "re-deriving the record, which is CLAUDE.md failure 1. Recorded so that cannot happen.",
    "AND_RIBOCICLIB_IS_NOT_A_CANDIDATE_FOR_THIS_ROW, stated so it is not chased": "CDK4/6 inhibition works by "
        "arresting cycling cells in G1. **E5 is ALREADY non-dividing, so arresting it changes nothing** -- and on "
        "this line arrest is how a cell ESCAPES rather than how it is killed (E5 is non-dividing AND pump-high by "
        "construction). The access figure is real and the mechanism is the wrong one. This is NOT the same as "
        "M.223's CDK2 repair, whose target is a kinase ACTIVITY shown to operate in cells that never replicate.",
}

#: THE CHECK THAT MATTERED: vorinostat's access is a RODENT Kp while a HUMAN measurement sits two entries above.
THE_M138_SHAPE_CHECKED_AGAIN = {
    "the_suspicion": "Vorinostat's stored brain access is **0.06**, graded 'MEASURED unbound CNS-tissue-to-plasma "
        "partition coefficient 0.06 +/- 0.02 **in mouse** (PMID 39893010)'. Rule 14 is explicit that a "
        "MEASUREMENT IN THE COMPARTMENT AT ISSUE outranks any inference into it, a rodent Kp named as the "
        "example -- and a human ventricular-CSF measurement of the SAME DRUG is cited two entries above in the "
        "SAME FILE. M.138's own note reads 'brain access was 0.0 with the reason no figure found. THE FIGURE WAS "
        "IN THE PAPER THIS ENTRY ALREADY CITES.' The same shape, one entry along.",
    "why_it_could_not_be_converted_directly": "A CSF concentration is not an access fraction without a matched "
        "plasma denominator, and the panobinostat entry already states the obstacle: 'neither paper reports "
        "matched plasma ... so a ratio cannot be computed without inventing its denominator.' So the human figure "
        "was read the way that entry reads its own ceiling -- **absolute concentration in the compartment against "
        "THIS agent's own IC50**.",
    "THE_ARITHMETIC": "75.4 nM against vorinostat's stored canine IC50 range of 0.6-4.8 uM gives **0.0157 to "
        "0.1257**. The stored 0.06 sits inside that bracket and near its middle.",
    "THE_VERDICT_AND_IT_IS_CONFIRMATORY": "**THE RODENT Kp AND THE HUMAN CSF MEASUREMENT AGREE. No correction is "
        "owed and the direction is neither favourable nor unfavourable.** Recorded because the M.138 shape has "
        "now been checked twice on this file and found to be a real defect once and clean once -- which is "
        "exactly why it has to be checked rather than assumed either way.",
    "WHAT_IT_SETTLES_FOR_THE_CANDIDATE": "Vorinostat's effective kill of **0.0016/day** is therefore NOT "
        "understated. M.217 put vorinostat in group 5 -- direct apoptosis, the only killing step whose members "
        "carry no shared failure tag, and the emptiest at 0.0024/day total. **SO GROUP 5's EMPTINESS IS REAL, "
        "and the BCL-xL candidate gets no free boost from its only neighbour there.** A candidate joining that "
        "group carries the group alone, which is what makes it an independent closer and also what makes it "
        "load-bearing."
}

#: THE CLASS-LEVEL DATUM THAT DOES SURVIVE, STATED AT ITS STRENGTH AND NOT TRANSFERRED.
WHAT_THE_PANEL_IS_AND_IS_NOT_EVIDENCE_FOR = (
    "The panel -- vorinostat 75.4, imatinib 77.7, ribociclib 44.1, regorafenib 6.7, dasatinib 1.2 nM, one "
    "panobinostat non-detect -- is a CLASS-LEVEL EXISTENCE PROOF that small-molecule kinase and HDAC inhibitors "
    "reach ventricular CSF at single-to-tens of nanomolar in humans. **IT IS NOT AN ACCESS FIGURE FOR ANY OTHER "
    "COMPOUND.** Rule 15 forbids attaching one compound's exposure to another without a written comparison and a "
    "direction, and the panel's own spread is 60-fold across five drugs of broadly similar size, which is itself "
    "the reason a class figure cannot stand in for a measurement. Where it IS relevant to M.220: that worry was "
    "whether a ~1500 Da PROTAC crosses at all, and nothing in this panel speaks to a molecule of that size -- "
    "every member is a conventional small molecule. So the panel bounds the SMALL-MOLECULE question and leaves "
    "the degrader's own access exactly as unmeasured as M.220 recorded it."
)


def the_record_already_held_the_control_and_the_rodent_kp_agrees_with_it() -> bool:
    """Guard. Asserts the Vienna panel is recorded as ALREADY on this branch with the places it lives; that
    ribociclib is ruled out on mechanism rather than access and the reason is stated; that the vorinostat
    check is recorded as CONFIRMATORY with its arithmetic and the denominator obstacle that forced the
    IC50 reading; that group 5's emptiness is therefore real; and that the panel is barred from transferring
    to the degrader. A later pass 'discovering' the ribociclib figure, or raising vorinostat's access on the
    human number, is what this forbids."""
    v = THE_VIENNA_PANEL_IS_ALREADY_ON_THIS_BRANCH
    if "75.4 nM" not in v["what_it_says"] or "44.1" not in v["what_it_says"]:
        return False
    if "never read as anything else" not in v["WHY_IT_MATTERS_THAT_IT_WAS_ALREADY_HERE"]:
        return False
    k = "AND_RIBOCICLIB_IS_NOT_A_CANDIDATE_FOR_THIS_ROW, stated so it is not chased"
    if "ALREADY non-dividing" not in v[k] or "wrong one" not in v[k]:
        return False
    m = THE_M138_SHAPE_CHECKED_AGAIN
    if "in mouse" not in m["the_suspicion"]:
        return False
    if "inventing its denominator" not in m["why_it_could_not_be_converted_directly"]:
        return False
    if "0.0157 to" not in m["THE_ARITHMETIC"] or "0.1257" not in m["THE_ARITHMETIC"]:
        return False
    if "AGREE" not in m["THE_VERDICT_AND_IT_IS_CONFIRMATORY"]:
        return False
    if "No correction is" not in m["THE_VERDICT_AND_IT_IS_CONFIRMATORY"]:
        return False
    if "EMPTINESS IS REAL" not in m["WHAT_IT_SETTLES_FOR_THE_CANDIDATE"]:
        return False
    if "NOT AN ACCESS FIGURE FOR ANY OTHER" not in WHAT_THE_PANEL_IS_AND_IS_NOT_EVIDENCE_FOR:
        return False
    return "exactly as unmeasured" in WHAT_THE_PANEL_IS_AND_IS_NOT_EVIDENCE_FOR
