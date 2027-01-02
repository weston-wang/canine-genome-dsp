"""M.214. THE LARGEST ANTIGEN-INDEPENDENT KILL ON THIS ROW IS EXCLUDED FROM THE BINDING LINEAGE BY EFFLUX, AND
THAT EXCLUSION IS CORRECT ON THREE MEASUREMENTS -- TWO OF THEM IN DOGS, ONE RANDOMISED.

A favourable-looking lead, resolved against the programme and applied at once. Row open at M.147, open now.
"""

#: Why this was worth chasing: the number is large enough to change M.213's inequality on its own.
WHAT_WAS_AT_STAKE = {
    "the_agent": "hydroxychloroquine (autophagy), axis AUTOPHAGY (position-independent), division_gated FALSE, "
        "antigen_directed FALSE, vulnerable_to empty, potency 0.2840/day, access 0.30, duty 1.0, "
        "**effective_kill 0.0852/day**.",
    "why_it_matters": "That is MORE THAN TWICE the 0.0409/day total of every non-antigen-directed agent M.213 "
        "found that reaches E5. It is excluded from E5 by ONE field: efflux_substrate=True. Had that field been "
        "wrong, the antigen-independent total against the binding lineage would be 0.0409 + 0.0852 = 0.1261 "
        "against growth 0.0903 -- ABOVE GROWTH, and M.213's 'every route runs through CD19 or CD20' would fall.",
    "and_it_rested_on_one_citation": "The field was set with a single inline comment, PMID 32992777, "
        "'P-gp-overexpressing cells 5.2x more resistant'. One citation carrying the structure of the row.",
}

#: THE RESOLUTION, AND IT HARDENS THE REFUSAL RATHER THAN OPENING IT.
THE_EXCLUSION_IS_CORRECT_ON_BOTH_LEGS = {
    "leg_1_the_agent_IS_a_P_gp_substrate": "Weiss 2020 (PMID 32992777, doi 10.3390/pharmaceutics12100919, "
        "Heidelberg) assessed it directly: 'P-gp overexpressing cells were 5.2-fold more resistant to "
        "hydroxychloroquine than control cells STRESSING ITS SUBSTRATE CHARACTERISTICS.' Measured by comparing "
        "growth inhibition of over-expressing against parental lines. The flag is right and well sourced.",
    "leg_2_AND_THE_LINEAGE_S_PUMP_IS_P_GP, WHICH I HAD SPECULATED IT WAS NOT": "Tomiyasu 2013 (PMID 23167606, "
        "doi 10.3109/10428194.2012.751529, University of Tokyo -- so the non-English-literature instruction is "
        "met in sourcing, not claimed): in TWO CANINE LYMPHOMA CELL LINES, 'expression levels of ABCB1 and LRP "
        "genes, which encode efflux pumps, were significantly higher in the SP than in the MP', with MeSH terms "
        "including Resting Phase, Cell Cycle and Neoplastic Stem Cells. **SO E5'S EFFLUX IS ABCB1 -- P-GP "
        "ITSELF -- MEASURED IN THE RIGHT SPECIES AND THE RIGHT DISEASE.** I had speculated the pump might not be "
        "P-gp, which would have made a P-gp substrate flag the wrong match. That speculation is refuted.",
    "SO_THE_TWO_FIELDS_MATCH_ON_MECHANISM_AND_NOT_ONLY_ON_A_SHARED_BOOLEAN": "The model couples "
        "escape.effluxes_substrates to agent.efflux_substrate as one boolean, which is the kind of coupling that "
        "can be right by accident. Here both sides are the SAME TRANSPORTER, each measured. The binary is earned.",
}

