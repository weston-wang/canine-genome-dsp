"""M.225. THE GATE RUNS NOW, THE MARROW OBJECTION IS ANSWERED OVER A RANGE, AND MY OWN DIAGNOSIS OF WHY IT DID
NOT RUN WAS WRONG.

Row open at M.147, open now. Nothing scored. The candidate gains a new tumour-side CONDITION from the
histiocyte line, which is unmeasured on this lineage.
"""

#: THE CORRECTION, FIRST, BECAUSE IT WAS RELAYED TO A SIBLING LINE AS A RECOMMENDATION.
THERE_IS_ONE_HARM_REGISTRY_NOT_TWO = {
    "what_M221_and_M224_said": "That 'the clearing path and the budget gate read TWO DIFFERENT HARM REGISTRIES', "
        "and that an agent added to one is invisible to the other. **THAT IS WRONG.**",
    "WHAT_IS_ACTUALLY_THE_CASE": "`budget_ok` calls `M._build(ip, (), agents=list(live), ...)`, and `_build` with "
        "`agents=` does `by_name = agent_pool(ip, comp); reg = [by_name[n] for n in agents]`. `agent_pool` is "
        "built from `J._pools(...)` -- THE CATALOGUE. So the KeyError is on the **AGENT NAME not being in the "
        "catalogue**, not on a missing toxicity profile. `_build` then calls `G.regimen_profiles(reg, ...)`, "
        "which resolves through `profile_for` -- **THE SAME STORE THE CLEARING PATH READS AND THE SAME ONE I "
        "POPULATED.** One harm registry. Two agent-resolution paths.",
    "DIRECTION_AND_WHY_IT_MATTERS": "FAVOURABLE to the fix and UNFAVOURABLE to my credibility on it: the repair "
        "is easier than I said, because `_build` ALREADY TAKES `agent_objs=` for exactly this case -- its own "
        "comment says 'a programme may contain an agent that is NOT the catalogue's version of itself ... "
        "Passing the objects lets that be modelled instead of dropping the agent whole.' The proper repair is to "
        "route `budget_ok` through objects rather than names. No new registry is needed and none should be built.",
    "THE_RELAY_I_MUST_CORRECT": "I sent the two-registry diagnosis to the spleen line with a recommendation to "
        "check their own candidates for vacuous budget verdicts. **The SYMPTOM I described is real and worth "
        "their check -- a candidate priced by injecting a profile can still return a vacuous ok=False -- but the "
        "CAUSE and therefore the fix were wrong.** Corrected to them in the same pass. A wrong diagnosis that "
        "sends a sibling line looking in the wrong place costs them time I cannot see.",
    "how_it_was_caught": "By reading `_build` before writing the repair, rather than writing the repair against "
        "my own description of the problem. The standing instruction's form: list the inputs a conclusion is "
        "computed from and confirm each has been read at source IN THIS PASS.",
}

#: THE GATE NOW EXECUTES AND BITES. Verified by making it refuse.
THE_GATE_RUNS = {
    "how": "`agent_pool` patched to include the candidate; `_BUDGET_CACHE` cleared between points (the M.119 "
        "fingerprint covers profile edits, not an agent-pool change).",
    "THE_MEASURED_TABLE, stored programme plus an injected MARROW-charged repair at kill 0.02/day": {
        "0.00-0.55": "ok=True at BOTH levels (worst axis IMMUNE_MEDIATED 0.828 at L0.50, 0.956 at L0.90 -- "
            "unchanged, so the repair is not binding there)",
        "0.70-0.90": "ok=True at L0.50, **ok=False at L0.90**, worst axis switching to MARROW",
        "1.00": "ok=False at BOTH levels, MARROW 1.001 at L0.50 and 1.753 at L0.90",
        "2.00": "MARROW 2.002 / 3.506",
    },
    "IT_CAN_FAIL_NOW_AND_THAT_IS_THE_POINT": "M.224 recorded a check that could not fail. This one refuses, names "
        "MARROW when it refuses, and the refusal moves monotonically with the load. The binding axis also "
        "CHANGES at the boundary -- IMMUNE_MEDIATED below it, MARROW above -- which is the spleen line's own "
        "signature for a gate that is actually pricing the new agent rather than ignoring it.",
}

