"""M.136 -- the six agents gated with no reason recorded. Five contradicted, one correct and now reasoned.

M.134's structural audit found that `division_gated` defaults to True in `core/regimen.Agent`, and that although 26
of 27 catalogue constructions pass the flag explicitly, NONE of the six gated agents recorded a reason for it. Rule
13 allows a class to be excluded only for a stated scientific reason, so six agents were excluded with none. Done a
class at a time, as the same defect was done for the vaccines in M.129.

THE PROXY (rule 14). "Does this drug kill a non-dividing malignant lymphocyte" has no direct assay. Its operational
form does: the CIRCULATING CHRONIC LYMPHOCYTIC LEUKAEMIA CELL, which is the canonical non-dividing malignant B cell
-- overwhelmingly in G0, and the reason CLL resists cycle-dependent cytotoxics in the first place. Freshly isolated
CLL lymphocytes are a resting population by construction, so activity in them is activity against a resting cell.

ROMIDEPSIN -- CONTRADICTED, MEASURED. PMID 12649137 (Aron, Blood 2003, Ohio State; DOI 10.1182/blood-2002-12-3794).
Depsipeptide kills cultured CLL cells with an LC50 of 0.038 uM, at the same concentrations that produce histone H3
and H4 acetylation and HDAC enzyme inhibition. The death pathway is named and it is the decisive part: caspase-8
via the TNF-receptor (EXTRINSIC) pathway with c-FLIP down-regulation, and explicitly NO change in Bcl-2, Bax, Mcl-1
or XIAP. A DEATH-RECEPTOR PATHWAY IS NOT S-PHASE DEPENDENT. The authors note the drug entered CLL trials "on the
basis of earlier observations demonstrating selective in vitro activity in CLL".

BORTEZOMIB -- CONTRADICTED, MEASURED, AND IN THE LARGEST SERIES. PMID 14555532 (Pahler, Clin Cancer Res 2003, MD
Anderson). Isolated CLL lymphocytes from MORE THAN 100 PATIENTS: bortezomib "stimulated apoptosis more rapidly than
positive controls (glucocorticoid and fludarabine)", with release of SMAC, AIF and cytochrome c from mitochondria
and no effect on IAP-family inhibitors. THE UNFAVOURABLE HALF OF THE SAME PAPER, stated rather than dropped: in
vivo apoptosis was only "marginally elevated" in 2 of 5 fludarabine-refractory patients. That bounds the POTENCY,
which is unchanged here; it does not restore the GATE, which is a question of whether the agent can act on a
resting cell at all.

VORINOSTAT, BELINOSTAT, PANOBINOSTAT -- TRANSFERRED, MECHANISM ONLY (rule 15). Same target (class I/II HDAC), same
consequence (histone acetylation), and romidepsin's measured death route is a death-receptor pathway that does not
depend on replication. THE TRANSFER IS OF CYCLE-INDEPENDENCE AND NOTHING ELSE: no potency, no exposure and no
efflux status is moved between these compounds, and every potency in the catalogue is untouched.

ORAL CONTINUOUS CYTARABINE -- THE GATE IS CORRECT AND NOW CARRIES ITS REASON. Cytarabine is an S-phase-specific
antimetabolite: it is phosphorylated to ara-CTP and incorporated into DNA DURING REPLICATION, so a cell that is not
replicating its DNA does not incorporate it. That is a mechanism, not an absence of data, and it is the one of the
six that should have been gated all along. One of six correct is the point worth keeping: a default that is right
sometimes is still a default.

WHAT THE CORRECTION ACTUALLY OPENS, AND WHY THE DECIDING LINEAGE STAYS SHUT. Exactly two escapes carry
requires_division=False: the non-dividing drug-tolerant persister, and E5, the quiescent efflux-high progenitor.
After the correction, four of the five reach the PERSISTER, three of them at potencies well above the 0.0903/day
growth bar (belinostat 0.470, romidepsin 0.230, panobinostat 0.115). But only ONE reaches E5 -- vorinostat, because
it is the only one of the five that is not an efflux substrate -- AND ITS POTENCY IS 0.026/DAY, well below growth.
So E5 remains unreachable by this class for a MEASURED reason, efflux, rather than an assumed one. That is the same
net effect as M.120: the unreachability claim is now structural rather than a modelling choice, which is a strictly
stronger basis even though no verdict moved.

WHAT IS NOT CLAIMED. Adding the five to the stored programmes AT FULL DOSE WITHOUT RE-SOLVING makes three of four
rows worse (T CNS requirement 0.17 -> 0.22, share 0.694 -> 0.276; B systemic day 123.2 -> 139.8) and breaches the
budget on all four. THAT IS THE M.88 DEFECT AND NOT A RESULT ABOUT THE AGENTS: greedy addition at full dose is
order-dependent and cannot reduce an agent already placed, so it spends organ budget on the newcomer and shortens
the best schedule through the newcomer's own window. The proper test pins the clock agent and lets the LP re-solve
around it. NOT RUN HERE, and the gain against the persister is therefore UNSCORED rather than zero.
"""

