"""M.182. THE METABOLIC-DEPENDENCY AXIS IS ABSENT FROM THIS LINE'S CATALOGUE. A RULE-9 GAP, FOUND IN MY OWN POOL.

M.181 established the row is out of toxicity budget on every axis a lymphoma agent normally loads, so a second
closer must be non-myelosuppressive, non-immune-mediated and non-CNS-local. That brief points at a METABOLIC
DEPENDENCY, which the histiocyte line holds as core/metabolic.py and which the project memory records as having
been MISSING from two other lines' catalogues. Checked here: grep for arginine, ASS1, ADI-PEG, asparaginase,
glutamine across the catalogue and the toxicity profiles returns NOTHING. The axis is absent entirely.

THAT IS A GAP IN THE CANDIDATE UNIVERSE, not a finding about the medicine: rule 9 says a closure or exhaustion
claim is only as complete as the universe it searched, and L-ASPARAGINASE IS A LICENSED, ROUTINELY USED CANINE
LYMPHOMA DRUG that was absent from a 30-agent canine lymphoma pool.

WHY IT IS THE RIGHT SHAPE FOR THIS ROW, AND IT IS THE ONLY CANDIDATE SO FAR THAT IS:
  - Its harm is PANCREATIC, HEPATIC and COAGULOPATHIC, not myelosuppressive -- the axes M.181 showed spent.
  - ITS KILL CARRIES NO EXPONENT, because it is not derived from an IC50 at a tissue concentration.
  - AND IT NEVER HAS TO ARRIVE. The enzyme stays in plasma; what reaches the compartment is the ABSENCE of a
    substrate. So neither brain access nor the unpublished concentration-effect curve can bind it.
"""

#: The "never has to arrive" property is MEASURED, in the compartment at issue, in four human series and a primate.
CSF_DEPLETION_IS_MEASURED = {
    "PMID 34170389": "St Jude Total XVI, 482 children, 2114 CSF samples. Two induction doses of pegaspargase "
                     "depleted CSF asparagine below 1 uM for a median of 30.7 days against 15.3 for one dose. "
                     "Serum activity needed: median 0.44 IU/mL. CNS RELAPSE WAS HIGHER WITH LESS CSF "
                     "DEPLETION (p=0.0486) -- an outcome link in the compartment. doi 10.1007/s00280-021-04315-0.",
    "PMID 10334545": "31 children, E coli asparaginase. CSF asparagine undetectable (<0.04 uM) in 73.9% during "
                     "therapy, median falling 4.42 uM -> <0.04. EXPLICITLY REBOUNDS once therapy completes.",
    "PMID 24702187": "NOPHO, 31 patients, 128 samples. Median CSF asparagine 5.3 -> <=1.5 uM, but only 4 of 31 "
                     "below the detection limit. Depletion corresponded to serum activity above 50 IU/L.",
    "PMID 35880973": "30 patients. CSF L-asparagine reduced by 85% (range 76-100%), but only 32% fell below "
                     "0.5 uM. SO 'DEPLETED' IS NOT 'ZERO' AND THE SERIES DISAGREE ON HOW COMPLETE IT IS.",
    "PMID 8324873":  "Rhesus monkey, PEG-asparaginase 2500 IU/m2 IM: CSF L-asparagine 4.7-13.6 uM -> <0.25 uM "
                     "by 48 h in 5 of 6, held below for 10-14 days.",
    "what_this_licenses_and_what_it_does_not": (
        "It licenses treating CNS access for this mechanism as near 1.0, which no other agent on this row can "
        "claim. It does NOT license a complete kill: the depletion is 85% typical and below detection in only a "
        "minority, and all five are ALL or normal primates, NOT B-cell lymphoma."),
}

