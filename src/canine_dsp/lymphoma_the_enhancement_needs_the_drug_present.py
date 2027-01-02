"""M.235. THE WASH-OUT EXPERIMENT EXISTS, IT WAS DONE BOTH WAYS, AND IT ANSWERS AGAINST THE FAVOURABLE ARM --
so lenalidomide is refused on this row over almost its whole joint range, and the class moves to pomalidomide.

M.233 reduced this row to one binary: does the sensitiser's fold need the drug PRESENT where the killing happens
(concurrent), or does it change a trafficking effector cell's STATE in the blood so the state travels (primed)?
At the fold's own ceiling the concurrent reading gives a +0.0006/day margin and the primed reading +0.1533/day,
so the binary decided the row and the fold did not. This section resolves the binary.

ROW STATE: B CNS open at M.147, open now. Nothing scored.
"""

# ---------------------------------------------------------------------------------------------------------
# 1. THE EXPERIMENT, READ IN FULL, AND THE ABSTRACT POINTS THE OTHER WAY
# ---------------------------------------------------------------------------------------------------------
THE_WASHOUT_WAS_DONE_BOTH_WAYS = {
    "source": "Wang, Urak, Brown, Forman et al., Clin Cancer Res 2018;24(1):106-19, PMID 29061640, PMC5991104, "
              "doi 10.1158/1078-0432.CCR-17-0344. City of Hope. READ IN FULL.",
    "why_it_is_the_right_experiment": (
        "It is the only shape that can separate the two states: CAR T cells were transduced and expanded WITH "
        "lenalidomide and then assayed, and separately infused into mice WITHOUT further drug. The agent enhanced "
        "is a CAR T cell, which on this row is one of the two IMMUNE_EFFECTOR agents carrying the whole of the "
        "kill that reaches E5 (M.234), so the construct is the right one and not a proxy."),
    "THE_ABSTRACT_READS_AS_SUPPORTING_PRIMING": (
        "Verbatim: 'the addition of lenalidomide during CS1 CAR T cell expansion in vitro enhanced the immune "
        "functions of CS1 CAR T cells, including cytotoxicity, memory maintenance, Th1 cytokine production, and "
        "immune synapse formation.' On that sentence alone the primed arm is established and this row closes. "
        "**IT IS THE FOURTH TIME ON THIS LINE THAT A BODY HAS CARRIED A NEGATIVE ITS ABSTRACT REVERSED.**"),
    "and_the_body_refutes_it_twice": {
        "the_infusion_test": (
            "'CS1 CAR T cells treated ex vivo with and without lenalidomide were injected into MM-bearing mice "
            "without giving exogenous lenalidomide administration. Consistently, NO IMPROVED ANTITUMOR ACTIVITY "
            "was observed when mice were treated with the lenalidomide PRE-TREATED CAR T cell products as "
            "compared with untreated CS1 CAR T cells (Figure S8).' That is the primed arm, run, and negative."),
        "the_split_culture_test": (
            "A treated culture was split at two weeks, one half continued and one half stopped. Continued: higher "
            "CD107a, higher CD8+ share, higher intracellular IL-2. Discontinued: 'decreased IL-2 production and a "
            "lower percentage of CD8+ T cells ... CAR T cells expressed HIGHER levels of PD1 upon discontinuation' "
            "-- i.e. the exhaustion marker returns. CD107a alone was unchanged, which is the one quantity that "
            "does persist and is not enough on its own."),
        "the_authors_state_the_conclusion_outright": (
            "'the costimulatory effects of CAR T cells mediated by lenalidomide RELY ON THE CONTINUING ACTIVATION "
            "of the T cell signaling pathway. The role of lenalidomide in this context is therefore NOT AN "
            "ENHANCEMENT DURING MANUFACTURING but rather a combinatorial agent that improves the function of "
            "these CAR T cells.'"),
    },
    "and_the_in_vivo_arm_is_HOLDING_which_rule_17_scores_at_nothing": (
        "The favourable mouse arm gave complete remission DURING 30 days of dosing, and 'relapse occurs once "
        "ceasing lenalidomide treatment for two weeks', the authors concluding that 'lenalidomide is required for "
        "durable tumor regression as it is used in the clinic as a LONG-TERM MAINTENANCE THERAPY'. Under rule 17 "
        "a programme that beats the tumour while being given has deferred the failure mode, not removed it. So "
        "even the arm that worked is the wrong shape for this bar, independently of the access arithmetic."),
    "what_is_transferred_and_what_is_not": (
        "Rule 15. TRANSFERRED: the STATE-DEPENDENCE of the costimulation, which is a property of the T cell and "
        "its signalling, not of CS1, myeloma or the mouse. NOT TRANSFERRED: any effect size, the CD4/CD8 skew "
        "magnitude, or the antitumour result, all of which are antigen- and disease-specific. Cross-species "
        "(human cells in NSG mice), cross-disease (myeloma), cross-antigen (CS1 not CD19/CD20)."),
    "depth": "FULL_TEXT",
}

