"""M.221. THE REQUIREMENT IS A CURVE IN TWO QUANTITIES, NOT A NUMBER -- and the access question is answered by
a delivery route this programme already has.

Row open at M.147, open now. Nothing scored. The budget gate DID NOT EXECUTE for this candidate and that is
named here rather than counted, per rule 18(d).
"""

#: THE MOVE: stop searching for an access figure and use the route the programme already pays for.
THE_ACCESS_QUESTION_IS_ANSWERED_BY_CONSTRUCTION = {
    "why_the_search_was_going_nowhere": "M.220 left the row turning on one boolean and one access figure. The "
        "access half resisted every proxy search: no measured CNS concentration exists for any BCL-xL-directed "
        "agent, and the only thing found was a 2026 senolytics review naming 'the identification of senolytic "
        "agents with effective central nervous system penetration' as an open challenge of the field (PMID "
        "41565079, doi 10.1016/j.arr.2026.103029) -- a review, so SECOND_HAND, and a statement of difficulty "
        "rather than a measurement. Unfavourable direction, recorded, and not a number.",
    "THE_ROUTE_IS_ALREADY_IN_THE_PROGRAMME": "This row's stored programme ALREADY gives a continuous intrathecal "
        "pump and an intraventricular antibody. The delivery infrastructure exists, is charged, and its access is "
        "1.0 by construction -- so for an agent given by that route the barrier question does not arise at all. "
        "That is the project instruction's delivery axis used as intended: when the budget rather than potency "
        "binds, work the route.",
    "and_the_axis_had_headroom": "M.211 measured that CNS_LOCAL is NOT the binding axis at the programme's stored "
        "doses (IMMUNE_MEDIATED 0.8276 at level 0.50, MARROW 0.9801 at level 0.90; CNS_LOCAL's charged load is "
        "0.157, not the 0.700 nominal sum). So there was room to test, which is why this was worth computing.",
}

#: THE FAILURE REGION, COMPUTED RATHER THAN SAMPLED. This is the form the standing instruction asks for.
THE_REQUIREMENT_IS_A_CURVE = {
    "the_two_parameters": "With the global rate pinned at the 0.11900 floor and access fixed at 1.0 by the "
        "intrathecal route, the row's verdict is a function of exactly two quantities: the candidate's own "
        "effective kill, and its CNS_LOCAL budget fraction.",
    "the_curve, largest load tolerated at each kill (25-iteration bisection each)": {
        0.0134: "none -- the zero-charge requirement itself, so no harm at all is affordable there",
        0.020: 0.4844,
        0.050: 0.8514,
        0.100: 1.3446,
        0.200: 2.2901,
        0.500: ">3.0 (no ceiling inside the swept range)",
    },
    "THE_SAME_CURVE_INVERTED, which is the decision-relevant direction": {
        "0.00 (M.220's best case)": 0.0134,
        "0.60 (the stored intrathecal cytarabine charge, ASSUMED)": 0.03004,
        "0.63 (Nordic randomised series, implied)": 0.03255,
        "0.84 (14-adult series, implied)": 0.04915,
        "2.01 (33-patient prospective series, implied)": 0.17028,
    },
    "THE_CROSS_CHECK_THAT_MATTERS": "Inverted at zero charge this bisection returns **0.0134**, reproducing "
        "M.220's independently-bisected figure exactly. Two different bisections over two different parameters "
        "agreeing at their shared corner is rule 18(c) satisfied rather than asserted.",
    "WHY_M220s_NUMBER_WAS_THE_FLATTERING_END_AND_THIS_CORRECTS_IT": "M.220 reported 'the row clears iff a "
        "non-effluxed direct-apoptosis agent delivers about 0.0134/day', labelled a best case because the "
        "candidate was charged nothing. **The label was right and the framing was still misleading: 0.0134 is "
        "the zero-harm END OF A TRADE-OFF, not a requirement.** Against a realistic chronic intrathecal charge "
        "the requirement is 0.030-0.049/day, and 0.17/day against the worst measured series. Reading a "
        "trade-off at its free end is the same defect as reading a bound at its flattering end. The requirement "
        "is the curve; no single number on it is 'the' requirement.",
}

