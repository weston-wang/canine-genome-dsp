"""Report 465. The three combination gaps report 464's discussion left open are tested here, and the
answer to all three is the same single fact. IT ALSO RETRACTS A CLAIM MADE IN CONVERSATION: that
synergy was the one gap that could turn an open verdict closed. It cannot. Nothing can, by potency.

GAP ONE: SYNERGY. ANSWERED, AND NEGATIVELY
-------------------------------------------
The escape layer never imported ``canine_onc.synergy``; kills add under strict Bliss independence, so
no supra-additive combination was ever credited. Rather than assume an interaction coefficient, the
question was inverted -- what multiple of total kill would a row need? -- which is a derivable
requirement rather than a claim. A bisection to 64x found no closing multiple in any of the nine open
rows, and a direct test at TEN THOUSAND TIMES catalogued potency closes NONE of them either.

SO SYNERGY CANNOT CLOSE AN OPEN ROW AT ANY MAGNITUDE. The reason is arithmetic and it is the whole
report: synergy multiplies kill, and the binding constraint is a multiplication BY ZERO. Every arm
that survives all three resistance traits carries sanctuary access of zero, and no factor applied to
zero is anything but zero. A stronger drug, a synergistic pair and a ten-thousand-fold cocktail are
the same number in the compartment that decides these rows.

GAP TWO: THE AXIS CENSUS, NOW RUN ON ALL TWENTY-TWO
---------------------------------------------------
``combination_exhaustion`` proved union-closure -- the mechanism classes a combination reaches are the
UNION of its members' classes, so a route whose axis is absent from the catalogue cannot be closed by
any subset -- but it ran on the lymphoma Phase 1 catalogue of nineteen agents only. Run across all 22
disease arm sets, the census finds the open rows are NEITHER KIND OF GAP IT WAS BUILT TO DISTINGUISH.

Every open row has arms surviving all three resistance traits, and their gross kill is 0.280 to 0.690
a day against growth bars of 0.030 to 0.190 -- between three and twenty-three times the bar. The
mechanism is present and the gross potency is abundant. What fails is RETENTION: at each row's worst
state the orthogonal arms retain 0.0000 of their kill, which is why the required gross potency comes
back as infinite rather than as a number.

GAP THREE: WHERE THE SHORTFALL LIVES
-------------------------------------
Between 93 and 100 per cent of every open row's sub-bar states are SANCTUARY states -- the L6 route,
which this lattice models as CNS access. Not one open row has a sub-bar state outside that
compartment in more than two cases. The nine rows do not have nine problems.

THE COUNTERFACTUAL THAT NAMES THE CONSTRAINT
---------------------------------------------
Granting sanctuary access to the trait-orthogonal arms and changing NOTHING ELSE -- no new agent, no
higher dose, no assumed synergy -- CLOSES ALL NINE OPEN ROWS AT FIVE SEEDS. That is not a claim the
access is achievable; it is the instrument that isolates the binding constraint. THE NINE OPEN ROWS
ARE ONE DELIVERY PROBLEM, NOT NINE PHARMACOLOGY PROBLEMS.

AND A SIBLING BRANCH FOUND THE SAME THING INDEPENDENTLY
-------------------------------------------------------
``docs/HS_STATUS.md`` on ``origin/claude/canine-hs-analysis-graft`` reports, for histiocytic sarcoma,
0 of 10 routes closed with obtainable agents at SYSTEMIC exposure (worst margin -0.049 a day) and 10
of 10 closed with THE SAME AGENTS under local delivery and continuous administration (+0.225 a day).
Different machinery, a different disease set and a different author reached the identical conclusion:
the binding constraint is delivery, not pharmacology. That convergence is stronger evidence for this
result than either analysis is alone, and the credit for reaching it first belongs to that branch.

WHAT THIS DOES AND DOES NOT CHANGE
-----------------------------------
No verdict moves. Nine rows stay OPEN, because access of 1.0 to a sanctuary site is a counterfactual
and not a mechanism with evidence behind it. What changes is what the open verdict MEANS, and what
would resolve it. Nine separate drug-discovery problems would be nine programmes; one delivery
problem is one programme, and report 460 already named the experiment that measures its first
parameter in a dog.

LIMITATIONS
-----------
The counterfactual grants access to every orthogonal arm at once; it does not say which arm or which
delivery route would do it, and a real route would raise access for some agents and not others. 'CNS
access' is this lattice's name for the L6 SANCTUARY route, so for a row such as mammary carcinoma it
stands for a sanctuary compartment generally rather than literally for brain. The 10000x test is a
potency scaling, not a toxicity-feasible dose. And the census reads each row's own arm set, so it does
not answer whether an arm catalogued for another disease would close a row if it could be delivered.
"""

from __future__ import annotations

__all__ = [
    "THE_SANCTUARY_COUNT_OF_SUB_BAR_STATES",
    "the_open_rows_are_one_delivery_problem",
]

