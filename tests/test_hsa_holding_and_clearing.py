"""Holding versus clearing, and where this line's robustness lives."""

from canine_dsp import hsa_holding_and_clearing as C
from canine_dsp import hsa_horizon as H


def test_the_headline_is_a_clearing_field_and_there_is_no_holding_figure_beside_it():
    out = C.audit()
    assert out["headline_is_a_clearing_field"]
    assert not out["holding_figure_in_STORED"], (
        "a margin has appeared in STORED: a rate while dosing may not stand where the clearing "
        "field stands")


def test_clearance_is_monotone_in_the_one_uncertain_input_and_zero_without_it():
    rows = C.CLEARANCE_AGAINST_THE_ONE_UNCERTAIN_INPUT
    values = [rows[k] for k in sorted(rows)]
    assert values == sorted(values)
    assert rows[0.00] == 0.0, "the clearing layer has no redundancy for the activator"


def test_the_vaccine_cannot_substitute_for_it():
    assert C.audit()["best_the_vaccine_can_recover_alone"] < 0.05


def test_the_margin_layer_survives_what_the_clearing_layer_does_not():
    out = C.audit()
    assert out["margin_with_the_activator_removed"] > 0.4
    assert out["clearance_with_the_activator_removed"] < 0.01


def test_the_stage_matching_check_names_both_cohorts():
    s = C.THE_STAGE_MATCHING_CHECK
    assert "9815908" in s["the_answer_and_it_is_a_structural_pass"]
    assert "9728473" in s["the_answer_and_it_is_a_structural_pass"]
    assert "10632367" in s["and_the_stage_effect_runs_the_OTHER_WAY_here"]


def test_the_one_pooled_kill_has_its_removal_cohort_recorded():
    p = C.POOLED_KILLS_AND_THEIR_REMOVAL_COHORTS
    assert "block_ratio" in p["the_one_pooled_kill_on_this_line"]
    assert "REMOVAL EXPERIMENT" in p["the_removal_cohort_exists_and_the_prior_spans_it"]
    assert C.audit()["pooled_kills"] == 1


def test_the_clearing_threshold_is_expressed_against_this_line_s_own_bar():
    t = C.THE_CLEARING_THRESHOLD
    assert t["clearing_threshold_in_units_of_growth"] > t["holding_threshold_in_units_of_growth"]
    lo, hi = t["clearing_threshold_5_to_95"]
    assert lo < t["clearing_threshold_in_units_of_growth"] < hi
    assert "504 days" in t["and_the_relay_is_right_that_the_window_is_what_sets_it"]


def test_a_second_mechanism_is_monotone_in_both_directions():
    rows = C.A_SECOND_MECHANISM_CARRYING_PART_OF_THE_SHARE
    for share in sorted(rows):
        values = [rows[share][k] for k in sorted(rows[share])]
        assert values == sorted(values)
    for activator in (0.0, 0.5, 1.0):
        column = [rows[f][activator] for f in sorted(rows)]
        assert column == sorted(column)


def test_three_quarters_is_what_closes_the_agent_absent_case():
    rows = C.A_SECOND_MECHANISM_CARRYING_PART_OF_THE_SHARE
    assert rows[0.25][0.0] < 0.05          # a quarter share is nearly worthless there
    assert rows[0.75][0.0] > 0.6           # three quarters is not


def test_no_two_kill_inputs_trace_to_one_measurement():
    g = C.GROUPED_BY_INPUT_NAME_NOT_BY_AGENT
    assert g["so_the_additivity_requirement_is_not_an_artefact_of_double_charging"] is True
    inputs = g["this_line_s_three_immune_agents_and_their_inputs"]
    assert "9815908" in inputs["macrophage activator"]
    assert "136/235" in inputs["vaccine"]
    assert "NOT A KILL" in inputs["checkpoint antibody"]


