"""M.184. THE RESUPPLY QUESTION, ANSWERED IN THE RIGHT LINEAGE -- AND MY OWN MECHANISM REFUTED BY IT.

Source read IN FULL (rule 18(a)): Takahashi et al., Oncogene 2017;36(30):4267-4276, PMID 28346428 /
PMC5537607, doi 10.1038/onc.2017.59. Tokyo Medical and Dental University + Hamamatsu (a Japanese group,
so the non-English-literature instruction is met in sourcing rather than claimed).

NOTHING HERE IS SCORED. The B CNS row was open at M.147 and is open now.
"""

#: WHAT I PREDICTED, AND WHY IT WAS A GOOD PREDICTION TO MAKE.
#: The histiocyte relay's framing -- "depletion bites only if the cell cannot remake the nutrient AND cannot
#: scavenge it" -- points at one scavenge route for an amino acid: autophagy, recycling intracellular protein.
#: This row's closer, hydroxychloroquine, blocks exactly the lysosomal step autophagy ends in. So the
#: prediction was that HCQ closes the precise resupply route asparaginase's failure depends on.
MY_MECHANISM_IS_REFUTED_BY_THE_PAPER_THAT_CONFIRMS_THE_COMBINATION = {
    "what_I_predicted": "autophagy is the asparagine SCAVENGE route, and HCQ closes it.",
    "THE_AUTHORS_TESTED_EXACTLY_THAT_AND_IT_IS_FALSE": (
        "They measured intracellular amino-acid profiles with and without CQ: 'the rate of decrease of these "
        "amino acids in the L-asp-treated cells did NOT significantly differ between cells treated with or "
        "without CQ, suggesting that autophagy might not contribute to supply a detectable amount of these "
        "amino acids.' And in the Discussion, against the field: 'While it has been BELIEVED that L-asp-induced "
        "autophagy contributes to the supply of amino acids including Asn and Gln, our data ... suggest that "
        "L-asp-induced autophagy predominantly have a function as ELIMINATION OF DAMAGED MITOCHONDRIA rather "
        "than supply of intracellular amino acids by recycling.'"),
    "the_real_mechanism": (
        "L-asp causes metabolic shutdown (both glycolysis AND oxidative phosphorylation fall) with "
        "mitochondrial injury; autophagy is MITOPHAGY, clearing damaged mitochondria and holding ROS down. "
        "Blocking it lets ROS accumulate -> DNA damage -> a ROS-p53 positive feedback loop -> apoptosis."),
    "WHY_THIS_MATTERS_MORE_THAN_BEING_WRONG": (
        "THE OPERATIONAL RESULT SURVIVES AND IS STRONGER THAN MY STORY WAS, because it does not depend on my "
        "mechanism being right. But a closure argued on the scavenge mechanism would have rested on a premise "
        "that is REFUTED BY DIRECT MEASUREMENT in the nearest lineage -- and the measurement is in the body, "
        "not the abstract. This is rule 18(a) earning its keep on a FAVOURABLE finding."),
    "OWED_TO_THE_HISTIOCYTE_LINE": (
        "Their arginine case may rest on the same scavenge premise. This paper tests it directly for asparagine "
        "and finds autophagy supplies no detectable amount. Relayed to them, because it cuts against a shared "
        "assumption rather than against one line's number."),
}

