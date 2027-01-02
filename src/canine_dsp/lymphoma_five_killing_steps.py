"""M.217. THE FIFTEEN AGENTS REACHING E5 ARE FIVE KILLING STEPS, AND THE CANDIDATE M.215 OPENED IS NOT A SIXTH.

An independence audit borrowed from the histiocyte line, run on this branch and narrowing my OWN new lead before
it was scored. Row open at M.147, open now. Nothing scored.
"""

#: The borrowed rule, and why counting entries cannot see it.
THE_RULE = (
    "For every pair of forward routes, ask whether they share their KILLING STEP rather than their TARGET. Two "
    "routes reaching the same state by different first agents, needing the same second agent, are ONE ROUTE WITH "
    "TWO FRONT HALVES, and one correction takes both. Under the standing rule that a second closer is worth more "
    "when it fails for an UNRELATED reason, such a pair supplies no second closer at all. A CENSUS THAT COUNTS "
    "FORWARD ENTRIES CANNOT SEE THIS, because the entries are genuinely distinct agents."
)

#: THE CENSUS. Fifteen agents, grouped by WHO PERFORMS THE KILL, with each group's shared failure tag.
THE_FIFTEEN_COLLAPSE_INTO_FIVE = {
    "1_redirected_T_cell_cytotoxicity": {
        "agents": ("tandem CD19/CD20 CAR-T (canine binder) [buildable] 0.1750",
                   "persistence-engineered canine-binder CAR-T (specification) 0.1750",
                   "tandem CD19/CD20 CAR-T, intraventricular/intrathecal [buildable] 0.1400",
                   "CD3xCD20 bispecific T-cell engager (canine-specific) 0.0800"),
        "summed_effective_kill": 0.5700,
        "shared_failure": "All four are CD19/CD20-directed and THREE carry vulnerable_to 'antigen_density', which "
            "is exactly what E7 (antigen-low, sub-threshold CD20/CD19) defeats. The tandem construct survives E7 "
            "only because losing BOTH antigens is required.",
        "WHAT_THIS_MEANS": "**95% of the antigen-directed kill reaching E5 is FOUR FRONT HALVES OF ONE KILLING "
            "STEP, and one escape tag takes three of them at once.** M.213 said every route to E5 runs through "
            "CD19 or CD20; this is sharper -- they also run through the same effector.",
    },
    "2_macrophage_phagocytosis_and_complement": {
        "agents": ("anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route] 0.0283",
                   "anti-CD20 monoclonal antibody (systemic) 0.0002"),
        "summed_effective_kill": 0.0285,
        "shared_failure": "Both carry vulnerable_to {'macrophage_checkpoint', 'antigen_density', "
            "'adhesion_protection'} -- THREE tags, the most fragile group on the row.",
    },
    "3_endogenous_T_cell_recognition_of_presented_antigen": {
        "agents": ("allogeneic DLA-identical HCT (graft-versus-lymphoma) 0.0241",
                   "autologous T-cell add-back 0.0001", "autologous tumour vaccine (APAVAC) 0.0001",
                   "dTERT genetic vaccine (Tel-eVax) 0.0000"),
        "summed_effective_kill": 0.0243,
        "shared_failure": "All four carry vulnerable_to 'antigen_presentation'. ONE TAG TAKES THE ENTIRE GROUP, "
            "including both vaccines and the graft. This is the group a vaccine-based closure would live in.",
    },
    "4_radiation": {
        "agents": ("total body irradiation + transplant 0.0056", "craniospinal radiotherapy 0.0047",
                   "half-body irradiation (low-dose-rate) 0.0040"),
        "summed_effective_kill": 0.0143,
        "shared_failure": "No escape tag, but all three are refused on CNS_LOCAL (M.157) -- a shared AXIS rather "
            "than a shared escape, which is the same single-point-of-failure shape one level over.",
    },
    "5_direct_apoptosis_induction": {
        "agents": ("vorinostat (HDAC inhibitor) 0.0016", "prednisolone (glucocorticoid) 0.0008"),
        "summed_effective_kill": 0.0024,
        "shared_failure": "Prednisolone carries 'gc_resistance'; vorinostat carries none. The only group with a "
            "member carrying no shared tag, and it supplies 0.0024/day.",
    },
}

