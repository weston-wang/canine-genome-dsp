"""M.237. THE BUDGET GATE RUN ON A REAL CANDIDATE FOR THE FIRST TIME SINCE M.227 REPAIRED IT -- pomalidomide is
AFFORDABLE over a usable dose range -- plus one model gap recorded as UNRUN, and the resume point.

WRITTEN AS A HANDOFF. Work on this line was paused by Wes (2027-01-02, "pause lymph and spleen, focus on
histiocyte") while the next step was mid-flight. Everything below is computed and pushed; everything in
WHAT_WAS_IN_FLIGHT is NOT done and must not be read as done.

ROW STATE: B CNS open at M.147, open now. Nothing scored.
"""

# ---------------------------------------------------------------------------------------------------------
# 1. THE GATE BITES, AND THE BINDING AXIS CHANGES AT THE BOUNDARY
# ---------------------------------------------------------------------------------------------------------
THE_GATE_PRICES_IT = {
    "why_this_was_the_next_step_and_not_more_literature": (
        "M.202/M.203 established that on this line the AXIS is the cheapest discriminator and zero of 25 unused "
        "pool agents survived it. So affordability is checked BEFORE any more work on the kill side. And "
        "`budget_ok` has been able to price a non-catalogue candidate since M.227 and had never been used on "
        "one -- M.227 repaired the machinery and this is the first time it has carried a real agent."),
    "the_harm_entered": (
        "axis MARROW 1.11 (grade 3/4 neutropenia 21% + anaemia 8% + thrombocytopenia 8% = 37%, summed, the "
        "conservative reading), secondary PULMONARY 0.84 (lung infection 12% + respiratory failure 8% + dyspnoea "
        "4% + hypoxia 4% = 28%), on the one-in-three convention (load = rate x 3). Source PMID 30262659, n=25, "
        "pomalidomide 5 mg MTD + dexamethasone, relapsed/refractory PCNSL and vitreoretinal lymphoma."),
    "infection_is_charged_to_marrow_and_lung_NOT_to_the_immune_axis": (
        "A judgement, written down because it decides the verdict. IMMUNE_MEDIATED on this line is CRS and "
        "ICANS -- the cell-product axis -- and pomalidomide causes neither. Its infections are "
        "neutropenia-driven, i.e. a CONSEQUENCE of the marrow charge. Charging them to IMMUNE_MEDIATED as well "
        "would double-count the same injury on the one axis that cannot pay (M.229: it binds at load 0.12-0.15, "
        "a 4.0-5.0% rate)."),
    "measured_phase_2_after_engraftment_level_0.90_n_1000": {
        "baseline_no_candidate": (True, "IMMUNE_MEDIATED", 0.9510),
        "dose_0.20":             (True, "IMMUNE_MEDIATED", 0.9682),
        "dose_0.50":             (True, "MARROW",           0.9736),
        "dose_1.00":             (False, "MARROW",          1.9472),
    },
    "THE_BINDING_AXIS_CHANGES_AT_THE_BOUNDARY": (
        "Spleen's own signature for a gate that is genuinely pricing the new agent rather than ignoring it: the "
        "worst axis is IMMUNE_MEDIATED while the candidate is small and switches to MARROW as it grows. "
        "**SO POMALIDOMIDE IS AFFORDABLE AT DOSES UP TO AT LEAST 0.50 AND REFUSES AT 1.00.** That is the first "
        "time a candidate on this row has cleared the budget at a dose that is not vanishing (contrast M.203's "
        "engager, which fit only at 0.05 and only at a harm rate this row's patient does not have)."),
    "and_the_enhancement_RAISES_ITS_PARTNERS_HARM_AS_DESIGNED": (
        "At dose 0.20 the worst axis is still IMMUNE_MEDIATED but it ROSE from 0.9510 to 0.9682 -- that is "
        "M.231's non-selective scaling working: a sensitiser that acts on host as well as tumour makes its "
        "partners more toxic as well as more effective, and the gate sees it. The rise is small because the "
        "delivered fold at access 0.24 is 1.43, not 2.79 (M.233)."),
    "WHAT_THIS_IS_NOT": (
        "Not a closure, and not even a kill result -- it is affordability alone. `evaluate_best_schedule` has "
        "NOT been run with this agent. Phase 1 (conditioning, pre-engraftment) was NOT separately measured here; "
        "the three-call `two_phase_budget` exceeded the time limit, so this is the phase-2 subset computed "
        "directly, which is the phase M.229 showed governs for a non-replacing agent. Every input is "
        "ABSTRACT_ONLY and confounded by dexamethasone, so under rule 21 this verdict is ABSTRACT_ONLY too."),
}

