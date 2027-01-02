"""M.230: THE CDK REPAIR READ IN FULL -- the suppression is TRANSIENT, the same paper names the fix, and the
mechanism may not be the one M.223 wrote down.

Row open at M.147, open now. Nothing scored. Source READ IN FULL (PMC3784060, PMID 23949430, doi
10.1007/s00280-013-2249-z, Gojo et al., phase II, NCT00798213, 20 patients with relapsed/refractory acute leukaemia).
Reached because M.229 redirected the question from marrow harm to immune harm; what the body gave was neither.
"""

from __future__ import annotations

#: THE PHARMACODYNAMIC FINDING, AND IT IS THE LOAD-BEARING ONE. Unfavourable, so applied at once.
THE_SUPPRESSION_IS_TRANSIENT = {
    "what_was_measured": "Western blot on PBMC from 4 patients (1 AML, 3 ALL), pre-treatment, 4 h and 24 h after a "
        "2-hour infusion of 50 mg/m2. MCL-1 fell in ALL FOUR specimens at 4 h -- quantified in the discussion as "
        "**34-76% down-regulation** -- with PARP cleavage induced at the same time.",
    "THE_SENTENCE_THAT_MATTERS": "'Mcl-1 levels returned to baseline at 24 h, **indicating that the surviving cells "
        "were able to recover**'. In the results: 'the expression of Mcl-1 returned to baseline by 24 h, suggesting "
        "that the inhibition was lost by that time.'",
    "why_it_bears_on_this_row": "M.222 established that this row is lost to a SURVIVOR, not to a bulk failure, and "
        "M.223 offered a CDK inhibitor as the repair for the MCL-1 the survivors raise. **A repair whose effect on "
        "MCL-1 is gone by 24 hours cannot hold against a protein the survivors re-express, unless the schedule "
        "keeps it suppressed.** So the repair is not an AGENT question, it is a SCHEDULE question -- which is the "
        "duty term, not the potency term.",
    "grade_and_depth": "MEASURED, FULL_TEXT, n=4, human, PBMC rather than the marrow progenitor at issue. Under "
        "rule 21 anything derived from it inherits n=4 and the compartment caveat.",
}

#: AND THE SAME PAPER NAMES THE FIX. It is a DELIVERY change, which the project instruction names as the lever to
#: reach for when a schedule rather than a potency binds.
THE_FIX_IS_IN_THE_SAME_PAPER_AND_IT_IS_DELIVERY = {
    "the_in_vitro_result": "'prolonged exposures to dinaciclib (>=24 h), at concentrations (<=200 nM) that are FAR "
        "BELOW the Cmax (>4,000 nM) observed in the clinical study, caused more profound and PERSISTENT "
        "down-regulation of Mcl-1 and/or p-Rb across all cell lines/primary leukemia cells, leading to more "
        "effective cell kill.' A 2-hour exposure reproduced the clinical transience in vitro -- the effect was lost "
        "by 24 h in the one line where a 2-hour pulse worked at all.",
    "THE_HUMAN_EXPOSURE_FIGURES, quoted from the discussion": "continuous infusion in solid-tumour studies achieves "
        "average concentrations of **200-1,031 nM over 8 hours (7.4-50 mg/m2)** and **82.3-184 nM over 24 hours "
        "(7.4-14.6 mg/m2)**.",
    "THE_INEQUALITY_THIS_SETS_UP": "the IC50 on six primary AML samples at 24 h is **8-17 nM** (0.008-0.017 uM, "
        "WST-1). The LOWEST sustained 24-hour human concentration in the record is 82.3 nM. **So a continuous "
        "infusion holds 5-10x the measured IC50 for a full day at the BOTTOM of its dose range, and 12-22x at the "
        "top** -- an inequality in measured human exposure against a measured potency, which is the proof form the "
        "project instruction asks for, rather than a sampled share.",
    "WHAT_IT_DOES_NOT_ESTABLISH": "that the persistence transfers to a QUIESCENT progenitor. Every potency figure "
        "here is a 24-hour WST-1 on proliferating blasts, and this row's binding lineage is non-dividing. The "
        "exposure half of the inequality is sound; the potency half is measured in the wrong cell state, which rule "
        "15 requires be said rather than absorbed.",
}