#: THE OBVIOUS WORKAROUND IS REFUTED, IN DOGS, BY A RANDOMISED PLACEBO-CONTROLLED TRIAL. The most useful half.
BLOCKING_THE_PUMP_WAS_TRIED_IN_THIS_EXACT_DISEASE_AND_FAILED = {
    "the_trial": "Ito / Modiano, F1000Research 2015 (PMID 28357033, doi 10.12688/f1000research.6055.3; Minnesota, "
        "Purdue, Penn). TWENTY dogs with therapy-naive large B-cell lymphoma, DOUBLE-BLINDED AND "
        "PLACEBO-CONTROLLED. Neoadjuvant valspodar, a SELECTIVE ABCB1/P-gp inhibitor, 7.5 mg/kg twice daily for "
        "five days, then five doses of doxorubicin 21 days apart. LPCs quantified in node and blood at "
        "diagnosis, day 4 of the neoadjuvant period, and one week after the first chemotherapy dose.",
    "THE_RESULT": "'There were NO DIFFERENCES between groups in total LPCs in lymph nodes or peripheral blood, "
        "nor in event-free survival or overall survival.' Authors' conclusion: attenuating ABCB1+ cells 'does not "
        "alter the composition of lymph node or blood LPCs, and it does not appear to be sufficient to prolong "
        "doxorubicin-dependent remissions in this setting.'",
    "WHY_IT_IS_THE_USEFUL_HALF": "The next pass's obvious move is 'co-administer a P-gp inhibitor so the "
        "autophagy inhibitor reaches E5'. **THAT ROUTE IS REFUTED IN THE RIGHT SPECIES, THE RIGHT DISEASE, THE "
        "RIGHT CELL POPULATION AND UNDER RANDOMISATION.** It is the same progenitor population E5 is built from "
        "-- the paper's LPCs are CD34+/CD117+/CD133+ with 'slow proliferation' signatures, which is E5's own "
        "evidence line. DO NOT RE-SEARCH IT.",
    "what_it_does_NOT_refute": "That a DIFFERENT agent which is not a P-gp substrate could reach E5. The trial "
        "tested blocking the pump, not bypassing it. Bypassing is the live route and is the brief.",
}

#: A store defect found while reading, not load-bearing, recorded rather than fixed silently.
A_POSSIBLE_MISATTRIBUTION_IN_MY_OWN_EVIDENCE_STRING = (
    "E5's evidence field reads 'side-population cells efflux-high, NOT SHIFTED BY VERAPAMIL (PMID 23167606, "
    "23820219)'. PMID 23167606's record reports ABCB1 and LRP expression and the MAPK/ERK pathway driving it, and "
    "says nothing about verapamil. The verapamil claim may belong to 23820219 alone, or may be mine. It is NOT "
    "load-bearing -- the refusal now rests on the ABCB1 measurement and the valspodar RCT, neither of which needs "
    "it -- but a citation carrying a claim its source does not make is the wrong-pointer defect this project has "
    "caught before, and 23820219 has not been read."
)

