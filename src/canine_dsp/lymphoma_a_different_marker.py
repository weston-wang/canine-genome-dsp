"""M.215. A HYPOTHESIS OF MINE REFUTED BEFORE IT WAS REPORTED, AND THE CANDIDATE IT POINTED AT.

Row open at M.147, open now. The candidate is UNSCORED and its likely refusal is named with it.
"""

#: REFUTED. Said rather than assumed, and it took one run.
E10_IS_NOT_AN_UNCOVERED_ESCAPE = {
    "the_hypothesis": "E10 macrophage checkpoint (CD47/SIRPa) appears in the escape ledger and no agent in the "
        "catalogue is NAMED as a CD47 blocker, so it looked like a rule-9 candidate-universe gap -- an escape "
        "with no closer, which would have been the strongest kind of finding.",
    "REFUTED": "**25 of the 30 pool agents both cover and reach E10, and THREE ARE IN THE STORED PROGRAMME** (the "
        "cytarabine pump, the thiotepa consolidation and the tandem CAR-T). E10 `defeats` only the tag "
        "'macrophage_checkpoint', which exactly one agent is vulnerable_to -- the anti-CD20 antibody's "
        "phagocytosis arm, as its own note says. An escape that disables one arm of one agent is not an "
        "uncovered escape.",
    "the_lesson_is_the_cheap_one": "An escape with no agent NAMED for it is not an escape with no closer. "
        "Coverage here is derived from mechanism position, not from a matching name, so a name search finds "
        "gaps that the model does not have. Checking cost one run; reporting it would have cost a withdrawal.",
}

#: WHAT THE CHECK POINTED AT INSTEAD, AND IT IS THE FIRST CANDIDATE TO SATISFY THE WHOLE NARROWED BRIEF.
AN_ANTI_CD47_AGENT_WOULD_REACH_E5_WITHOUT_CD19_OR_CD20 = {
    "why_it_fits_BY_CONSTRUCTION": (
        "E5 excludes agents two ways and an antibody of this kind fails neither. (1) DIVISION-GATING: "
        "phagocytosis does not require the target to divide, so not division-gated. (2) EFFLUX: **P-gp pumps "
        "small molecules; an antibody is not a transporter substrate at all**, so the field that excluded "
        "hydroxychloroquine (M.214) cannot apply. Its axis would be IMMUNE_EFFECTOR, which is "
        "POSITION_INDEPENDENT, so `covers` passes. E5 carries no `defeats` tag to catch it."),
    "AND_IT_ANSWERS_M213_RATHER_THAN_WORKING_AROUND_IT": "M.213's finding is that every route to E5 runs through "
        "CD19 or CD20, which matters because E7 (antigen-low CD19/CD20) is a separate escape on the same row. "
        "**CD47 IS A DIFFERENT MARKER AND E7 DOES NOT REMOVE IT** -- E7's `removes_antigen` is empty and it "
        "defeats only the 'antigen_density' tag, so an agent targeting CD47 survives it. This is marker-directed "
        "at a marker the row's antigen escape does not touch, which is the shape the record has been asking for "
        "since M.190 ('a target the normal lineage does not carry') from the other direction.",
    "the_biology_points_the_same_way": "CD47 is UPREGULATED on leukaemic stem cells, which is E5's population "
        "rather than an adjacent one, and this line's own E10 evidence already records that the **canine** "
        "CD47/SIRPa axis is 'conserved and functional' (PMID 27856424). So the species transfer has a canine "
        "anchor before any search begins.",
    "IT_IS_UNSCORED_AND_NOT_A_CLOSURE": "No catalogue entry, no potency, no access figure, no toxicity profile, "
        "no clearing run. Nothing here may be read as the row moving.",
}