#: THE TENSION WITH M.223, AND IT RUNS AGAINST THE DIRECTION M.225 AND M.229 POINTED ME IN.
WHICH_KINASE_ACTUALLY_DROPS_MCL1 = {
    "what_M223_recorded": "Cyclin E/CDK2 phosphorylates and STABILISES MCL-1; cyclin E depletion lowered MCL-1 "
        "protein with NO change in mRNA, so MCL-1 tracks CDK2 ACTIVITY post-translationally (PMID 26219338).",
    "what_this_paper_attributes_it_to": "CDK9. The methods state MCL-1 was measured 'as an indirect measure of the "
        "ability of dinaciclib to repress transcription through the inhibition of CDK9', and the p-Rb readout -- "
        "which IS the CDK1/CDK2 readout -- was INCONSISTENT: 'we could not consistently demonstrate such a "
        "relationship between p-Rb inhibition and cell death ... including at the times when Mcl-1 down-regulation "
        "was clearly present', and 'at least in some leukemias, the primary target of dinaciclib activity may not "
        "be CDK1/2.'",
    "WHY_THIS_MATTERS_AND_IT_IS_UNFAVOURABLE": "M.229 concluded the search should prefer a CDK2-SELECTIVE agent, "
        "because marrow is the cheap axis and a selective agent carries less of everything else. **But if the "
        "MCL-1 drop is CDK9-driven, a CDK2-selective agent does not reproduce it.** Both readings are sourced and "
        "they are not reconciled: one is a transcription mechanism, the other a protein-stability mechanism, and "
        "they predict different answers to 'would a CDK2-selective drug work'. Recorded as OPEN, not resolved, and "
        "the CDK2-selective search is NOT to be pursued as though M.229 settled it.",
    "the_one_thing_both_agree_on": "neither mechanism requires the cell to divide. M.223's is kinase ACTIVITY on a "
        "protein's stability; CDK9's is transcription of a short-lived protein. Both operate in a quiescent cell, "
        "which is why the class was worth pursuing at all.",
}

#: THE HARM, READ FROM THE TABLE RATHER THAN THE ABSTRACT -- and why it cannot be charged to this row as it stands.
THE_HARM_TABLE_AND_WHY_IT_IS_THE_WRONG_STRATUM = {
    "grade_3_or_worse_cycle_1_of_20": "AST increased 3 (15%); tumour lysis syndrome 3 (15%); acute renal failure 2 "
        "(10%); bacteremia 2 (10%); pneumonia 2 (10%); hyperglycaemia 2 (10%); hyperkalaemia 2 (10%); LDH 2 (10%); "
        "fatigue 2 (10%); hypotension 1; syncope 1; dehydration 1; diarrhoea 1; nausea 1; hyponatraemia 1; "
        "hypocalcaemia 1; hyperphosphataemia 1; creatinine 1. Haematologic grade >=3: leukopenia 40%, anaemia 25%, "
        "febrile neutropenia 25%, thrombocytopenia 20%, neutropenia 10%. 75% had some grade >=3 related event.",
    "THE_INFECTION_READING_WOULD_REFUSE_IT, so it is stated first": "bacteremia plus pneumonia is 4 of 20 = **20% "
        "grade >=3 infection**, a load of 0.60 against M.229's measured IMMUNE_MEDIATED bar of 0.12-0.15. **On a "
        "face-value transfer this repair is refused outright.**",
    "WHY_THAT_TRANSFER_IS_NOT_ADMISSIBLE_AS_IT_STANDS": "the cohort is relapsed/refractory acute leukaemia, 85% "
        "aged 60+, 80% refractory to prior therapy, median marrow blasts 54%, and **the paper itself says "
        "haematologic toxicity is 'difficult to assess in a leukemia patient population'** because the disease "
        "causes the cytopenia that causes the infection. An infection rate measured in uncontrolled marrow failure "
        "already contains the disease's own neutropenia -- rule 21(c)'s shape, an outcome embedding a factor the "
        "product would double-count. It is a CEILING for a debulked animal, not its rate.",
    "AND_TUMOUR_LYSIS_IS_BURDEN_DEPENDENT, which changes the stratum not the number": "median circulating blast "
        "count 627 x 10^6/L; half the cohort had a TLS laboratory abnormality; the one death 'had evidence of TLS "
        "even before treatment ... including history of chronic renal insufficiency' and higher pre-treatment "
        "creatinine trended with TLS risk (p = 0.0543). **This line's entry condition is AFTER DEBULKING at a "
        "burden of 1e8 cells.** A lysis harm measured at a 54%-marrow burden is not the harm at 1e8, and saying so "
        "is a statement about the stratum rather than a discount of the figure.",
    "THE_MORTALITY_ITEM, OWED AND NOT DISCHARGED": "one treatment death in 20 (5%), acute renal failure on day 13 "
        "of cycle 1 despite full prophylaxis. **M.229's table is the toxicity gate only and explicitly did not "
        "exercise the mortality gate. This figure belongs to that gate and has not been put through it.** It is "
        "also burden-dependent by the same argument, which is a reason to compute it rather than to drop it.",
}

