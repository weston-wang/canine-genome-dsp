"""M.203. THE BRIEF RUN AGAINST THE CATALOGUE. Two candidates no earlier pass had tested; both refused, one of
them only after an input defect was found in the stratum its harm was charged at.

Row open at M.147, open now. NOTHING SCORED.
"""

#: THE FILTER RUN AGAINST THE POOL. This is what the M.202 brief was written for.
THE_CATALOGUE_DOES_NOT_CONTAIN_AN_AFFORDABLE_AGENT = {
    "method": "All 30 agents in the B CNS pool, minus the 5 the programme already gives, each tested for whether "
              "its harm lands on any of the five spent axes.",
    "RESULT": "ZERO OF 25 SURVIVE. Every unused agent in a 30-agent canine lymphoma pool loads MARROW, GI, "
              "CNS_LOCAL, IMMUNE_MEDIATED or OCULAR.",
    "THE_QUALIFIER_THAT_MUST_TRAVEL_WITH_IT": "That is the CONSERVATIVE-QUANTILE reading. At the standard level "
        "the budget passes (M.192), so 'barred' means 'refuses at the conservative quantile', not 'refuses'. "
        "Reporting it unqualified would repeat exactly the shorthand M.192 withdrew, one level up.",
    "what_it_converts_the_row_into": "Not 'the agent has not been found yet' but 'no member of this catalogue "
        "closes this row, and the reason is structural'. The brief must therefore be filled from OUTSIDE the "
        "catalogue, by an agent whose harm lands on one of the ten free axes.",
}

#: THE TERMS THAT ARE NOT SHORT. Histiocyte's habit, via the coordinator, and it is worth more here than a
#: candidate: without it the next pass re-derives a kill rate this row already has.
DO_NOT_SEARCH_THESE_AGAIN = {
    "THE KILL RATE ITSELF IS NOT SHORT": "The pool holds 0.08000/day unused in the engager and 0.05950 in the "
        "persistence construct, against a shortfall of 0.02759. Either one is larger than the gap. THE ROW HAS "
        "NEVER BEEN SHORT OF KILL MAGNITUDE -- it is short of kill on an affordable axis.",
    "ARRIVAL IS NOT SHORT for an infused product": "The engager carries access 0.5 and the intraventricular "
        "construct 1.0. The access problem is specific to ENDOGENOUS vaccine-primed cells (M.198, M.201) and "
        "does not generalise to the compartment.",
    "THE WINDOW IS NOT SHORT": "sustainable_days 365.0 on the engager, and M.142 buys window by RE-DOSING rather "
        "than by extending a course. Window decides the T rows, not this one.",
    "BUDGET IS THE SHORT TERM, AND IT IS SHORT AT THE CONSERVATIVE QUANTILE ONLY": "MARROW 1.200, CNS_LOCAL "
        "0.700, GI 0.550, IMMUNE_MEDIATED 0.350, OCULAR 0.300.",
    "THE_SYNTHESIS_THAT_RESOLVES_A_STANDING_DISAGREEMENT": "The coordinator relayed that this row is "
        "budget-limited; M.192 measured it as short of kill at the standard level. BOTH ARE TRUE OF DIFFERENT "
        "OBJECTS, and the test above is what shows it: with no candidate added the row lacks kill, and the "
        "moment a candidate with enough kill is added the budget refuses. Neither statement is wrong and "
        "neither is the whole shape.",
}

