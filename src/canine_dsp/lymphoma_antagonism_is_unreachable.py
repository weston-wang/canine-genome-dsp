"""M.234. THE ADDITIVITY SWEEP CANNOT GO BELOW ITS STRONGEST AGENT, SO IT CANNOT EXPRESS ANTAGONISM AT ALL --
and the programme's whole kill against the binding lineage turns out to sit on ONE axis.

Prompted by the histiocyte line (2027-01-02): "if your kill terms are summed, you are assuming independence
across every pair, and nobody has checked the pairs on any line", with the observation that it matters more here
because this line's killing is distributed across four comparable agents. Checked rather than accepted, because
this line DOES carry an additivity parameter and their line does not -- so the question was which way it points.

ROW STATE: B CNS open at M.147, open now. Nothing scored.
"""
import numpy as np

from canine_dsp import lymphoma_structure as _ST

# ---------------------------------------------------------------------------------------------------------
# 1. THE BOUND, AND IT IS A PROOF RATHER THAN A SWEEP
# ---------------------------------------------------------------------------------------------------------
THE_COMBINATION_FAMILY_HAS_A_FLOOR = {
    "the_function": "lymphoma_structure._combine(k, q) = (sum_i k_i**q) ** (1/q), with q == inf returning "
                    "k.max(). Swept over ADDITIVITY_SWEEP = (1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0, inf).",
    "the_algebra": (
        "This is the power mean (an L^q norm of the kill vector). For q >= 1 it decreases monotonically in q, "
        "from the full sum at q = 1 to max(k) as q -> inf. SO max(k) IS THE INFIMUM OF THE WHOLE FAMILY. For "
        "q < 1 it goes the other way and exceeds the sum, i.e. super-additive. THERE IS NO q, INSIDE THE SWEEP "
        "OR OUTSIDE IT, FOR WHICH THE COMBINATION FALLS BELOW ITS STRONGEST SINGLE MEMBER."),
    "measured_on_a_worked_vector": {
        "kills": (0.10, 0.08, 0.05, 0.02), "max": 0.10, "sum": 0.25,
        "q=0.25": 14.2555, "q=0.5": 0.92949, "q=1.0": 0.25, "q=1.5": 0.16702,
        "q=3.0": 0.11805, "q=10.0": 0.10103, "q=50.0": 0.10, "q=inf": 0.10,
    },
    "WHAT_THIS_MAKES_FALSE_AND_IT_IS_A_CLAIM_IN_THE_CODE": (
        "`additivity_sweep`'s own docstring says: 'If the verdict survives at q = infinity, the programme does "
        "not depend on the kills adding, AND INTERACTION COEFFICIENTS CANNOT OVERTURN IT.' The first half is "
        "right and the second half is FALSE IN ONE DIRECTION. q = inf is the floor of THIS FAMILY, not the floor "
        "of reality: an antagonism takes a combination BELOW its best member and is therefore outside the family "
        "entirely, at every exponent. Surviving winner-takes-all proves independence from STACKING, which is a "
        "different proposition from independence from INTERACTION. M.43's requirement (the combination must be "
        "worth ~1.4-1.5x its strongest member) and every conclusion resting on the q = inf corner are sound as "
        "statements about sub-additivity and say nothing about antagonism."),
    "and_the_asymmetry_is_in_the_SEARCH_not_the_biology": (
        "The histiocyte line's framing, kept because it is the generalisable half: a sensitiser is something you "
        "go looking for and an antagonism is something you stumble on. One missing representation, two signs, and "
        "the favourable sign got built first (M.231) purely because it was the one being searched for."),
}

# ---------------------------------------------------------------------------------------------------------
# 2. BUT IT IS ALREADY REPRESENTABLE HERE, WITH NO NEW FIELD -- MEASURED, NOT ARGUED
# ---------------------------------------------------------------------------------------------------------
ANTAGONISM_IS_ALREADY_REPRESENTABLE_VIA_M231 = {
    "how": "M.231's `Agent.enhances_axis` / `enhancement_factor` multiplies a same-axis partner's POTENCY. The "
           "field was built for folds above 1.0 and a factor BELOW 1.0 scales the partner down. Nothing in "
           "`_effective_agents_for` assumes the factor exceeds 1.0, so the antagonistic sign came free.",
    "measured_kill_reaching_E5_per_day": {
        "baseline":   0.0872,
        "factor_1.00": 0.0872,
        "factor_0.75": 0.0654,
        "factor_0.50": 0.0436,
        "factor_0.25": 0.0218,
        "factor_0.00": 0.0000,
    },
    "it_reaches_below_the_floor_the_sweep_cannot_reach": (
        "0.0654 at a 0.75 factor is below the baseline and therefore below max(k) over the programme's agents, "
        "which no exponent of the additivity family can produce. So the representation gap is in the COMBINATION "
        "RULE, not in the agent model, and it is already closed on the agent side."),
    "what_is_NOT_claimed": (
        "No antagonistic pair on this line has been searched for, let alone measured. This establishes that one "
        "COULD be entered and would bite; it does not establish that one exists. Under rule 13 an unsearched "
        "interaction is UNSCORED, not absent -- and the direction of that unknown runs AGAINST the programme, "
        "because an unrepresented antagonism always makes a combination look stronger than it is, exactly as an "
        "unapplied toxicity interaction always makes one look more affordable."),
}

