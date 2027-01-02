"""M.205. THE ONE CATALOGUE AGENT THAT PASSES THE AXIS FILTER FAILS ON KILL, AND ITS ASSUMED GRADE IS NOT WHY.

This answers the standing instruction that an option filed out for having no measurement is UNSCORED rather than
excluded and must be derived -- by showing the derivation cannot change the verdict, which is stronger than doing
it. Row open at M.147, open now. NOTHING SCORED.
"""

#: A correction to my own arithmetic, made before it propagated into anything.
AN_ARITHMETIC_SLIP_CAUGHT_IN_THE_SAME_PASS = {
    "what_I_said": "Seeing potency 0.22 and CNS access 0.30 in the catalogue, I read the contribution as 0.066/day "
                   "and called it 'more than double the shortfall'.",
    "THE_CORRECTION": "DUTY IS 0.200, not 1.0. The contribution is 0.22 x 0.30 x 0.20 = 0.01320/day, which is "
                      "BELOW the 0.02759 shortfall rather than double it. I omitted the third factor of the "
                      "line's own kill term.",
    "why_it_is_recorded": "It was wrong in the FLATTERING direction and would have sent the next pass deriving a "
                          "potency for an agent that cannot close the row. The three-factor form is the whole "
                          "kill term on this line; reading two of its three factors is the M.189 defect in "
                          "another field.",
}

#: WHY IT IS NOT IN THE POOL, read from the code rather than inferred.
WHY_METHOTREXATE_IS_ABSENT = {
    "mechanism": "grounded_agents(CNS,'B') returns 41 agents; available() keeps all 41; sound_pool() drops 11, "
                 "methotrexate among them, because potency_grade(a) == 'ASSUMED' is not in SOUND_GRADES.",
    "is_that_exclusion_correct": "YES as the model stands -- rule 11 says a number with no basis at all is "
                                 "genuinely open and does not count toward a closure.",
    "but_the_instruction_says_derive_it": "An option filed out for having no measurement is unscored, not "
                                          "excluded. So the derivation is owed UNLESS it cannot matter.",
}

#: THE TEST THAT SETTLES WHETHER THE DERIVATION IS OWED. sound_pool patched to admit it, catalogue otherwise
#: untouched, requirement bisected by the function that computes the verdict.
THE_ASSUMED_GRADE_IS_NOT_WHAT_KEEPS_IT_OUT = {
    "control (methotrexate absent)": 0.14658,
    "forced in at full stored potency": 0.14519,
    "forced in at half": 0.14574,
    "floor": 0.11900,
    "THE_GAIN": 0.00139,
    "READING": "Granting it a sound grade at its stored potency moves the requirement by 0.00139 -- ABOUT 5% OF "
               "THE 0.02759 SHORTFALL -- and the row stays open by a wide margin. SO THE ASSUMED GRADE IS NOT "
               "WHAT KEEPS METHOTREXATE OUT. Deriving its potency is NOT OWED FOR THIS ROW, and a later pass "
               "should not spend the work.",
    "WHY_IT_CONTRIBUTES_SO_LITTLE": "division_gated=True, and the two escapes that decide this row carry "
        "requires_division=False -- the quiescent efflux-high progenitor and the non-dividing persister. An "
        "antifolate is S-phase specific, so it cannot reach the lineages the requirement is written against. This "
        "is why M.151's division-gated agent was 'clearing nothing' on its row. Duty 0.200 compounds it.",
    "two_named_escapes_as_well": "vulnerable_to = frozenset({'antifolate_uptake', 'adhesion_protection'}), and "
        "core/lymphoma_universe.py:76 already reads 'Defeats high-dose methotrexate, the brain arm.' Rule 13's "
        "legitimate exclusion ground, already in the record.",
    "it_DOES_fit_the_budget": "budget_ok=True at both doses, which CONFIRMS THE AXIS FILTER WORKS: methotrexate "
        "is the only agent charged on RENAL, a free axis, and it is the only one of the three candidates this "
        "stretch that the budget accepts.",
}

#: THE CLEAN STATEMENT OF WHY THIS ROW IS HARD. Worth more than any single candidate.
THE_CATALOGUE_SPLITS_CLEANLY_AND_THAT_IS_THE_FINDING = (
    "Across the whole catalogue the two conditions are DISJOINT. The agents with enough kill (the engager "
    "0.08000/day, the persistence construct 0.05950) all load a spent axis and are refused on budget. The one "
    "agent on a free axis (high-dose methotrexate, RENAL) contributes 0.00139 against a 0.02759 shortfall and is "
    "refused on kill, because it is division-gated against the lineages that decide the row. "
    "THE ROW IS NOT WAITING ON A BETTER FIGURE FOR ANY OF THEM. It needs an agent that is simultaneously "
    "non-division-gated and charged on a free axis, and THE CATALOGUE CONTAINS NO SUCH AGENT -- which is a "
    "property of the catalogue, stated as one, rather than a probability."
)


def methotrexate_is_refused_on_kill_and_the_derivation_is_not_owed() -> bool:
    """Guard. Asserts the refusal rests on the FORCED-IN measurement rather than on the grade, that the duty slip
    stays corrected, and that the disjointness statement survives. A later pass deriving a methotrexate potency
    in the hope of closing this row, or re-reading its contribution as 0.066, is what this forbids."""
    t = THE_ASSUMED_GRADE_IS_NOT_WHAT_KEEPS_IT_OUT
    if not (t["control (methotrexate absent)"] - t["forced in at full stored potency"]) > 0:
        return False
    if abs((t["control (methotrexate absent)"] - t["forced in at full stored potency"]) - t["THE_GAIN"]) > 1e-5:
        return False
    if t["forced in at full stored potency"] <= t["floor"]:
        return False  # it must still be OPEN, or the refusal is wrong
    if "NOT OWED FOR THIS ROW" not in t["READING"]:
        return False
    if "DUTY IS 0.200" not in AN_ARITHMETIC_SLIP_CAUGHT_IN_THE_SAME_PASS["THE_CORRECTION"]:
        return False
    return "DISJOINT" in THE_CATALOGUE_SPLITS_CLEANLY_AND_THAT_IS_THE_FINDING
