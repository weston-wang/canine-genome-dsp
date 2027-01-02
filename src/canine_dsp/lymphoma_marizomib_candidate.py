"""M.206. A CANDIDATE MATCHING THE M.205 SHAPE, RECORDED WITH ITS NEGATIVE AND NOT SCORED.

M.205 established the catalogue's two conditions are disjoint and named the shape needed: non-division-gated kill
on a free axis, reaching the intact barrier. MARIZOMIB matches the shape. It also carries a 749-patient randomised
negative. NOTHING IS SCORED HERE AND NOTHING MAY BE until the three reads below are done IN FULL -- every figure
below is ABSTRACT_ONLY, which under rule 21(b) caps anything derived from them at ABSTRACT_ONLY.

Row open at M.147, open now.
"""

#: WHY IT MATCHES THE SHAPE. All ABSTRACT_ONLY.
WHY_IT_MATCHES_THE_M205_SHAPE = {
    "it_crosses_where_its_own_class_does_not": "PMID 26681765 (Di, Neuro-Oncology 2016, PMC4864261, doi "
        "10.1093/neuonc/nov299): 'marizomib distributed into the brain at 30% OF BLOOD LEVELS IN RATS' and "
        "inhibited baseline chymotrypsin-like proteasome activity by >30% IN BRAIN TISSUE OF MONKEYS. The same "
        "abstract states BORTEZOMIB AND CARFILZOMIB 'have little activity against malignant gliomas in vivo', so "
        "the class does not transfer and marizomib is the member that does. The monkey figure is a "
        "PHARMACODYNAMIC READOUT IN THE COMPARTMENT AT ISSUE, which is rule 14's PREFERRED proxy, not an "
        "inference into it.",
    "it_is_not_division_gated": "Proteasome inhibition kills quiescent plasma cells, which is the whole basis of "
        "the class in myeloma. That is the property M.205 showed methotrexate lacks, and it is why an antifolate "
        "contributes 0.00139 here while this class might not.",
    "IT_SPARES_THE_SPENT_AXIS, THE DECIDING PROPERTY": "PMID 27117181 (Harrison, Clin Cancer Res 2016, doi "
        "10.1158/1078-0432.CCR-15-2616), 86 patients across two schedules: 'Marizomib does NOT exhibit the severe "
        "peripheral neuropathy OR HEMATOLOGIC TOXICITY observed with other proteasome inhibitors.' Most common "
        "related events fatigue, nausea, diarrhoea, infusion-site pain. MARROW is this row's axis at 1.200, and "
        "sparing it is exactly what the brief asks for.",
}

#: THE CONFOUND THAT WOULD HAVE MIS-CHARGED THE AXIS, caught before it was used. Rule 21(c)'s shape.
THE_MARROW_FIGURES_BELONG_TO_THE_PARTNER_NOT_THE_DRUG = {
    "the_trap": "PMID 29076150 (Spencer, Br J Haematol 2018, doi 10.1111/bjh.14987) reports grade >=3 neutropenia "
                "29%, anaemia 11%, thrombocytopenia 11% -- which would charge marizomib ~0.87 on MARROW and "
                "refuse it on this row's most-spent axis immediately.",
    "WHY_THAT_WOULD_BE_WRONG": "That arm is MARIZOMIB PLUS POMALIDOMIDE PLUS DEXAMETHASONE, and pomalidomide is "
        "itself myelosuppressive. The figure is an OUTCOME of the combination and already contains the partner's "
        "marrow toxicity, so charging it to marizomib double-counts -- rule 21(c) exactly. The SINGLE-AGENT study "
        "(27117181) is the one that speaks to this drug's own axis, and it says the opposite.",
    "direction_and_honesty": "The confound runs in the FAVOURABLE direction for the candidate, so the resolution "
        "flatters it. Recorded for that reason: the single-agent study is the right source on the merits, not "
        "because it is the kinder one, and the combination figure stays on the record rather than being dropped.",
}