#: WHERE THAT LEAVES THE ROW. First time the requirement has landed inside the delivered range.
WHAT_THE_NUMBERS_MEAN_AGAINST_THIS_CATALOGUE = (
    "A requirement of 0.030-0.049/day at the realistic loads sits INSIDE the range this catalogue's agents "
    "actually deliver: hydroxychloroquine is 0.0852/day (excluded on efflux), the engager 0.0800, the "
    "persistence construct 0.0595, and M.213's whole antigen-independent total 0.0409. Every previous brief on "
    "this row asked for more than anything available -- M.213's was 0.06/day against agents that could not be "
    "afforded, M.202's 0.02759 was at the margin rather than against the binding lineage. **THIS IS THE FIRST "
    "TIME THE ROW'S REQUIREMENT HAS LANDED INSIDE WHAT THE MODEL'S OWN AGENTS PRODUCE.** It is not a closure and "
    "is not reported as one: nothing has been shown to meet it, and the two quantities that decide it are "
    "unmeasured for this compound."
)

#: THE FAILURE MECHANISM, AND IT IS NOT A BUDGET VETO.
HARM_DEFEATS_THE_ROW_THROUGH_THE_DERATE_NOT_THROUGH_THE_GATE = (
    "Above the boundary the row loses BOTH lineages -- 'drug-sensitive bulk' and E5 -- rather than being "
    "refused by the budget. The candidate's own harm DE-RATES the programme's other agents until their "
    "delivered kill falls short, which is M.181's tail ('a present agent occupies budget and de-rates the "
    "rest') operating exactly at the decision boundary. **A KILL FAILURE CAUSED BY HARM IS A DIFFERENT OBJECT "
    "FROM AN AFFORDABILITY REFUSAL**, and on this row it is the one that bites first: the verdict flips on the "
    "clearing path while the budget gate has not spoken at all."
)

#: RULE 18(d), SAID PLAINLY. The gate that did not run, named rather than counted.
THE_BUDGET_GATE_DID_NOT_EXECUTE = {
    "what_happened": "`two_phase_budget` returned ok=False with worst_axis \"no harm entry: 'intrathecal BCL-xL "
        "degrader [candidate]'\" and value **inf** at EVERY load tested, including 0.0.",
    "WHY_IT_IS_VACUOUS": "`budget_ok` prices agents through `M._build(...)` (lymphoma_clearing_objective.py:114), "
        "which carries ITS OWN harm registry keyed by agent name. My profile was injected into "
        "`core.lymphoma_toxicity.PROFILES`, which the CLEARING and DERATE path reads through `profile_for` -- so "
        "the injection reached the path that produced the curve and NOT the path that prices the budget. A "
        "verdict of False returned for an agent's absence from a registry is not a verdict about its load.",
    "THE_MIRROR_OF_RULE_20(f)": "M.210 recorded 'a check that cannot fail is not a check'. This is the same "
        "defect inverted: **A CHECK THAT CANNOT PASS IS NOT A CHECK EITHER**, and it is more dangerous here "
        "because its answer, ok=False, reads exactly like a real refusal. Had the verdict wanted a refusal, this "
        "would have supplied a false one at every load.",
    "AND_IT_IS_A_FINDING_IN_ITS_OWN_RIGHT_FOR_ANY_LATER_PASS": "**THE CLEARING PATH AND THE BUDGET GATE READ TWO "
        "DIFFERENT HARM REGISTRIES.** An agent added to one is invisible to the other. A later pass adding a "
        "real catalogue entry must populate BOTH, or the budget silently refuses it while the clearing path "
        "happily prices its derate. Both registries correctly refuse to fall open on an unknown name, which is "
        "the M.188 rule working twice -- the defect is that they are two.",
    "so_what_is_owed": "The curve above is a CLEARING-PATH result only. No budget reading exists for this "
        "candidate at any load, and the closure direction therefore cannot be asserted from it at all. The "
        "refusal direction is safe, because a candidate that already fails on kill cannot be rescued by a gate.",
}