#: THE NARROWING OF MY OWN LEAD, ARRIVING BEFORE IT WAS SCORED. Unfavourable, applied at once.
THE_CD47_CANDIDATE_IS_A_REPAIR_TO_GROUP_2_AND_NOT_A_SIXTH_STEP = {
    "what_M215_implied": "M.215 presented an anti-CD47 agent as a route to E5 that does not run through CD19 or "
        "CD20 -- true of its TARGET. M.216 then found its predicted toxicity refusal does not appear.",
    "WHAT_THIS_AUDIT_SHOWS": "**ITS KILLING STEP IS MACROPHAGE PHAGOCYTOSIS, WHICH IS GROUP 2 -- THE GROUP ALREADY "
        "IN THE PROGRAMME AND THE GROUP E10 ALREADY DEFEATS.** It is not an independent sixth route. It is a "
        "REPAIR to the most fragile group on the row.",
    "the_complementarity_is_real_and_is_not_withdrawn": "E10 `defeats` exactly the tag 'macrophage_checkpoint', "
        "and the two group-2 agents are the only agents carrying it. So CD47 blockade removes the checkpoint that "
        "disables precisely this group's phagocytosis arm -- genuine complementarity, not redundancy, and it is "
        "why M.215's reasoning was not wrong so much as incomplete.",
    "BUT_THE_ARITHMETIC_IS_THE_PROBLEM": "**GROUP 2'S WHOLE KILL IS 0.0285/day.** Restoring it in full does not "
        "reach the ~0.06/day the brief needs to bring the antigen-independent total past growth 0.0903. So unless "
        "the anti-CD47 agent carries DIRECT kill of its own beyond de-repressing the antibody, repairing group 2 "
        "is not sufficient on this row. **THAT IS THE FIGURE TO DERIVE, AND IT IS A DIFFERENT FIGURE FROM THE ONE "
        "M.216 WAS CHASING.**",
    "and_both_group_2_members_then_share_an_effector_pool": "Whatever CD47 blockade restores is performed by "
        "resident macrophages in the sanctuary, whose presence this line has never established. M.215 and M.216 "
        "both flagged that an agent whose kill is performed by a resident cell inherits THAT CELL'S access. The "
        "independence audit sharpens it: group 2 has no member that kills without those macrophages, so the "
        "effector question is not a caveat on one agent, IT IS THE GROUP'S SINGLE POINT OF FAILURE.",
}

#: A second borrowed check, recorded as OWED rather than run, because it needs a paper read in full.
THE_SYNGENEIC_HOST_CHECK_IS_OWED_ON_MY_OWN_PAIRING = (
    "The histiocyte line found that its metabolic-plus-autophagy in vivo evidence is in IMMUNE-DEFICIENT NUDE "
    "MICE, that a SYNGENEIC host resupplies the starved cell through macropinocytosis of stromal vesicles, and "
    "that the syngeneic result reports growth reduced rather than VOLUME reduced -- so they had read the stronger "
    "verb from the weaker model. **A DOG IS SYNGENEIC.** M.185 on this line rests on the same pairing shape "
    "(hydroxychloroquine already given in three of four programmes, with the metabolic agent supplying the stress "
    "that makes autophagy inhibition lethal), and M.184's in vivo readout is LC3B puncta in marrow, blood and "
    "CNS. WHICH HOST THAT WAS MEASURED IN IS NOT RECORDED HERE, and it must be, because the same correction "
    "would apply. Their references: PMID 39898973 (doi 10.1158/1078-0432.CCR-24-2548) and PMID 37339179 "
    "(doi 10.1158/1078-0432.CCR-22-2642), neither read here. RECORDED AS OWED, NOT AS CHECKED."
)


def the_routes_collapse_into_five_and_the_CD47_candidate_is_not_a_sixth() -> bool:
    """Guard. Asserts the five groups are recorded with their shared failure tags, that the largest group is named
    as four front halves of one killing step, and that the CD47 candidate is held as a REPAIR to group 2 with
    group 2's own kill stated as insufficient. A later pass presenting it as an independent route is forbidden."""
    g = THE_FIFTEEN_COLLAPSE_INTO_FIVE
    if len(g) != 5:
        return False
    if "FOUR FRONT HALVES OF ONE KILLING STEP" not in g["1_redirected_T_cell_cytotoxicity"]["WHAT_THIS_MEANS"]:
        return False
    if "ONE TAG TAKES THE ENTIRE GROUP" not in g["3_endogenous_T_cell_recognition_of_presented_antigen"]["shared_failure"]:
        return False
    total = sum(v["summed_effective_kill"] for v in g.values())
    if abs(total - 0.6395) > 2e-3:                      # 0.5700 + 0.0285 + 0.0243 + 0.0143 + 0.0024
        return False
    c = THE_CD47_CANDIDATE_IS_A_REPAIR_TO_GROUP_2_AND_NOT_A_SIXTH_STEP
    if "not an independent sixth route" not in c["WHAT_THIS_AUDIT_SHOWS"]:
        return False
    if "0.0285" not in c["BUT_THE_ARITHMETIC_IS_THE_PROBLEM"]:
        return False
    if "not redundancy" not in c["the_complementarity_is_real_and_is_not_withdrawn"]:
        return False
    if "SINGLE POINT OF FAILURE" not in c["and_both_group_2_members_then_share_an_effector_pool"]:
        return False
    if "COUNTS FORWARD ENTRIES CANNOT SEE THIS" not in THE_RULE:
        return False
    return "RECORDED AS OWED, NOT AS CHECKED" in THE_SYNGENEIC_HOST_CHECK_IS_OWED_ON_MY_OWN_PAIRING