#: THE REFUSAL TO TEST FIRST, NAMED BEFORE THE SEARCH SO THE SEARCH CANNOT BE STEERED BY HOPE.
THE_LIKELY_KILLER_IS_ON_TARGET_ANAEMIA_AND_IT_LANDS_ON_THE_BINDING_AXIS = {
    "the_mechanism": "Red cells express CD47 as their own do-not-eat signal, so an anti-CD47 agent clears them "
        "too. Anaemia is the documented dose-limiting toxicity of this class in humans.",
    "WHY_IT_IS_THE_WORST_POSSIBLE_AXIS_HERE": "Harm is charged to the organ injured, so anaemia lands on MARROW "
        "-- and MARROW is this row's BINDING axis, measured at 0.9801 at the conservative quantile (M.211). "
        "There is essentially no room. THIS IS THE FIRST THING TO COMPUTE AND IT MAY REFUSE THE AGENT OUTRIGHT.",
    "AND_IT_CANNOT_BE_ENGINEERED_AWAY_AT_THAT_TARGET": "The instruction requires saying so where a toxicity IS "
        "the agent's mechanism rather than an off-target effect. Clearing CD47-bearing cells is the mechanism, "
        "and red cells bear CD47. Priming-dose schedules mitigate the DEPTH of the anaemia, not its existence, "
        "so any charge derived must come from a schedule actually given rather than from the mechanism's best "
        "case. M.203's lesson: a dose fraction credited linearly where the response saturates is the flattering "
        "error.",
    "the_second_thing_to_check": "Whether the phagocytosis arm needs a macrophage population in the CNS "
        "sanctuary at all. The compartment's effector availability is a separate question from the antibody's "
        "access, and M.198/M.201 established on this line that an infused product and an endogenous effector "
        "reach that compartment by DIFFERENT STEPS. An agent whose kill is performed by a resident cell inherits "
        "that cell's access, not its own.",
}

THE_BRIEF_IT_IS_BEING_TESTED_AGAINST = (
    "From M.213 and M.214, unchanged: covers AND reaches E5; not division-gated; NOT a P-gp substrate, and that "
    "bar may not be met by co-administering an inhibitor (refuted in 20 dogs under randomisation); effective "
    "kill above about 0.06/day to bring the antigen-independent total past growth 0.0903; on an affordable axis; "
    "persisting past day 115. An anti-CD47 agent meets the first three by construction. THE OPEN ONES ARE THE "
    "RATE, THE AXIS AND THE WINDOW, and the axis is the one expected to refuse it."
)


def the_E10_gap_was_refuted_and_the_CD47_candidate_is_unscored_with_its_likely_refusal_named() -> bool:
    """Guard. Asserts the refuted hypothesis stays recorded as refuted with its count, that the candidate is held
    as UNSCORED rather than as progress, and that the on-target anaemia is named as landing on the binding axis
    and as unengineerable. A later pass presenting this agent as a closure without a MARROW computation is what
    this forbids."""
    r = E10_IS_NOT_AN_UNCOVERED_ESCAPE
    if "25 of the 30" not in r["REFUTED"] or "THREE ARE IN THE STORED PROGRAMME" not in r["REFUTED"]:
        return False
    if "not an escape with no closer" not in r["the_lesson_is_the_cheap_one"]:
        return False
    c = AN_ANTI_CD47_AGENT_WOULD_REACH_E5_WITHOUT_CD19_OR_CD20
    if "not a transporter substrate at all" not in c["why_it_fits_BY_CONSTRUCTION"]:
        return False
    if "E7 DOES NOT REMOVE IT" not in c["AND_IT_ANSWERS_M213_RATHER_THAN_WORKING_AROUND_IT"]:
        return False
    if "may be read as the row moving" not in c["IT_IS_UNSCORED_AND_NOT_A_CLOSURE"]:
        return False
    t = THE_LIKELY_KILLER_IS_ON_TARGET_ANAEMIA_AND_IT_LANDS_ON_THE_BINDING_AXIS
    if "0.9801" not in t["WHY_IT_IS_THE_WORST_POSSIBLE_AXIS_HERE"]:
        return False
    if "is the mechanism" not in t["AND_IT_CANNOT_BE_ENGINEERED_AWAY_AT_THAT_TARGET"]:
        return False
    return "expected to refuse it" in THE_BRIEF_IT_IS_BEING_TESTED_AGAINST