from __future__ import annotations

PROXY = ("the circulating chronic lymphocytic leukaemia cell -- the canonical non-dividing malignant B cell, "
         "overwhelmingly in G0, which is why CLL resists cycle-dependent cytotoxics in the first place")

VERDICTS = {
    "romidepsin (HDAC inhibitor, human-licensed for PTCL)": (
        "CONTRADICTED, MEASURED", "PMID 12649137", "LC50 0.038 uM in cultured CLL cells; caspase-8 / TNF-receptor "
        "with c-FLIP down-regulation and NO change in Bcl-2/Bax/Mcl-1/XIAP -- a death-receptor pathway, not "
        "S-phase dependent"),
    "bortezomib (proteasome inhibitor)": (
        "CONTRADICTED, MEASURED", "PMID 14555532", "isolated CLL lymphocytes from >100 patients; apoptosis more "
        "RAPID than glucocorticoid or fludarabine, via SMAC/AIF/cytochrome c. Unfavourable half kept: in vivo only "
        "marginally elevated in 2 of 5 refractory patients, which bounds the POTENCY and not the gate"),
    "vorinostat (HDAC inhibitor)": (
        "TRANSFERRED, MECHANISM ONLY", "PMID 12649137 via the class", "same target and same acetylation "
        "consequence; cycle-independence transfers, nothing else does"),
    "belinostat (HDAC inhibitor, human-licensed for PTCL)": (
        "TRANSFERRED, MECHANISM ONLY", "PMID 12649137 via the class", "as vorinostat"),
    "panobinostat (HDAC inhibitor)": (
        "TRANSFERRED, MECHANISM ONLY", "PMID 12649137 via the class", "as vorinostat"),
    "cytarabine ocfosfate, oral continuous": (
        "GATE CORRECT, REASON NOW RECORDED", "mechanism", "an S-phase-specific antimetabolite: phosphorylated to "
        "ara-CTP and incorporated into DNA DURING REPLICATION, so a cell not replicating its DNA does not "
        "incorporate it"),
}

STILL_GATED = ("cytarabine ocfosfate, oral continuous",)

#: After the correction: which of the two requires_division=False escapes each agent now reaches. Computed.
WHAT_IT_OPENS = {
    "belinostat (HDAC inhibitor, human-licensed for PTCL)": ("persister",),
    "romidepsin (HDAC inhibitor, human-licensed for PTCL)": ("persister",),
    "panobinostat (HDAC inhibitor)": ("persister",),
    "vorinostat (HDAC inhibitor)": ("persister", "E5"),
    "bortezomib (proteasome inhibitor)": (),
}
GROWTH_PER_DAY = 0.0903
POTENCIES = {"belinostat (HDAC inhibitor, human-licensed for PTCL)": 0.470,
             "romidepsin (HDAC inhibitor, human-licensed for PTCL)": 0.230,
             "panobinostat (HDAC inhibitor)": 0.115,
             "vorinostat (HDAC inhibitor)": 0.026,
             "bortezomib (proteasome inhibitor)": 0.048}

WHY_E5_STAYS_SHUT = (
    "Only vorinostat reaches E5, because it is the only one of the five that is not an efflux substrate, and its "
    "potency is 0.026/day against a growth bar of 0.0903. So E5 remains unreachable by this class for a MEASURED "
    "reason -- efflux -- rather than an assumed one. Same net effect as M.120: the unreachability claim becomes "
    "structural rather than a modelling choice, which is a strictly stronger basis even though no verdict moved."
)

NOT_CLAIMED = (
    "Adding the five at FULL DOSE WITHOUT RE-SOLVING makes three of four rows worse (T CNS 0.17 -> 0.22, share "
    "0.694 -> 0.276; B systemic day 123.2 -> 139.8) and breaches the budget on all four. THAT IS THE M.88 DEFECT, "
    "not a result about the agents: greedy addition at full dose cannot reduce an agent already placed, so it "
    "spends organ budget on the newcomer and shortens the best schedule through the newcomer's own window. The "
    "proper test pins the clock agent and lets the LP re-solve. NOT RUN HERE, so the gain against the persister "
    "is UNSCORED rather than zero."
)


