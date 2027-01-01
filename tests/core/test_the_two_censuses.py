"""TWO CENSUSES KEPT AS DATA, WITH THE CHECK BITING ON ADDITIONS.

Both came from the spleen line, as REASONING; not one of its figures is used here.

CENSUS ONE, THE ANALYSIS NOTHING BUT A GUARD CALLS. This line already enumerates its public names
from the parse tree rather than from the report (tests/core/test_every_field_has_a_consumer.py), so
it does not have the hole that census was written to find. But it passes anything a TEST calls, and
a function reachable only from a test is a NOTE, not a verdict -- which is exactly the defect found
on this line when the eye charge turned out to be called by a test and an axis declaration alone.
THE SCOPE OF THAT CATEGORY IS 119 FUNCTIONS, NOT ONE. Most are legitimate: a one-off analysis whose
finding went into a numbered status section and whose value to the record is the finding. So the
census is DATA, not a list of faults, and the guard bites on an ADDITION: a newly test-only public
function must be declared here, with the session that added it saying whether it is an analysis or
an unconnected repair.

CENSUS TWO, A CONSTANT FROZEN INTO A DEFAULT ARGUMENT. `def f(x=MODULE_CONSTANT)` binds at
definition time, so the value cannot be moved once the module is imported -- the same false negative
as a memoised verdict, with no cache anywhere. HOW FAR IT ACTUALLY BITES, stated rather than
implied: an ordinary EDIT to the constant does move it, because the module is imported afresh next
run. It bites only where something reassigns the constant at RUNTIME, and exactly one place in this
repository does (the planted-fault guard of the consumer census). So these 56 are a LATENT defect,
not a live one -- which is the honest reading, and is why they are recorded rather than rewritten.
The one place it was live, the lens constraint, is already repaired by reading the constant inside
the function, and its guard runs the verdict in a SUBPROCESS each way for this reason.
"""

import ast
import pathlib

PKG = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"
CORE = PKG / "core"
TESTS = pathlib.Path(__file__).resolve().parents[1]

