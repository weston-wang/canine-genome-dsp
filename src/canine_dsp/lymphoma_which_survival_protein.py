"""M.218. WHICH SURVIVAL PROTEIN THE ARREST LEAVES THE CELL HOLDING -- the question M.217 borrowed and had never
asked here. It has a documented answer for stem-like progenitors, and the toxicity that would refuse it is
engineered around rather than assumed away.

Row open at M.147, open now. NOTHING SCORED: no catalogue entry, no potency, no access, no profile, no run.
"""

#: The question, and why this line had never asked it.
THE_QUESTION = (
    "The histiocyte line's framing: the useful question is not whether an agent arrests a cell, but WHICH SURVIVAL "
    "PROTEIN THE ARREST LEAVES THE CELL HOLDING. On their line arrest is what makes the cell killable (the pause "
    "drops CDK2, CDK2 drops MCL-1, the cell is left on BCL-xL alone). On this line arrest is how a cell ESCAPES, "
    "because E5 is modelled as non-dividing AND pump-high -- a deliberate conjunction. SAME VARIABLE, OPPOSITE "
    "SIGN, and a rule written from either end is wrong about the other. So the question transfers even though "
    "their conclusion does not, and it had never been asked here."
)

#: THE ANSWER, AT ABSTRACT DEPTH, IN THE POPULATION THAT MATTERS.
BCL_XL_IS_THE_DEPENDENCE_OF_STEM_LIKE_PROGENITORS = {
    "the_load_bearing_source": "Wang / Konopleva, Blood 2025 (PMID 40163809, doi 10.1182/blood.2024027117), "
        "post-MPN AML. Single-cell multiomics: leukaemia cells carrying both driver and TP53 mutations showed "
        "**higher BCL2L1 expression and elevated scores for LEUKEMIA STEM CELL, megakaryocyte development and "
        "erythroid progenitor** than wild-type cells. **'BH3 PROFILING CONFIRMED A STRONG DEPENDENCE ON BCL-xL'**. "
        "DT2216 'effectively inhibited the clonogenic potential of **CD34+ leukemia cells** from patients'.",
    "WHY_CD34_IS_THE_POINT": "E5 is defined on this line as a CD34+/CD117+/CD133+ lymphoid progenitor (PMID "
        "21777289, 28 dogs, clonally identical to bulk). **THE MARKER IN THE SOURCE IS E5'S OWN MARKER**, and the "
        "readout is clonogenic potential, which is the property E5 contributes -- not bulk viability.",
    "the_coherence_check_that_passes": "If quiescence drops MCL-1 and leaves the cell on BCL-xL, then a "
        "BCL-2-SELECTIVE agent should fail on this lineage. **VENETOCLAX IS ALREADY IN THIS CATALOGUE AND DOES "
        "NOTHING HERE** (M.214: efflux True, CNS access 0.0074). Its failure is now PREDICTED BY THE MECHANISM "
        "rather than only by its access figures, which is a check the hypothesis could have failed and did not.",
    "DEPTH": "ABSTRACT_ONLY, and rule 21(b) propagates that to anything derived. Also: the species is human and "
        "the disease is myeloid, so this is a cross-species AND cross-lineage transfer of a DEPENDENCE, not of a "
        "rate. Nothing here is a potency.",
}

#: THE TOXICITY IS ENGINEERED AROUND BY CONSTRUCTION, WHICH IS THE PART THAT MATTERS ON THIS ROW.
THE_PLATELET_PROBLEM_AND_WHY_THE_DEGRADER_AVOIDS_IT = {
    "the_problem": "Navitoclax (ABT-263), the dual BCL-xL/BCL-2 inhibitor, has DOSE-LIMITING THROMBOCYTOPENIA, "
        "and it is ON-TARGET -- platelets depend on BCL-xL (PMID 38534371, doi 10.3390/cells13060528). On this "
        "row that lands on MARROW, the binding axis at 0.9801, so navitoclax would be refused the way M.215 "
        "predicted for CD47.",
    "WHY_THE_PROTAC_IS_DIFFERENT_AND_IT_IS_A_MECHANISM_NOT_A_SCHEDULE": "DT2216 is a proteolysis-targeting "
        "chimera that recruits the VHL E3 ligase, **which platelets do not express at useful levels**, so the "
        "degrader spares them while degrading BCL-xL in tumour cells. The same group's dual BCL-xL/BCL-2 "
        "degrader 753b gave TUMOUR REGRESSIONS at 5 mg/kg every four days 'without observable induction of "
        "severe thrombocytopenia as seen with navitoclax'. And DT2216 with an mTOR inhibitor (which downregulates "
        "MCL-1) was synergistic 'without causing appreciable thrombocytopenia or other normal tissue injuries' "
        "(PMID 36588105, doi 10.1038/s41420-022-01296-8).",
    "the_distinction_this_line_has_been_keeping": "M.215 recorded that for CD47 'the toxicity IS the mechanism, so "
        "it cannot be engineered away at that target'. **HERE IT CAN, AND NOT AT THE TARGET -- AT THE LIGASE.** "
        "The target is the same protein in platelet and tumour; what differs is the machinery recruited to "
        "destroy it. That is a genuine category difference from a priming schedule, which only bounds depth.",
}