#: THE ANSWER TO M.223's OBJECTION, AS A RANGE RATHER THAN A POINT.
THE_MARROW_OBJECTION_ANSWERED = (
    "**A myelosuppressive repair fits this row iff its serious marrow-event rate is below about 18.3%-23.3% at "
    "the conservative quantile** (budget load 0.55 passes, 0.70 fails; load = rate / the one-in-three budget, so "
    "0.55 is a rate of 0.183 and 0.70 is 0.233). At the central quantile it passes to at least a 30% rate. "
    "Bisecting further was attempted and EXCEEDED THE TIMEOUT TWICE at 18 and 25 iterations against a "
    "4000-sample budget draw, so the figure is reported as the stepped bracket it was measured as -- which is "
    "the preferred form anyway: a verdict that holds at every value inside a range is worth more than a point. "
    "**WHAT THIS DOES NOT SAY: whether any real CDK inhibitor is under that bar.** A pan-CDK agent such as "
    "dinaciclib is myelosuppressive well beyond it on recollection, which is not evidence -- the grade 3/4 rate "
    "must be read from its trials, and that is the next step. The objection M.223 named in advance is therefore "
    "LIVE AND NOW DECIDABLE, where before it was untestable."
)

#: A CONDITION ON THE CANDIDATE, FROM THE HISTIOCYTE LINE, AND IT NARROWS M.218.
THE_DEGRADER_NEEDS_THE_TUMOUR_TO_EXPRESS_THE_LIGASE = {
    "their_source": "Relayed from the histiocyte line, checked by them at source: PMID 31792461, doi "
        "10.1038/s41591-019-0668-z. VHL was chosen because platelet RNA sequencing showed it minimally expressed "
        "there, confirmed by immunoblot as barely detectable; EC50 0.052 uM on the tumour line against no effect "
        "on platelet viability at 3 uM. **NOT READ BY ME -- this is a relay, and per M.195 and M.223 a relayed "
        "claim is not evidence until read here.**",
    "CAVEAT_ONE, a margin not an absence": "Platelets are mildly and transiently reduced, and the ~58-fold "
        "separation is a LOWER BOUND because platelets survived the top dose tested. So M.218's 'spares them' is "
        "a margin, correctly stated as a margin.",
    "CAVEAT_TWO_AND_IT_IS_THE_LOAD_BEARING_ONE": "**The degrader requires THE TUMOUR to express the recruited "
        "ligase, and the same paper reports a VHL-null line where DT2216 FAILS.** That is a tumour-side "
        "requirement the plain inhibitor did not have. **IT SWAPS A PRICED HARM FOR AN UNMEASURED REQUIREMENT**, "
        "which is a trade this line has been caught by before (M.186's erythrocyte-encapsulated asparaginase: an "
        "unmeasurable absence is worse than a measured level).",
    "WHAT_IT_MEANS_HERE, and it is not closed": "**E5's VHL status is UNMEASURED and has not been searched**, and "
        "nothing measures VHL in canine lymphoid progenitors. Under rule 13 that is UNSCORED rather than "
        "excluded, and under the standing instruction the move is a prior and a sweep on the VHL-positive share "
        "rather than naming an assay. NOT YET DONE. A question worth asking first, recorded as a question and "
        "not a finding: VHL is the oxygen-sensing ligase, and a quiescent progenitor in a niche is typically "
        "hypoxic -- but VHL's *expression* and its *activity on HIF* are different quantities, and a PROTAC "
        "needs the protein present and able to form a ternary complex, which does not obviously require oxygen. "
        "**DO NOT TREAT THE HYPOXIA POINT AS AN ARGUMENT UNTIL IT IS READ.**",
}

