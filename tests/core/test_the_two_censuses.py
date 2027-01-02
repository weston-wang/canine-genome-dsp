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
import re

PKG = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"
CORE = PKG / "core"
TESTS = pathlib.Path(__file__).resolve().parents[1]

ANALYSES_WHOSE_ONLY_CONSUMER_IS_A_GUARD = {
    "one_measurement_one_rate.py::audit",
    "full_ledger.py::summary",
    "escape_by_escape.py::summary",
    "durable_regimen.py::organ_loads",
    "declare_the_axis.py::summary",
    "arrest_then_senolytic.py::brain_tissue",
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

def _aliases(text: str, stem: str) -> set[str]:
    """Every local name bound to the module `stem` here, under any import form -- relative ones
    included, because `from . import radiation_depth as rd` is how this package imports."""
    out: set[str] = set()
    for n in ast.walk(ast.parse(text)):
        if isinstance(n, ast.ImportFrom):
            for a in n.names:
                if a.name == stem:
                    out.add(a.asname or a.name)
        elif isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[-1] == stem:
                    out.add(a.asname or a.name.split(".")[-1])
    return out


def _imports_the_name(text: str, stem: str, name: str) -> bool:
    for n in ast.walk(ast.parse(text)):
        if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[-1] == stem:
            if any(a.name == name for a in n.names):
                return True
    return False


def _census() -> tuple[set[str], set[str]]:
    """NAMES ARE RESOLVED PER FILE WHERE THEY COLLIDE.

    A bare occurrence count hides a collision: this package defines `worst_margin` in seven modules
    and `summary` in five, so ONE call made the other six look used. For a name defined in more than
    one module, a use counts only where the referring file binds THAT module (under any alias) or
    from-imports the name from it. Twelve names were hidden this way, six of them called by nothing
    at all. Unique names keep the cheap global count, which cannot collide.
    """
    prod = {p: p.read_text() for p in PKG.rglob("*.py")}
    tests = {p: p.read_text() for p in TESTS.rglob("*.py")}
    core_files = sorted(CORE.rglob("*.py"))
    texts = {f: prod[f] for f in core_files}

    defined: dict[str, list] = {}
    for f in core_files:
        for n in ast.parse(texts[f]).body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                defined.setdefault(n.name, []).append(f)

    only_a_guard: set[str] = set()
    frozen: set[str] = set()
    for f in core_files:
        if f.name == "__init__.py":
            continue
        text = texts[f]
        tree = ast.parse(text)
        consts = {n.targets[0].id for n in tree.body
                  if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                  and n.targets[0].id.isupper()}
        for n in tree.body:
            if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not n.name.startswith("_"):
                name = n.name
                if len(defined.get(name, ())) > 1:
                    aliases = {p: _aliases(t, f.stem) for p, t in {**prod, **tests}.items()}
                    elsewhere = sum(
                        1 for p, t in prod.items() if p != f and (
                            _imports_the_name(t, f.stem, name)
                            or any(re.search(rf"\b{re.escape(a)}\.{re.escape(name)}\b", t)
                                   for a in aliases[p])))
                    in_tests = sum(
                        1 for p, t in tests.items() if (
                            _imports_the_name(t, f.stem, name)
                            or any(re.search(rf"\b{re.escape(a)}\.{re.escape(name)}\b", t)
                                   for a in aliases[p])))
                    own = len(re.findall(rf"\b{re.escape(name)}\b", text))
                else:
                    elsewhere = (sum(t.count(name) for p, t in prod.items() if p != f))
                    in_tests = sum(t.count(name) for t in tests.values())
                    own = text.count(name)
                if elsewhere == 0 and own <= 1 and in_tests > 0:
                    only_a_guard.add(f"{f.name}::{name}")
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


#: Public functions that NOTHING calls -- not production, not a test -- and that the consumer census
#: could not see because another module defines the same name and its call made these look used.
#: Each is a presentation rollup ("everything the write-up quotes, from one place"), so no verdict
#: moves; what moved is that the census was blind to them. Checked and NONE carries a derived
#: quantity the model still takes as assumed, which is the case that would have been a repair.
UNCALLED_BECAUSE_A_NAME_COLLISION_HID_THEM = {
    "delivery_budget.py::table",
    "derived_rates.py::table",
    "edge_monte_carlo.py::report",
    "genotype_tiered_durability.py::summary",
    "independent_mechanism.py::report",
    "two_toxicity_tables.py::summary",
}


def _uncalled_where_a_name_collides() -> set[str]:
    """The same resolution, reporting the names nothing calls AT ALL.

    Kept separate from the main consumer guard because that guard also counts occurrences globally
    and is therefore blind in exactly this way: these six were invisible to it.
    """
    prod = {p: p.read_text() for p in PKG.rglob("*.py")}
    tests = {p: p.read_text() for p in TESTS.rglob("*.py")}
    core_files = sorted(CORE.rglob("*.py"))
    defined: dict[str, list] = {}
    for f in core_files:
        for n in ast.parse(prod[f]).body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                defined.setdefault(n.name, []).append(f)
    out: set[str] = set()
    for name, files in defined.items():
        if len(files) < 2:
            continue
        for f in files:
            own = len(re.findall(rf"\b{re.escape(name)}\b", prod[f]))
            if own > 1:
                continue
            reached = False
            for p, t in {**prod, **tests}.items():
                if p == f:
                    continue
                if _imports_the_name(t, f.stem, name) or any(
                        re.search(rf"\b{re.escape(a)}\.{re.escape(name)}\b", t)
                        for a in _aliases(t, f.stem)):
                    reached = True
                    break
            if not reached:
                out.add(f"{f.name}::{name}")
    return out


def test_a_name_collision_does_not_hide_an_uncalled_function():
    undeclared = sorted(_uncalled_where_a_name_collides()
                        - UNCALLED_BECAUSE_A_NAME_COLLISION_HID_THEM)
    assert not undeclared, (
        "nothing calls these, and a same-named function elsewhere made them look used. Wire each in, "
        "delete it, or declare it:\n  " + "\n  ".join(undeclared))


def test_the_resolver_bites_on_a_planted_collision():
    """The collision defect planted directly: a function nothing calls, sharing its name with one
    that is called everywhere. Under a global occurrence count it is invisible."""
    import canine_dsp.core.log_kill as victim

    path = pathlib.Path(victim.__file__)
    original = path.read_text()
    colliding = "summary"   # defined in five modules already, and called in several
    try:
        path.write_text(original + f"\n\ndef {colliding}():\n    return 1.0\n")
        found = _uncalled_where_a_name_collides()
        assert f"log_kill.py::{colliding}" in found, (
            "the resolver did not bite on a function hidden behind a name defined in five other "
            "modules -- which is the whole defect it exists for")
    finally:
        path.write_text(original)


def test_no_guard_rigs_a_quantity_that_is_frozen_at_import():
    """THE CHECK THAT MAKES THE 56 FROZEN DEFAULTS SAFE TO LEAVE ALONE.

    Another line found its survival gate reading a frozen copy of the very input its gate test varies:
    setting that input to zero left the answer unchanged, so the rig was silently ignored and the gate
    passed a programme it should have failed. Here the two sets are disjoint -- every constant a guard
    rigs is read INSIDE a function, and nothing in a default argument is rigged -- and that is asserted
    rather than claimed, because the moment the sets intersect a planted fault stops biting.
    """
    rigged = set()
    for p in TESTS.rglob("*.py"):
        text = p.read_text()
        rigged.update(re.findall(r"\b[A-Za-z_]+\.([A-Z][A-Z_0-9]{2,})\s*=(?!=)", text))
    frozen_constants = {entry.split("::")[2] for entry in CONSTANTS_FROZEN_INTO_A_DEFAULT_ARGUMENT}
    overlap = sorted(rigged & frozen_constants)
    assert not overlap, (
        "a guard moves a constant that is bound into a default argument, so the rig is ignored and the "
        "guard passes whatever it is shown: " + ", ".join(overlap))
    assert rigged, "the scan found no rigged constant at all, so it is reading nothing"


#: Public METHODS on core classes that nothing references. The census above walks module level only,
#: so 62 class methods were never examined at all -- and this module has had the defect before
#: (`survivable.Load.is_measured`, defined and read by nothing). Each entry says what it is, because
#: an accessor nobody needs and an EVIDENCE GRADE nobody consumes are different findings.
UNREFERENCED_METHODS_ON_CORE_CLASSES = {
    # Plain accessors: a dict view and two set/tuple helpers. Nothing rests on them.
    "chosen_programme.py::Programme.decisions",
    "evidence.py::Registry.for_population",
    "regimen.py::Regimen.axes_covered",
    "regimen.py::Regimen.vertical_pairs",
    "schedule_coherence.py::Schedule.grants_gain",
    # THE TWO THAT MATTER, and neither moves a verdict only because nothing reads them:
    # `reaches_persisters` is a predicate about a real escape -- whether any agent is not
    # division-gated and so reaches a cell that has stopped dividing. The persister row is closed
    # elsewhere, by name, on the proteasome inhibitor (arrest_not_kill), so the verdict does not
    # depend on this; but a predicate written for that escape and consulted nowhere is the shape
    # this project calls a caveat that changes no number.
    "regimen.py::Regimen.reaches_persisters",
    # `derived` distinguishes a MEASURED backing from an assumed one -- an evidence grade. The
    # grading that reaches verdicts lives in coverage_assessment, which reads `backing` directly,
    # so this one is a second spelling of a live idea rather than the live one.
    "survivable.py::Load.derived",
}


def _unreferenced_methods() -> set[str]:
    """Public methods on core classes that nothing anywhere refers to by attribute.

    Kept deliberately crude -- a bare `.name` match across the package -- because a method can be
    reached through any instance, so resolving the owner is not possible from the text. A crude
    check that OVER-reports is the safe direction here; the census above is the one that must be
    precise, because it is the one whose clean result would be trusted.
    """
    prod = {p: p.read_text() for p in PKG.rglob("*.py")}
    tests = {p: p.read_text() for p in TESTS.rglob("*.py")}
    out: set[str] = set()
    for f in sorted(CORE.rglob("*.py")):
        for n in ast.parse(prod[f]).body:
            if not isinstance(n, ast.ClassDef):
                continue
            for m in n.body:
                if not isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if m.name.startswith("_"):
                    continue
                pattern = rf"\.{re.escape(m.name)}\b"
                if not any(re.search(pattern, t) for t in {**prod, **tests}.values()):
                    out.add(f"{f.name}::{n.name}.{m.name}")
    return out


def test_a_method_on_a_class_is_examined_too():
    """THE CATEGORY THE CENSUS NEVER LOOKED AT. Another line found 29 functions never examined at all
    because of how its list was keyed; here the gap is class methods, 62 of them."""
    undeclared = sorted(_unreferenced_methods() - UNREFERENCED_METHODS_ON_CORE_CLASSES)
    assert not undeclared, (
        "nothing refers to these methods. Wire each in, delete it, or declare it with what it is:\n  "
        + "\n  ".join(undeclared))


def test_the_method_sweep_bites_on_a_planted_method():
    import canine_dsp.core.survivable as victim

    path = pathlib.Path(victim.__file__)
    original = path.read_text()
    planted = "_".join(("zplanted", "method", "nothing", "refers", "to"))
    marker = "\nclass ZPlantedHolder:\n    def " + planted + "(self):\n        return 1.0\n"
    try:
        path.write_text(original + marker)
        assert f"survivable.py::ZPlantedHolder.{planted}" in _unreferenced_methods(), (
            "the method sweep did not bite on a planted method")
    finally:
        path.write_text(original)


def test_a_planted_fault_rigs_in_the_direction_that_must_flip_the_verdict():
    """THE CHEAP RULE: A RIG ONLY TESTS SOMETHING IF IT COULD HAVE CHANGED THE ANSWER.

    From the lymph node line, which first rigged its death cap TIGHTER and proved nothing -- a
    programme already failing keeps failing. Every rig in this suite is checked here for shape: it
    must assert that the answer DIFFERS between the two settings, not merely that it is still wrong.
    The guard that rigs a LIMIT rather than an agent is the one at risk, and on this line that is the
    lens planning constraint, which asserts clears True against False and a charge of zero against a
    positive one -- a flip in both directions.
    """
    lens = (TESTS / "core" / "test_the_condition_is_not_prose.py").read_text()
    assert 'adopted_clears == "True" and dropped_clears == "False"' in lens, (
        "the lens rig must assert the verdict FLIPS between the two settings; asserting that it still "
        "fails either way would prove nothing"
    )
    assert "float(adopted_charge) == 0.0 < float(dropped_charge)" in lens, (
        "and that the charge moves with it, so the flip is not cosmetic"
    )
    # THE SECOND RIG ON THIS LINE, REGISTERED RATHER THAN EXEMPTED. It collapses the radiosensitivity
    # interval to a point and asserts the outputs DIFFER, which is the shape this guard demands: a rig
    # that narrowed the interval and asserted the rows still failed would prove nothing, which is the
    # lymph node line's own mistake. Its direction is the one that must change the answer, because a
    # consumer of an interval cannot report the same thing when the interval has no width.
    perturb = (TESTS / "core" / "test_the_store_is_what_was_reported.py").read_text()
    # The needle is BUILT rather than written, because writing it would make this file match the rig
    # regex below -- this line's own recurring defect, a guard that keys on text and matches its own
    # source. Found here for the second time, which is why it is built and not quoted.
    needle = "thm." + "ADMISSIBLE_ALPHA_PER_GY" + " = (0.30, 0.30)"
    assert needle in perturb, (
        "the perturbation rig must collapse the interval, not merely shift it"
    )
    assert "inert = [n for n in readers if wide[n] == point[n]" in perturb, (
        "and it must assert the outputs DIFFER between the two settings rather than that they are "
        "still wrong at both"
    )
    restore = "finally:\n        thm." + "ADMISSIBLE_ALPHA_PER_GY" + " = original"
    assert restore in perturb, (
        "a rig that does not restore the constant leaks into every later test in the session"
    )

    rigs = [p for p in (TESTS / "core").rglob("*.py")
            if re.search(r"\b[a-z_]+\.[A-Z][A-Z_0-9]{2,}\s*=(?!=)", p.read_text())]
    assert sorted(p.name for p in rigs) == [
        "test_the_condition_is_not_prose.py", "test_the_store_is_what_was_reported.py"], (
        "a new guard rigs a constant; check it rigs in the direction that must flip the verdict, then "
        f"add it here: {[p.name for p in rigs]}")


def test_the_growth_bar_is_declared_once_and_no_module_re_declares_it():
    """Relayed from the lymph node line, whose kill floor was eleven literals in eleven modules -- all
    equal, so nothing had broken, and the failure mode is that a correction in one leaves ten stale.

    THE SAME DEFECT WAS HERE IN ITS SHARPEST FORM: four modules declared the growth bar and three said
    in their own comments that they were the one place. A comment asserting singularity is not
    singularity, and four such comments are worse than none because each stops the next reader looking.

    AST-KEYED, NOT TEXT-KEYED, which is this branch's own rule after a guard of its own matched its own
    source twice in one night. It also catches the sub-kind a module-constant census would have buried:
    a DEFAULT ARGUMENT holding the bar is a worse copy than a constant, because it is invisible at every
    call site and a stale one supplies the old number silently.
    """
    import ast
    import pathlib

    from canine_dsp.core import catalogue as cat

    bar = cat.GROWTH_PER_DAY
    root = pathlib.Path(cat.__file__).parent
    offenders: list[str] = []
    for path in sorted(root.glob("*.py")):
        if path.name == "catalogue.py":
            continue  # the one place, by design
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            # A module-level or class-level constant holding the bar.
            if isinstance(node, ast.Assign):
                for value in ([node.value] if not isinstance(node.value, ast.Tuple)
                              else list(node.value.elts)):
                    if isinstance(value, ast.Constant) and value.value == bar:
                        names = [t.id for t in node.targets if isinstance(t, ast.Name)]
                        if names:
                            offenders.append(f"{path.name}: {names[0]} = {bar}")
            # A default argument holding the bar.
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for default in list(node.args.defaults) + list(node.args.kw_defaults):
                    if isinstance(default, ast.Constant) and default.value == bar:
                        offenders.append(f"{path.name}: {node.name}(... = {bar})")

    assert not offenders, (
        "the growth bar is declared once, in catalogue, and read everywhere else; each of these is a "
        "copy that a correction to the bar would leave stale while every guard compared a module "
        f"against its own copy: {offenders}")

    # And the reading still agrees everywhere, which is what makes this a latent defect rather than a
    # live one -- stated so that a future pass does not read a clean guard as "nothing was wrong".
    from canine_dsp.core import adjuvant_route as ar
    from canine_dsp.core import arrest_not_kill as ak
    from canine_dsp.core import radiation_depth as rd
    assert rd.GROWTH_PER_DAY == ak.BRAIN_BAR_PER_DAY == ar.BRAIN_BAR_PER_DAY == bar