#: THE ENGAGER. It cleared BOTH gates at one dose, and that is why it needed auditing rather than reporting.
THE_ENGAGER_IS_REFUSED_ON_FOUR_INDEPENDENT_GROUNDS = {
    "what_looked_like_a_closure": "At dose 0.05 the requirement falls to 0.11442 against the 0.11900 floor and "
        "two_phase_budget returns ok=True at BOTH the standard and the conservative level. On its own terms that "
        "is a closure, and it is the first this row has produced.",
    "WHY_IT_WAS_NOT_REPORTED": "The requirement moved 0.032 while the agent's own contribution at that dose is "
        "0.16 x 0.5 x 1.0 x 0.05 = 0.004 -- EIGHT TIMES ITS OWN CONTRIBUTION. A conclusion moving several times "
        "more than its input is rule 20(e)'s signature: audit the input before re-grading the conclusion.",
    "GROUND_1_THE_HARM_IS_CHARGED_AT_THE_WRONG_STRATUM_AND_THIS_ALONE_DECIDES_IT": {
        "the_defect": "budget_fraction 0.35 implies a serious-event rate of 11.67%, which reconstructs as CRS "
            "grade>=3 5% + ICANS 8% -- THE GENERAL POPULATION. The profile's OWN dose_limiting_event text reads "
            "'ICANS 8% (25% WITH CNS INVOLVEMENT)', and this row is BY DEFINITION the CNS-involved patient.",
        "the_sweep": {0.35: "closes, budget True", 0.40: "closes, budget True", 0.45: "closes, budget True",
                      0.50: "closes, budget FALSE", 0.60: "closes, budget FALSE",
                      0.75: "OPEN (req 0.12667), budget FALSE"},
        "THE_INEQUALITY": "THE ENGAGER CLEARS BOTH GATES ONLY WHILE ITS SERIOUS-EVENT RATE IS AT OR BELOW "
            "15.00-16.67% (load 0.45-0.50). At the CNS-involved rate of 25% it fails both. So the closure exists "
            "only at a harm rate THIS ROW'S OWN PATIENT POPULATION DOES NOT HAVE.",
        "the_shape_is_M183s": "The asparaginase refusal over again: the setting that fits the budget is not a "
            "setting the patient is in. A refusal by inequality, not by absence of data.",
        "direction": "UNFAVOURABLE, so recorded at once rather than held as a caveat.",
        "scope": "The engager is in NO stored programme (checked, all four), so re-charging it is inert on every "
                 "stored row and bites only in candidate evaluation, which is where it was just used.",
    },
    "GROUND_2_DEFEATED_BY_A_NAMED_ESCAPE_ON_THIS_ROW": "antigen_directed=True, antigen_targets=('CD20',), and "
        "vulnerable_to=frozenset({'antigen_density'}). It is not merely marker-directed at a lineage antigen -- "
        "the model already records it as defeated by antigen density, which is rule 13's legitimate exclusion "
        "ground. The M.189 refusal of the alpha emitter, for the same reason, on the same panel.",
    "GROUND_3_THE_DOSE_IS_CREDITED_LINEARLY_AND_THE_RESPONSE_SATURATES": "Dose 0.05 is 5% of the dose the "
        "potency was derived at (TRANSFER-OUTCOME from human time-to-CR, 'central used as gross'). The model "
        "scales potency linearly in dose; an engager's dose-response saturates, and human step-up dosing gives "
        "sub-therapeutic fractions of this size deliberately, to mitigate cytokine release. So the closure "
        "credits 5% of a plateau as if it were 5% of a line -- M.160's defect, running the FLATTERING way.",
    "GROUND_4_NO_WINDOW_LIMIT_AND_NOT_OBTAINABLE": "hard_cap_days=None, which M.176 established means NO "
        "TOXICITY CAP IDENTIFIED rather than a longer one, and obtainable=False. Near-future is admissible "
        "under rule 13; an unbounded window is not.",
}

#: THE OTHER CANDIDATE, refused more simply.
THE_PERSISTENCE_CONSTRUCT = {
    "result": "Closes on kill at doses 0.10 and above (req 0.11895 at 0.10) and FAILS THE BUDGET at every dose "
              "that closes. At 0.05 and below it fits the budget and does not close. The two conditions never "
              "overlap -- no interior point, which is M.192's monotone shape again.",
    "verdict": "REFUSED. No stratum defect behind it; the gates simply do not overlap.",
}


def the_engager_closure_is_refused_and_the_stratum_defect_is_recorded() -> bool:
    """Guard. Asserts the refusal stands on the STRATUM ground specifically, that the catalogue result keeps its
    conservative-quantile qualifier, and that the not-short terms stay listed. A later pass re-reporting the
    d=0.05 cell as a closure, or re-deriving the kill rate as though it were the shortfall, is what this stops."""
    g = THE_ENGAGER_IS_REFUSED_ON_FOUR_INDEPENDENT_GROUNDS
    s = g["GROUND_1_THE_HARM_IS_CHARGED_AT_THE_WRONG_STRATUM_AND_THIS_ALONE_DECIDES_IT"]
    if "25% WITH CNS INVOLVEMENT" not in s["the_defect"]:
        return False
    if "DOES NOT HAVE" not in s["THE_INEQUALITY"]:
        return False
    if s["the_sweep"][0.75][:4].lower() != "open" or "True" not in s["the_sweep"][0.45]:
        return False
    if len([k for k in g if k.startswith("GROUND_")]) != 4:
        return False
    c = THE_CATALOGUE_DOES_NOT_CONTAIN_AN_AFFORDABLE_AGENT
    if "CONSERVATIVE-QUANTILE" not in c["THE_QUALIFIER_THAT_MUST_TRAVEL_WITH_IT"]:
        return False
    if "NEVER BEEN SHORT OF KILL MAGNITUDE" not in DO_NOT_SEARCH_THESE_AGAIN["THE KILL RATE ITSELF IS NOT SHORT"]:
        return False
    return "DIFFERENT OBJECTS" in DO_NOT_SEARCH_THESE_AGAIN["THE_SYNTHESIS_THAT_RESOLVES_A_STANDING_DISAGREEMENT"]