#: THE NEGATIVE. It is large, randomised, and must not be softened.
THE_749_PATIENT_NEGATIVE = {
    "source": "PMID 38502052 (Roth, Neuro-Oncology 2024, PMC11376448, doi 10.1093/neuonc/noae053). EORTC 1709 / "
              "CCTG CE.8, phase 3 superiority, 82 institutions, 749 randomised.",
    "result": "OS median 17 vs 16.5 months, HR 1.04, p=.64. PFS 6.0 vs 6.3, HR 0.97, p=.67. MGMT-unmethylated "
              "subgroup 14.5 vs 15.1, HR 1.13, p=.27. MORE grade 3/4 treatment-emergent events in the marizomib "
              "arm. Authors: 'resulted in more toxicity, but did not improve OS or PFS'.",
    "WHAT_IT_DOES_AND_DOES_NOT_ESTABLISH": "It measures marizomib's added benefit ON TOP OF TMZ/RT IN NEWLY "
        "DIAGNOSED GLIOBLASTOMA and finds none. Under the standing rule it is INDIRECT for this line -- another "
        "tumour, another standard-of-care backbone, a different proteasome dependence -- and the class DOES have "
        "measured lymphoid activity (bortezomib is licensed in myeloma and mantle cell). BUT INDIRECT IS NOT "
        "DISMISSED: a null in 749 randomised patients is the strongest single piece of evidence about this "
        "compound in a brain compartment that exists, and the added grade 3/4 events bear directly on a budget "
        "this row has no room in. IT MAY WELL REFUSE THE CANDIDATE. It is recorded BEFORE the favourable figures "
        "are worked, not after.",
}

#: Rule 20(f): a published correction exists on one source and is UNREAD.
UNREAD_CORRECTION = ("PMID 40439869 (Kusaczuk, Pharmacol Rep 2025, doi 10.1007/s43440-025-00739-0), the review "
                     "that frames marizomib's clinical failure, CARRIES A PUBLISHED CORRECTION at PMID 40576723 "
                     "(Pharmacol Rep 2025;77(5):1440-2). UNREAD. Nothing here depends on that review -- it is "
                     "cited only for the framing that marizomib has not reached the clinic -- but the notice was "
                     "returned and is recorded rather than ignored.")

#: WHAT MUST BE READ BEFORE ANY NUMBER IS SCORED. Named so the next pass does not score from the abstracts.
READS_OWED_BEFORE_ANYTHING_IS_SCORED = (
    "Di 2016 (PMC4864261) IN FULL: is the 30% rat brain:blood a measured concentration ratio or a modelled one, "
    "in what matrix, at what time, and what IS the monkey PD figure beyond '>30%'? A PD inhibition percentage is "
    "NOT an access fraction and must not be substituted for one -- that is the M.200 coincidence-of-units trap.",
    "Harrison 2016 (no PMC) IN FULL: the grade 3/4 rates by organ, to derive a load at the dose given rather "
    "than sweeping flat. The abstract gives a qualitative 'no hematologic toxicity', which is not a rate.",
    "Roth 2024 (PMC11376448) IN FULL: WHICH grade 3/4 events were added, because that decides which axis the "
    "candidate loads on this row, and whether the null has a stated mechanism that would transfer to a lymphoid "
    "target.",
    "And the canine question, unsearched: any proteasome-inhibitor exposure in dogs at all, in any language.",
)


def the_candidate_is_recorded_with_its_negative_and_neither_is_scored() -> bool:
    """Guard. Asserts the 749-patient null stays on the record beside the favourable figures, that the marrow
    confound stays resolved on the merits with the combination figure retained, and that nothing is scored. A
    later pass quoting the 30% or the 'no hematologic toxicity' without the phase 3 null is what this forbids."""
    n = THE_749_PATIENT_NEGATIVE
    if "749" not in n["source"] or "1.04" not in n["result"]:
        return False
    if "INDIRECT IS NOT" not in n["WHAT_IT_DOES_AND_DOES_NOT_ESTABLISH"]:
        return False
    if "MAY WELL REFUSE THE CANDIDATE" not in n["WHAT_IT_DOES_AND_DOES_NOT_ESTABLISH"]:
        return False
    c = THE_MARROW_FIGURES_BELONG_TO_THE_PARTNER_NOT_THE_DRUG
    if "double-counts" not in c["WHY_THAT_WOULD_BE_WRONG"] or "stays on the record" not in c["direction_and_honesty"]:
        return False
    if len(READS_OWED_BEFORE_ANYTHING_IS_SCORED) != 4:
        return False
    return "40576723" in UNREAD_CORRECTION
