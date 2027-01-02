"""M.207. MARIZOMIB READ IN FULL AND REFUSED: ITS ACCESS AND ITS HARM ARE THE SAME FACT, AND THE HARM LANDS ON
THE ONE AXIS THIS ROW HAS NO ROOM IN.

PMID 38502052 / PMC11376448, doi 10.1093/neuonc/noae053, Roth et al., Neuro-Oncology 2024. EORTC 1709 / CCTG CE.8
(MIRAGE), phase 3, 82 sites in 12 European countries plus Canada and the US, 749 randomised. READ IN FULL, body
and adverse-event table, not the abstract. Row open at M.147, open now.
"""

#: THE ATTRACTIVE PROPERTY IS REAL AND CONFIRMED IN THE BODY. Recorded first, because it is the favourable half.
THE_MARROW_SPARING_IS_CONFIRMED = (
    "The body states it directly: 'THE HEMATOLOGICAL AND BIOCHEMISTRY TOXICITY PROFILES WERE NOT DIFFERENT "
    "BETWEEN THE 2 TREATMENT ARMS.' Table 2 bears it out -- blood and lymphatic grade 3/4 10.0% marizomib against "
    "9.4% standard, thrombocytopenia 4.9% against 5.0%, platelet count decreased 3.2% against 6.6% (LOWER in the "
    "marizomib arm). So M.206's reason for pursuing this candidate was correct and is not withdrawn: marizomib "
    "genuinely spares MARROW, the axis this row carries at 1.200, and it is the only candidate this session that "
    "does. THE REFUSAL BELOW IS NOT A RETRACTION OF THAT."
)

#: THE REFUSAL. Computed on the stored convention, load = rate / (one-in-three budget) = rate x 3 (M.183).
THE_HARM_LANDS_ON_THE_SPENT_AXIS = {
    "nervous_system_grade_3_4": {"marizomib": "124/371 = 0.3342", "standard": "73/362 = 0.2017",
                                 "ADDED": 0.1326, "load_on_CNS_LOCAL": 0.3977},
    "psychiatric_grade_3_4": {"marizomib": "53/371 = 0.1429", "standard": "10/362 = 0.0276",
                              "ADDED": 0.1152, "load_on_CNS_LOCAL": 0.3457},
    "the_individual_terms_from_the_table": "Ataxia grade 3 5.1% vs 0.3%. Hallucination grade 3/4 6.7% vs 0.3%, "
        "AND GRADE >=1 41.0% VS 0.8% -- a fiftyfold excess. Gait disturbance grade >=1 27.0% vs 6.9%. Dizziness "
        "28.3% vs 10.8%. Confusional state 22.1% vs 8.8%. Eight patients died of adverse events in the marizomib "
        "arm against one in the standard arm, and four of the eight were neurological (seizure, cerebral "
        "haemorrhage, leukoencephalopathy, bacterial meningitis). Any grade 3/4 event 67.4% vs 48.1%.",
    "THE_ARITHMETIC": "CNS_LOCAL already carries 0.700 on this row. 0.700 + 0.3977 = 1.0977, WHICH EXCEEDS 1.0 ON "
        "THE NERVOUS-SYSTEM EXCESS ALONE, BEFORE ANY DERATING AND BEFORE THE PSYCHIATRIC EXCESS. Both together "
        "give 1.4434. M.157 measured this axis 97% SPENT at the conservative quantile, where it refuses far "
        "harder. THE REFUSAL DOES NOT DEPEND ON WHICH QUANTILE IS READ, which is what makes it a proof over a "
        "range rather than at a point.",
}

#: THE PART THAT GENERALISES, AND IT IS THE REASON THIS CANDIDATE WAS NEVER AVAILABLE TO THIS ROW.
THE_ACCESS_AND_THE_HARM_ARE_THE_SAME_FACT = (
    "The authors say it twice, in their own words. Results: 'exposure to marizomib was associated with more grade "
    "3/4 adverse events, notably neurological and psychiatric disorders, PROVIDING FURTHER CLINICAL EVIDENCE OF "
    "BLOOD-BRAIN BARRIER PENETRATION.' Discussion: 'the occurrence of CNS adverse events following marizomib "
    "administration SUGGESTS PENETRATION OF THE DRUG TO THE BRAIN.' "
    "SO THE VERY MEASUREMENT THAT QUALIFIED THIS AGENT FOR THE ROW IS THE MEASUREMENT THAT REFUSES IT. This is "
    "M.201's 'price both or neither' in its strongest form yet -- not a coupling that has to be argued, but one "
    "the trialists state as their own inference. A small molecule that reaches the intact brain parenchyma in "
    "quantity charges the parenchyma, and on this row the parenchyma is the axis with no room. "
    "CROSS-LINE CONSEQUENCE: for ANY line whose CNS_LOCAL axis is near-spent, brain penetration by a "
    "non-targeted small molecule is not a free property to search for -- it arrives with its charge, and the "
    "stronger the evidence of penetration the larger the charge. Searching for 'a drug that crosses' on such a "
    "row is searching for the thing that refuses it."
)