# ---------------------------------------------------------------------------------------------------------
# 2. SO THE CONCURRENT READING GOVERNS, AND THE REFUSAL IS A PROOF OVER A RANGE
# ---------------------------------------------------------------------------------------------------------
LENALIDOMIDE_IS_REFUSED_ON_THIS_ROW = {
    "the_two_unknowns_and_their_measured_ranges": (
        "FOLD: 1.769 (investigator reading) to 2.794 (IRC reading), both from AUGMENT, and the upper end is "
        "already a CEILING because it contains direct kill (M.233). ACCESS: 0.013 to 0.024, measured human "
        "CSF-to-plasma at AUGMENT's own dose and route (PMID 35732975)."),
    "kill_reaching_E5_at_the_four_corners_per_day": {
        ("fold 1.769", "access 0.013"): 0.0881,
        ("fold 1.769", "access 0.024"): 0.0888,
        ("fold 2.794", "access 0.013"): 0.0892,
        ("fold 2.794", "access 0.024"): 0.0909,
    },
    "growth_per_day": 0.0903,
    "THE_PROOF": (
        "THREE OF THE FOUR CORNERS OF ITS OWN JOINT BOX SIT BELOW GROWTH, AND THE FOURTH -- both unknowns at "
        "their most favourable ends, one of which is a ceiling -- CLEARS IT BY 0.0006/day, which is 0.7% of "
        "growth and is a tie. Since the kill is monotone increasing in both unknowns, every interior point lies "
        "between these corners, so the refusal holds over the WHOLE admissible rectangle rather than at a "
        "sampled share of it. This is the form the standing instruction asks for: characterise the region, do "
        "not estimate it."),
    "three_independent_grounds_each_measured": (
        "(1) the enhancement requires continuing drug presence -- measured in both directions, full text; "
        "(2) its access to this compartment is 1.3-2.4% -- measured, human, at the right dose and route; "
        "(3) therefore the delivered fold is 1.02-1.04 and the kill reaching the binding lineage does not clear "
        "growth. Each alone is sufficient; they do not depend on one another."),
    "and_a_fourth_that_is_about_SHAPE_not_size": (
        "Rule 17: the only arm that produced remission relapsed two weeks after stopping and the authors call the "
        "agent a maintenance therapy. An agent whose benefit ends with dosing cannot remove a failure mode, at "
        "any fold and any access."),
    "NOT_CLAIMED": (
        "That the class is refused -- see below. That lenalidomide is inert in systemic disease, which AUGMENT "
        "plainly refutes; the refusal is specific to delivering an enhancement BEHIND THIS BARRIER. And the "
        "figures above are the kill term reaching E5, not a closure verdict; no clearing run was done, because "
        "the arithmetic refuses before one is reached (rule 18(d), said plainly)."),
}

# ---------------------------------------------------------------------------------------------------------
# 3. THE CLASS IS NOT REFUSED, AND THE SUCCESSOR IS NAMED WITH ITS BOUND DERIVED RATHER THAN ASSUMED
# ---------------------------------------------------------------------------------------------------------
THE_CLASS_SURVIVES_AND_POMALIDOMIDE_IS_THE_LIVE_CANDIDATE = {
    "why_the_refusal_does_not_generalise": (
        "Rule 13: a class is excluded only when its kill is contradicted, it is defeated by a named escape, or "
        "its toxicity cannot be afforded. None of those happened. What failed is ONE MEMBER'S ACCESS, and access "
        "is the quantity on which this class is MEASURED TO DIFFER MOST -- 1.3% to 42% across three compounds in "
        "one assay. A refusal driven entirely by the variable with the widest within-class spread is the least "
        "generalisable kind there is."),
    "the_successor_s_access_bound_and_BOTH_of_its_steps": (
        "Ogiya (PMID 35732975) measures pomalidomide's influx permeability as ONE ORDER OF MAGNITUDE ABOVE "
        "lenalidomide's in a monkey BBB model and human placental cells. STEP ONE: that is a bound on "
        "PERMEABILITY, in vitro. STEP TWO: carrying it to a clinical CSF-to-plasma ratio is a second inference, "
        "because a ratio also depends on clearance and binding. Both steps are named because rule 21(a) grades "
        "the result at the worst of them. So 0.13-0.24 is a DERIVED BRACKET, graded DERIVED and depth "
        "ABSTRACT_ONLY, and it is NOT a measurement. Pomalidomide's own clinical CSF ratio returns zero records "
        "-- ABSENT, not negative (M.189's distinction)."),
    "kill_reaching_E5_across_that_bracket_per_day": {
        ("fold 1.769", "access 0.13"): 0.0959,
        ("fold 1.769", "access 0.24"): 0.1033,
        ("fold 2.794", "access 0.13"): 0.1075,
        ("fold 2.794", "access 0.24"): 0.1247,
    },
    "it_clears_growth_at_every_corner": (
        "Margins +0.0056 to +0.0344/day against growth 0.0903. By the same monotonicity, that holds over the "
        "whole rectangle. THE DIRECTION IS OPPOSITE TO LENALIDOMIDE'S AT EVERY CORNER, which is what makes this "
        "a successor rather than a second attempt at the same agent."),
    "BUT_CLEARING_GROWTH_IS_NOT_CLEARING_THE_LINEAGE": (
        "A margin above growth means the lineage is driven down rather than up. The bar is burden below one cell "
        "inside every agent's window, which is `evaluate_best_schedule` over the whole ledger and has NOT been "
        "run. Out-pacing growth is explicitly not a closure and is not to be reported as a partial one."),
    "and_it_inherits_the_concurrent_requirement": (
        "Nothing above exempts pomalidomide from M.235's finding -- the state-dependence transferred is a "
        "property of T-cell signalling, so it applies to any IMiD. Pomalidomide passes because its ACCESS is "
        "better, not because its enhancement persists. The rule-17 maintenance problem therefore applies to it "
        "too and is UNRESOLVED."),
    "what_it_already_has_that_lenalidomide_lacks": (
        "An outcome in this row's own compartment and disease: 6 complete responses in relapsed/refractory "
        "primary CNS and vitreoretinal lymphoma (PMID 30262659). Body UNREADABLE -- PMC serves no full text and "
        "the publisher refused a fetch, three routes tried -- so it stays ABSTRACT_ONLY, and the project's own "
        "bar means it CANNOT COUNT TOWARD A CLOSURE on that source alone. Confounded by dexamethasone besides."),
}