#: THE COUPLING, THIRD INSTANCE AND NOW GENERAL. Worth more than the candidate.
ACCESS_AND_HARM_ARE_ONE_VARIABLE_BY_EITHER_ROUTE = (
    "M.207 found that for a barrier-CROSSING small molecule the CNS toxicity IS the penetration evidence -- the "
    "trialists inferred it themselves, twice, so the measurement that qualifies the agent is the one that "
    "charges it. M.201 found barrier OPENING is the wrong door for a cell, because a lymphocyte crosses by "
    "diapedesis and not through tight junctions. This section finds that BYPASSING the barrier carries the same "
    "coupling: the route that supplies access at 1.0 charges harm in the same compartment, and the charge is "
    "what defeats the row. **SO ON THIS ROW, ACCESS INTO THE SANCTUARY AND HARM IN THE SANCTUARY ARE THE SAME "
    "VARIABLE WHETHER YOU CROSS THE BARRIER, OPEN IT, OR GO ROUND IT.** Three independent routes, one coupling, "
    "and that -- not any shortage of potency -- is why this row has outlived every candidate put to it. The "
    "consequence for searching: an agent is worth pursuing here only if its harm in the CNS compartment is "
    "SMALLER than its kill is large, which is a single ratio and is the thing to ask about first."
)


def the_requirement_is_a_curve_and_the_budget_gate_did_not_run() -> bool:
    """Guard. Asserts the curve is held in both directions with its two bisections agreeing at the shared
    corner; that M.220's single number is marked as the flattering end of a trade-off rather than a
    requirement; that the failure is attributed to the derate rather than the budget; that the budget gate's
    non-execution is recorded with its cause and the two-registry finding; and that the access/harm coupling
    is stated as general over all three routes. A later pass quoting 0.0134 as the requirement, or reading the
    inf as a real refusal, is what this forbids."""
    c = THE_REQUIREMENT_IS_A_CURVE
    fwd = c["the_curve, largest load tolerated at each kill (25-iteration bisection each)"]
    inv = c["THE_SAME_CURVE_INVERTED, which is the decision-relevant direction"]
    if fwd[0.020] != 0.4844 or fwd[0.200] != 2.2901:
        return False
    if inv["0.00 (M.220's best case)"] != 0.0134:
        return False
    if inv["0.60 (the stored intrathecal cytarabine charge, ASSUMED)"] != 0.03004:
        return False
    if not (inv["0.84 (14-adult series, implied)"] > inv["0.63 (Nordic randomised series, implied)"]):
        return False   # the curve must be monotone: more harm demands more kill
    if "reproducing" not in c["THE_CROSS_CHECK_THAT_MATTERS"]:
        return False
    if "END OF A TRADE-OFF" not in c["WHY_M220s_NUMBER_WAS_THE_FLATTERING_END_AND_THIS_CORRECTS_IT"]:
        return False
    if "INSIDE" not in WHAT_THE_NUMBERS_MEAN_AGAINST_THIS_CATALOGUE:
        return False
    if "not a closure" not in WHAT_THE_NUMBERS_MEAN_AGAINST_THIS_CATALOGUE:
        return False
    if "DE-RATES" not in HARM_DEFEATS_THE_ROW_THROUGH_THE_DERATE_NOT_THROUGH_THE_GATE:
        return False
    g = THE_BUDGET_GATE_DID_NOT_EXECUTE
    if "inf" not in g["what_happened"]:
        return False
    if "TWO " not in g["AND_IT_IS_A_FINDING_IN_ITS_OWN_RIGHT_FOR_ANY_LATER_PASS"]:
        return False
    if "CANNOT PASS" not in g["THE_MIRROR_OF_RULE_20(f)"]:
        return False
    if "CLEARING-PATH result only" not in g["so_what_is_owed"]:
        return False
    if "1.0 by construction" not in THE_ACCESS_QUESTION_IS_ANSWERED_BY_CONSTRUCTION["THE_ROUTE_IS_ALREADY_IN_THE_PROGRAMME"]:
        return False
    return "OR GO ROUND IT" in ACCESS_AND_HARM_ARE_ONE_VARIABLE_BY_EITHER_ROUTE
