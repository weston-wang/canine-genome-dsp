"""M.223. THE RELAYED MECHANISM IS CONFIRMED, ITS STRONG FORM IS REFUTED BY THE SAME SEARCH, AND A THIRD REPAIR
FOR M.222's ESCAPE FALLS OUT OF IT.

I was one step from dissolving this row's last escape on a claim that reached me as a relay. The check confirmed
the mechanism and produced its own counter-example in the same pass.

Row open at M.147, open now. Nothing scored. The escape STAYS OPEN.
"""

#: THE CLAIM UNDER TEST, and why it was not allowed to be used before checking.
THE_CLAIM = (
    "Relayed from the histiocyte line and used as M.218's whole premise: a cell-cycle pause drops CDK2, CDK2 "
    "drops MCL-1, and the cell is left holding BCL-xL alone. M.222 then noticed that if that holds, E5 -- which "
    "is DEFINED as non-dividing -- may be unable to mount the MCL-1 escape the DT2216 paper measured in its "
    "survivors, which would dissolve this row's last open escape. **THAT IS EXACTLY THE SHAPE M.195 FORBIDS: a "
    "relayed claim is not evidence, and M.195 was itself the section where a relayed question cost this line "
    "three modules of re-derivation.** So it was checked before use."
)

#: CONFIRMED, BY TWO INDEPENDENT SOURCES, AND THE FIRST IS IN THE RIGHT LINEAGE.
THE_MECHANISM_IS_REAL = {
    "the_primary_source": "According to PubMed, Choudhary / Almasan / Mazumder, Cleveland Clinic, Oncotarget "
        "2015;6(19):16912-25 (PMID 26219338, doi 10.18632/oncotarget.4857), titled 'Cyclin E/Cdk2-dependent "
        "phosphorylation of Mcl-1 determines its stability and cellular sensitivity to BH3 mimetics'.",
    "what_it_establishes": "Cyclin E/Cdk2 phosphorylates and STABILISES Mcl-1. Cyclin E depletion in several "
        "human tumour lines and in cyclin E-null mouse embryo fibroblasts gave **decreased Mcl-1 protein with NO "
        "change in Mcl-1 mRNA**, and in cyclin E's absence '**Mcl-1 ubiquitination was enhanced, leading to "
        "decreased protein stability**'. Sites named: Thr92 and Thr163 for stability, Ser64 for Bim binding.",
    "WHY_POST_TRANSLATIONAL_MATTERS_HERE": "A transcriptional mechanism and a protein-stability mechanism behave "
        "differently under quiescence, and this one is stability. The mRNA being unchanged is the load-bearing "
        "detail: it means MCL-1 levels track CDK2 ACTIVITY rather than transcription, which is what makes the "
        "cell-cycle state relevant at all.",
    "AND_IT_IS_IN_THE_RIGHT_LINEAGE": "The synergy of dinaciclib with ABT-737 and ABT-199 was shown 'in leukemic "
        "cells and **primary chronic lymphocytic leukemia patient samples**', and the record is MeSH-indexed "
        "*Leukemia, Lymphocytic, Chronic, B-Cell*. **B-LYMPHOID PRIMARY CELLS** -- not the myeloid transfer "
        "M.222's kill figure rests on.",
    "the_independent_second_source": "Phoomvuthisarn (Chulalongkorn) and Edwards (Liverpool), Clin Exp Immunol "
        "2018;192(2):171-180 (PMID 29377076, doi 10.1111/cei.13107): the CDK2 inhibitor purvalanol A caused a "
        "rapid fall in Mcl-1 'due to a ... decrease in STABILITY, with the half-life of the protein decreasing "
        "from approximately 2 h in control cells to just over 1 h'. A different cell type, a different "
        "compound, the same post-translational mechanism.",
    "RULE_20(f): AN UNREAD CORRECTION ON THE PRIMARY SOURCE": "PMID 26219338's record carries a published "
        "correction, **Oncotarget 2024 Jul 12;15:468-469, doi 10.18632/oncotarget.28593, PMID 39007277, UNREAD**. "
        "It must be read before anything derived from this paper is scored -- the same discipline M.219 applied "
        "to the other load-bearing source, and on this line that sweep has now returned a real hit twice.",
}

#: AND THE STRONG FORM IS REFUTED, BY THE SAME SEARCH THAT CONFIRMED THE MECHANISM.
THE_STRONG_FORM_DOES_NOT_HOLD = {
    "what_would_have_been_claimed": "That because E5 is non-dividing it has little CDK2 activity, therefore "
        "little MCL-1, therefore CANNOT mount the escape M.222 found -- dissolving the row's last open escape.",
    "THE_COUNTER_EXAMPLE_IS_IN_THE_SECOND_SOURCE_I_CITED_TO_SUPPORT_IT": "Its opening sentence: '**Human "
        "neutrophils are terminally differentiated cells that do not replicate and yet express a number of "
        "enzymes, notably cell cycle-dependent kinases (CDKs)**', and purvalanol A 'only induces apoptosis in "
        "neutrophils **which are dependent upon expression on this protein for survival**'. So a cell that does "
        "not divide at all still carries CDK2 activity AND is MCL-1-dependent. **'NON-DIVIDING THEREFORE NO "
        "MCL-1' IS FALSE, WITH A DIRECT HUMAN COUNTER-EXAMPLE.**",
    "so_the_escape_stays_open": "M.222's MCL-1 escape is NOT dissolved. What survives is weaker and still "
        "useful: CDK2 activity sets MCL-1 stability, and a quiescent cell plausibly has LESS of it than a "
        "cycling one -- a DIRECTION, not an exemption. Quantifying it would need MCL-1 measured in quiescent "
        "versus cycling lymphoid progenitors, which has not been searched.",
    "THE_LESSON_AND_IT_IS_THE_SECOND_TIME_THIS_SESSION": "The search that confirms a mechanism is the same "
        "search that bounds it, and the bound was in the abstract of a paper I fetched to SUPPORT the claim. "
        "M.214 had the identical shape -- both legs of an exclusion turned out measured when I went looking to "
        "question one of them. **READ THE SUPPORTING SOURCE FOR WHAT IT REFUTES, NOT ONLY FOR WHAT IT SUPPORTS.**",
}