# ---------------------------------------------------------------------------------------------------------
# 2. A MODEL GAP, CENSUSED AND RECORDED AS UNRUN
# ---------------------------------------------------------------------------------------------------------
NO_AGENT_RECORD_IDENTIFIES_ITS_EFFECTOR_CELL = {
    "the_question": "Relayed from the histiocyte line: does each cell-mediated agent record WHICH KIND OF CELL "
                    "performs the killing, and does any other programme agent act against that lineage?",
    "censused_here_and_the_answer_is_no": (
        "`Agent` has 20 fields -- name, axis, layer, potency, access, duty, obtainable, division_gated, "
        "antigen_targets, efflux_substrate, evidence, potency_evidence, note, enhances_axis, "
        "enhancement_factor, enhancement_is_selective, enhancement_is_primed_systemically, "
        "raises_antigen_density, vulnerable_to, resists_axis_independence. **NONE NAMES AN EFFECTOR CELL TYPE.** "
        "Same gap as theirs, confirmed rather than assumed."),
    "and_on_this_row_there_is_a_specific_pair_it_hides": (
        "The intraventricular anti-CD20 antibody kills by ADCC and ADCP, whose effectors are FcgammaR-bearing "
        "MYELOID cells and NK cells -- M.236 established exactly that, since trogocytosis is the FcgammaR "
        "mechanism. And the programme's thiotepa consolidation carries the dose-limiting event 'OBLIGATORY "
        "MARROW APLASIA needing autologous rescue'. **SO THE PROGRAMME MAY DESTROY THE CELLS ONE OF ITS OWN "
        "AGENTS NEEDS, AND NO FIELD IN THE MODEL CAN EXPRESS THAT.** It is the sixth programme pair and the one "
        "M.236 named as highest priority."),
    "THE_COUNTER_ARGUMENT_THAT_MUST_BE_CHECKED_NOT_ASSUMED": (
        "CNS macrophages and microglia are largely TISSUE-RESIDENT AND SELF-RENEWING rather than replenished "
        "from circulating monocytes, and are characteristically resistant to myeloablation -- if that holds in "
        "this compartment then myeloablation does not deplete the antibody's effectors and the pair is inert. "
        "**THAT IS AN ARGUMENT, NOT A RESULT. NO SOURCE HAS BEEN READ FOR IT AND IT IS NOT SCORED.** It is "
        "recorded because it is the first thing to check, and because it runs FOR the programme, which is "
        "exactly the direction that needs evidence rather than assertion."),
    "status": "UNRUN. Not measured, not modelled, not scored. The field does not exist and was not added: "
              "choosing an effector type for a buildable construct would manufacture a fact, which is the same "
              "reason the histiocyte line gave for leaving theirs blank.",
}

WHAT_WAS_IN_FLIGHT_WHEN_THIS_LINE_WAS_PAUSED = (
    "NOT DONE, and none of it is to be read as done. (1) The affordability boundary between dose 0.50 and 1.00 "
    "was being narrowed by a stepped bracket at 0.60/0.70/0.80/0.90; THE RUN TIMED OUT AND PRODUCED NOTHING, so "
    "the bracket is only 'fits at 0.50, refuses at 1.00'. Use `budget_ok` on the phase-2 subset at n=1000, never "
    "`two_phase_budget` for more than two cells, and never a bisection. (2) The effector-cell pair above. "
    "(3) `evaluate_best_schedule` with pomalidomide entered -- the actual closure question, never run. "
    "(4) Pomalidomide's own measured CSF ratio, to replace M.235's two-step derived bracket 0.13-0.24; and a "
    "READABLE source for its PCNSL activity, the body being unreachable by three routes. (5) The rule-20(f) "
    "corrections sweep on all six new sources (30897038, 35732975, 22109830, 30262659, 29061640, 39774793) -- "
    "NOT RUN, so every figure on this row is SWEPT AT ZERO. (6) The rule-17 problem, which M.235 showed is the "
    "CLASS's and not one drug's: an enhancement that ends with dosing removes no failure mode, so any IMiD here "
    "is admissible only INSIDE a clearing course. Whether a course can finish inside its window is UNASKED."
)


def the_gate_prices_an_imid_and_the_effector_gap_is_recorded_as_unrun() -> bool:
    """Guard on why this holds: the gate must still bite, the binding axis must still change at the boundary,
    and the effector gap must still be recorded as UNRUN rather than as a finding."""
    t = THE_GATE_PRICES_IT["measured_phase_2_after_engraftment_level_0.90_n_1000"]
    if not (t["baseline_no_candidate"][0] and t["dose_0.50"][0] and not t["dose_1.00"][0]):
        return False                                    # fits low, refuses high, or it is not pricing anything
    if t["baseline_no_candidate"][1] != "IMMUNE_MEDIATED" or t["dose_0.50"][1] != "MARROW":
        return False                                    # the binding axis must still CHANGE
    if not t["dose_0.20"][2] > t["baseline_no_candidate"][2]:
        return False                                    # non-selective harm scaling must still show up
    if NO_AGENT_RECORD_IDENTIFIES_ITS_EFFECTOR_CELL["status"][:5] != "UNRUN":
        return False
    if "ARGUMENT, NOT A RESULT" not in NO_AGENT_RECORD_IDENTIFIES_ITS_EFFECTOR_CELL[
            "THE_COUNTER_ARGUMENT_THAT_MUST_BE_CHECKED_NOT_ASSUMED"]:
        return False
    return "TIMED OUT AND PRODUCED NOTHING" in WHAT_WAS_IN_FLIGHT_WHEN_THIS_LINE_WAS_PAUSED
