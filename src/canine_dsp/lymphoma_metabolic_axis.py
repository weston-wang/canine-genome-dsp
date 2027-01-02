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
