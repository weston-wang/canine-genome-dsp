"""M.216. THE REFUSAL M.215 PREDICTED DOES NOT APPEAR AT ABSTRACT DEPTH. The candidate survives its first gate
PROVISIONALLY, and every figure here is ABSTRACT_ONLY, so none of it may move a stored number.

Row open at M.147, open now. NOTHING SCORED. No catalogue entry, no toxicity profile, no clearing run.
"""

#: M.215 named the expected killer BEFORE searching, precisely so this step could not be steered by hope.
WHAT_WAS_PREDICTED = (
    "M.215: 'Red cells carry CD47 as their own do-not-eat signal ... anaemia is this class's documented "
    "dose-limiting toxicity ... it lands on MARROW -- this row's binding axis, at 0.9801 at the conservative "
    "quantile. There is essentially no room, and this is the first thing to compute; IT MAY REFUSE THE AGENT "
    "OUTRIGHT.' The prediction was written down first. It is not what the record says."
)

#: THREE SOURCES, ALL AT ABSTRACT DEPTH. The grade is attached to every figure, per rule 20.
WHAT_THE_RECORD_SAYS = {
    "phase_1b, the right disease": "Advani, NEJM 2018 (PMID 30380386, doi 10.1056/NEJMoa1807315), 22 patients "
        "with relapsed/refractory NHL (15 DLBCL, 7 follicular), 95% rituximab-refractory, median 4 prior lines. "
        "Magrolimab (then 5F9) 1 mg/kg priming then 10-30 mg/kg weekly WITH rituximab. **'Adverse events were "
        "predominantly of grade 1 or 2. The most common adverse events were anemia and infusion-related "
        "reactions. ANEMIA (AN EXPECTED ON-TARGET EFFECT) WAS MITIGATED BY THE STRATEGY OF 5F9 PRIME AND "
        "MAINTENANCE DOSING. DOSE-LIMITING SIDE EFFECTS WERE RARE.'** ORR 50%, CR 36%; 91% of responses ongoing "
        "at 6.2-8.1 months median follow-up.",
    "three_year_follow_up, 132 patients": "Maakaron, Blood Advances 2024 (PMID 39293083, doi "
        "10.1182/bloodadvances.2024013338). 99 on magrolimab+rituximab, 33 on magrolimab+rituximab+GemOx. Most "
        "common any-grade events ON THE M+R ARM were fatigue 40% and infusion reactions 39% -- **ANAEMIA IS NOT "
        "IN THAT ARM'S LIST AT ALL**. Treatment-related events led to magrolimab discontinuation in **7%** on "
        "M+R. One treatment-related death, in the GemOx arm (colitis).",
    "systematic_review, 9 trials, >800 patients": "Mirza 2025 (PMID 41217554, doi 10.1007/s10238-025-01915-5). "
        "'Across malignancies, CD47-targeted combinations were well tolerated, WITH MANAGEABLE ANEMIA AND NO "
        "UNEXPECTED TOXICITY.' In indolent NHL, magrolimab plus rituximab gave ORR 74% and CR 39%, including in "
        "rituximab-refractory patients. DEPTH NOTE: a systematic review is SECOND_HAND for any figure quoted "
        "THROUGH it (rule 20(f)), so it is used here only for the breadth claim, never for a number.",
}

#: THE CONFOUND, CAUGHT BEFORE USE FOR THE SECOND TIME THIS SESSION.
THE_SEVENTY_PERCENT_ANAEMIA_BELONGS_TO_THE_CHEMOTHERAPY_ARM = (
    "The 2024 paper reports anaemia at 70% -- and that figure is the MAGROLIMAB + RITUXIMAB + GEMCITABINE-"
    "OXALIPLATIN arm. Gemcitabine and oxaliplatin are myelosuppressive, so that rate is an outcome ALREADY "
    "CONTAINING THE PARTNERS' HARM, which is rule 21(c). Charging it to CD47 blockade would repeat exactly the "
    "error caught at M.206, where marizomib's 29% neutropenia came from a pomalidomide-containing arm. THE M+R "
    "ARM IS THE ONE THAT PRICES THIS AGENT, and it is the larger arm (99 against 33)."
)

#: THE MECHANISTIC FACT THAT MAKES THE MILD ANAEMIA CREDIBLE RATHER THAN SURPRISING.
OCCUPANCY_IS_NOT_CLEARANCE = (
    "The NEJM paper states that 30 mg/kg 'led to an approximate 100% CD47-RECEPTOR OCCUPANCY ON CIRCULATING "
    "WHITE AND RED CELLS' -- and the anaemia was still predominantly grade 1-2. **SO SATURATING THE TARGET ON RED "
    "CELLS DOES NOT CLEAR THEM.** Phagocytosis needs a pro-phagocytic 'eat me' signal as well as the loss of the "
    "'don't eat me' one, and a healthy erythrocyte does not display it. That is a MECHANISM, not a dose trick, "
    "which matters because M.215 recorded that priming schedules 'mitigate the depth of the anaemia, not its "
    "existence' -- correct as far as it goes, but the depth is bounded by biology rather than by schedule. "
    "FAVOURABLE, AND THEREFORE HELD AT ABSTRACT DEPTH RATHER THAN BANKED."
)