# ---------------------------------------------------------------------------------------------------------
# 3. THE FINDING THAT CAME OUT OF THE CONTROL RATHER THAN THE QUESTION, AND IT IS THE BIGGEST OF THE THREE
# ---------------------------------------------------------------------------------------------------------
THE_PROGRAMMES_WHOLE_KILL_AGAINST_E5_IS_ON_ONE_AXIS = {
    "the_observation": "At `enhancement_factor = 0.0` on IMMUNE_EFFECTOR the kill reaching E5 falls to EXACTLY "
                       "0.0000, not to some residue. A single antagonist on one axis removes all of it.",
    "why": (
        "The stored B CNS programme has four agents on two axes: the intrathecal cytarabine pump and the "
        "thiotepa consolidation on CYTOTOXIC, the tandem CAR-T and the intraventricular anti-CD20 antibody on "
        "IMMUNE_EFFECTOR. E5 carries requires_division=False and BOTH CYTOTOXIC agents are division-gated, so "
        "M.213's result holds exactly: they do not reach E5 at all, pump included, and the pump holds the "
        "programme's largest kill term. EVERYTHING THAT REACHES THE LINEAGE DECIDING THIS ROW IS ON "
        "IMMUNE_EFFECTOR."),
    "and_it_does_not_contradict_M231_it_refines_it": (
        "M.231 censused the 30-agent POOL and found the ability to kill a non-dividing cell distributed -- 19 "
        "agents, top one 22.9% and 0.3x the rest combined, which is why no single correction opens this row. "
        "THAT IS A PROPERTY OF THE POOL. The stored PROGRAMME is a different object and is concentrated: 100% of "
        "its kill against E5 on one axis, across two agents that share it. DISTRIBUTED ACROSS AGENTS, "
        "CONCENTRATED ON AN AXIS. Both are true and only the second bears on fragility to an interaction, "
        "because an interaction is typed by axis here."),
    "consequence_for_the_candidate_line_of_work": (
        "It cuts both ways and the unfavourable way is bigger. FAVOURABLE: an IMMUNE_EFFECTOR sensitiser is aimed "
        "at 100% of the kill that reaches E5, which is why M.231 found the axis matters more than the factor. "
        "UNFAVOURABLE: any antagonism on that one axis, or any escape defeating it, takes the whole of it, and "
        "the programme has no second axis reaching the lineage to fall back on. A candidate that DIVERSIFIES the "
        "axis reaching E5 is therefore worth more than one that multiplies the axis already there -- which is "
        "the opposite of the conclusion M.231 reached from the pool census, and it is the programme-level "
        "reading that governs."),
}

WHAT_IS_OWED = (
    "1. The additivity family needs a member that can fall below max(k), or every verdict resting on the q = inf "
    "corner must be restated as 'independent of stacking' rather than 'independent of interaction'. The second is "
    "cheaper and is done here in prose; the first is the real repair and is NOT done. "
    "2. Search the six pairs in the stored B CNS programme for a reported antagonism, starting with the two "
    "IMMUNE_EFFECTOR agents against each other, since they carry the whole of the kill that matters. "
    "3. Spleen's which-layers-apply-it probe on every fold range here -- still not run (owed since M.228)."
)


def antagonism_is_unreachable_by_the_sweep_but_reachable_by_the_agent_model() -> bool:
    """Guard on WHY, recomputing the bound rather than trusting the stored table.

    Fails if any exponent in the real ADDITIVITY_SWEEP ever drops a combination below its strongest member, if
    the stored antagonism table stops falling below baseline, or if the one-axis concentration is softened.
    """
    k = np.array([[0.10, 0.08, 0.05, 0.02]])
    floor = k[0].max()
    for q in _ST.ADDITIVITY_SWEEP:                       # the real sweep, not a copy of it
        if _ST._combine(k, q)[0] < floor - 1e-9:
            return False                                  # the floor claim would be wrong
    if abs(_ST._combine(k, float("inf"))[0] - floor) > 1e-12:
        return False                                      # winner-takes-all must BE the floor, not approach it
    t = ANTAGONISM_IS_ALREADY_REPRESENTABLE_VIA_M231["measured_kill_reaching_E5_per_day"]
    if not (t["factor_0.75"] < t["baseline"] and t["factor_0.00"] == 0.0):
        return False                                      # the agent model must reach below the floor, and to zero
    if "FALSE IN ONE DIRECTION" not in THE_COMBINATION_FAMILY_HAS_A_FLOOR[
            "WHAT_THIS_MAKES_FALSE_AND_IT_IS_A_CLAIM_IN_THE_CODE"]:
        return False
    return "CONCENTRATED ON AN AXIS" in THE_PROGRAMMES_WHOLE_KILL_AGAINST_E5_IS_ON_ONE_AXIS[
        "and_it_does_not_contradict_M231_it_refines_it"]
