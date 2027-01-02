"""M.211. THE AXIS FIGURE I HAVE QUOTED ALL SESSION IS A NOMINAL SUM AT FULL DOSE, NOT WHAT THE BUDGET CHARGES.
Two of my own conclusions are corrected by it, and the marizomib refusal does not hold in the form M.207 gave.

Row open at M.147, open now. NOTHING REPORTED. The candidate is now UNSCORED rather than refused, which is a
worse state for the record than a refusal and is why this is written down rather than quietly re-run.
"""

#: What the measurement was, and how the flat sweep exposed it.
HOW_IT_SURFACED = {
    "the_trigger": "Sweeping the chronic intrathecal cytarabine charge 0.60 -> 0.63 -> 0.84 -> 2.01 left "
        "two_phase_budget ok=True at BOTH levels throughout. M.208's own rule says a flat sweep is the shape of a "
        "patch that did not take, so the positive control ran before the flatness was believed.",
    "the_control": "profile_for returns the SHARED object (a is b -> True) and budget_ok's cache is fingerprinted "
        "on the profiles themselves (the M.119 fix), so the mutation was seen. The flatness is real.",
    "WHY_IT_IS_FLAT": "THE PUMP'S DOSE IN THE STORED PROGRAMME IS 0.094842, NOT 1.0. Its nominal 0.60 enters the "
        "charge multiplied by that dose, about 0.057. Raising the fraction to 2.01 adds about 0.13 of charge, "
        "which an axis with headroom absorbs.",
    "the_enumeration_the_two_relayed_warnings_asked_for": "Every axis of every live agent on the open row, read "
        "from axis, secondary_axis AND extra_loads rather than one field: antibody CNS_LOCAL 0.10 at dose 1.0; "
        "pump CNS_LOCAL 0.60 at dose 0.0948; thiotepa MARROW 1.00 AND GI 0.30; CAR-T IMMUNE_MEDIATED 0.35. No "
        "hidden secondary charge on this programme -- thiotepa's GI is a second row and it was already counted.",
}

#: CORRECTION ONE, and it is the larger of the two.
THE_0_700_IS_NOMINAL = {
    "what_I_said": "M.207 and M.209 both state 'CNS_LOCAL already carries 0.700 here', and M.209 built its "
        "headline on it: the pump's 0.60 is '86% of the axis that refused marizomib, radiation in all three "
        "forms, and half the reason the catalogue's conditions are disjoint'.",
    "WHAT_IS_TRUE": "0.700 is the sum of the stored fractions AT FULL DOSE (0.60 + 0.10). The programme gives the "
        "pump at 0.0948, so the NOMINAL charge is 0.10 + 0.60*0.0948 = 0.157 -- which is exactly the CNS_LOCAL "
        "0.157 M.181 recorded as the central load, now understood rather than merely noted.",
    "MEASURED_FROM_THE_STORE": "budget_ok on the stored programme returns worst axis IMMUNE_MEDIATED 0.8276 at "
        "level 0.50 and MARROW 0.9801 at level 0.90. CNS_LOCAL IS NOT THE BINDING AXIS ON THE OPEN ROW AT THE "
        "DOSES THE PROGRAMME GIVES. Raising the pump to dose 1.0 does make it bind, at 1.2202, ok=False -- which "
        "is the state my 0.700 was describing, and the programme is not in it.",
    "the_ratio_between_them": "About 1.74 at level 0.90 (nominal 0.157 -> charged 0.273 on the same agents), "
        "which is the derate. SO A NOMINAL SUM AND A CHARGED LOAD DIFFER BY BOTH A DOSE AND A DERATE, AND I WAS "
        "COMPARING A MEASURED EXCESS AGAINST THE WRONG ONE.",
    "the_86_percent_survives_as_what_it_is": "Of the NOMINAL axis the pump is still 86%, and its source field "
        "still reads ASSUMED with canine chronic toxicity not found. What does NOT survive is the gloss that this "
        "is '86% of the axis that refused every candidate', because at the stored doses that axis refused nobody.",
}