#: WHAT THIS DOES AND DOES NOT ESTABLISH.
STATUS = {
    "the_first_gate": "PROVISIONALLY SURVIVED. The axis M.215 expected to refuse the agent outright does not "
        "refuse it at abstract depth: grade 1-2 anaemia, discontinuation 7%, no dose-limiting pattern, in the "
        "right disease, with anti-CD20 as the partner this row already gives.",
    "WHY_IT_IS_PROVISIONAL, NAMED IN THE SAME BREATH PER RULE 18": "Every figure above is ABSTRACT_ONLY. Rule "
        "18(a) forbids a load-bearing figure from an abstract and rule 21(b) propagates the shallowest reading, "
        "so NO MARROW LOAD MAY BE DERIVED until the per-grade anaemia rates and denominators are read in the "
        "bodies of PMID 30380386 and PMID 39293083. 'Predominantly grade 1 or 2' is not a rate.",
    "what_is_NOT_established": "Any kill rate (none sought yet). Any CNS access -- and for an antibody whose kill "
        "is performed by a RESIDENT MACROPHAGE, the access that matters is the effector's, not the antibody's "
        "(M.198/M.201 on this line). Whether the sanctuary compartment holds a macrophage population at all. The "
        "window. Whether canine CD47 blockade is obtainable.",
    "THE_EFFICACY_WARNING_THAT_TRAVELS": "The 2025 review states that recent PHASE III trials in newly diagnosed "
        "AML did NOT confirm the benefit, and that CD47 blockade 'remains investigational'. That is evidence "
        "about EFFICACY in AML, indirect for lymphoma, and it does not touch the harm question this section "
        "answers -- but it is the marizomib shape (a promising early signal with a later large null) and any kill "
        "figure derived for this agent must be read against it, not around it.",
}

THE_READS_OWED_BEFORE_ANYTHING_IS_SCORED = (
    "(1) PMID 30380386 body: per-grade anaemia rates by dose level, haemoglobin nadir, transfusion requirement. "
    "(2) PMID 39293083 body: the M+R arm's anaemia rate separated from the GemOx arm, and the 7% "
    "discontinuation's composition. (3) Canine CD47/SIRPa beyond PMID 27856424, which this line cites for "
    "'conserved and functional' and which has NOT been read in full here. (4) Whether any anti-CD47 reagent "
    "cross-reacts with canine CD47, since an antibody is the one modality where species specificity is the "
    "binding constraint rather than a transfer."
)


def the_predicted_refusal_did_not_appear_and_the_candidate_is_provisional() -> bool:
    """Guard. Asserts the prediction is kept on the record, the survival is labelled PROVISIONAL with its missing
    condition named, the 70% confound is attributed to the chemotherapy arm, and the occupancy-is-not-clearance
    point is held as favourable-and-unbanked. A later pass deriving a MARROW load from 'predominantly grade 1 or
    2' is what this forbids."""
    if "MAY REFUSE THE AGENT" not in WHAT_WAS_PREDICTED.upper():
        return False
    if "GEMCITABINE" not in THE_SEVENTY_PERCENT_ANAEMIA_BELONGS_TO_THE_CHEMOTHERAPY_ARM.upper():
        return False
    if "rule 21(c)" not in THE_SEVENTY_PERCENT_ANAEMIA_BELONGS_TO_THE_CHEMOTHERAPY_ARM:
        return False
    if "DOES NOT CLEAR THEM" not in OCCUPANCY_IS_NOT_CLEARANCE:
        return False
    if "HELD AT ABSTRACT DEPTH RATHER THAN BANKED" not in OCCUPANCY_IS_NOT_CLEARANCE:
        return False
    s = STATUS
    if "PROVISIONALLY SURVIVED" not in s["the_first_gate"]:
        return False
    if "is not a rate" not in s["WHY_IT_IS_PROVISIONAL, NAMED IN THE SAME BREATH PER RULE 18"]:
        return False
    if "resident macrophage" not in s["what_is_NOT_established"].lower():
        return False
    if "remains investigational" not in s["THE_EFFICACY_WARNING_THAT_TRAVELS"]:
        return False
    return "species specificity" in THE_READS_OWED_BEFORE_ANYTHING_IS_SCORED