def test_the_vaccine_is_capped_and_that_explains_why_it_cannot_substitute():
    d = C.THE_CEILING_DISCRIMINATOR_RUN_ON_THIS_LINE_S_OWN_TWO_AGENTS
    assert d["vaccine"]["gain_exceeds_dosing"] is False
    assert d["macrophage activator"]["gain_exceeds_dosing"] is True
    assert C.audit()["best_the_vaccine_can_recover_alone"] < 0.05


def test_neither_candidate_second_mechanism_qualifies_as_derived_today():
    c = C.THE_TWO_CANDIDATES_CLASSIFIED
    for name in ("alpha radioligand", "epigenetic inhibitor (KDM2B / GSK-J4)"):
        assert c[name]["can_it_carry_0_75_of_the_activator_s_kill"] is False
    assert c["alpha radioligand"]["kind"] == "TIME-DERIVED"
    assert c["epigenetic inhibitor (KDM2B / GSK-J4)"]["kind"] == "RESPONSE-DERIVED"
    assert "NEITHER DOES" in C.THREE_KINDS_OF_EVIDENCE_NOT_TWO[
        "and_it_overturns_what_this_module_said_an_hour_ago"]


def test_the_toxicity_cap_is_one_serious_event_in_three_in_every_module():
    from canine_dsp import hsa_optimize, hsa_toxicity
    for module in (hsa_optimize, hsa_toxicity, H):
        assert module.BUDGET == 0.33, (
            f"{module.__name__}.BUDGET is {module.BUDGET}: the project's standing instruction is "
            "one serious event in three, and a looser cap sits under every margin")
    assert C.THE_CAP_IS_THE_ONE_WES_SET["this_line_s_value"] == 0.33


def test_no_mortality_row_is_a_point_estimate_and_none_enters_at_zero():
    import numpy as np
    from canine_dsp import hsa_net_survival as N
    rng = np.random.default_rng(3)
    for row in N.DEATH_RISKS:
        draws = N._rate_draws(row, rng, 20_000)
        assert draws.min() >= 0.0
        assert draws.std() > 0.0, f"{row['agent']} is carried as a point estimate"
        if row.get("n") == 0 or row.get("deaths") == 0:
            assert draws.mean() > 0.0, f"{row['agent']} enters at zero"


def test_the_zero_event_posteriors_reach_most_of_their_own_ceiling():
    rows = C.ZERO_EVENT_ROWS_ARE_ALREADY_DISTRIBUTIONS["the_posteriors_against_their_own_ceilings"]
    for label, r in rows.items():
        assert r["posterior_mean"] < r["posterior_95th"] < r["rule_of_three"], label
        assert r["posterior_95th"] / r["rule_of_three"] > 0.85, label


def test_the_negative_result_is_carried_as_a_bound_not_as_a_nil():
    r = C.THE_NEGATIVE_RESULT_S_OWN_RESOLUTION
    assert "19175734" in r["the_trial"]
    assert "bound" in r["so_the_honest_statement"]
    assert "N-telopeptide" in r["and_the_trial_shows_the_DRUG_HIT_ITS_TARGET"]


def test_the_route_matrix_does_not_contain_the_dog_s_remaining_lifespan():
    from canine_dsp import hsa_deterministic_closure as D
    numbers = [r.number for r in D.ROUTES]
    assert 11 not in numbers, "a fact about the dog has entered the escape matrix"
    assert len(D.ROUTES) == 16


def test_no_hazard_is_built_at_import():
    import inspect
    from canine_dsp import hsa_net_survival as N
    source = inspect.getsource(N)
    top_level = [line for line in source.splitlines()
                 if line and not line[0].isspace() and "rng" in line and "def " not in line]
    assert not top_level, f"a generator is used at module level: {top_level}"


def test_immune_competence_is_a_parameter_of_the_patient_model():
    p = H.draw(500, 7)
    assert "immune_competence" in p
    # symmetric about 1.0: a one-sided discount double-counts a clinically derived figure
    assert 0.75 <= p["immune_competence"].min() and p["immune_competence"].max() <= 1.25
    assert abs(float(p["immune_competence"].mean()) - 1.0) < 0.02
    assert H.MACROPHAGE_SENSITIVITY == 0.5