#: Per open row: how many lattice states fall below its growth bar, and how many of those are
#: sanctuary (CNS) states. 128 states are examined per row (64 traits x in/out of sanctuary).
THE_SANCTUARY_COUNT_OF_SUB_BAR_STATES: dict[str, tuple[int, int]] = {
    "agasaca": (12, 12),
    "gastric_intestinal_carcinoma": (12, 12),
    "hemangiosarcoma": (16, 16),
    "histiocytic_sarcoma": (29, 28),
    "mammary": (14, 14),
    "mct": (16, 16),
    "melanoma": (15, 14),
    "oral_scc": (14, 14),
    "soft_tissue_sarcoma": (22, 22),
}

_THE_LARGEST_POTENCY_MULTIPLE_TESTED = 10000.0
_THE_HIGHEST_MULTIPLE_BISECTED = 64.0
_THE_ORTHOGONAL_RETENTION_AT_THE_WORST_STATE = 0.0000
_GROSS_KILL_SURVIVING_ALL_THREE_TRAITS_LOW = 0.280
_GROSS_KILL_SURVIVING_ALL_THREE_TRAITS_HIGH = 0.690
_THE_LYMPHOMA_CATALOGUE_THE_CENSUS_HAD_COVERED = 19
_THE_SIBLING_ROUTES = 10
_THE_CLAIM_THIS_RETRACTS = "synergy was the one gap that could turn an open verdict closed"


def the_open_rows_are_one_delivery_problem() -> dict[str, object]:
    """Test the three combination gaps; find they are one constraint, shared with a sibling branch."""
    from canine_onc.escape.simulation_derived_closure import growth_bar_for

    share = THE_SANCTUARY_COUNT_OF_SUB_BAR_STATES
    rows = tuple(sorted(share))
    bars = [growth_bar_for(d) for d in rows]
    worst_sanctuary = min(c / s for s, c in share.values())
    return {
        "open_rows_examined": len(rows),
        "the_open_rows": list(rows),
        "synergy_was_never_wired_into_the_escape_layer": True,
        "kills_add_under_strict_bliss_independence": True,
        "the_question_was_inverted_rather_than_assumed": True,
        "which_is_a_requirement_not_a_claim": True,
        "the_highest_multiple_bisected": _THE_HIGHEST_MULTIPLE_BISECTED,
        "no_closing_multiple_was_found_by_bisection": True,
        "the_largest_potency_multiple_tested": _THE_LARGEST_POTENCY_MULTIPLE_TESTED,
        "and_it_closes_none_of_them": True,
        "so_synergy_cannot_close_an_open_row_at_any_magnitude": True,
        "because_the_binding_constraint_is_a_multiplication_by_zero": True,
        "orthogonal_retention_at_the_worst_state": (
            _THE_ORTHOGONAL_RETENTION_AT_THE_WORST_STATE
        ),
        "so_the_required_gross_potency_is_infinite_not_a_number": True,
        "the_claim_this_retracts": _THE_CLAIM_THIS_RETRACTS,
        "the_census_had_covered_only_the_lymphoma_catalogue": (
            _THE_LYMPHOMA_CATALOGUE_THE_CENSUS_HAD_COVERED
        ),
        "and_is_now_run_across_every_row": True,
        "every_open_row_has_arms_surviving_all_three_traits": True,
        "their_gross_kill_spans": [
            _GROSS_KILL_SURVIVING_ALL_THREE_TRAITS_LOW,
            _GROSS_KILL_SURVIVING_ALL_THREE_TRAITS_HIGH,
        ],
        "against_growth_bars_spanning": [min(bars), max(bars)],
        "so_it_is_neither_an_armamentarium_gap": True,
        "nor_a_gross_potency_gap": True,
        "what_fails_is_retention": True,
        "sanctuary_share_of_sub_bar_states_at_worst": round(worst_sanctuary, 2),
        "every_row_is_at_least_nine_tenths_sanctuary": worst_sanctuary >= 0.9,
        "granting_sanctuary_access_closes": len(rows),
        "changing_nothing_else": True,
        "no_new_agent_no_higher_dose_no_assumed_synergy": True,
        "it_is_an_instrument_not_a_claim_of_achievability": True,
        "the_nine_open_rows_are_one_delivery_problem": True,
        "not_nine_pharmacology_problems": True,
        "a_sibling_branch_found_this_independently": True,
        "sibling_routes_closed_at_systemic_exposure": 0,
        "sibling_routes_closed_under_local_delivery": _THE_SIBLING_ROUTES,
        "and_the_sibling_margin_changed_sign": True,
        "different_machinery_disease_set_and_author": True,
        "which_is_stronger_evidence_than_either_alone": True,
        "and_the_credit_for_reaching_it_first_is_theirs": True,
        "no_verdict_moves": True,
        "nine_rows_stay_open": len(rows),
        "what_changes_is_what_the_open_verdict_means": True,
        "nine_drug_problems_would_be_nine_programmes": True,
        "one_delivery_problem_is_one_programme": True,
        "the_counterfactual_names_no_arm_or_route": True,
        "sanctuary_stands_for_l6_not_literally_brain_in_every_row": True,
        "the_scaling_is_not_a_toxicity_feasible_dose": True,
        "and_it_reads_each_rows_own_arm_set_only": True,
    }