#: TWO MORE THINGS FROM THE SAME NOTE, BOTH RECORDED SO A LATER PASS DOES NOT REDISCOVER THEM.
FROM_THE_SAME_NOTE = {
    "A_FOURTH_ROUTE_FOR_THE_COUPLING": "They confirm access-equals-harm as a fourth route, TARGETING: the "
        "antigen they were chasing is induced by inflammation, and their row's killing releases cytokines into "
        "parenchyma AS ITS MECHANISM, so the treatment induces its own target on the normal cells it recruits. "
        "**CROSSING, OPENING, BYPASSING, AND NOW TARGETING.** Four independent routes, one coupling. The single "
        "ratio -- is the agent's harm in the compartment smaller than its kill is large -- is now confirmed as "
        "the right first question on two lines rather than one.",
    "LOGIC_GATED_CONSTRUCTS, checked there and refused for a reason that applies here": "They checked all 1,493 "
        "commits on their branch: a logic-gated construct had never been considered. It fails on their row "
        "because **a gate MULTIPLIES unknowns rather than reducing them -- each arm needs a surface measurement "
        "in the tumour AND in the population spared.** Recorded here because this row's E7 (antigen-low "
        "CD19/CD20) is exactly the shape that invites a gated construct, and a later pass reaching for one "
        "should find this first. NOT a refusal on this line, which has not enumerated it: a reason to expect one.",
}


def the_gate_runs_and_my_diagnosis_of_why_it_did_not_was_wrong() -> bool:
    """Guard. Asserts the two-registry diagnosis is recorded as WRONG with the true cause and the relay
    correction owed; that the gate's new refusal is recorded with the axis switch that proves it prices the
    agent; that the marrow answer is a bracket with the timeout named; and that the VHL condition is held as
    unmeasured with the hypoxia argument explicitly barred until read. A later pass building a second harm
    registry, or crediting the platelet sparing without the tumour-side condition, is what this forbids."""
    c = THERE_IS_ONE_HARM_REGISTRY_NOT_TWO
    if "THAT IS WRONG" not in c["what_M221_and_M224_said"]:
        return False
    if "AGENT NAME not being in the catalogue" not in c["WHAT_IS_ACTUALLY_THE_CASE"]:
        return False
    if "agent_objs" not in c["DIRECTION_AND_WHY_IT_MATTERS"]:
        return False
    if "none should be built" not in c["DIRECTION_AND_WHY_IT_MATTERS"]:
        return False
    if "CAUSE and therefore the fix were wrong" not in c["THE_RELAY_I_MUST_CORRECT"]:
        return False
    g = THE_GATE_RUNS
    tbl = g["THE_MEASURED_TABLE, stored programme plus an injected MARROW-charged repair at kill 0.02/day"]
    if "ok=False" not in tbl["0.70-0.90"] or "MARROW" not in tbl["1.00"]:
        return False
    if "binding axis also" not in g["IT_CAN_FAIL_NOW_AND_THAT_IS_THE_POINT"]:
        return False
    if "18.3%-23.3%" not in THE_MARROW_OBJECTION_ANSWERED:
        return False
    if "EXCEEDED THE TIMEOUT" not in THE_MARROW_OBJECTION_ANSWERED:
        return False
    if "which is not evidence" not in THE_MARROW_OBJECTION_ANSWERED:
        return False
    v = THE_DEGRADER_NEEDS_THE_TUMOUR_TO_EXPRESS_THE_LIGASE
    if "relayed claim is not evidence until read here" not in v["their_source"]:
        return False
    if "LOWER BOUND" not in v["CAVEAT_ONE, a margin not an absence"]:
        return False
    if "VHL-null line where DT2216 FAILS" not in v["CAVEAT_TWO_AND_IT_IS_THE_LOAD_BEARING_ONE"]:
        return False
    if "DO NOT TREAT THE HYPOXIA POINT AS AN ARGUMENT" not in v["WHAT_IT_MEANS_HERE, and it is not closed"]:
        return False
    f = FROM_THE_SAME_NOTE
    if "TARGETING" not in f["A_FOURTH_ROUTE_FOR_THE_COUPLING"]:
        return False
    return "MULTIPLIES unknowns" in f["LOGIC_GATED_CONSTRUCTS, checked there and refused for a reason that applies here"]