#: CORRECTION TWO. The refusal of the best-shaped candidate does not hold in the form it was written.
THE_MARIZOMIB_REFUSAL_IS_NOT_WHAT_M207_CLAIMED = {
    "what_M207_claimed": "'CNS_LOCAL already carries 0.700 here, and 0.700 + 0.3977 = 1.0977 -- it exceeds 1.0 on "
        "the nervous-system excess ALONE, before derating and before the psychiatric excess. THE REFUSAL HOLDS AT "
        "EITHER QUANTILE.' That was arithmetic in prose, against a nominal sum.",
    "THE_TEST_RUN_THE_WAY_THE_MODEL_CHARGES_IT": "Marizomib's measured grade 3/4 EXCESS was charged through a "
        "full-dose CNS_LOCAL agent of the programme, so no dose attenuation flatters it, and budget_ok was run:\n"
        "  nothing added          L0.50 ok=True IMMUNE_MEDIATED 0.8276 | L0.90 ok=True MARROW 0.9801\n"
        "  + nervous 0.3977       L0.50 ok=True IMMUNE_MEDIATED 0.8276 | L0.90 ok=True MARROW 0.9801\n"
        "  + psychiatric 0.7434   L0.50 ok=True CNS_LOCAL 0.9017      | L0.90 ok=False CNS_LOCAL 1.5774",
    "WHAT_THAT_MEANS": "THE NERVOUS-SYSTEM EXCESS ALONE DOES NOT BREAK THE BUDGET AT EITHER QUANTILE -- it does "
        "not even move the binding axis. The refusal needs BOTH excesses AND the conservative quantile; at the "
        "central level the programme passes WITH marizomib's whole measured excess on board, at 0.9017.",
    "SO_THE_AGENT_IS_UNSCORED_AND_NOT_REFUSED": "M.207 refused it on the axis and therefore never made a "
        "catalogue entry or ran a clearing pass (it said so under rule 18(d)). That refusal is withdrawn in the "
        "form given. The candidate returns to UNSCORED: marizomib is not division-gated, its marrow sparing is "
        "confirmed in a 749-patient phase 3 body, and its harm is now measured rather than assumed.",
    "WHAT_STILL_COUNTS_AGAINST_IT_AND_IS_NOT_WITHDRAWN": (
        "The brain-penetration coupling stands and is the trialists' own inference -- the measurement that "
        "qualifies it is the one that charges it. The refusal DOES hold at the conservative quantile, which is "
        "the reading a closure claim is graded at. And the 749-patient null with the authors' stated cause "
        "(concentrations at the tumour site insufficient to inhibit the proteasome) bears on whether any kill "
        "figure may be credited at all -- M.207 was right that Di 2016's 30% may not be quoted as establishing "
        "kill. NONE OF THAT IS AN AXIS REFUSAL, which is what was reported."),
    "THE_SHORTHAND_THAT_FAILED_IS_THE_ONE_M192_ALREADY_WITHDREW": "'The refusal holds at either quantile' is the "
        "same flattening as 'out of budget on every axis', one level up: a verdict true at the conservative "
        "quantile stated as true at both. I withdrew that phrasing on this line in M.192 and reproduced it in "
        "M.207 against a different object.",
    "AND_IT_DEPENDS_ON_A_MISSING_AXIS, WHICH THE RELAYS PREDICTED": "Both excesses land on CNS_LOCAL because the "
        "Organ enum has no PSYCHIATRIC member, so they stack on one axis. Had psychiatric harm its own budget, "
        "neither excess would bind and the refusal would fail at BOTH quantiles. The refusal therefore rests on "
        "an absent axis doing double duty -- conservative here, but it is a property of the enum, not of the drug.",
}

#: The process lesson, stated because the cause is ordering and no per-figure check can see it.
WHY_NO_PER_FIGURE_CHECK_COULD_HAVE_CAUGHT_THIS = (
    "Every figure in M.207 was correct. 0.700 is really the sum of the stored fractions, 0.3977 is really the "
    "derived load of a measured excess read in the body of a phase 3, and 1.0977 is really their sum. THE DEFECT "
    "IS THAT THE TWO ARE NOT THE SAME KIND OF QUANTITY, and that is invisible to any check reading either one. "
    "It is rule 20(e) exactly -- the input was never opened in that pass -- and rule 18(c), which says the figure "
    "must be read from the store BY THE FUNCTION THAT COMPUTES THE VERDICT. Arithmetic in prose is not a verdict, "
    "even when every number in it is sourced, because prose does not know what the function multiplies."
)