#: WHAT THE PAPER ACTUALLY ESTABLISHES, each figure with which end and which state it was read at.
WHAT_IS_MEASURED = {
    "synergy_quantified": "Chou-Talalay combination index at IC50 = 0.515 (REH) and 0.686 (697). Below 1 is "
                          "synergy. Cell lines, B-precursor ALL, human.",
    "IT_IS_A_CLEARING_STATEMENT_NOT_A_HOLDING_ONE": (
        "'Almost all cells treated with the combination of L-asp and CQ DIED AFTER 6-9 DAYS, whereas cells "
        "treated with L-asp or CQ alone REMAINED VIABLE AND CONTINUED TO SLOWLY PROLIFERATE during treatment.' "
        "Under the bar (rule 17) that distinction is the whole point: each single agent HOLDS, the pair CLEARS. "
        "Dosing was repeated every 72 h, matching the clinical schedule."),
    "IT_OVERCOMES_ACQUIRED_RESISTANCE_WHICH_IS_THE_RE_CLASSIFICATION_M183_NEEDED": (
        "697-R cells were made resistant by six months of escalating L-asp (IC50 0.74 -> 2.4) and the "
        "COMBINATION still killed them. And the resistant cells showed HIGHER L-asp-induced autophagy flux than "
        "the parent. So the adaptation the canine adverse signals describe -- real kill on first exposure, lost "
        "after -- is the adaptation this combination is measured to defeat, in the nearest lineage."),
    "IT_REACHED_THE_CNS_IN_VIVO": (
        "In the NOD/SCID xenograft, 'LC3B-positive puncta were observed to be accumulated in ALL cells that "
        "remained within the bone marrow, peripheral blood and CENTRAL NERVOUS SYSTEM of the mice receiving "
        "combined treatment, indicating the therapeutically sufficient autophagy inhibition.' CQ 50 mg/kg IP "
        "daily, L-asp 6 U/g. This is rule 14's preferred shape: a PHARMACODYNAMIC readout IN THE COMPARTMENT "
        "AT ISSUE, not a concentration ratio inferred into it. Mouse, n per arm 7-11, and it is a "
        "PD marker rather than a kill figure -- it says the inhibition arrived, not how much it killed there."),
    "DIVISION_GATING_ANSWERED_AND_THE_CANDIDATE_SURVIVES_IT": (
        "'the treatment with L-asp alone induced cell cycle arrest at the G1 phase', and the combination "
        "increased the sub-G1 (dead) population. So the kill is NOT S-phase-dependent: L-asp arrests cells and "
        "the pair kills the ARRESTED cells. That settles WHAT_IS_NOT_YET_DERIVED item (2) from M.182, which was "
        "the item that could have killed this candidate outright, and it settles it FAVOURABLY. Corroborated in "
        "direction by PMID 31870867 (Burkitt Raji and MOLT-4, apoptosis 'due to the arrest of the G0 cell "
        "cycle', MeSH Resting Phase) -- ABSTRACT_ONLY, different enzyme, so corroboration not evidence."),
}

#: THE GATING STRATUM. A property that decides it, which is what the instruction demands instead of a share.
THE_P53_STRATUM = {
    "the_finding": "The synergy REQUIRES functional p53. TP53 knockdown by two independent systems abrogated "
                   "it; a TP53-mutant (R248Q) primary patient sample showed NO synergy while six wild-type "
                   "primary samples did; adenoviral TP53 restored synergy in that sample and in Jurkat and "
                   "CCRF-CEM. Mice transplanted with sh-p53 cells did as badly as untreated.",
    "why_it_is_a_STRATUM_and_not_a_share": (
        "TP53 status is a property of the tumour that decides the verdict and can be observed, so under the "
        "instruction it gets its own route-by-site verdict rather than being averaged into a percentage."),
    "WHAT_IS_NOT_KNOWN_HERE": (
        "The human figure is ~6-8% of paediatric ALL. THE CANINE LYMPHOMA TP53 MUTATION RATE IS NOT READ, and "
        "a human rate may not transfer. That is a derivation owed, not a gap: it is a prevalence for a stratum, "
        "and the stratum gets its own verdict either way."),
}