#: THE OTHER UNFAVOURABLE ITEM, AND IT IS IN THE RIGHT LINEAGE.
MCL1_KNOCKDOWN_DID_NOT_PREDICT_RESPONSE_IN_B_CELLS = (
    "From the discussion: 'Down-regulation of Mcl-1 was also observed after dinaciclib treatment in CLL patients "
    "[37]; however, while serving as a pharmacodynamic marker of CDK inhibition, **Mcl-1 modulation was not found to "
    "correlate with response in CLL patients** [38].' CLL is B-lymphoid, i.e. THIS LINE'S LINEAGE, and it is the same "
    "lineage M.223's synergy evidence came from. So the readout the whole repair is built on has been measured "
    "against outcome in the right lineage and did not track it. That does not refute the mechanism -- a marker can "
    "move without being rate-limiting, and these are unselected patients rather than the BCL-xL-dependent stratum -- "
    "but it is the second item in this paper that runs against the repair, and both are recorded before either of "
    "the two favourable ones is used. References 37 and 38 are UNREAD and are now owed."
)

#: WHAT THE ROW'S STATE IS.
NOT_CLAIMED = (
    "That the repair works, fails, or is scored. Nothing entered the catalogue. The row is open on CLEARING and "
    "this section changed no kill term, no harm term and no verdict. "
    "That continuous infusion is available for a dog on this row: the intrathecal pump exists in this programme, but "
    "a systemic 24-hour infusion is a different route with its own procedural charge, and M.193/M.196's rule is that "
    "a local or continuous route is charged exactly as a drug rather than granted as a free dose increase. "
    "That the 20% infection rate is wrong -- only that it is a ceiling measured in a stratum this row is not in, and "
    "a defensible rate for a debulked animal has NOT been derived."
)


def the_repair_is_a_schedule_not_an_agent_and_two_things_run_against_it() -> bool:
    """Guard. Asserts the transience is recorded with its numbers and its consequence for the duty term; that the
    same paper's continuous-infusion fix is recorded WITH the exposure-versus-IC50 inequality and with the
    wrong-cell-state caveat on its potency half; that the CDK2-versus-CDK9 conflict with M.223 is recorded as OPEN
    and that the CDK2-selective search is explicitly not settled; that the infection reading that would refuse the
    repair is stated BEFORE the reasons it is inadmissible; that the mortality death is recorded as owed to a gate
    M.229 did not exercise; and that the B-lineage non-correlation is carried. A later pass treating a CDK2-selective
    agent as the indicated shape, or transferring the 20% infection rate at face value, or quoting the persistence
    fix without the quiescent-cell caveat, is what this forbids."""
    t = THE_SUPPRESSION_IS_TRANSIENT
    if "34-76%" not in t["what_was_measured"]:
        return False
    if "able to recover" not in t["THE_SENTENCE_THAT_MATTERS"]:
        return False
    if "SCHEDULE question" not in t["why_it_bears_on_this_row"]:
        return False
    f = THE_FIX_IS_IN_THE_SAME_PAPER_AND_IT_IS_DELIVERY
    if "82.3-184 nM" not in f["THE_HUMAN_EXPOSURE_FIGURES, quoted from the discussion"]:
        return False
    if "8-17 nM" not in f["THE_INEQUALITY_THIS_SETS_UP"]:
        return False
    if "wrong cell state" not in f["WHAT_IT_DOES_NOT_ESTABLISH"]:
        return False
    k = WHICH_KINASE_ACTUALLY_DROPS_MCL1
    if "may not be CDK1/2" not in k["what_this_paper_attributes_it_to"]:
        return False
    if "NOT to be pursued" not in k["WHY_THIS_MATTERS_AND_IT_IS_UNFAVOURABLE"]:
        return False
    h = THE_HARM_TABLE_AND_WHY_IT_IS_THE_WRONG_STRATUM
    if "refused outright" not in h["THE_INFECTION_READING_WOULD_REFUSE_IT, so it is stated first"]:
        return False
    if "difficult to assess" not in h["WHY_THAT_TRANSFER_IS_NOT_ADMISSIBLE_AS_IT_STANDS"]:
        return False
    if "did not exercise the mortality gate" not in h["THE_MORTALITY_ITEM, OWED AND NOT DISCHARGED"]:
        return False
    if "did not track it" not in MCL1_KNOCKDOWN_DID_NOT_PREDICT_RESPONSE_IN_B_CELLS:
        return False
    return "charged exactly as a drug" in NOT_CLAIMED