#: THE CANINE EVIDENCE, AND IT IS THREE ADVERSE SIGNALS AGAINST ONE POSITIVE. Read before deriving anything.
THE_CANINE_EVIDENCE = {
    "positive, and it is a controlled comparison": (
        "Valerius 1997, 121 dogs, doxorubicin alone or with asparaginase then CVP: 'Asparaginase favorably "
        "influenced the initial response rate, but did not significantly influence overall remission or "
        "survival times.' PMID 9040837. SO THE KILL IS REAL AND THE DURABILITY IS NOT."),
    "adverse 1 -- EXTENDING IT WAS ALREADY TRIED IN DOGS AND DID NOT WORK": (
        "Saba 2009, 48 dogs, doi 10.1111/j.1939-1676.2009.0357.x. The earlier LAP study noted remission was "
        "typically lost around the time asparaginase was discontinued, so they gave it with EVERY lomustine "
        "dose. Result: ORR 77% and TTP 70 d against a historical 87% and 63 d, and 'continued use of "
        "L-asparaginase with each lomustine treatment does not significantly increase remission duration and "
        "toxicity appears greater'. THE AUTHORS' OWN WORDS ARE 'based on loose comparison' AGAINST A HISTORICAL "
        "CONTROL, so it is an underpowered non-randomised comparison -- a real adverse signal, not a refutation."),
    "adverse 2 -- PRIOR EXPOSURE PREDICTS A WORSE OUTCOME": (
        "Cawley 2020, 52 dogs, rabacfosadine with L-ASP: 'having previously received L-ASP' was a NEGATIVE "
        "prognostic factor on multivariate analysis. Consistent with acquired resistance by ASNS upregulation."),
    "adverse 3 -- THE DEPLETION ITSELF REBOUNDS": "PMID 10334545, above. So the mechanism holds while given.",
    "THE_MECHANISTIC_READING_THESE_THREE_SHARE": (
        "Asparaginase delivers real kill on FIRST exposure and loses it -- the signature of ASNS-mediated "
        "acquired resistance. For this model that is not fatal, because kill is scored as rate x access x duty "
        "INSIDE a window and nothing is credited beyond it. It means the agent is admissible with a SHORT "
        "window (the documented canine schedule is 400 IU/kg with the first two doses of a 3-weekly protocol, "
        "i.e. ~42 days) and must NOT be credited with a long clearing course."),
    "A_PUBLISHED_CORRECTION_EXISTS_AND_IS_UNREAD": (
        "The literature tool's notices field returned one on PMID 32064697: J Vet Intern Med 2020;34(3):1358, "
        "PMID 32463988. M.154 established that this field DOES return corrections on this line's records, so "
        "the sweep is not vacuous here. WHAT IT CORRECTS IS UNKNOWN AND IS RECORDED AS UNREAD, NOT AS REVIEWED "
        "-- rule 20(f). Nothing is scored on that paper until it is read."),
}

#: What still has to be settled before this agent may be tested in the programme, let alone reported.
WHAT_IS_NOT_YET_DERIVED = (
    "An outcome-calibrated canine kill RATE. None of the four canine papers isolates asparaginase's own effect "
    "size: the 1997 study reports that it improved initial response without giving the separate rates, and the "
    "rest are combinations. A PubMed search for a single-agent canine series returns five papers and none is "
    "one. So the rate must be DERIVED, and until it is, nothing here is scored and the row's state is unchanged.",
    "Whether asparagine starvation is division-gated. If it only kills cycling cells it cannot reach the "
    "quiescent lineage that is the whole reason hydroxychloroquine is this row's closer.",
    "Whether the toxicity ledger even carries a PANCREATIC or HEPATIC axis -- the B CNS programme loads only "
    "MARROW, IMMUNE_MEDIATED, GI and CNS_LOCAL, so a new axis may have to be added with its own budget.",
)


def the_metabolic_gap_is_recorded_as_a_gap_and_nothing_is_scored_on_it() -> bool:
    """Guard. This section found a hole in the candidate universe; it must not read as a closure. Assert the
    adverse canine evidence stays present, the correction stays UNREAD, and the rate stays underived."""
    if "UNREAD, NOT AS REVIEWED" not in THE_CANINE_EVIDENCE["A_PUBLISHED_CORRECTION_EXISTS_AND_IS_UNREAD"]:
        return False
    adverse = [k for k in THE_CANINE_EVIDENCE if k.startswith("adverse")]
    if len(adverse) < 3:
        return False
    return any("must be DERIVED" in s or "must be DERIVED" in str(s) for s in WHAT_IS_NOT_YET_DERIVED)


# M.183. THE RESUPPLY TEST, FROM THE HISTIOCYTE LINE, AND IT RE-CLASSIFIES MY OWN ADVERSE SIGNALS.
# Their framing: a depletion mechanism bites only if the cell cannot REMAKE the nutrient AND cannot SCAVENGE it,
# so THE BINDING QUANTITY IS THE DEPTH AND DURABILITY OF THE DEPLETION, not genotype prevalence. Their worked
# case: a 12-line panel had only 4 of 12 fail to recover in arginine-free medium, and the authors' stated reason
# was TRACE nutrient below their own detection limit -- not the tumour. Every human trial holds the nutrient at
# the limit of quantification, never at zero.
THE_RESUPPLY_TEST = {
    "the_target_the_trials_themselves_use": "CSF asparagine below 1 uM (the endpoint of PMID 34170389's PK-PD "
                                            "model), which is the pharmacodynamic threshold, not an assay limit.",
    "depth_against_that_target": {
        "St Jude 1999 (PMID 10334545)": "baseline 4.42 uM -> median <0.04 during therapy. BELOW.",
        "rhesus (PMID 8324873)": "4.7-13.6 uM -> <0.25 by 48 h in 5 of 6. BELOW.",
        "Dutch 2022 (PMID 35880973)": "6.1 uM, reduced 85% -> ~0.91 uM. BELOW, BUT BARELY.",
        "NOPHO 2014 (PMID 24702187)": "5.3 uM -> median <=1.5 uM. ABOVE THE TARGET. Resupply survives.",
    },
    "share_reaching_it_ranges_13_to_83_percent": {
        "St Jude 1999, <0.04 uM": "73.9%", "Dutch 2022, <0.5 uM": "32%",
        "NOPHO 2014, below detection": "4 of 31 = 13%", "rhesus, <0.25 uM": "5 of 6 = 83%"},
    "the_verdict_on_depth": (
        "THE TROUGHS STRADDLE THE TARGET AND THE SHARE REACHING IT SPANS 13% TO 83% ACROSS FOUR SERIES. That is "
        "their arginine finding in another nutrient: the depletion is held at the limit of quantification and "
        "NOT at zero, so the binding question is whether a lymphoma cell survives on sub-micromolar asparagine. "
        "NOT ANSWERED HERE, and it is now the load-bearing unknown for this candidate."),
}