#: THE EFFICACY NULL, AND THE AUTHORS' OWN EXPLANATION, WHICH IS WORSE FOR US THAN THE NULL.
THE_NULL_AND_WHY_ITS_STATED_CAUSE_TRAVELS = {
    "the_result_at_maturity": "538 of 749 dead, median follow-up 29.1 months. OS 16.5 vs 17.0 months, stratified "
        "HR 1.04 (95% CI 0.86-1.27), p=.64. PFS 6.3 vs 6.0, HR 0.97, p=.67. MGMT-unmethylated 15.1 vs 14.5, HR "
        "1.13, p=.27. Methylated 29.4 vs 25.5, HR 0.86, p=.41. No subgroup effect. Per-protocol identical. The "
        "IDMC stopped recruitment, judging it 'extremely unlikely that a difference would emerge'.",
    "WHY_IT_IS_STILL_INDIRECT": "Another tumour, another backbone, another proteasome dependence. Under the "
        "standing rule it does not by itself refuse a lymphoid target, and the class HAS measured lymphoid "
        "activity. The refusal above rests on the AXIS, not on this null.",
    "BUT_THE_AUTHORS_STATED_CAUSE_IS_NOT_TUMOUR_SPECIFIC": "They write that penetration was shown and that CNS "
        "adverse events confirm it, then: 'HOWEVER, IT IS POSSIBLE THAT THE CONCENTRATIONS REACHED AT THE TUMOR "
        "SITE WERE INSUFFICIENT TO INTERFERE WITH THE ENZYMATIC ACTIVITIES OF THE PROTEASOME.' That is PENETRATION "
        "WITHOUT TARGET ENGAGEMENT AT THE TUMOUR, measured at 749-patient scale -- the M.200/M.201 lesson in "
        "human outcome data, and it is a statement about the gap between a compartment figure and engagement in "
        "the disease, which transfers across tumours in a way the survival null does not. Their own prescription "
        "is the rule-14 one: 'phase 0 concepts in order to demonstrate sufficient drug delivery to the tumor "
        "site'.",
    "what_this_forbids": "Quoting Di 2016's 30% rat brain:blood, or the monkey proteasome-inhibition figure, as "
        "though either established kill at the tumour. The largest trial ever run on this compound says those two "
        "figures held AND the drug did nothing.",
}

#: A PROCESS DEFECT OF MINE THAT HAS NOW RECURRED THREE TIMES IN ONE SESSION. Recorded because the repetition is
#: the finding, not the individual slip.
THE_GUARD_SLIP_THAT_KEEPS_RECURRING = (
    "M.183, M.193 and M.207 each wrote a guard asserting a phrase that lives in the CONSTANT'S NAME rather than "
    "in its VALUE, and each failed on first run. The names here are deliberately long and declarative, which is "
    "what makes the phrase feel present when reading the module. THE FIX IS ALWAYS THE SAME AND IS NEVER TO "
    "RELAX THE GUARD: assert a phrase from the stored text itself, chosen for substance rather than for emphasis. "
    "Worth carrying cross-line, because every line here names constants this way: A GUARD THAT READS ITS OWN "
    "VARIABLE NAME IS CHECKING THE CODE IT IS WRITTEN IN, NOT THE RECORD IT IS MEANT TO PROTECT."
)

#: Rule 18(d): what has and has not been run.
WHAT_WAS_AND_WAS_NOT_RUN = (
    "RUN: the adverse-event arithmetic above, from the table in the body, on the line's stored one-in-three "
    "convention, against the CNS_LOCAL figure this row carries. The refusal follows from that arithmetic alone.",
    "NOT RUN, AND NOT NEEDED: no catalogue entry was created and no clearing run was done, because the axis "
    "arithmetic refuses the agent before any kill figure is reached. Said plainly rather than leaving a reader to "
    "assume a full scoring pass happened.",
    "NOT DONE: Di 2016 and Harrison 2016 were NOT read in full. M.206 named both as owed. They are no longer "
    "owed FOR THIS ROW, because the refusal does not depend on either -- but the access figure would have to be "
    "read before this agent is considered on any row whose CNS_LOCAL axis has room.",
)


def marizomib_is_refused_on_the_spent_axis_and_the_marrow_sparing_stands() -> bool:
    """Guard. Asserts the refusal rests on the CNS_LOCAL arithmetic rather than on the survival null, that the
    confirmed marrow-sparing is NOT retracted alongside it, and that the authors' own access-equals-harm statement
    stays recorded. A later pass re-proposing marizomib because it spares marrow is what this forbids."""
    h = THE_HARM_LANDS_ON_THE_SPENT_AXIS
    if not 0.700 + h["nervous_system_grade_3_4"]["load_on_CNS_LOCAL"] > 1.0:
        return False
    if "BEFORE ANY DERATING" not in h["THE_ARITHMETIC"]:
        return False
    if "is not withdrawn" not in THE_MARROW_SPARING_IS_CONFIRMED:
        return False
    # NB: assert the SUBSTANCE in the value, never a phrase that lives in the constant's NAME. This check first
    # read `"SAME FACT" not in THE_ACCESS_AND_THE_HARM_ARE_THE_SAME_FACT` and failed, because that phrase is in
    # the identifier. THIRD TIME THIS SESSION (M.183, M.193, here) -- see THE_GUARD_SLIP_THAT_KEEPS_RECURRING.
    if "IS THE MEASUREMENT THAT REFUSES IT" not in THE_ACCESS_AND_THE_HARM_ARE_THE_SAME_FACT:
        return False
    if "arrives with its charge" not in THE_ACCESS_AND_THE_HARM_ARE_THE_SAME_FACT:
        return False
    n = THE_NULL_AND_WHY_ITS_STATED_CAUSE_TRAVELS
    if "rests on the AXIS, not on this null" not in n["WHY_IT_IS_STILL_INDIRECT"]:
        return False
    return len(WHAT_WAS_AND_WAS_NOT_RUN) == 3
