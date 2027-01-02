"""M.181. A SECOND CLOSER FOR THE B CNS ROW, SOUGHT WHERE ITS VALUE CANNOT DEPEND ON THE UNPUBLISHED CURVE.

M.180 reduced the row to one exponent and showed it unsourceable across six routes. The project instruction
says a second closer failing for an UNRELATED reason is worth more than a better figure for the first, so the
filter is not "a stronger agent" but "an agent whose kill carries no exponent at all". Only four
(compartment, agent) entries on this line are IC50-derived (M.161), so every other agent in the pool is
shape-free by construction -- which makes this a decidable enumeration rather than a search.
"""

#: The B CNS pool is 30 agents and the programme gives 4. Filtered to: shape-free, marker-free
#: (vulnerable_to empty), NOT division-gated, access > 0 in the CNS, and not already given.
THE_SHAPE_FREE_CANDIDATES = {
    "total body irradiation + transplant": {"kill": 0.1451, "status": "REFUSED at M.157 on CNS_LOCAL"},
    "craniospinal radiotherapy": {"kill": 0.0951, "status": "REFUSED at M.157 on CNS_LOCAL at every dose"},
    "half-body irradiation (low-dose-rate)": {"kill": 0.0522, "status": "radiation, same CNS_LOCAL axis"},
    "zanubrutinib (BTK inhibitor, human-licensed)": {
        "kill": 0.0870, "access": 0.43, "effective": 0.0374,
        "status": "TESTED HERE FOR THE FIRST TIME AND REFUTED, on two independent grounds"},
    "vorinostat (HDAC inhibitor)": {"kill": 0.0260, "access": 0.06,
                                    "status": "class CLOSED for this row and compartment at M.156"},
}

#: Zanubrutinib was the only untested one, and it was the right thing to test: an ORAL SYSTEMIC agent, so
#: its harm does not land on the CNS_LOCAL axis M.157 showed to be 97% spent, and its CNS access is 0.43
#: rather than the 0.05 small-molecule throttle.
THE_ZANUBRUTINIB_TEST = {
    "requirement_by_dose": {0.00: 0.18128, 0.25: 0.19545, 0.50: 0.18655, 0.75: 0.17908, 1.00: 0.16876},
    "budget_by_dose": {0.00: (True, "MARROW", 0.990), 0.25: (False, "MARROW", 1.067),
                       0.50: (False, "MARROW", 1.154), 0.75: (False, "MARROW", 1.240),
                       1.00: (False, "MARROW", 1.327)},
    "floor": 0.119,
    "refuted_on_kill": (
        "At no dose does it approach the floor -- the best is 0.16876 against 0.11900, and AT LOW DOSE IT "
        "MAKES THE ROW WORSE (0.19545 against a control of 0.18128). That is the M.152/M.153 tail: a "
        "present agent occupies organ budget and de-rates everything else whether or not it contributes."),
    "refuted_on_budget_independently": (
        "MARROW is ALREADY 0.990 before the addition -- A NEAR-MISS, NOT SLACK, which is the M.119/M.151 "
        "lesson. The row holds 0.010 of marrow headroom and zanubrutinib costs ~0.087 per 0.25 of dose, so "
        "it is refused at every dose tested."),
    "the_control_reproduced_first": "0.18128 at dose 0, identical to M.163's figure for the stored "
                                    "programme without the M.147 schedule and window settings. Reproducing "
                                    "the stored point before believing a new one is the M.167 lesson.",
}

#: THE STRUCTURAL RESULT, which is worth more than the candidate and EXTENDS M.157.
WHERE_A_CLOSER_IS_EVEN_PERMITTED_TO_LAND = {
    "at_the_conservative_quantile": {"phase_1_MARROW": 0.990, "phase_2_IMMUNE_MEDIATED": 0.956,
                                     "CNS_LOCAL": "97% spent, M.157"},
    "at_the_central_estimate": {"MARROW": 0.571, "IMMUNE_MEDIATED": 0.346, "GI": 0.171, "CNS_LOCAL": 0.157},
    "the_statement": (
        "M.157 established this row cannot buy CNS-LOCAL kill at any potency. THIS EXTENDS IT: at the "
        "conservative reading MARROW is 99.0% spent and IMMUNE_MEDIATED 95.6% spent as well. SO THE ROW IS "
        "NOT SHORT OF CANDIDATE AGENTS, IT IS OUT OF TOXICITY BUDGET ON EVERY AXIS A LYMPHOMA AGENT "
        "NORMALLY LOADS. Any second closer must be non-myelosuppressive AND non-immune-mediated AND "
        "non-CNS-local -- which is a far more specific brief than 'find a stronger drug', and it is why "
        "hydroxychloroquine (GI and immune-mediated) was the only addition that ever helped this row."),
    "the_gap_is_the_quantile_and_that_is_already_settled_against_us": (
        "Central loads sit far below the quantiled ones (MARROW 0.571 against 0.990), so nearly half the "
        "charge is uncertainty rather than expected harm -- which looks like a lever. IT IS NOT, AND THIS "
        "IS NOT RE-RAISED AS OPEN: M.148 read the row at each agent's OWN posterior instead of the flat "
        "quantile and found the carrier UNDERCHARGED 3.333x, so THE CORNER WIDENS. The evidential "
        "direction is the unfavourable one, which is what makes the verdict about the programme rather "
        "than about the reading."),
    "what_to_search_next": "an agent whose dose-limiting harm is GI, hepatic, renal or cardiac -- axes this "
                           "programme barely touches -- and which is marker-free, not division-gated, "
                           "shape-free and reaches the CNS. Outside the 30-agent pool, which is exhausted.",
}


def the_shape_free_enumeration_is_complete_and_every_candidate_has_a_reason() -> bool:
    """Guard: rule 9 -- a closure or exhaustion claim needs its candidate universe enumerated and each
    member dispositioned. Every entry must carry a status, and the one tested here must stay refuted."""
    for name, rec in THE_SHAPE_FREE_CANDIDATES.items():
        if not rec.get("status"):
            return False
    z = THE_ZANUBRUTINIB_TEST
    if min(z["requirement_by_dose"].values()) <= z["floor"]:
        return False                      # if an edit ever makes it reach the floor, re-score this section
    if z["requirement_by_dose"][0.25] <= z["requirement_by_dose"][0.00]:
        return False                      # the adverse low-dose tail must stay visible
    return all(not ok for ok, _, _ in list(z["budget_by_dose"].values())[1:])


def the_row_is_out_of_budget_rather_than_short_of_agents() -> bool:
    """Guard on the structural claim, asserting WHY rather than the numbers: every principal axis must
    still be at or above 0.95 at the conservative reading, and the posterior escape must stay closed."""
    q = WHERE_A_CLOSER_IS_EVEN_PERMITTED_TO_LAND["at_the_conservative_quantile"]
    if q["phase_1_MARROW"] < 0.95 or q["phase_2_IMMUNE_MEDIATED"] < 0.95:
        return False
    return "WIDENS" in WHERE_A_CLOSER_IS_EVEN_PERMITTED_TO_LAND[
        "the_gap_is_the_quantile_and_that_is_already_settled_against_us"]
