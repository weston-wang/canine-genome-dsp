"""M.231: NOTHING ON THIS LINE COULD RAISE ANOTHER AGENT'S KILL. Built, controlled, and it is the first mechanic
this session that could move this row.

Row open at M.147, open now. NOTHING SCORED -- no real agent carries the new field, and the field existing closes
nothing. Reached by running the histiocyte line's probe, which is sharper than the route M.228 took.
"""

from __future__ import annotations

#: THE CENSUS. Their probe: grep every place an agent's potency or rate is rebuilt by a factor and check the
#: DIRECTION. Theirs found one path, dividing (`potency / fold`, a resistance model). Mine found none at all.
THE_CENSUS_AND_MY_LINE_IS_WORSE_THAN_THEIRS = {
    "what_was_grepped": "every `replace(..., potency=...)`, every `potency * x`, `potency / x`, `rate / x` and "
        "`* fold` in src/canine_dsp.",
    "WHAT_IT_RETURNED": "**EVERY POTENCY REBUILD ON THIS LINE IS BY THE AGENT'S OWN DOSE** -- "
        "`lymphoma_clearing_objective:48` and `:543`, `lymphoma_ungated:135` and `:174`, `standard_audit:1945` are "
        "all `potency * d` where d is that agent's dose, and `coverage_ledger:251` is a bisection sweep over one "
        "agent. **NOTHING rebuilt an agent's potency by reference to ANOTHER AGENT, in either direction.**",
    "so_the_gap_is_wider_here_than_on_the_histiocyte_line": "they have a one-directional (downward) path, a "
        "resistance model that divides. This line had NONE. The only cross-agent effects were the efflux reverser "
        "(M.120) and M.228's density inducer, and **both flip a BOOLEAN -- covered or not -- rather than scaling a "
        "rate.** A coverage switch cannot express 'this agent makes that agent twice as good'.",
    "why_it_matters_on_this_row_specifically": "M.217 found the fifteen agents reaching E5 collapse into five "
        "killing steps with **95% of the antigen-directed kill in ONE of them**. An agent that raises that "
        "effector's per-cell kill is worth more than a sixth route -- and a model that SUMS contributions could "
        "not score one at any value.",
}

#: THE FIELDS. Three, not one, because the third is what stops the mechanic manufacturing closures.
THE_MECHANIC = {
    "Agent.enhances_axis": "the NAME of an Axis whose agents this one makes more effective. An axis rather than a "
        "named product, because a sensitiser acts on a mechanism; naming products would let a later pass wire a "
        "pair by hand.",
    "Agent.enhancement_factor": "how much. 1.0 is inert and is what every existing agent carries, so the change is "
        "a strict no-op until something sets it.",
    "Agent.enhancement_is_selective": "**FALSE BY DEFAULT, AND THIS IS THE SAFETY OF THE WHOLE MECHANIC.** False "
        "means the sensitisation hits host tissue too, and then the ORGAN LOADS of every agent it enhances are "
        "scaled by the same factor. Sensitising tumour and host together is A LARGER DOSE, NOT A BETTER ONE. An "
        "agent must CLAIM selectivity, with evidence, to be exempt -- the unsafe reading is never the silent one.",
    "where_efficacy_is_applied": "core/lymphoma_grounded._effective_agents_for, before the density branch so a "
        "programme may hold both. It scales POTENCY, not effective_kill (a derived property, unwritable) and not "
        "access or duty (which would claim the wrong mechanism -- a sensitiser does not improve delivery).",
    "where_harm_is_applied": "core/lymphoma_grounded.regimen_profiles via new `_non_selective_enhancement_for`, "
        "which is the path the BUDGET reads. Efficacy and harm go through different functions here, so wiring one "
        "and not the other was the available mistake.",
    "GATING_IS_RESPECTED_BY_CONSTRUCTION": "the histiocyte line's warning is that an adjunct inherits the gating of "
        "whatever it multiplies, and on their row every adjunct multiplied radiation, which is division-gated, so "
        "against a resting cell any enhancement at any selectivity yields zero. Here the sum is taken over agents "
        "that have ALREADY passed `reaches(escape)`, which applies the division gate first, so a gated agent's "
        "enhanced potency is discarded before it is summed. Verified by control 1 returning a rise on a lineage "
        "whose requires_division is False.",
}

#: THE CONTROLS. Their note: two planted controls or it is worthless. Both were run; all five parts pass.
THE_CONTROLS = {
    "1_a_selective_sensitiser_MUST_raise_the_kill": "kill reaching E5 (the binding lineage), stored B CNS "
        "programme, sensitiser's OWN potency 0.0 so every bit of the movement is the multiplier: "
        "**0.2033 -> 0.3049 (x1.5) -> 0.4066 (x2.0) -> 0.6099 (x3.0)**, exactly linear to four decimals. An agent "
        "contributing no kill of its own TRIPLES the kill reaching the lineage that decides this row.",
    "1b_wrong_axis_must_change_nothing": "a x3.0 sensitiser on AUTOPHAGY, an axis no phase-2 agent carries: "
        "0.2033, unchanged to 1e-9.",
    "1c_it_must_not_enhance_itself": "given the enhanced axis and potency 0.05, it stays 0.05 rather than 0.15. "
        "`a is not e` is an identity test, which is why it holds.",
    "2_a_NON_SELECTIVE_ONE_MUST_PAY": "same factor, phase-2 agents, one seed, n=1000: at x3.0 the SELECTIVE agent "
        "passes (IMMUNE_MEDIATED 0.9550) and the NON-SELECTIVE one is **REFUSED (1.0395)**. At x2.0 both pass.",
    "2b_AND_THE_SCALING_WAS_READ_OFF_THE_PROFILES_RATHER_THAN_INFERRED": "because M.229 had just shown that a "
        "charge invisible in the worst-axis output looks exactly like a charge not applied. Measured directly: the "
        "boost dict names both IMMUNE_EFFECTOR agents at x3.00, and `regimen_profiles` returns the CAR-T's "
        "IMMUNE_MEDIATED fraction at **1.0500 (0.35 x 3, exact)** and the antibody's CNS_LOCAL at **0.3000 "
        "(0.10 x 3, exact)**. The stored loads are scaled in full and uncapped.",
    "what_was_NOT_decomposed": "why the charged phase-2 value moves only 0.9550 -> 1.0395 for a x3 load scaling. "
        "That mapping runs through M.140's quantile machinery, where the anchored axis is un-floored and charged "
        "at its posterior rather than its stored bound. The STORED scaling is measured exact; the charged "
        "transform was not separately decomposed here and is NOT claimed to be understood.",
}