def five_are_open_and_one_stays_gated_for_a_mechanism() -> bool:
    return (len(VERDICTS) == 6 and len(STILL_GATED) == 1
            and VERDICTS[STILL_GATED[0]][0].startswith("GATE CORRECT")
            and "DURING REPLICATION" in VERDICTS[STILL_GATED[0]][2])


def the_deciding_lineage_stays_shut_for_a_measured_reason() -> bool:
    """Only one agent reaches E5 and its potency is below growth -- so no verdict can have moved there."""
    reach_e5 = [n for n, v in WHAT_IT_OPENS.items() if "E5" in v]
    return len(reach_e5) == 1 and POTENCIES[reach_e5[0]] < GROWTH_PER_DAY


def the_naive_addition_result_is_labelled_as_a_search_artefact() -> bool:
    return "M.88 DEFECT" in NOT_CLAIMED and "UNSCORED rather than zero" in NOT_CLAIMED


# ===================================================================================================
# SCOPE CORRECTION, found by the guard written for this very section -- which is what a guard is for.
# ===================================================================================================

THE_SCOPE_WAS_WIDER_THAN_M134_COUNTED = (
    "M.134 COUNTED SIX gated agents because it read the UNIVERSE MODULES ONLY. The pool actually served to the "
    "solver carries THIRTEEN, the other seven coming from core/lymphoma_grounded. The guard written for this "
    "section failed on that, which is the guard doing its job. So the six above are a CLASS, not the population, "
    "and this section has not cleared the pool."
)

#: Every agent still gated in the served pool, after M.136. Pinned so the widened scope cannot be lost.
STILL_GATED_IN_THE_WHOLE_POOL = (
    "doxorubicin", "vincristine", "cyclophosphamide", "rabacfosadine", "craniospinal radiotherapy",
    "P-gp / TGF-beta-inhibitor chemosensitiser", "total body irradiation + transplant",
    "verdinexor (XPO1 inhibitor)", "half-body irradiation (low-dose-rate)", "cytarabine CRI (q14d)",
    "cytarabine CRI (q7d)",
    "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]",
    "cytarabine ocfosfate, oral continuous",
)

#: Triaged by mechanism, NOT yet searched. The second group is the one that needs the proxy search next,
#: because a gate that is wrong there is wrong on agents that carry closures.
TRIAGE_OF_THE_REMAINING_TWELVE = {
    "mechanistically gated, almost certainly right": (
        "doxorubicin, vincristine, cyclophosphamide, rabacfosadine, cytarabine CRI q7d and q14d -- "
        "cycle-dependent cytotoxics (topoisomerase II, microtubule, alkylator, nucleoside analogues), where "
        "killing a cell that is not cycling is not what the mechanism does"),
    "QUESTIONABLE AND LOAD-BEARING, needs the proxy search": (
        "craniospinal radiotherapy, total body irradiation + transplant, half-body irradiation (low-dose-rate), "
        "high-dose thiotepa consolidation -- IONISING RADIATION BREAKS DNA IN A RESTING CELL TOO; what differs "
        "with cycle phase is repair and the timing of death, not whether the lesion is made. If those gates are "
        "wrong they are wrong on the agents that carry this line's consolidations, which is where it matters most. "
        "NOT SEARCHED, NOT CHANGED."),
    "unclear, needs its own look": (
        "verdinexor (XPO1 inhibitor) and the P-gp / TGF-beta chemosensitiser -- nuclear export inhibition is not "
        "obviously replication-dependent, and the chemosensitiser has potency 0.0 so its gate decides nothing"),
}

REMAINING_WORK = (
    "The radiation group is next and is the one that could change an answer, because those four agents carry the "
    "consolidations. Until it is searched, their gates stand as they are and are NOT claimed as reasoned."
)


def the_scope_correction_is_recorded_rather_than_papered_over() -> bool:
    return (len(STILL_GATED_IN_THE_WHOLE_POOL) == 13
            and "IONISING RADIATION BREAKS DNA IN A RESTING CELL TOO"
            in TRIAGE_OF_THE_REMAINING_TWELVE["QUESTIONABLE AND LOAD-BEARING, needs the proxy search"]
            and "NOT claimed as reasoned" in REMAINING_WORK)