def test_route_10_is_marked_superseded_and_still_visible():
    from canine_dsp import hsa_deterministic_closure as D
    row = [r for r in D.ROUTES if r.number == "10"]
    assert len(row) == 1, "the row must stay so the enumeration is not silently shortened"
    assert "SUPERSEDED AS A ROUTE" in row[0].note


def test_the_clearing_figure_is_reported_across_the_competence_range():
    r = C.IMMUNE_COMPETENCE_IS_NOW_IN_THE_PATIENT_MODEL["the_result_across_the_range"]
    assert r[1.0] > r[0.875] > r[0.75] > r[0.625] > r[0.5]
    assert r[1.0] - r[0.5] > 0.14
    stored = H.STORED["recommended"]["host_immune_competence"]
    # the one-sided form is kept only as the superseded column; the live sweep is symmetric
    assert stored["cleared as swept U(0.75, 1.25)"] == 0.650
    assert H.STORED["recommended"][
        "the_ten_year_figure_is_a_function_of_five_assumptions"]["independent_assumptions"] == 5
    assert 0.75 <= H.draw(400, 5)["immune_competence"].min()


def test_no_kill_on_this_line_rests_on_a_permitted_endpoint():
    rows = C.EVERY_KILL_ON_THIS_LINE_AGAINST_THAT_LIST
    assert len(rows) == 6
    assert not any(r["admissible for a depth of kill"] for r in rows.values()), (
        "if a kill becomes admissible, say which cytotoxic magnitude licensed it")
    assert "10850295" in rows["macrophage activator"][
        "the partial exception, stated at its real strength"]


def test_the_two_kinds_of_uncertainty_are_split_and_both_numbers_recorded():
    d = C.THE_PUBLISHED_FIGURE_MIXES_TWO_KINDS_OF_UNCERTAINTY
    got = d["decomposed_properly"]
    assert got["SHARE OF DOGS that clear, epistemic axes at their medians"] > got[
        "both swept together, what is published today"]
    assert "immune_competence" in " ".join(d["the_split_on_this_line"][
        "aleatory, properties of the dog"])


def test_the_blended_figure_is_withdrawn_and_the_pair_replaces_it():
    stored = H.STORED["recommended"]["host_immune_competence"]
    assert stored["DO_NOT_QUOTE_THE_BLENDED_FIGURE"] == 0.650
    assert stored["share_of_dogs_that_clear_at_central_beliefs"] == 0.880
    assert stored["confidence_in_the_inputs_for_a_central_dog"] == 0.676
    assert "9 dogs in" in stored["share_of_dogs_as_a_count"]
    w = C.THE_BLENDED_FIGURE_IS_WITHDRAWN
    assert "do not multiply" in w["so_0_577_goes_away_entirely"]


def test_the_one_missing_number_is_named_with_its_three_arguments():
    t = C.THE_WHOLE_CLEARING_CLAIM_TURNS_ON_ONE_NUMBER_FOR_ONE_AGENT
    assert len(t["three_independent_arguments_converged_on_it_tonight"]) == 3
    assert "1.403" in t["what_the_number_would_have_to_be"]


def test_the_competence_penalty_is_centred_on_the_trials_own_dogs():
    e = C.THE_CLINICAL_OUTCOME_EXEMPTION
    moved = e["the_figure_moved_twice_and_the_record_says_why"]
    assert moved["before"] == moved["after the exemption"] == 0.650
    assert moved["under the one-sided penalty"] == 0.577
    assert "9 dogs in every 10" in e["the_pair_to_quote_now"]["as a count"]