ANALYSES_WHOSE_ONLY_CONSUMER_IS_A_GUARD = {
    "a_course_has_a_length.py::does_a_slower_tumour_help",
    "a_course_has_a_length.py::does_the_budget_take_a_course_length",
    "all_sites.py::clodronate_into_the_fluid",
    "all_sites.py::soft_organs_by_stratum",
    "all_sites.py::the_fluid_rows_at_both_ends_of_the_dose_reading",
    "all_sites.py::the_open_sites_with_the_forward_pair",
    "arrest_not_kill.py::bar_under_arrest_with_a_quiescent_fraction",
    "arrest_not_kill.py::it_cannot_touch_the_clearance_question",
    "brain_end_to_end.py::the_fluid_inside_the_skull_cheaper_than_ten_sessions",
    "brain_end_to_end.py::the_operation_decided_by_net_survival",
    "brain_end_to_end.py::without_the_operation",
    "breed_wide_durability.py::induction_profiles",
    "breed_wide_durability.py::maintenance_profiles",
    "buildable.py::lomustine_programme",
    "buildable.py::minimum_car_potency",
    "buildable.py::potency_grid",
    "combination_search.py::closing_combos",
    "combination_search.py::multiplier_needed",
    "combination_search.py::per_escape_prescription",
    "cycled_regimen.py::continuous_days_to_clear",
    "cycled_regimen.py::debulk_saving",
    "delivery.py::obtainable_routes",
    "delivery.py::routes_defeating_efflux",
    "delivery_budget.py::best_route",
    "delivery_budget.py::how_many_sessions_the_budget_affords",
    "delivery_budget.py::how_much_proteasome_exposure_the_budget_affords",
    "delivery_budget.py::repeatable_convection_catheter",
    "derived_not_blank.py::donor_immune_effect_on_the_marrow_row",
    "derived_not_blank.py::the_fluid_row_across_the_derivation",
    "derived_not_blank.py::the_primed_donor_on_the_marrow_row",
    "derived_not_blank.py::the_second_drug_reaches_the_fluid_or_not",
    "derived_not_blank.py::the_split_back_tested_on_the_cleared_mice",
    "derived_rates.py::best_programme_joint",
    "derived_rates.py::clodronate_hepatic_load",
    "derived_rates.py::slope_sensitivity",
    "every_version_of_the_cns.py::the_comparison",
    "holding_against_clearing.py::decompose_the_holding_count",
    "interaction_and_states.py::additivity_sweep",
    "interaction_and_states.py::where_a_latent_state_model_WOULD_matter",
    "interaction_and_states.py::why_not_lotka_volterra",
    "lineage_receptor.py::against_the_marrow_requirement",
    "log_kill.py::a_time_derived_rate_is_capped_at_its_own_CEILING",
    "log_kill.py::can_screening_rescue_a_row",
    "log_kill.py::classify_the_metabolic_candidate",
    "log_kill.py::how_much_the_clearance_result_rests_on_the_backbone",
    "log_kill.py::how_the_standard_drug_s_rate_is_actually_derived",
    "log_kill.py::the_brain_compartments",
    "log_kill.py::the_perfused_bar_contradicts_its_own_cohort",
    "maintenance_and_asserted_rates.py::maintenance_both_ways",
    "maintenance_and_asserted_rates.py::which_rates_reach_a_reported_number",
    "marrow_rescue.py::does_the_gate_still_pass",
    "marrow_rescue.py::escapes_charged_to_this_route",
    "metabolic.py::against_the_named_corner",
    "metabolic.py::does_the_new_route_open",
    "metabolic.py::screen_summary",
    "metabolic.py::supplies_the_requirement",
    "metabolic.py::the_canine_time_course",
    "metronomic_bbb_check.py::total_exposure_ratio",
    "mgmt_escape.py::survives_mgmt",
    "microtubule_route.py::edge_closure_thresholds",
    "net_survival.py::debulking_on_its_own_terms",
    "net_survival.py::the_gate_bites",
    "net_survival.py::whole_course_before_and_after",
    "no_share_of_dogs.py::what_the_small_dog_does_to_the_marrow_charge",
    "optimise.py::against_the_enumerated_programme",
    "optimise.py::shadow_prices",
    "other_axes.py::the_one_worth_building",
    "per_compartment_routes.py::the_gate_with_both_routes",
    "presentation.py::occupied_compartments",
    "presentation.py::the_problem_in_one_line",
    "radiation_depth.py::the_other_two_ways_to_meet_the_bar",
    "re_read_the_gate.py::an_absent_organ_must_not_pass",
    "re_read_the_gate.py::the_stale_gate",
    "reachability.py::measured_lineage_sd",
    "reachability.py::regate_with_the_pruned_prior",
    "response_duration.py::duration_table",
    "response_duration.py::resistance_is_covered",
    "schedule_coherence.py::is_coherent",
    "select_on_reaching_zero.py::the_kill_function_reads_the_programmes_agents",
    "sites.py::across_the_range_of_starting_marrow_consumption",
    "sites.py::marrow_site_closed_by_dropping_the_marrow_loading_agent",
    "sites.py::marrow_site_coupled",
    "sites.py::the_growth_bar_is_brain_derived",
    "sites.py::the_heavily_consumed_marrow_state",
    "sites.py::what_carries_the_non_brain_sites",
    "stain_prior.py::how_the_old_line_was_wrong",
    "target_resynthesis.py::agents_refused_by_mechanism",
    "target_resynthesis.py::can_the_model_reproduce_the_measured_response",
    "target_resynthesis.py::open_cell_counts_between_the_two_states",
    "target_resynthesis.py::the_programme_across_the_two_states",
    "ten_year_horizon.py::can_any_site_reach_ten_years_by_holding",
    "ten_year_horizon.py::holding_rows_against_the_ten_year_bar",
    "ten_year_horizon.py::what_would_have_to_be_true",
    "ten_year_horizon.py::which_rows_meet_wes_s_bar",
    "the_anaesthetic_count.py::every_field_in_the_count",
    "the_deeper_resection.py::how_the_residual_was_derived",
    "the_dose_lever.py::what_the_default_moves",
    "the_late_cost_priced.py::a_slope_in_dose_per_fraction_cannot_be_fitted",
    "the_late_cost_priced.py::the_mebendazole_row_priced",
    "the_marrow_graft_restored.py::the_graft_for_budget_and_a_targeted_product_for_depth",
    "the_objective_cannot_see_depth.py::can_the_optimiser_select_a_one_time_intervention",
    "the_objective_cannot_see_depth.py::offer_a_depth_agent",
    "the_objective_cannot_see_depth.py::what_the_objective_reads",
    "the_objective_cannot_see_depth.py::what_the_programme_becomes_under_the_clearing_objective",
    "the_window.py::every_open_row_across_the_window",
    "the_window.py::the_divisor_has_four_definitions",
    "the_window.py::the_older_machinery_on_the_same_test",
    "the_window.py::the_requirement_is_one_over_the_window",
    "the_window.py::what_binds_each_length",
    "time_to_relapse.py::corrected_bars",
    "time_to_relapse.py::is_there_a_clinical_clearing_ENDPOINT_on_this_line",
    "time_to_relapse.py::the_standard_drug_cohorts_SHAPE_rather_than_its_median",
    "tolerable_search.py::derated_kill",
    "tolerable_search.py::regimen_toxicity",
    "treatment_horizon.py::is_curative",
    "treatment_horizon.py::margin_required_for_cure",
    "which_endpoint.py::the_two_uncertainties_are_reported_as_a_pair",
    "which_kill_carries_the_day.py::the_ceiling_at_each_site",
    "which_kill_carries_the_day.py::what_closes_the_three_point_four_per_cent",
}