#: THE TWO ADVERSE INTERACTIONS, NEITHER OF WHICH IS BURIED. Both land inside this row's own programme.
WHAT_CUTS_AGAINST_IT = {
    "1_THE_IMMUNE_AXIS_AND_IT_IS_THE_WORST_PLACE_FOR_IT": (
        "PMID 28358370 (doi 10.1038/cddis.2017.144, same Fudan group): asparaginase INHIBITS autophagy in "
        "macrophages, and that is HOW it causes immune suppression -- phagocytosis, ROS and NO, IL-6 and "
        "TNF-alpha, MHC-II all fall; the autophagy inhibitor 3-MA reproduces the suppression WITHOUT "
        "asparaginase, and the autophagy INDUCER trehalose reverses it. So in the immune compartment the "
        "direction is opposite: adding an autophagy inhibitor should COMPOUND asparaginase's immune "
        "suppression. M.181 measured this row's phase-2 IMMUNE_MEDIATED load at 0.956 -- 4.4% of headroom. "
        "THE COMBINATION THAT MAY HELP THE TUMOUR LOADS THE AXIS THIS ROW HAS LEAST ROOM ON, so pricing it can "
        "only make the row worse on the harm side, never better. Not priced. "
        "ABSTRACT_ONLY, mouse peritoneal macrophages."),
    "2_IT_MAY_ANTAGONISE_A_DRUG_THIS_PROGRAMME_ALREADY_GIVES": (
        "The authors' own Discussion: 'Prednisone is reported to induce autophagy, which is REQUIRED FOR CELL "
        "DEATH. Thus, the modulation of autophagy by CQ needs to consider autophagic effect on combined drugs "
        "other than L-asp in the clinical setting of ALL.' THIS ROW'S PROGRAMME CONTAINS PREDNISOLONE. So the "
        "autophagy inhibition this candidate depends on may SUBTRACT from a kill term already being counted. "
        "That is the M.152/M.153 tail in the pharmacology rather than the budget, and it has to be scored "
        "before any closure, because it can make the row WORSE."),
    "3_the_authors_own_cautions_kept": (
        "CQ is 'not a specific autophagy inhibitor, but also modulates various additional signal transduction "
        "pathways', and they flag irreversible retinal toxicity. This line already charges an ocular load of "
        "0.30 and M.177 established the human retinopathy figure is a FLOOR for this dog, not a ceiling, "
        "because the canine dose is 2.5x the human ceiling."),
    "4_species_and_construct": (
        "Human cell lines and primary human samples, mouse xenograft. The enzyme was LEUNASE (native E. coli). "
        "Under M.183 that is the construct on the worse side of the durability difference -- so the canine "
        "negative and this positive used the SAME construct, which removes M.183's construct explanation for "
        "THIS paper while leaving it standing for the canine durability signals."),
}

WHAT_IS_STILL_NOT_DERIVED = (
    "(1) An outcome-calibrated canine kill rate for the pair. (2) The canine lymphoma TP53 mutation rate, for "
    "the stratum. (3) The immune-axis interaction, which may be the thing that refuses this. (4) The "
    "prednisolone antagonism, which may subtract from a term already counted. (5) Whether the toxicity ledger "
    "carries a pancreatic or hepatic axis at all (M.182 item 3, still open). UNTIL (3) AND (4) ARE PRICED THIS "
    "CANDIDATE CANNOT BE SCORED EVEN FAVOURABLY, because both can make the row worse rather than better."
)


def the_refuted_mechanism_is_recorded_as_refuted_and_the_adverse_half_is_present() -> bool:
    """Guard: my own scavenge mechanism must stay marked REFUTED rather than being quietly dropped once the
    operational result is in hand, and both adverse interactions must stay on the record -- a favourable
    finding kept without the evidence against it is the one-sided reading M.179's guard exists to stop."""
    d = MY_MECHANISM_IS_REFUTED_BY_THE_PAPER_THAT_CONFIRMS_THE_COMBINATION
    if "not contribute to supply" not in d["THE_AUTHORS_TESTED_EXACTLY_THAT_AND_IT_IS_FALSE"]:
        return False
    if "mitochondria" not in d["the_real_mechanism"].lower():
        return False
    for k in ("1_THE_IMMUNE_AXIS_AND_IT_IS_THE_WORST_PLACE_FOR_IT",
              "2_IT_MAY_ANTAGONISE_A_DRUG_THIS_PROGRAMME_ALREADY_GIVES"):
        if k not in WHAT_CUTS_AGAINST_IT or "worse" not in WHAT_CUTS_AGAINST_IT[k].lower():
            return False
    # The division-gating answer is favourable, so it must carry its own corroboration grade.
    if "ABSTRACT_ONLY" not in WHAT_IS_MEASURED["DIVISION_GATING_ANSWERED_AND_THE_CANDIDATE_SURVIVES_IT"]:
        return False
    return "CANNOT BE SCORED" in WHAT_IS_STILL_NOT_DERIVED