WHAT_IS_OWED = (
    "1. Pomalidomide's own measured CSF ratio, to replace a two-step derived bracket with a measurement. "
    "2. A readable source for its PCNSL activity, since the trial's body is unreachable by three routes. "
    "3. THE RULE-17 PROBLEM IS NOW THE CLASS'S AND NOT ONE DRUG'S: an enhancement that ends with dosing cannot "
    "remove a failure mode, so the only admissible use of any IMiD here is INSIDE a clearing course whose end is "
    "the burden reaching zero, never as maintenance. Whether the course is long enough is unasked. "
    "4. Harm: AUGMENT grade 3/4 neutropenia 50% vs 13% (excess 37%, MARROW load ~1.11 against M.229's ~1.73 bar) "
    "with every other grade 3/4 event under 5%, and zero excess grade 5 (2 per arm); pomalidomide's PCNSL table "
    "gives neutropenia 21%, lung infection 12%, respiratory failure 8%. NEITHER HAS BEEN PUT THROUGH THE BUDGET "
    "GATE, which has been priceable since M.227. 5. Rule 20(f) corrections sweep: NOT RUN on any of the five new "
    "sources, so every figure on this row is SWEPT AT ZERO."
)


def the_enhancement_needs_the_drug_present_so_the_member_fails_and_the_class_does_not() -> bool:
    """Guard on why this holds. Fails if the wash-out stops being recorded as negative, if the refusal stops
    being a whole-rectangle proof, or if the class refusal is ever widened from the member's."""
    b = THE_WASHOUT_WAS_DONE_BOTH_WAYS
    if b["depth"] != "FULL_TEXT":
        return False
    if "NO IMPROVED ANTITUMOR ACTIVITY" not in b["and_the_body_refutes_it_twice"]["the_infusion_test"]:
        return False
    # Test a phrase that survives line-wrapping. An earlier version of this guard asserted on a quotation
    # spanning a wrapped newline and could never pass -- the same key-versus-value family of slip as M.233's.
    if "CONTINUING ACTIVATION" not in b["and_the_body_refutes_it_twice"][
            "the_authors_state_the_conclusion_outright"]:
        return False
    L = LENALIDOMIDE_IS_REFUSED_ON_THIS_ROW
    g = L["growth_per_day"]
    corners = list(L["kill_reaching_E5_at_the_four_corners_per_day"].values())
    if sum(1 for c in corners if c < g) != 3:          # exactly three corners below growth
        return False
    if max(corners) - g >= 0.005:                       # and the fourth must be a tie, not a win
        return False
    P = THE_CLASS_SURVIVES_AND_POMALIDOMIDE_IS_THE_LIVE_CANDIDATE
    if not all(v > g for v in P["kill_reaching_E5_across_that_bracket_per_day"].values()):
        return False                                    # the successor must differ in DIRECTION at every corner
    if "DERIVED BRACKET" not in P["the_successor_s_access_bound_and_BOTH_of_its_steps"]:
        return False                                    # never let the bracket be read as a measurement
    # Again: assert on the VALUE. "NOT CLEARING THE LINEAGE" is in this entry's KEY. Third instance of that
    # slip on this line, so it is now written beside the assertion rather than only in the notes.
    return "not to be reported as a partial one" in P["BUT_CLEARING_GROWTH_IS_NOT_CLEARING_THE_LINEAGE"]