CONSTANTS_FROZEN_INTO_A_DEFAULT_ARGUMENT = {
    "brain_closing_regimen.py::build::CLODRONATE_ASSUMED_POTENCY",
    "brain_closing_regimen.py::build::HCQ_ASSUMED_POTENCY",
    "brain_closing_regimen.py::build::PARTHENOLIDE_ASSUMED_POTENCY",
    "brain_closing_regimen.py::build::STATIN_ASSUMED_POTENCY",
    "brain_native_regimen.py::build::REFERENCE_POTENCY",
    "brain_native_regimen.py::closes::REFERENCE_POTENCY",
    "brain_native_regimen.py::worst_margin::REFERENCE_POTENCY",
    "breed_wide_durability.py::days_to_clear::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::induction::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::induction_margin::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::maintenance::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::maintenance_margin::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::prmt5_agent::CONSERVATIVE_ACCESS",
    "breed_wide_durability.py::suppresses_second_primary::CONSERVATIVE_ACCESS",
    "delivery_budget.py::procedure_load::SESSIONS",
    "delivery_budget.py::with_the_procedure_charged::SESSIONS",
    "edge_monte_carlo.py::run::N_DRAWS",
    "edge_monte_carlo.py::run::SEED",
    "intraarterial_route.py::build::REFERENCE_POTENCY",
    "intraarterial_route.py::closes::REFERENCE_POTENCY",
    "intraarterial_route.py::worst_margin::REFERENCE_POTENCY",
    "log_kill.py::burden_that_would_clear::LONGEST_DOCUMENTED_DOSING_DAYS",
    "log_kill.py::can_screening_rescue_a_row::LONGEST_DOCUMENTED_DOSING_DAYS",
    "log_kill.py::days_to_clear::LOGS_TO_ONE_CELL",
    "log_kill.py::the_perfused_bar_contradicts_its_own_cohort::RELAPSE_DAYS",
    "microtubule_route.py::build::PAXALISIB_POTENCY",
    "microtubule_route.py::build::REFERENCE_DUTY",
    "microtubule_route.py::build::REFERENCE_POTENCY",
    "microtubule_route.py::build::SAGOPILONE_BRAIN_PLASMA_AUC",
    "net_survival.py::radiation_anaesthesia::SPINE_SHARES_THE_SESSION",
    "net_survival.py::score::HELD_ONLY_SURVIVAL_DAYS",
    "net_survival.py::score::HORIZON_DAYS",
    "net_survival.py::score::PROGRAMME_OF_RECORD",
    "net_survival.py::score_curve::PROGRAMME_OF_RECORD",
    "net_survival.py::score_curve::TIME_GRID_DAYS",
    "net_survival.py::standard_of_care_survival::HORIZON_DAYS",
    "net_survival.py::treatment_death::HORIZON_DAYS",
    "net_survival.py::treatment_death::PROGRAMME_OF_RECORD",
    "net_survival.py::untreated_survival::HORIZON_DAYS",
    "optimise.py::effective_gain::CYCLES",
    "radiation_depth.py::logs_removed::COURSE_OF_RECORD",
    "response_duration.py::days_to_clear::CELLS_PER_CM3",
    "response_duration.py::duration_table::CELLS_PER_CM3",
    "sites.py::derived_bar_verdicts::DEFAULT_FOLDS",
    "sites.py::swept_bar_verdicts::DEFAULT_FOLDS",
    "sites.py::the_growth_bar_is_brain_derived::DEFAULT_FOLDS",
    "sites.py::verdicts::DEFAULT_FOLDS",
    "sites.py::what_carries_the_non_brain_sites::DEFAULT_FOLDS",
    "the_late_cost_priced.py::_late_bed::LATE_ALPHA_OVER_BETA_CENTRAL",
    "the_late_cost_priced.py::the_bed_ceiling_in_late_units::LATE_ALPHA_OVER_BETA_CENTRAL",
    "the_late_cost_priced.py::the_ceiling_in_late_units::LATE_ALPHA_OVER_BETA_CENTRAL",
    "treatment_horizon.py::burden_after::STARTING_BURDEN",
    "treatment_horizon.py::is_curative::TOLERABLE_WINDOW_DAYS",
    "treatment_horizon.py::margin_required_for_cure::STARTING_BURDEN",
    "treatment_horizon.py::margin_required_for_cure::TOLERABLE_WINDOW_DAYS",
    "treatment_horizon.py::outcome::TOLERABLE_WINDOW_DAYS",
}