#: Recorded so the next pass does not re-derive it: the chronic charge now HAS its human anchor, and it runs the
#: other way from M.210's quarantined figure.
THE_CHRONIC_ANCHOR_EXISTS_AND_IS_WORSE_NOT_BETTER = {
    "M210_quarantined_4_percent": "A drug bulletin's 4% arachnoiditis, which would have implied a load of 0.12 "
        "against the stored 0.60. Quarantined as SECOND_HAND. THE PRIMARY LITERATURE ON REPEATED DOSING REFUTES "
        "IT AS A CHRONIC FIGURE.",
    "three_independent_series_of_REPEATED_intrathecal_liposomal_cytarabine, all under steroid prophylaxis": (
        "PMID 27571129 (doi 10.1097/MPH.0000000000000642), a randomised trial in childhood ALL: arachnoiditis in "
        "ALL FIVE initial patients given liposomal cytarabine with intrathecal prednisolone; after switching to "
        "systemic dexamethasone, neurotoxicity at 6 of 27 administrations (22%) and in 6 of 9 patients (67%) "
        "against 3 of 28 (11%) on triple intrathecal therapy, p=0.002. "
        "PMID 20953897 (doi 10.1007/s11060-010-0428-x), 14 adults with high-grade NHL, all on corticosteroids: "
        "4 of 14 (28%) grade 2-3 neurotoxicity, conus medullaris/cauda equina or pseudotumour cerebri, after a "
        "median of 3.5 courses. "
        "PMID 20953896 (doi 10.1007/s11060-010-0435-y), 33 primary CNS lymphoma patients, 149 administrations, "
        "PROSPECTIVELY monitored: 7 of 33 (21%) incomplete conus medullaris/cauda equina syndrome with bladder "
        "(6) and bowel (3) incontinence, RESOLVING ONLY INCOMPLETELY over 9-30 months."),
    "WHICH_END_AND_WHICH_STATE": "Per PATIENT over a multi-course regimen, not per administration; humans; "
        "liposomal depot by lumbar injection, NOT a continuous pump; every series on steroid prophylaxis, so "
        "these are rates WITH the mitigation already applied.",
    "THE_IMPLIED_LOADS, AND THE DIRECTION IS AGAINST THE PROGRAMME": "On the stored one-in-three convention: "
        "0.21 -> 0.63, 0.28 -> 0.84, 0.67 -> 2.01. THE STORED 0.60 SITS AT OR BELOW THE BOTTOM OF THE MEASURED "
        "RANGE, so the ASSUMED figure was conservative-to-generous rather than inflated. The hope M.210 "
        "quarantined is dead, and quarantining it was right.",
    "DEPTH": "ABSTRACT_ONLY for all three. Under rule 21(b) anything derived from them inherits that depth, so "
        "none may be substituted for the stored 0.60 until the bodies are read. THE DIRECTION IS RECORDED AT "
        "ONCE because it is unfavourable; the VALUE is not.",
    "and_the_store_carries_my_withdrawn_anchor": "The pump profile's dose_limiting_event text still cites PMID "
        "25041580 for '1 seizure in 112 dogs and 8 cats'. M.210 showed that study's window ends at discharge. "
        "THE STRING NEEDS THE SAME ANNOTATION THE ENGAGER'S GOT, and is not yet annotated.",
}


def the_nominal_and_charged_loads_are_distinguished_and_the_refusal_is_withdrawn() -> bool:
    """Guard. Asserts the three things a later pass must not undo: that 0.700 is nominal and CNS_LOCAL does not
    bind at the stored doses; that marizomib's nervous-system excess alone does NOT break the budget, so the
    M.207 refusal is withdrawn in the form given and the agent is UNSCORED; and that the chronic anchor now
    found runs AGAINST the programme, so M.210's 4% may not be revived. A guard asserting the old refusal is the
    stale-guard shape this line has caught twice."""
    a = THE_0_700_IS_NOMINAL
    if "NOT THE BINDING AXIS" not in a["MEASURED_FROM_THE_STORE"]:
        return False
    if "NOMINAL CHARGE" not in a["WHAT_IS_TRUE"].upper():
        return False
    m = THE_MARIZOMIB_REFUSAL_IS_NOT_WHAT_M207_CLAIMED
    if "DOES NOT BREAK THE BUDGET AT EITHER QUANTILE" not in m["WHAT_THAT_MEANS"]:
        return False
    if "UNSCORED" not in m["SO_THE_AGENT_IS_UNSCORED_AND_NOT_REFUSED"]:
        return False
    if "stands" not in m["WHAT_STILL_COUNTS_AGAINST_IT_AND_IS_NOT_WITHDRAWN"]:
        return False
    c = THE_CHRONIC_ANCHOR_EXISTS_AND_IS_WORSE_NOT_BETTER
    if "AT OR BELOW THE BOTTOM" not in c["THE_IMPLIED_LOADS, AND THE DIRECTION IS AGAINST THE PROGRAMME"]:
        return False
    if "ABSTRACT_ONLY" not in c["DEPTH"]:
        return False
    return "prose does not know what the function multiplies" in WHY_NO_PER_FIGURE_CHECK_COULD_HAVE_CAUGHT_THIS