def test_the_competence_response_is_monotone_so_nothing_was_re_selected():
    r = C.THE_CORNER_WAS_NOT_RE_SELECTED
    assert "no search inside it" in r["it_cannot_arise_in_this_line_s_clearing_layer"].replace(
        "There is no search", "no search")
    stored = H.STORED["recommended"]["host_immune_competence"]
    assert (stored["cleared at competence 0.75"] < stored["cleared at competence 1.00"]
            < stored["cleared at competence 1.25"])


def test_the_gate_and_the_early_curve_use_the_same_standard_of_care_median():
    """The gate read a disease-free interval while the record said median survival. One function
    was corrected and the other was not; this fails if they diverge again."""
    import inspect
    from canine_dsp import hsa_net_survival as N
    source = inspect.getsource(N)
    # strip comment lines: the fix's own explanatory comment quotes the old call, and a check that
    # matches prose rather than code is the text-keyed guard this line already banned once
    code = "\n".join(line for line in source.splitlines()
                     if not line.lstrip().startswith("#"))
    assert "rng.uniform(110.0, 140.0" not in code, (
        "the disease-free interval is back in a comparator path")
    assert source.count("rng.uniform(*STANDARD_OF_CARE_MEDIAN_DAYS") == 3, (
        "every comparator path must read the corrected median survival")


def test_no_cohort_implies_an_impossible_regrowth():
    d = C.THE_IMPOSSIBLE_REGROWTH_DIAGNOSTIC["run_here"]
    assert d["share of 200,000 draws where treated regrowth exceeds the untreated bar"] == 0.0
    assert d["implied regrowth under the induction block, median"] < d["untreated bar, median"]


def test_the_growth_bar_is_a_burden_to_death_traverse():
    b = C.THE_BAR_IS_IMMUNE_BY_CONSTRUCTION
    assert "log_death" in b["why_this_line_s_growth_bar_does_not_have_it"]
    p = H.draw(200, 11)
    assert "log_death" in p, "the lethal burden must be an explicit parameter for this to hold"


def test_the_gate_assertions_are_one_sided_on_the_gate_s_definition():
    """A recomputed threshold tracks the model; a one-sided bound resists being tuned towards."""
    import inspect
    import tests.test_hsa_net_survival as T
    source = inspect.getsource(T.test_the_recorded_programme_passes_against_both_real_comparators)
    assert 'result["net_survival_median"] > 0.0' in source
    assert 'result["share_better_than_the_comparator"] > 0.95' in source
    assert 'result["alive_under_the_comparator"] > 0.08' in source


def test_every_selected_extreme_is_biased_in_the_safe_direction():
    sel = C.A_MAXIMUM_OVER_NOISY_ESTIMATES_IS_BIASED_UPWARD["where_this_line_selects"]
    for description in sel.values():
        assert "CONSERVATIVE" in description, (
            "a selected extreme that flatters the programme has appeared; say which quantity it is "
            "and whether it is a benefit or a harm")


def test_a_hold_cannot_reach_ten_years_on_this_line_either():
    d = C.WHY_A_HOLD_CANNOT_REACH_TEN_YEARS_HERE_EITHER["what_ten_years_demands_on_THIS_line"]
    required = d["kappa_required_for_a_TEN_YEAR_GAIN"]
    delivered = C.THE_CLEARING_THRESHOLD["clearing_threshold_in_units_of_growth"]
    # one-sided on the arithmetic, not on a stored figure: the window against the horizon
    assert required > delivered * 3, (
        "a hold now reaches within a factor of three of the ten-year requirement; if the window or "
        "the kill changed, say which, because this is the reason the path must clear and stop")
    assert abs(required - 3650.0 / 504.0) < 0.01


def test_the_two_early_detection_findings_name_the_quantity_each_moves():
    t = C.WHY_A_HOLD_CANNOT_REACH_TEN_YEARS_HERE_EITHER[
        "THE_TWO_EARLY_DETECTION_FINDINGS_ARE_NOT_IN_CONFLICT"]
    text = t["which_quantity_each_one_moves"]
    assert "BURDEN" in text and "KILL RATE" in text
    assert "Both are true at once" in text