def _census() -> tuple[set[str], set[str]]:
    texts = {f: f.read_text() for f in sorted(CORE.rglob("*.py"))}
    tests = {p: p.read_text() for p in TESTS.rglob("*.py")}
    outside = {f: f.read_text() for f in PKG.rglob("*.py") if CORE not in f.parents}
    only_a_guard: set[str] = set()
    frozen: set[str] = set()
    for f, text in texts.items():
        if f.name == "__init__.py":
            continue
        tree = ast.parse(text)
        consts = {n.targets[0].id for n in tree.body
                  if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                  and n.targets[0].id.isupper()}
        for n in tree.body:
            if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not n.name.startswith("_"):
                elsewhere = (sum(o.count(n.name) for g, o in texts.items() if g != f)
                             + sum(o.count(n.name) for o in outside.values()))
                in_tests = sum(t.count(n.name) for t in tests.values())
                if elsewhere == 0 and text.count(n.name) <= 1 and in_tests > 0:
                    only_a_guard.add(f"{f.name}::{n.name}")
            for d in list(n.args.defaults) + list(n.args.kw_defaults):
                target = None
                if isinstance(d, ast.Name) and d.id in consts:
                    target = d.id
                elif isinstance(d, ast.Subscript) and isinstance(d.value, ast.Name) \
                        and d.value.id in consts:
                    target = d.value.id
                if target:
                    frozen.add(f"{f.name}::{n.name}::{target}")
    return only_a_guard, frozen


def test_a_newly_test_only_analysis_must_be_declared():
    """Bites on an ADDITION. An analysis is fine; an unconnected repair is not, and the two are told
    apart by a session saying which it is -- which is what being on this list means."""
    only_a_guard, _ = _census()
    undeclared = sorted(only_a_guard - ANALYSES_WHOSE_ONLY_CONSUMER_IS_A_GUARD)
    assert not undeclared, (
        "these public functions are reached only from a test. If one is a REPAIR, wire it into the "
        "computation path; if it is a one-off analysis, add it to "
        "ANALYSES_WHOSE_ONLY_CONSUMER_IS_A_GUARD:\n  " + "\n  ".join(undeclared))