#: THE RE-CLASSIFICATION, AND IT CORRECTS M.182's OWN MECHANISTIC READING.
WHAT_M182_ATTRIBUTED_TO_THE_TUMOUR_MAY_BE_THE_CONSTRUCT = {
    "what_M182_said": "that the three adverse canine signals 'all read as ASNS-mediated acquired resistance -- "
                      "real kill on first exposure, lost after'.",
    "why_that_attribution_is_now_UNSUPPORTED_rather_than_wrong": (
        "The histiocyte line priced the SAME mechanism in two constructs and found they price DIFFERENTLY: the "
        "pegylated human arginase holds systemic depletion with no immunogenicity past two years of weekly "
        "dosing, while the BACTERIAL arginine deiminase depletes only transiently in melanoma patients and the "
        "source names IMMUNOGENICITY as the reason. One mechanism, two constructs, and the difference is "
        "ANTIBODY RESPONSE rather than potency. A ceiling on depletion DURABILITY is not a ceiling on the "
        "enzyme's activity, and it has a different fix."),
    "AND_THE_CONSTRUCT_COMPARISON_IS_ALREADY_INSIDE_MY_OWN_SOURCE": (
        "PMID 34170389 reports that PEGASPARGASE DEPLETED CSF ASPARAGINE 1.3-5.3-FOLD LONGER THAN ERWINASE "
        "(p<0.001), and that THE NUMBER OF DOSES HAS A STRONGER INFLUENCE THAN THE DOSAGE, because serum "
        "asparaginase PK is nonlinear. So for CSF depletion the measured lever is MORE DOSES OF THE PEGYLATED "
        "FORM, not a bigger dose -- which is the same construct-over-potency result in this nutrient."),
    "THE_CONSEQUENCE_FOR_THE_CANINE_NEGATIVE": (
        "THE CANINE STUDIES USED NATIVE E. COLI L-ASPARAGINASE AT 400 IU/kg, NOT PEGASPARGASE -- i.e. the "
        "construct on the WORSE side of that 1.3-5.3-fold durability difference. So Saba 2009's finding that "
        "giving MORE of it did not extend remission is evidence about THAT CONSTRUCT, and M.182's attribution "
        "to tumour adaptation is not established. Note what does NOT distinguish them: both antibody "
        "inactivation and ASNS upregulation predict that continuous dosing fails, so Saba 2009 cannot "
        "separate them. WHAT WOULD is serum asparaginase ACTIVITY over time in dogs -- if activity falls it is "
        "the antibody, if activity holds while remission is lost it is the tumour."),
    "the_canine_immunogenicity_literature_is_thin": (
        "A PubMed search for asparaginase antibodies and hypersensitivity in dogs returns THREE papers, all "
        "from the early 1970s. So this cannot be settled from canine immunogenicity data directly."),
    "NAMED_TO_READ_NEXT": (
        "Teske 1994, PMID 7744644, 138 dogs: 'treated for 10 weeks ... and were then given asparaginase "
        "weekly', with MeSH terms including Polyethylene Glycols and Enzymes, Immobilized -- SO THIS IS A "
        "PEGYLATED FORM GIVEN AS WEEKLY MAINTENANCE IN 138 DOGS, which is the durability test in the right "
        "species with the BETTER construct. Its abstract is about prognostic factors and says nothing about "
        "asparaginase efficacy, so the body must be read. NOTHING IS SCORED ON IT UNTIL IT IS."),
}

#: Recorded before a pass is spent on it, per their warning.
GLUTAMINE_IS_NOT_THE_NEXT_CANDIDATE = (
    "The histiocyte line reports that glutamine 'shows what the gap looks like, because the property that makes "
    "it safe makes it useless'. Recorded so this line does not spend a pass rediscovering that.")


def the_depletion_depth_is_the_binding_question_and_is_unanswered() -> bool:
    """Guard: the resupply test must stay unresolved rather than quietly resolving in the favourable direction,
    and M.182's mechanistic attribution must stay marked unsupported rather than being silently deleted."""
    if "NOT ANSWERED HERE" not in THE_RESUPPLY_TEST["the_verdict_on_depth"]:
        return False
    d = WHAT_M182_ATTRIBUTED_TO_THE_TUMOUR_MAY_BE_THE_CONSTRUCT
    # The GRADE lives in the key, which is where a later pass would have to delete it to re-assert M.182.
    if not any("UNSUPPORTED" in k.upper() for k in d):
        return False
    if "not established" not in d["THE_CONSEQUENCE_FOR_THE_CANINE_NEGATIVE"]:
        return False
    if "cannot" not in d["THE_CONSEQUENCE_FOR_THE_CANINE_NEGATIVE"]:
        return False
    return "NOTHING IS SCORED" in d["NAMED_TO_READ_NEXT"]
