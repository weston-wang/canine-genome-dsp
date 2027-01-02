"""M.196. SPLEEN'S TWO CHECKS RUN AGAINST THE AGENT M.195 COMPUTED A THRESHOLD FOR.

The coupling is ABSENT. The other one is PRESENT, it is admitted in the store's own comment, and it makes
M.195's threshold an UNDER-estimate. Applied at once because it is unfavourable.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: CHECK 1: A FIGURE SERVING AS EFFICACY NUMERATOR AND HARM DENOMINATOR AT ONCE. NOT PRESENT HERE.
THE_COUPLING_IS_ABSENT_AND_THE_REASON_IS_CLEAN = {
    "what_was_checked": "APAVAC's kill is outcome_kill(APAVAC_TTP_RATIO), so if the same trial's LENGTH were the "
                        "exposure window behind its sustainable_days, the two would be positively coupled and "
                        "sweeping them independently would understate joint uncertainty.",
    "finding": "NOT COUPLED. APAVAC_TTP_RATIO = 2.55 comes from PMID 31174615, a 300-dog RETROSPECTIVE (148 of "
               "them the chemotherapy-only arm) -- a different and far larger study than the 19-dog randomised "
               "trial M.195 read. sustainable_days is 365.0, which is not a function of that ratio or of any "
               "time in it. Same cohort, but not the same number, and the window is not derived from the "
               "numerator.",
    "BUT_THE_CHECK_FOUND_SOMETHING_ELSE_IN_THE_SAME_FIELD": (
        "365.0 IS A ROUND LITERAL WITH NO STATED TERMINATOR, against a source whose own note says 'follow-up "
        "with data reaches about 3 years'. The project instruction requires each length to say WHAT ENDS IT -- "
        "documented harm, a dose ceiling, where the reports stop, or a reason unrelated to the drug. This one "
        "says none of those, and the evidence it sits against would argue for LONGER rather than 365. So it is "
        "M.177's shape: a number in a window field whose basis is unstated. Direction is FAVOURABLE to the "
        "agent if the true figure is longer, which is why it is recorded rather than quietly used."),
}

#: CHECK 2: A CAUTION CLEARED ON AN ABSENCE OF REPORTS. PRESENT, AND THE STORE SAYS SO ITSELF.
THE_PROCEDURE_IS_UNCHARGED_AND_THE_STORE_ADMITS_IT = {
    "the_stored_text": ("dose_limiting_event: 'no adverse events recorded in 300 dogs; NEEDS A SURGICAL NODE "
                        "EXCISION AT DIAGNOSIS (PROCEDURE RISK NOT COUNTED HERE)'. source: Marconato et al., "
                        "300 dogs (PMID 31174615): 'no adverse events'. Long-term autoimmunity: NOT FOUND."),
    "THE_HARM_SIDE_IS_ACTUALLY_CONSERVATIVE_AND_THAT_HALF_PASSES": (
        "budget_fraction is 0.05 against zero events in 300 dogs. The rule of three bounds the rate at 1%, which "
        "over a one-in-three budget is a load of 0.030 -- so the stored 0.05 OVER-charges against its own bound. "
        "Spleen's warning is that 'no adverse event was reported' and 'no adverse event is possible' look alike; "
        "here the store did not take the absence at face value. That half is the right side of the rule."),
    "WHAT_IS_GENUINELY_UNCHARGED_AND_IT_BEARS_ON_M195": (
        "THE VACCINE CANNOT BE MANUFACTURED WITHOUT A SURGICAL LYMPH NODE EXCISION -- it is autologous, made from "
        "the dog's own resected node -- and the store states in plain words that this risk IS NOT COUNTED. The "
        "standing rule is that a local route's procedure is charged EXACTLY AS A DRUG. So M.195's threshold of "
        "0.0625 was computed with one of this agent's real costs set to zero, and THE TRUE THRESHOLD IS HIGHER "
        "THAN 0.0625, not lower. The 1.9x gap at the top of the measured range is therefore an UNDER-estimate of "
        "the distance. Unfavourable, and applied to the reading at once rather than kept as a caveat."),
    "WHERE_IT_WOULD_LAND_AND_WHY_THE_BUDGET_VERDICT_PROBABLY_DOES_NOT_MOVE": (
        "M.189's axis census found this row loads only MARROW, CNS_LOCAL, GI and IMMUNE_MEDIATED, with eleven "
        "axes at zero -- PROCEDURAL among them. So a node-excision charge lands on a FRESH axis and axes combine "
        "freely, and M.195 already found budget_ok=True at every access for APAVAC alone. THE BUDGET VERDICT IS "
        "UNLIKELY TO MOVE. That is stated as the expectation, NOT as a result: it has not been computed, because "
        "no load has been derived for the procedure."),
    "WHERE_IT_WOULD_ACTUALLY_BITE_AND_THIS_IS_THE_UNCHECKED_PART": (
        "THE MORTALITY GATE, not the organ budget. A surgical excision under general anaesthesia carries a "
        "death risk, Wes's constraint is that the treatment cannot kill the patient, and the standing decision "
        "is that treatment mortality is a term in the same calculation rather than a printed cap. That is where "
        "an uncharged procedure shows up. NOT CHECKED. Named so it is not mistaken for checked."),
}


def the_uncharged_procedure_makes_the_threshold_an_underestimate() -> bool:
    """Guard: the coupling must stay recorded as ABSENT with its reason, and the uncharged node excision must
    stay recorded as making M.195's 0.0625 an UNDER-estimate. A later pass quoting 1.9x as the true distance,
    or treating the budget expectation as a computed result, is what this forbids."""
    c = THE_COUPLING_IS_ABSENT_AND_THE_REASON_IS_CLEAN
    if "NOT COUPLED" not in c["finding"]:
        return False
    if "no stated terminator" not in c["BUT_THE_CHECK_FOUND_SOMETHING_ELSE_IN_THE_SAME_FIELD"].lower():
        return False
    p = THE_PROCEDURE_IS_UNCHARGED_AND_THE_STORE_ADMITS_IT
    u = p["WHAT_IS_GENUINELY_UNCHARGED_AND_IT_BEARS_ON_M195"]
    if "HIGHER THAN 0.0625" not in u or "UNDER-estimate" not in u:
        return False
    # the budget expectation must stay labelled an expectation, never a computed result
    b = p["WHERE_IT_WOULD_NOT_MOVE"] if "WHERE_IT_WOULD_NOT_MOVE" in p else \
        p["WHERE_IT_WOULD_LAND_AND_WHY_THE_BUDGET_VERDICT_PROBABLY_DOES_NOT_MOVE"]
    if "NOT as a result" not in b:
        return False
    return "NOT CHECKED" in p["WHERE_IT_WOULD_ACTUALLY_BITE_AND_THIS_IS_THE_UNCHECKED_PART"]
