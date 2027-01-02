"""M.197. AUDITING THE FIGURE M.195'S THRESHOLD RESTS ON. One wrong pointer, one missing convention, and a
finding THE STORE ALREADY HELD that refutes what M.193 went looking for.

NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: (a) A WRONG POINTER CARRYING A RIGHT NUMBER -- the defect class the project instructions name expressly.
THE_CITATION_DISAGREES_WITH_THE_NUMBER = {
    "the_two_strings": (
        "The inline comment says APAVAC_TTP_RATIO = 2.55 is from '300 DLBCL dogs, retrospective ... (PMID "
        "31174615)'. The entry's potency_evidence says 'PMID 24300788 FOR THE RATIO, PMID 31174615 for the "
        "larger cohort'. They name DIFFERENT papers as the source of the same number."),
    "THE_ARITHMETIC_SETTLES_IT": (
        "PMID 24300788 (the RCT) reports TTP 304 vs 41 days, a ratio of 7.41. PMID 31174615 (300 dogs) reports "
        "median LSS 413 vs 165, a ratio of 2.50. THE STORED 2.55 IS THE 300-DOG FIGURE; it cannot be the RCT's. "
        "So potency_evidence names the wrong paper for the ratio and the inline comment is right."),
    "THE_NUMBER_IS_NOT_ONLY_RIGHT_BUT_THE_CONSERVATIVE_CHOICE": (
        "outcome_kill(2.55) = 0.05489/day against outcome_kill(7.41) = 0.07811/day -- the RCT's ratio would give "
        "a 42% LARGER kill and a correspondingly LOWER threshold in M.195. The store took the smaller one, and "
        "that is correct for a reason M.195 established independently: the RCT's control arm is compromised on "
        "its own authors' account (41-day TTP 'dramatically inferior to the published studies', four of seven "
        "placebo dogs with >3% marrow infiltration). A 300-dog retrospective with 148 controls is the better "
        "denominator. SO THE DEFECT IS THE POINTER, NOT THE FIGURE, and fixing the pointer must not be taken as "
        "licence to substitute 7.41."),
}

#: (b) M.158's SAVING CONVENTION IS NOT SATISFIED HERE, and M.158 named this exact form as the dangerous one.
THE_OUTCOME_RATE_DOES_NOT_STATE_ITS_COMPARTMENT = {
    "the_convention": "M.158 found this line's CAR-T outcome rate safe BECAUSE its entry writes down the "
                      "compartment it was read in ('0.12/day ... AT CSF ACCESS 1.0'), which is what makes a "
                      "later access multiplier a transfer rather than a second discount. It said plainly that "
                      "AN OUTCOME RATE WITH NO COMPARTMENT STATED IS THE DANGEROUS FORM.",
    "the_finding": "outcome_kill()'s docstring states the derivation (k = g * (1 - 1/ratio), regrowing cells "
                   "only) and grades it OUTCOME, but NAMES NO COMPARTMENT. The agent then takes "
                   "'1.0 if sys_ else VACCINE_BRAIN_ACCESS' as its access field.",
    "IS_IT_ACTUALLY_DOUBLE_COUNTED": (
        "NO, on substance. The TTP ratio comes from multicentric systemic disease, so the rate belongs to the "
        "SYSTEMIC compartment, and the systemic entry takes access 1.0 while the CNS entry takes the brain "
        "figure -- which is a genuine change of compartment, exactly the shape M.158 approved. THE SUBSTANCE IS "
        "RIGHT AND THE CONVENTION IS UNWRITTEN. Recorded as such rather than as a live defect, because the "
        "convention exists to stop a LATER pass double-discounting, and nothing here says what would stop it."),
    "the_reciprocal_warning_from_the_histiocyte_line_applied": (
        "Their point: where a quantity serves two jobs RECIPROCALLY -- divided on one side, multiplied on the "
        "other -- the two cannot disagree and sweeping them as two unknowns double-counts one; check the SIGN "
        "of the coupling before treating a two-jobs finding as transferable. APPLIED TO THE PENDING "
        "ACCESS-INSIDE-THE-LAW FIX: access today appears in exactly ONE place, as a linear multiplier on the "
        "finished rate (M.161 verified hcq_transfer() passes no access argument). THE FIX MUST REPLACE THAT "
        "MULTIPLIER, NOT COMPOSE WITH IT. Adding access inside the derivation while leaving the outside "
        "multiplier in place would apply it twice, and the result would look like a plausible smaller number "
        "rather than an error. NAMED BEFORE THE EDIT, which is where M.164 said such hazards belong."),
}

#: (c) THE THIRD INSTANCE OF THE RECORD ALREADY HOLDING THE ANSWER, and this one refutes M.193's whole errand.
THE_STORE_ALREADY_SAID_THE_TAIL_IS_FLAT = {
    "the_stored_text": "evidence field, verbatim: 'DOG: 300 DLBCL dogs (148 chemotherapy-only controls), median "
                       "LSS 413 vs 165 d, 3-YEAR SURVIVAL 10% vs 8% (THE TAIL IS FLAT), no adverse events in "
                       "300 dogs (PMID 31174615)'.",
    "WHY_IT_IS_DECISIVE_AND_WHY_I_SHOULD_HAVE_FOUND_IT_FIRST": (
        "A flat survival tail is the clearing-versus-holding distinction measured in 300 dogs: the vaccine moves "
        "the MEDIAN (413 vs 165) and barely moves the FRACTION ALIVE AT THREE YEARS (10% vs 8%). Under rule 17 "
        "that is holding, and holding earns nothing. M.193 went chasing the Marconato molecular remissions as "
        "evidence of cure; THE LARGER COHORT FROM THE SAME GROUP ALREADY SAYS THE CURED FRACTION BARELY MOVES, "
        "and it was sitting in the agent's own evidence string. That is the THIRD thing in this stretch the "
        "record already held -- after M.129's question and M.131's derivation."),
    "what_it_does_NOT_do": (
        "It does not refute the class and does not change M.195's threshold, which is a statement about access "
        "and not about the tail. It removes the REASON M.193 had for thinking a vaccine might clear."),
}


def the_pointer_is_wrong_the_figure_is_conservative_and_the_tail_is_flat() -> bool:
    """Guard: the citation mismatch must stay recorded WITH the warning that fixing it is not licence to
    substitute 7.41; the access fix must stay flagged as replace-not-compose; and the flat tail must stay
    present, because it is the finding that removes the reason to chase this class for a cure."""
    c = THE_CITATION_DISAGREES_WITH_THE_NUMBER
    if "2.55 IS THE 300-DOG FIGURE" not in c["THE_ARITHMETIC_SETTLES_IT"]:
        return False
    if "not be taken as licence" not in c["THE_NUMBER_IS_NOT_ONLY_RIGHT_BUT_THE_CONSERVATIVE_CHOICE"]:
        return False
    o = THE_OUTCOME_RATE_DOES_NOT_STATE_ITS_COMPARTMENT
    if "REPLACE THAT MULTIPLIER, NOT COMPOSE WITH IT" not in o["the_reciprocal_warning_from_the_histiocyte_line_applied"]:
        return False
    if not o["IS_IT_ACTUALLY_DOUBLE_COUNTED"].startswith("NO"):
        return False
    t = THE_STORE_ALREADY_SAID_THE_TAIL_IS_FLAT
    if "TAIL IS FLAT" not in t["the_stored_text"]:
        return False
    return "holding earns nothing" in t["WHY_IT_IS_DECISIVE_AND_WHY_I_SHOULD_HAVE_FOUND_IT_FIRST"]