def test_a_newly_frozen_default_argument_must_be_declared():
    _, frozen = _census()
    undeclared = sorted(frozen - CONSTANTS_FROZEN_INTO_A_DEFAULT_ARGUMENT)
    assert not undeclared, (
        "a module constant is bound into a default argument, so it cannot be moved at runtime. Read "
        "it inside the function (`x: float | None = None; x = CONSTANT if x is None else x`) or "
        "declare it:\n  " + "\n  ".join(undeclared))


def test_the_census_does_not_silently_empty():
    """The absence of a finding is not a clean bill. If either census collapses, the walk broke."""
    only_a_guard, frozen = _census()
    assert len(only_a_guard) > 50 and len(frozen) > 20, (
        f"the census walk returned {len(only_a_guard)} and {len(frozen)}; it is reading nothing")


def test_exactly_one_place_reassigns_a_module_constant_at_runtime():
    """WHAT MAKES THE FROZEN DEFAULTS LATENT RATHER THAN LIVE, asserted rather than asserted in prose.

    If a later session starts patching constants at runtime, the 56 frozen defaults become live and
    this guard is the one that says so.
    """
    marker = "set" + "attr("
    reassigns = sorted(p.name for p in list(TESTS.rglob("*.py")) + list(PKG.rglob("*.py"))
                       if marker in p.read_text())
    assert reassigns == ["test_every_field_has_a_consumer.py"], (
        "something now moves a module constant at runtime, which makes every frozen default argument "
        f"a live defect rather than a latent one: {reassigns}")


def test_each_census_bites_on_a_planted_fault():
    """A CLEAN RESULT FROM A SELF-REFERENTIAL SWEEP IS UNPROVEN UNTIL A PLANTED FAULT IS FOUND.

    The lymph node line's uncalled-function detector returned a clean bill across 589 functions and was
    wrong three times running, each time reporting things CLEANER than they were, and each time because
    the tool counted its own description of something as a use of it: a declaration in its notes, a
    mention in a write-up, a single character. This line's own scanner did the same when it matched its
    own source. Both censuses here count occurrences across the package AND the tests, so both are in
    that family by construction -- which is why neither is allowed to pass on a clean sweep alone.

    Both faults are planted in a real core module and removed in a finally block, and the NAMES ARE
    ASSEMBLED FROM PARTS for the same reason the cache scanner's markers are: a literal in this file
    would be counted as a use and the bite would not fire.
    """
    import canine_dsp.core.log_kill as victim

    path = pathlib.Path(victim.__file__)
    original = path.read_text()
    analysis = "_".join(("zplanted", "analysis", "only", "a", "guard", "calls"))
    constant = "_".join(("ZPLANTED", "FROZEN", "CONSTANT"))
    frozen_fn = "_".join(("zplanted", "reads", "a", "frozen", "default"))
    try:
        path.write_text(
            original
            + f"\n{constant} = 3.0\n"
            + f"\n\ndef {analysis}():\n    return 1.0\n"
            + f"\n\ndef {frozen_fn}(x: float = {constant}):\n    return x\n")
        only_a_guard, frozen = _census()
        assert f"log_kill.py::{analysis}" not in only_a_guard, (
            "a function NOTHING calls at all is the other census's business, not this one")
        # Make it test-only the way the real ones are: referenced from a test file and nowhere else.
        probe = pathlib.Path(__file__).with_name("zplanted_probe_test_file.py")
        probe.write_text(f"# {analysis}\n# {frozen_fn}\n")
        try:
            only_a_guard, frozen = _census()
            assert f"log_kill.py::{analysis}" in only_a_guard, (
                "the test-only census did not bite on a function referenced only from a test file")
            assert f"log_kill.py::{frozen_fn}::{constant}" in frozen, (
                "the frozen-default census did not bite on a constant bound into a default argument")
            assert f"log_kill.py::{analysis}" not in ANALYSES_WHOSE_ONLY_CONSUMER_IS_A_GUARD
            assert f"log_kill.py::{frozen_fn}::{constant}" \
                not in CONSTANTS_FROZEN_INTO_A_DEFAULT_ARGUMENT
        finally:
            probe.unlink()
    finally:
        path.write_text(original)