#: WHY IT FITS THE BRIEF BETTER THAN ANYTHING BEFORE IT -- stated as a fit, not as a closure.
WHY_IT_IS_THE_BEST_SHAPED_CANDIDATE_THIS_ROW_HAS_HAD = {
    "axis": "APOPTOSIS, which is in POSITION_INDEPENDENT, so `covers` passes on E5.",
    "division_gating": "A BH3-pathway agent kills cells that are not cycling -- that is the class's hallmark and "
        "the property M.205 showed methotrexate lacks and M.212 showed the proteasome class could not deliver on "
        "the wrong axis.",
    "NOT_ANTIGEN_DIRECTED": "So it does not join M.213's CD19/CD20 bottleneck, and E7 has nothing to act on.",
    "AND_THIS_IS_THE_ONE_THAT_ANSWERS_M217": "**ITS KILLING STEP IS DIRECT APOPTOSIS INDUCTION -- GROUP 5, THE "
        "ONLY GROUP WHOSE MEMBERS CARRY NO SHARED FAILURE TAG, AND THE EMPTIEST AT 0.0024/day.** Unlike the CD47 "
        "candidate, which M.217 showed is a repair to group 2, this would be a genuinely INDEPENDENT second "
        "closer -- failing, if it fails, for reasons unrelated to every other route on the row. That is the "
        "standing rule's stated preference.",
    "mechanistically_matched_rather_than_merely_compatible": "It does not work AROUND E5's quiescence; it works "
        "BECAUSE of it, if the CDK2/MCL-1 reasoning transfers. The agent's target is what the arrest leaves "
        "behind.",
}

#: WHAT IS NOT ESTABLISHED. Longer than what is, deliberately.
WHAT_IS_NOT_ESTABLISHED = (
    "(1) **TRANSPORTER STATUS -- the M.214 bar, and the FIRST question per that section.** Navitoclax and the "
    "degraders' P-gp substrate status is NOT KNOWN HERE. A PROTAC is a large bifunctional molecule, which cuts "
    "both ways: poor passive permeability, but not the classic efflux pharmacophore. UNTESTED. (2) CNS access: "
    "unknown, and for a molecule this size it is the likely blocker, to be searched by rule 14's proxy (a measured "
    "concentration in the compartment) and not by a rodent Kp. (3) Any potency or kill rate: none sought. (4) "
    "Canine BCL-xL dependence in lymphoid progenitors: not searched. (5) Obtainability: DT2216 is clinical-stage "
    "in humans, 753b is preclinical; neither is a dog product. Under rule 13's tiers this is NEAR-FUTURE at best "
    "and must be reported with that tier. (6) **RULE 20(f): PMID 40163809 CARRIES A PUBLISHED CORRECTION, Blood "
    "2026;147(23):2848, PMID 42241036, AND IT IS UNREAD.** That is the load-bearing source for the dependence "
    "claim, so the correction must be read BEFORE anything is scored, not after."
)