#: The cross-tumour-class transfer audit the histiocyte line asked for, run rather than assumed.
THE_CROSS_TUMOUR_CLASS_TRANSFER_AUDIT = {
    "their_finding": "A transfer across SPECIES gets labelled here; one across TUMOUR CLASS WITHIN a species does "
        "not, and nothing in the rules catches it. Their arginine rate was borrowed from the tumours where the "
        "class is lethal, while in their own tumour it is cytostasis.",
    "run_on_this_line": "Scanned every potency_evidence in the 30-agent B CNS pool for another tumour class. "
        "**ONE REAL INSTANCE**: hydroxychloroquine's 0.2840/day is 'human CLL IC50 ~95 uM (24 h, PMID 11167827) "
        "against the MEASURED canine tumour concentration ~31 uM'. The other two hits were regex false positives.",
    "and_it_is_a_weaker_instance_than_theirs": "CLL is B-lymphoid and so is this tumour, so it is a transfer "
        "across DISEASE WITHIN A LINEAGE rather than across tumour class. The entry also names the alternative it "
        "did not take (human ATLL IC50 13-26 uM, which 'would give more'), so the conservative end was chosen.",
    "BUT_THE_SHARPER_VERSION_OF_THEIR_POINT_DOES_LAND": "M.184 read Takahashi in full and recorded that "
        "chloroquine ALONE left cells 'viable and continued to slowly proliferate' in ALL lines, while this "
        "agent's stored potency is a SINGLE-AGENT kill rate from a CLL assay. Those are not contradictory -- CLL "
        "lymphocytes are primary and quiescent, Takahashi's lines are proliferating -- but the reconciliation is "
        "a MECHANISM CLAIM that is not written down: that the class kills quiescent lymphocytes and arrests "
        "dividing ones. IF THAT IS RIGHT IT IS FAVOURABLE FOR E5, WHICH IS QUIESCENT, AND IT IS STILL REFUSED BY "
        "EFFLUX. So it changes nothing here and is recorded for any row whose binding lineage is not pump-high.",
    "what_else_the_audit_turned_up": "VENETOCLAX IS ALREADY IN THE CATALOGUE -- one of the four candidate shapes "
        "M.213 named as unsearched -- with efflux_substrate=True (set on CONFLICTING sources, PMID 29441961 and "
        "26927160 against 34475043, conservatively) and CNS access 0.0074. So BCL-2 inhibition is taken AND "
        "blocked by the same mechanism, and its efflux flag is weaker than hydroxychloroquine's.",
}

#: The brief, narrowed again.
THE_BRIEF_NARROWS_ONCE_MORE = (
    "Add to M.213's brief: **NOT A P-GP SUBSTRATE**, and that bar may not be met by co-administering a P-gp "
    "inhibitor, because that was tested in 20 dogs with this disease under randomisation and changed neither the "
    "progenitor counts nor survival. Two of the four shapes M.213 named as unsearched are already in the "
    "catalogue and blocked here: proteasome inhibition (M.212, on the axis) and BCL-2 inhibition (efflux plus an "
    "access of 0.0074). The live shapes are OXPHOS inhibition and CD47 blockade, and for each the FIRST question "
    "is its transporter status, not its potency."
)


def the_efflux_exclusion_is_measured_on_both_legs_and_the_workaround_is_refuted() -> bool:
    """Guard. Asserts the exclusion is recorded as correct on both legs with the lineage's pump identified as
    ABCB1, that the valspodar RCT is recorded as refuting the pump-blocking workaround while NOT refuting a
    non-substrate agent, and that the cross-class audit's one instance is graded as within-lineage. A later pass
    relaxing hydroxychloroquine's efflux flag to reach E5 is what this forbids."""
    s = THE_EXCLUSION_IS_CORRECT_ON_BOTH_LEGS
    if "SUBSTRATE CHARACTERISTICS" not in s["leg_1_the_agent_IS_a_P_gp_substrate"]:
        return False
    if "P-GP ITSELF" not in s["leg_2_AND_THE_LINEAGE_S_PUMP_IS_P_GP, WHICH I HAD SPECULATED IT WAS NOT"]:
        return False
    if "earned" not in s["SO_THE_TWO_FIELDS_MATCH_ON_MECHANISM_AND_NOT_ONLY_ON_A_SHARED_BOOLEAN"]:
        return False
    b = BLOCKING_THE_PUMP_WAS_TRIED_IN_THIS_EXACT_DISEASE_AND_FAILED
    if "NO DIFFERENCES" not in b["THE_RESULT"]:
        return False
    if "Bypassing is the live route" not in b["what_it_does_NOT_refute"]:
        return False
    a = THE_CROSS_TUMOUR_CLASS_TRANSFER_AUDIT
    if "within a lineage" not in a["and_it_is_a_weaker_instance_than_theirs"].lower():
        return False
    if "changes nothing here" not in a["BUT_THE_SHARPER_VERSION_OF_THEIR_POINT_DOES_LAND"]:
        return False
    if "0.0852" not in WHAT_WAS_AT_STAKE["the_agent"]:
        return False
    return "NOT A P-GP SUBSTRATE" in THE_BRIEF_NARROWS_ONCE_MORE