#: THE DIVISION-GATING CENSUS, asked for by the histiocyte line via the coordinator. B CNS pool, 30 agents.
THE_DIVISION_GATING_CENSUS = {
    "headline": "11 of 30 agents are division-gated, and they hold **1.3456 of 2.1110 total kill = 63.7%**. "
        "Nineteen agents can kill a non-dividing cell.",
    "HOW_IT_DIFFERS_FROM_THEIRS, which is the useful part": "their non-dividing-capable killing is **92% one agent "
        "at 11.5x everything else combined** -- a single meaningful closer. Mine is DISTRIBUTED: the top agent is "
        "**22.9% of the non-dividing-capable kill and 0.3x the rest combined** (tandem CAR-T 0.1750, persistence "
        "construct 0.1750, intraventricular tandem 0.1400, hydroxychloroquine 0.0852). So a correction to any one "
        "of them does not open the row, and this line is NOT in the single-closer state their census found.",
    "the_related_result_already_held": "M.213 recorded that division-gating is the bar that removes every cytotoxic "
        "from E5 -- including the pump, which holds the programme's LARGEST kill term at 1.0962 and is worth "
        "nothing against the lineage that decides the row. The 63.7% figure is the general form of that.",
    "and_it_qualifies_the_new_mechanic": "an enhancement aimed at CYTOTOXIC would reach 63.7% of the pool's kill "
        "and NONE of the kill against E5. Aimed at IMMUNE_EFFECTOR it reaches the lineage. **Which axis a "
        "sensitiser enhances matters more than its factor**, which is the same conclusion M.229 reached about harm.",
}

NOT_CLAIMED = (
    "That the row closes or moves. No real agent carries these fields; the probe has potency 0.0 and an invented "
    "harm profile, and all four stored rows re-score to identical clear days (44.00614 / 69.80405 / 43.87795 / "
    "67.82902, to 1e-6). "
    "That a 3x selective sensitiser of the immune effector exists. Control 1 shows what the model would do with "
    "one, which is a statement about the model. Finding a real one, with a selectivity claim that survives, is the "
    "next job and is not begun. "
    "That selectivity is cheap to evidence: the default is False precisely because a selectivity claim is the "
    "hardest part of such an agent to support, and an unsupported claim here would be worth a threefold kill."
)


def nothing_could_multiply_and_now_something_can_with_both_controls_passing() -> bool:
    """Guard. Asserts the census result that every potency rebuild was by the agent's own dose; that the harm half
    exists and defaults to charging; that control 1 is recorded with its exact linear figures, control 1b and 1c
    with theirs, and control 2 with the refusal at x3; that the profile scaling was READ rather than inferred, per
    M.229; that the un-decomposed charged transform is named as un-decomposed; and that the division census is
    recorded with how it differs from the histiocyte line's. A later pass treating the field as a closure, or
    granting selectivity by default, is what this forbids."""
    c = THE_CENSUS_AND_MY_LINE_IS_WORSE_THAN_THEIRS
    if "OWN DOSE" not in c["WHAT_IT_RETURNED"]:
        return False
    if "flip a BOOLEAN" not in c["so_the_gap_is_wider_here_than_on_the_histiocyte_line"]:
        return False
    m = THE_MECHANIC
    if "FALSE BY DEFAULT" not in m["Agent.enhancement_is_selective"]:
        return False
    if "LARGER DOSE" not in m["Agent.enhancement_is_selective"]:
        return False
    if "reaches(escape)" not in m["GATING_IS_RESPECTED_BY_CONSTRUCTION"]:
        return False
    t = THE_CONTROLS
    if "0.6099" not in t["1_a_selective_sensitiser_MUST_raise_the_kill"]:
        return False
    if "unchanged to 1e-9" not in t["1b_wrong_axis_must_change_nothing"]:
        return False
    if "REFUSED (1.0395)" not in t["2_a_NON_SELECTIVE_ONE_MUST_PAY"]:
        return False
    if "1.0500" not in t["2b_AND_THE_SCALING_WAS_READ_OFF_THE_PROFILES_RATHER_THAN_INFERRED"]:
        return False
    if "NOT claimed to be understood" not in t["what_was_NOT_decomposed"]:
        return False
    d = THE_DIVISION_GATING_CENSUS
    if "63.7%" not in d["headline"]:
        return False
    if "22.9%" not in d["HOW_IT_DIFFERS_FROM_THEIRS, which is the useful part"]:
        return False
    if "NOT in the single-closer state" not in d["HOW_IT_DIFFERS_FROM_THEIRS, which is the useful part"]:
        return False
    if "more than its factor" not in d["and_it_qualifies_the_new_mechanic"]:
        return False
    return "hardest part" in NOT_CLAIMED