#: M.219. THE CORRECTION IS READ. It lands on the exact panel the dependence claim rests on, and it is narrow.
THE_CORRECTION_IS_READ_AND_IT_DOES_NOT_REVERSE_THE_CLAIM = {
    "what_it_says, in full": "Blood 2026;147(23):2848 (PMID 42241036, doi 10.1182/blood.2026034351): 'On page "
        "351, in Figure 5B, the positions of the labels \"ABT-199 1000 nM\" and \"0.1 uM\" should be swapped; "
        "\"0.1 uM\" should refer to BIM rather than ABT-199. The dashed line indicating BCL2 priming should be "
        "positioned between the graph bars for 0.1 uM BIM and the graph bars for 1000 nM ABT-199.'",
    "WHY_IT_MATTERED_ENOUGH_TO_READ_FIRST": "**FIGURE 5B IS THE BH3 PROFILING PANEL** -- the exact figure behind "
        "'BH3 profiling confirmed a strong dependence on BCL-xL', which is this section's load-bearing claim. A "
        "correction to the panel a claim rests on is the case rule 20(f) exists for, and it was read BEFORE "
        "anything was scored rather than after.",
    "WHAT_IT_DOES_AND_DOES_NOT_CHANGE": "It is a LABEL SWAP AND A REFERENCE-LINE POSITION, not a data revision: "
        "which bar is BIM 0.1 uM and which is ABT-199 1000 nM, and where the BCL-2-priming line sits between "
        "them. The abstract's BCL-xL dependence conclusion is not retracted or amended. **SO THE CLAIM STANDS AS "
        "STATED -- AND IT STANDS AT THE SAME DEPTH IT ALREADY HAD, which is ABSTRACT_ONLY.** I have read the "
        "correction notice and the abstract, not the figure or the body, so I cannot verify from here that the "
        "BCL-xL reading is untouched; I can only say the published correction does not alter it.",
    "the_one_thing_worth_noting_about_WHICH_labels_were_wrong": "Both swapped labels concern BCL-2 priming -- "
        "ABT-199 is venetoclax. My coherence check (a BCL-2-selective agent should fail on this lineage, and "
        "venetoclax does nothing here) was drawn from THIS CATALOGUE'S OWN venetoclax entry, not from that "
        "figure, so it is independent of the corrected panel. Said because a check that happened to rest on a "
        "mislabelled figure would have been worthless, and this one does not.",
    "GRADE": "The sweep is no longer a null: a correction EXISTS, was FOUND, and has been READ IN FULL. That is "
        "stronger than rule 20(f)'s SWEPT-NOT-CLEARED for this source. The body of the original remains unread "
        "and is still owed before any figure from it is scored.",
}


def the_survival_protein_question_is_answered_and_the_candidate_is_unscored() -> bool:
    """Guard. Asserts the dependence is recorded at abstract depth with CD34 named, that the platelet escape is
    attributed to the LIGASE rather than to a schedule, that the candidate is placed in group 5 as an independent
    killing step, and that the unread correction on the load-bearing source is recorded. A later pass scoring this
    agent without reading that correction, or without a transporter answer, is what this forbids."""
    b = BCL_XL_IS_THE_DEPENDENCE_OF_STEM_LIKE_PROGENITORS
    if "BH3 PROFILING CONFIRMED A STRONG DEPENDENCE" not in b["the_load_bearing_source"]:
        return False
    if "E5'S OWN MARKER" not in b["WHY_CD34_IS_THE_POINT"]:
        return False
    if "could have failed and did not" not in b["the_coherence_check_that_passes"]:
        return False
    if "ABSTRACT_ONLY" not in b["DEPTH"]:
        return False
    p = THE_PLATELET_PROBLEM_AND_WHY_THE_DEGRADER_AVOIDS_IT
    if "E3 ligase" not in p["WHY_THE_PROTAC_IS_DIFFERENT_AND_IT_IS_A_MECHANISM_NOT_A_SCHEDULE"]:
        return False
    if "AT THE LIGASE" not in p["the_distinction_this_line_has_been_keeping"]:
        return False
    w = WHY_IT_IS_THE_BEST_SHAPED_CANDIDATE_THIS_ROW_HAS_HAD
    if "GROUP 5" not in w["AND_THIS_IS_THE_ONE_THAT_ANSWERS_M217"]:
        return False
    if "INDEPENDENT second" not in w["AND_THIS_IS_THE_ONE_THAT_ANSWERS_M217"]:
        return False
    if "42241036" not in WHAT_IS_NOT_ESTABLISHED or "UNREAD" not in WHAT_IS_NOT_ESTABLISHED:
        return False
    if "TRANSPORTER STATUS" not in WHAT_IS_NOT_ESTABLISHED:
        return False
    c = THE_CORRECTION_IS_READ_AND_IT_DOES_NOT_REVERSE_THE_CLAIM
    if "BH3 PROFILING PANEL" not in c["WHY_IT_MATTERED_ENOUGH_TO_READ_FIRST"]:
        return False
    if "LABEL SWAP" not in c["WHAT_IT_DOES_AND_DOES_NOT_CHANGE"]:
        return False
    if "ABSTRACT_ONLY" not in c["WHAT_IT_DOES_AND_DOES_NOT_CHANGE"]:
        return False
    if "READ IN FULL" not in c["GRADE"]:
        return False
    return "OPPOSITE SIGN" in THE_QUESTION