#: THE PAYOFF: M.222's escape has a THIRD repair, and it is the first that is neither halted nor division-gated.
A_THIRD_REPAIR_FOR_THE_ESCAPE = {
    "why_a_third_was_needed": "M.222 found both obvious repairs blocked: an MCL-1 inhibitor is the most "
        "synergistic partner tested but the class is HALTED for on-target cardiac toxicity, and azacitidine does "
        "reduce MCL-1 but is DIVISION-GATED and so cannot reach E5 -- the bar that removes every cytotoxic in "
        "this pool.",
    "THE_THIRD": "A CDK INHIBITOR. Choudhary reports that '**cyclin E knock-down restored ABT-737 sensitivity to "
        "acquired and inherently resistant Mcl-1-dependent tumor cells**', that 'CDK inhibition by dinaciclib "
        "resulted in Bim release from Mcl-1 in ABT-737-resistant cells', and that dinaciclib with ABT-737 or "
        "ABT-199 gave '**robust synergistic cell death in leukemic cells and primary chronic lymphocytic "
        "leukemia patient samples**'. That is the exact escape, repaired, in B-lymphoid primary cells.",
    "WHY_IT_IS_NOT_OBVIOUSLY_DIVISION_GATED, which is the property that matters": "A cytotoxic must be "
        "incorporated during synthesis; a CDK inhibitor acts on a kinase's ACTIVITY. The neutrophil paper is the "
        "evidence that this particular activity is present and load-bearing in cells that do not replicate at "
        "all -- so the MCL-1 arm of a CDK inhibitor's action does not require the target cell to divide. **The "
        "counter-example that refuted the strong form is the same fact that makes this repair viable**, which is "
        "worth stating because it means the two findings are not independent.",
    "WHAT_IS_NOT_ESTABLISHED, and it is probably fatal": "**Dinaciclib is a pan-CDK inhibitor and is "
        "myelosuppressive.** This row's MARROW axis is at 0.9801 at the conservative quantile (M.211), so the "
        "likely outcome is an axis refusal of exactly the kind M.215 predicted for CD47 and M.207 delivered for "
        "marizomib. THAT IS THE FIRST THING TO COMPUTE and it is named before searching, per the habit that has "
        "saved this line three potency searches. A CDK2-SELECTIVE agent, rather than a pan-CDK one, is the shape "
        "that could survive it, and has not been searched.",
    "GRADE": "UNSCORED, not excluded: no catalogue entry, no toxicity profile, no kill figure, no canine data, "
        "no transporter status. Abstract depth on both sources, and the primary one has an unread correction.",
}


def the_relay_was_confirmed_its_strong_form_refuted_and_a_third_repair_found() -> bool:
    """Guard. Asserts the mechanism is recorded as post-translational with the unchanged-mRNA detail and the
    B-lymphoid lineage named; that the unread correction is flagged; that the strong form is recorded as
    REFUTED with its counter-example and that the escape is stated to stay open; and that the third repair
    carries its likely-fatal marrow objection named in advance. A later pass using 'E5 is quiescent so it
    cannot mount the MCL-1 escape' is what this forbids."""
    m = THE_MECHANISM_IS_REAL
    if "NO change in Mcl-1 mRNA" not in m["what_it_establishes"]:
        return False
    if "ubiquitination was enhanced" not in m["what_it_establishes"]:
        return False
    if "B-LYMPHOID" not in m["AND_IT_IS_IN_THE_RIGHT_LINEAGE"]:
        return False
    if "half-life" not in m["the_independent_second_source"]:
        return False
    if "39007277" not in m["RULE_20(f): AN UNREAD CORRECTION ON THE PRIMARY SOURCE"]:
        return False
    if "UNREAD" not in m["RULE_20(f): AN UNREAD CORRECTION ON THE PRIMARY SOURCE"]:
        return False
    s = THE_STRONG_FORM_DOES_NOT_HOLD
    if "do not replicate" not in s["THE_COUNTER_EXAMPLE_IS_IN_THE_SECOND_SOURCE_I_CITED_TO_SUPPORT_IT"]:
        return False
    if "IS FALSE" not in s["THE_COUNTER_EXAMPLE_IS_IN_THE_SECOND_SOURCE_I_CITED_TO_SUPPORT_IT"]:
        return False
    if "NOT dissolved" not in s["so_the_escape_stays_open"]:
        return False
    if "a DIRECTION, not an exemption" not in s["so_the_escape_stays_open"]:
        return False
    r = A_THIRD_REPAIR_FOR_THE_ESCAPE
    if "chronic lymphocytic leukemia patient samples" not in r["THE_THIRD"]:
        return False
    if "myelosuppressive" not in r["WHAT_IS_NOT_ESTABLISHED, and it is probably fatal"]:
        return False
    if "0.9801" not in r["WHAT_IS_NOT_ESTABLISHED, and it is probably fatal"]:
        return False
    if "UNSCORED, not excluded" not in r["GRADE"]:
        return False
    return "relayed claim is not evidence" in THE_CLAIM
