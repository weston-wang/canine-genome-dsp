"""M.185. PRICING THE TWO ADVERSE INTERACTIONS FROM M.184, READ FROM THE STORE. Three results, one of them a
withdrawal of something M.184 recorded an hour earlier.

NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: RESULT 1 -- A WITHDRAWAL. M.184's second adverse interaction does not bite anywhere on this line.
THE_PREDNISOLONE_ANTAGONISM_IS_WITHDRAWN = {
    "what_M184_recorded": "that chloroquine may antagonise prednisone, whose own kill is reported to REQUIRE "
                          "autophagy, and that 'this row's programme contains prednisolone'.",
    "READ_FROM_THE_STORE_AND_IT_DOES_NOT": (
        "Searched every stored programme in CLEARING_PROGRAMME_WITH_CLOSER for a prednisolone entry: NONE, on "
        "any of the four rows. The claim came from M.164's note that lymphoma_grounded uses `a.access < 1.0` as "
        "a sentinel for the CNS variants of prednisolone and venetoclax -- which says prednisolone is in the "
        "CATALOGUE, not that any programme gives it. A catalogue entry is not a programme entry."),
    "why_it_is_recorded_rather_than_deleted": (
        "It becomes live the moment prednisolone enters any programme, which is plausible because it is standard "
        "in canine lymphoma induction. So it is a CONDITION ON THE POOL, not a dead finding: if prednisolone is "
        "ever added to a programme that also gives an autophagy inhibitor, its kill term must be re-derived "
        "rather than carried."),
    "the_process_point": (
        "M.184 asserted a programme's contents from my own record instead of reading the store, in the same "
        "section that praised rule 18(a) for making a favourable finding read its source. The defect is rule "
        "20(e): the INPUTS to a conclusion must be read at their source in this pass, and a programme's "
        "membership is an input."),
}

#: RESULT 2 -- THE STRUCTURAL POINT, AND IT IS THE STRONGEST FRAMING THIS CANDIDATE HAS.
THIS_ROW_ALREADY_GIVES_THE_OTHER_HALF_OF_THE_PAIR = {
    "read_from_the_store": "Three of the four stored programmes already give 'hydroxychloroquine (autophagy)' "
                           "at dose 1.0 -- B systemic, T systemic and T CNS. The B CNS dict is the one that "
                           "does not hold it, and M.153 established the closer is ADDED to that row when it is "
                           "scored (which is how 0.13 -> 0.11933 happened).",
    "THE_CONSEQUENCE": (
        "SO THE SCORED B CNS PROGRAMME ALREADY CONTAINS THE AUTOPHAGY INHIBITOR. Adding asparaginase does not "
        "introduce a new inhibitor and does not pay for one: it supplies THE METABOLIC STRESS THAT MAKES "
        "AUTOPHAGY INHIBITION LETHAL. Takahashi's measured synergy is between exactly those two halves, and "
        "this row has been giving one of them alone -- which is the arm their figure 3c shows 'remained viable "
        "and continued to slowly proliferate'."),
    "why_this_is_worth_more_than_a_kill_figure": (
        "It reframes the candidate from 'a new agent needing its own budget' to 'the missing half of a pair'. "
        "Under M.181's structural result -- the row is out of budget on every axis a lymphoma agent normally "
        "loads -- a candidate that completes a pair already half-paid-for is the only shape that can fit."),
    "WHAT_IT_DOES_NOT_ESTABLISH": (
        "Nothing about magnitude. Takahashi's combination index is in human B-precursor ALL cell lines, and no "
        "canine kill rate for the pair is derived. This is a statement about STRUCTURE, not about size."),
}

#: RESULT 3 -- THE AXIS THAT DOES NOT EXIST, WHICH IS M.182 ITEM (3) ANSWERED AND IT ANSWERS AGAINST THE DRUG.
THE_PANCREATIC_AXIS_IS_ABSENT = {
    "the_enum_has_sixteen_members": ["MARROW", "GI", "HEPATIC", "CARDIAC", "RENAL", "PULMONARY", "BLADDER",
                                     "PERIPHERAL_NERVE", "CNS_LOCAL", "STEROID_CLASS", "IMMUNE_MEDIATED",
                                     "OCULAR", "SKIN", "ENDOCRINE", "PROCEDURAL", "NONE"],
    "THERE_IS_NO_PANCREATIC_AXIS": (
        "Asparaginase's single most characteristic dose-limiting toxicity is PANCREATITIS, and there is no "
        "column to carry it. HEPATIC exists; IMMUNE_MEDIATED exists; pancreas does not."),
    "THIS_IS_THE_M119_DEFECT_AND_THE_FILE_ALREADY_NAMES_IT": (
        "core/lymphoma_toxicity.py's own comment on ENDOCRINE, added at M.119 for exactly this reason: 'the "
        "organ census found a MEASURED canine harm with no column to carry it ... AN AGENT THE PROGRAMME GIVES "
        "WITH NO AXIS FOR ITS NAMED INJURY IS CHARGED NOTHING, AND NOTHING IN THE MODEL EVER ASKS.' So the "
        "precedent and the repair are both on the record."),
    "THE_DIRECTION_IS_UNFAVOURABLE_TO_THE_CANDIDATE_WHICH_IS_WHY_IT_MATTERS": (
        "Scoring asparaginase today would charge its pancreatitis ZERO and its verdict would be flattered by "
        "exactly the drug's worst harm. That is the failure the standing rule forbids -- an agent excluded or "
        "admitted by a missing column rather than by a computation. NOTHING MAY BE SCORED ON THIS CANDIDATE "
        "UNTIL A PANCREATIC AXIS EXISTS WITH A DERIVED BUDGET FRACTION, and the comment notes a new enum member "
        "is INERT until something loads it, so adding it cannot disturb any existing row."),
    "what_the_immune_half_then_becomes": (
        "Per the standing rule that harm is charged to the organ injured, asparaginase's PRIMARY load belongs "
        "on the pancreatic axis and its immune suppression is a SECONDARY fraction. M.181 measured this row's "
        "phase-2 IMMUNE_MEDIATED at 0.956, leaving 0.044 of headroom, so whether the row survives turns on the "
        "SECONDARY fraction rather than the primary one. That is a derivation owed, not a gap."),
}

WHAT_REMAINS_BEFORE_THIS_CANDIDATE_CAN_BE_SCORED = (
    "(1) A PANCREATIC axis with a derived budget fraction, from the measured canine and human pancreatitis "
    "rates. (2) Asparaginase's secondary IMMUNE_MEDIATED fraction, against 0.044 of headroom. (3) An "
    "outcome-calibrated canine kill rate for the PAIR, not for the enzyme alone -- and per rule 21(c) the "
    "combination index is an OUTCOME and already embeds both agents, so it may not be multiplied by a separate "
    "per-agent rate. (4) The canine lymphoma TP53 mutation rate, for the stratum M.184 identified."
)


def the_withdrawal_and_the_missing_axis_both_stand() -> bool:
    """Guard: the prednisolone withdrawal must stay recorded as a CONDITION rather than deleted, and the
    missing pancreatic axis must stay marked as blocking any score -- because its direction flatters the
    candidate, and a favourable omission is the one a later pass is tempted to leave alone."""
    w = THE_PREDNISOLONE_ANTAGONISM_IS_WITHDRAWN
    if "NONE, on" not in w["READ_FROM_THE_STORE_AND_IT_DOES_NOT"]:
        return False
    if "CONDITION ON THE POOL" not in w["why_it_is_recorded_rather_than_deleted"]:
        return False
    p = THE_PANCREATIC_AXIS_IS_ABSENT
    if "PANCREATIC" in p["the_enum_has_sixteen_members"]:
        return False  # if someone adds the axis, this guard must be revisited rather than silently passing
    if "NOTHING MAY BE SCORED" not in p["THE_DIRECTION_IS_UNFAVOURABLE_TO_THE_CANDIDATE_WHICH_IS_WHY_IT_MATTERS"]:
        return False
    # The structural result may not be stated as a magnitude.
    return "not about size" in THIS_ROW_ALREADY_GIVES_THE_OTHER_HALF_OF_THE_PAIR["WHAT_IT_DOES_NOT_ESTABLISH"]
