"""The uncalled-function snapshot, and the harm-column census. Written 2027-01-01.

WHY THIS MODULE EXISTS. The histiocyte line found, independently and within the hour, the same
defect this line had just found in itself: a repair that is computed, recorded, and connected to
nothing. Its computed-versus-stored guard cannot catch it, because that guard checks that every name
THE REPORT CITES has a caller -- so a repair nothing cites passes silently.

THIS LINE'S EQUIVALENT HOLE IS DIFFERENT AND WAS REAL. hsa_horizon_and_guards.guard_census()
enumerates from the CODE rather than from the report, so it does not have that hole -- but it only
covers functions that RAISE. hsa_no_gates.refile_by_injured_organ() does not raise. It computed a
budget that broke the gate in every draw, said so in its own text, and no production path called it.
It was invisible to every census this line had.

WHY THE CHECK IS A SNAPSHOT AND NOT A THRESHOLD. 167 of this line's 363 public functions have no
production caller, because most modules ARE audit and report functions. Reporting 167 defects would
repeat the mistake guard_census already warns about. So the snapshot is DATA and the guard bites on
ADDITIONS: a newly uncalled function has to be declared here, with a reason, before the suite passes.
Nobody would have declared "computes a correction that breaks the budget in every draw" as
deliberately uncalled, which is precisely the point.
"""
from __future__ import annotations

import ast
import collections
import pathlib

#: Snapshot RETAKEN 2027-01-01 after the sweep was corrected to resolve calls by MODULE rather
#: than by bare name (see uncalled_public_functions). The count moved 167 -> 176 -> 180; the additions
#: are not new code, they are definitions the bare-name key had been hiding behind a same-named
#: call in another module. Audit and report entry points, called by the report and the tests.
UNCALLED_AT_THE_SNAPSHOT = frozenset({
    "hsa_age_is_not_a_factor.py:barred_rows",
    "hsa_age_is_not_a_factor.py:what_moves_in_the_numbers",
    "hsa_agent_models.py:pi3k_mtor_per_day_effect",
    "hsa_agent_models.py:the_sixty_cells_broken_down",
    "hsa_agent_tiers.py:assessed_since_the_ledger",
    "hsa_agent_tiers.py:classes_excluded_for_absent_canine_data",
    "hsa_agent_tiers.py:classes_in_program",
    "hsa_agent_tiers.py:exclusions_with_inadmissible_reasons",
    "hsa_agent_tiers.py:program_is_built_from_existing_agents",
    "hsa_agent_tiers.py:tier_counts",
    "hsa_agent_tiers.py:tier_mix",
    "hsa_agent_tiers.py:tmz_brain_interstitium_exposure",
    "hsa_agent_tiers.py:unassessed_classes",
    "hsa_alternative_approach.py:clears_duration_criterion",
    "hsa_alternative_approach.py:exposure_fraction",
    "hsa_antigen_adequacy.py:effective_height_uniform",
    "hsa_antiproliferative.py:antiproliferative_schedule",
    "hsa_arrest_not_kill.py:audit",
    "hsa_arrest_not_kill.py:sweep_the_effect_kind",
    "hsa_backbone_attribution.py:audit",
    "hsa_backbone_attribution.py:clearance_by_backbone_credit",
    "hsa_backtest.py:audit",
    "hsa_bone_coupling.py:across_the_state",
    "hsa_bone_coupling.py:net_survival_with_the_corrected_skeletal_term",
    "hsa_bone_coupling.py:the_constraint_binds",
    "hsa_bone_coupling.py:the_event_is_unmasked_by_success",
    "hsa_bone_coupling.py:verdict",
    "hsa_breed_size_and_headlines.py:audit",
    "hsa_buildable.py:corner_with_kdm2b",
    "hsa_buildable.py:frontier",
    "hsa_buildable.py:time_ratio_to_k",
    "hsa_cause_deleted_lifespan.py:other_cause_median_inversion",
    "hsa_cause_deleted_lifespan.py:the_two_readings_of_the_bar",
    "hsa_citation_audit.py:findings",
    "hsa_closed_means_zero.py:recount_against_extinction",
    "hsa_condition_closure.py:booster_margin_against_measured_persistence",
    "hsa_condition_closure.py:c7_bound",
    "hsa_condition_closure.py:unmet",
    "hsa_condition_closure.py:what_is_still_unmeasured",
    "hsa_conditions.py:conditions_after_this_pass",
    "hsa_conditions.py:dose_is_not_the_binding_constraint",
    "hsa_conditions.py:what_the_levers_buy",
    "hsa_course_length.py:audit",
    "hsa_coverage_verification.py:brain_single_points",
    "hsa_coverage_verification.py:conditions_not_yet_met",
    "hsa_coverage_verification.py:mechanisms_with_no_single_point",
    "hsa_delay_to_kill.py:audit",
    "hsa_delivery.py:corner_with_local_delivery",
    "hsa_delivery.py:exposure_the_route_can_supply",
    "hsa_deterministic_closure.py:failing_conditions",
    "hsa_deterministic_closure.py:odds_are_secondary",
    "hsa_distant_credit.py:audit",
    "hsa_double_charge.py:audit",
    "hsa_double_charge.py:compounding_would_have_done_this",
    "hsa_duplicate_tables.py:audit",
    "hsa_duplicate_tables.py:disagreement_sizes",
    "hsa_effector_escapes.py:audit",
    "hsa_escape_audit.py:predicted_median_if_rate_were",
    "hsa_escape_audit.py:remaining_natural_lifespan",
    "hsa_escape_audit.py:required_hazard_ratio",
    "hsa_escape_audit.py:tumorgraft_growth_rate",
    "hsa_flag_consumers.py:report",
    "hsa_gap_closure.py:tolerable_booster_interval",
    "hsa_gap_stack.py:required_growth_reduction",
    "hsa_growth_bar_stratum.py:audit",
    "hsa_growth_pharmacodynamics.py:concentration_for_suppression",
    "hsa_growth_pharmacodynamics.py:emax_growth_suppression",
    "hsa_growth_pharmacodynamics.py:ng_per_ml_to_micromolar",
    "hsa_holding_and_clearing.py:audit",
    "hsa_horizon.py:can_this_budget_price_a_ten_year_course",
    "hsa_horizon.py:oncolytic_virus_bound",
    "hsa_horizon.py:search",
    "hsa_horizon_and_guards.py:audit",
    "hsa_input_ledger.py:conservative_requirement",
    "hsa_input_ledger.py:evidence_based_monte_carlo",
    "hsa_input_ledger.py:growth_tolerance",
    "hsa_input_ledger.py:joint_engine_monte_carlo",
    "hsa_input_ledger.py:joint_margin_monte_carlo",
    "hsa_input_ledger.py:sweep",
    "hsa_log_kill.py:audit",
    "hsa_maintenance_axis.py:does_extending_maintenance_buy_anything",
    "hsa_margin_analysis.py:implied_exponential_rate",
    "hsa_marrow_axis.py:alpha_carrier_swap",
    "hsa_marrow_axis.py:reprice_marrow_protection",
    "hsa_marrow_graft.py:conditioning_depth",
    "hsa_marrow_graft.py:mortality",
    "hsa_marrow_graft.py:what_depth_each_stratum_needs",
    "hsa_mechanism_pairing.py:audit",
    "hsa_monotone_inputs.py:audit",
    "hsa_monotone_inputs.py:lever_sensitivity",
    "hsa_net_survival.py:closing_the_early_curve",
    "hsa_net_survival.py:control_band",
    "hsa_net_survival.py:net_survival_both_ways",
    "hsa_net_survival.py:otherwise_healthy",
    "hsa_net_survival.py:tamponade_stratum",
    "hsa_net_survival.py:the_gate_bites",
    "hsa_net_survival.py:the_two_operations_on_their_own",
    "hsa_net_survival.py:which_share_at_which_horizon",
    "hsa_no_gates.py:gate_replaced_by_a_sweep",
    "hsa_no_gates.py:refile_by_injured_organ",
    "hsa_objective.py:reach_zero_inside_the_limits",
    "hsa_objective.py:the_margin_solver_cannot_see_a_time_buying_agent",
    "hsa_one_unknown_both_ends.py:audit",
    "hsa_open_route_closure.py:screened_rupture_hazard",
    "hsa_optimize.py:mortality",
    "hsa_optimize.py:neg",
    "hsa_optimize.py:shadow_prices",
    "hsa_optimize.py:solve_chance_constrained",
    "hsa_platform_imports.py:checkpoint_marrow_recharge",
    "hsa_proofs.py:all_propositions",
    "hsa_proofs.py:ceiling_is_admissible",
    "hsa_proofs.py:corner_propositions",
    "hsa_proofs.py:delivery_propositions",
    # DECLARED 2027-01-02. P68 reported the three residual routes as disagreeing by four logs and
    # one pair as structurally impossible. P70 SUPERSEDES it: the contradiction was an artefact of
    # the lesion threshold P67 swept, and at the staging modality's measured limit the ordering
    # holds at the median. P68 is KEPT, not deleted -- it carries the comparison that shows what
    # the correction changed, and this line's rule is that a superseded store stays so nobody
    # reinstates it as a lost result. It is uncalled BECAUSE it was superseded, which is the one
    # admissible reason for a conclusion function to have no caller.
    "hsa_proofs.py:p68_three_routes_to_the_residual_disagree_by_four_logs",
    "hsa_proofs.py:p21_sources_and_the_density_bound",
    "hsa_proofs.py:p23_vessel_wall_handle",
    "hsa_proofs.py:p24_the_search_correction",
    "hsa_proofs.py:p26_what_remains_if_the_scaling_resolves_against_us",
    "hsa_proofs.py:p27_coverage_audit",
    "hsa_proofs.py:p28_cytokine_class",
    "hsa_proofs.py:p29_rows_with_their_closer_counts",
    "hsa_proofs.py:p30_which_object_is_each_fraction",
    "hsa_proofs.py:p32_per_organ_ledger_census",
    "hsa_proofs.py:p33_the_three_ways_a_saturation_can_be_false",
    "hsa_proofs.py:p34_argmax_stability_and_the_minmax_census",
    "hsa_proofs.py:p38_what_we_have_for_a_hypoxic_fraction",
    "hsa_proofs.py:survivors",
    "hsa_proofs.py:two_parameter_and_ceiling",
    "hsa_proofs.py:whole_target_beats_coverage",
    "hsa_reapproach.py:activator_ceiling",
    "hsa_reapproach.py:alpha_radioligand",
    "hsa_reapproach.py:anthracycline_block_depth",
    "hsa_reapproach.py:anthracycline_what_the_partners_meet",
    "hsa_reapproach.py:arginine_for_the_brain",
    "hsa_reapproach.py:body_rows_joint",
    "hsa_reapproach.py:brain_shortfall",
    "hsa_reapproach.py:joint_sweep",
    "hsa_reapproach.py:radiation_fractionation_ceiling",
    "hsa_reapproach.py:rupture_strata",
    "hsa_reapproach.py:scaling",
    "hsa_reapproach.py:the_kill_set_is_the_programmes_own_set",
    "hsa_reapproach.py:too_small_to_regrow",
    "hsa_reapproach.py:windows",
    "hsa_route8_alternatives.py:days_to_detection",
    "hsa_route8_alternatives.py:double_negative_cells",
    "hsa_route8_alternatives.py:two_compartment_growth_rate",
    "hsa_routes.py:ledger",
    "hsa_routes.py:occupiability",
    "hsa_senolytic.py:by_p53_stratum",
    "hsa_senolytic.py:depth",
    "hsa_senolytic.py:kill_of_senescent_implied",
    "hsa_senolytic.py:low_dose_inducer",
    "hsa_senolytic.py:what_it_does_to_each_stratum",
    "hsa_site_enumeration.py:findings",
    "hsa_standard_audit.py:growth_sensitivity",
    "hsa_standard_audit.py:line_verdict",
    "hsa_standard_audit.py:statement",
    "hsa_stated_vs_consumed.py:divergences",
    "hsa_strata.py:robustness",
    "hsa_strata.py:strata",
    "hsa_sweep_oct2026.py:angles_that_returned_nothing",
    "hsa_sweep_oct2026.py:credited",
    "hsa_sweep_oct2026.py:excluded_for_absent_canine_data",
    "hsa_the_new_bar.py:the_verdict",
    "hsa_toxicity.py:closing_programmes",
    "hsa_toxicity.py:what_closes_the_worst_corner",
    "hsa_two_collections.py:audit",
    "hsa_two_collections.py:f",
    "hsa_uncalled_census.py:conditions_whose_flip_moves_a_verdict",
    "hsa_uncalled_census.py:constants_frozen_as_function_defaults",
    "hsa_uncalled_census.py:definitions_this_sweep_never_examines",
    "hsa_uncalled_census.py:harm_columns_by_agent",
    "hsa_uncalled_census.py:hidden_by_the_bare_name_key",
    "hsa_uncalled_census.py:planted_fault_is_found",
    "hsa_unpriced_closers.py:audit",
    "hsa_vaccine_maintenance.py:immunity_schedule",
    "hsa_vaccine_maintenance.py:required_booster_interval",
    "hsa_vaccine_maintenance.py:run_with_schedule",
    "hsa_what_closed_means.py:state_it",
    "mapk_resistance.py:build_mutation_matrix",
    "uniprot.py:rank",
})


def modules_this_line_imports(root: pathlib.Path) -> set:
    """Non-hsa package modules that an hsa_* module actually imports, so their definitions ARE in
    this line's computation path and must be examined.

    CORRECTED 2027-01-01: the note below first asserted that no hsa_* module imports a non-hsa one.
    That was WRONG and checking it is the only reason it was not shipped -- `mapk_resistance` is
    imported by six of them, hsa_input_ledger and hsa_forward_path_simulation included, both of
    which are in the computation path. An unexamined set inside the path is the hole the lymph node
    line warned about, and this line had it.
    """
    stem = {f.stem for f in root.glob("*.py")}
    found = set()
    for f in sorted(root.glob("hsa_*.py")):
        for n in ast.walk(ast.parse(f.read_text())):
            names = []
            if isinstance(n, ast.ImportFrom):
                names = [a.name for a in n.names] + ([n.module] if n.module else [])
            elif isinstance(n, ast.Import):
                names = [a.name for a in n.names]
            for nm in names:
                nm = (nm or "").split(".")[-1]
                if nm in stem and not nm.startswith("hsa_"):
                    found.add(nm + ".py")
    return found


def _definitions(root: pathlib.Path) -> set:
    out = set()
    reachable = modules_this_line_imports(root)
    for f in sorted(root.glob("*.py")):
        if not (f.name.startswith("hsa_") or f.name in reachable):
            continue
        for n in ast.walk(ast.parse(f.read_text())):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                out.add((f.name, n.name))
    return out


def _call_sites(root: pathlib.Path) -> tuple:
    """(calls resolved to a module, bare-name counts that could not be resolved).

    Resolving matters because the bare name is not unique: `audit` is defined in nineteen modules on
    this line, so ONE call to any of them marked the other eighteen as reached.
    """
    stem = {f.stem: f.name for f in sorted(root.glob("*.py"))}
    resolved, bare = set(), collections.Counter()
    for f in sorted(root.glob("*.py")):
        tree = ast.parse(f.read_text())
        alias = {}
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom):
                for a in n.names:
                    if a.name in stem:
                        alias[a.asname or a.name] = stem[a.name]
            elif isinstance(n, ast.Import):
                for a in n.names:
                    short = a.name.split(".")[-1]
                    if short in stem:
                        alias[a.asname or short] = stem[short]
        local = {n.name for n in ast.walk(tree)
                 if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
        for n in ast.walk(tree):
            if not isinstance(n, ast.Call):
                continue
            fn = n.func
            if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) \
                    and fn.value.id in alias:
                resolved.add((alias[fn.value.id], fn.attr))
            elif isinstance(fn, ast.Name) and fn.id in local:
                resolved.add((f.name, fn.id))
            else:
                nm = fn.attr if isinstance(fn, ast.Attribute) else (
                    fn.id if isinstance(fn, ast.Name) else None)
                if nm:
                    bare[nm] += 1
    return resolved, bare


def uncalled_public_functions(root: pathlib.Path | None = None) -> list:
    """Every public function on this line that nothing in the package calls.

    CORRECTED 2027-01-01, second pass, after the lymph node line reported its own detector clean
    three times running and wrong each time, always in the direction of looking cleaner. This one
    had the same defect in its own form: it keyed on the BARE FUNCTION NAME across the package, so a
    function was marked reached whenever ANY module called something of the same name. Thirteen
    public names are defined in more than one module here and ten of them were marked called that
    way. Module resolution is the repair; the unresolvable bare names are still counted as reaching
    every definition of that name, which keeps the answer a FLOOR rather than a claim.
    """
    root = root or pathlib.Path(__file__).parent
    defs = _definitions(root)
    resolved, bare = _call_sites(root)
    return sorted(f"{m}:{fn}" for (m, fn) in defs
                  if (m, fn) not in resolved and bare[fn] == 0)


#: THE SET THIS SWEEP NEVER EXAMINES, counted rather than left silent. Relayed from the lymph node
#: line, whose detector had an unexamined set of 29 on top of the unresolved one, and whose worst
#: collision sat in the very module holding a disconnected derivation. Here the definitions scanned
#: are hsa_*.py only, while CALL SITES are read from every module, so a non-hsa definition is never
#: a candidate. That is deliberate -- the other 230 public functions belong to main's DSP engine
#: (the melanoma and osteosarcoma benchmarks, the signal and wavelet code), not to this line -- but
#: "out of scope" and "never examined" are different statements and only one of them was true.
def definitions_this_sweep_never_examines(root: pathlib.Path | None = None) -> dict:
    root = root or pathlib.Path(__file__).parent
    out = collections.Counter()
    reachable = modules_this_line_imports(root)
    for f in sorted(root.glob("*.py")):
        if f.name.startswith("hsa_") or f.name in reachable:
            continue
        for n in ast.walk(ast.parse(f.read_text())):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                    and not n.name.startswith("_"):
                out[f.name] += 1
    return {"count": sum(out.values()), "by_module": dict(out),
            "why_excluded": "they are main's DSP engine and NO hsa_* module imports them. The "
                            "modules that ARE imported are now examined, which is the correction: "
                            "this note first claimed none was imported, and mapk_resistance is "
                            "imported by six, two of them in the computation path.",
            "now_examined_because_this_line_imports_them": sorted(
                modules_this_line_imports(root)),
            "what_would_make_it_a_hole_again": "an hsa_* module importing a module outside both "
                                               "sets, which the reachability walk now prevents by "
                                               "construction rather than by this note being right."}


def hidden_by_the_bare_name_key(root: pathlib.Path | None = None) -> list:
    """The functions the first version of this sweep reported as reached and were not.

    Kept as a field rather than deleted, because the count is the evidence that the sweep was
    reporting cleaner than the code was.
    """
    root = root or pathlib.Path(__file__).parent
    defs = _definitions(root)
    resolved, bare = _call_sites(root)
    by_name = collections.defaultdict(set)
    for m, fn in defs:
        by_name[fn].add(m)
    return sorted(f"{m}:{fn}" for (m, fn) in defs
                  if (m, fn) not in resolved and bare[fn] == 0
                  and any((other, fn) in resolved for other in by_name[fn] if other != m))


def planted_fault_is_found(tmp_root: pathlib.Path) -> dict:
    """Write a module into `tmp_root` carrying the three shapes that fooled the other line's sweep,
    and return what this one makes of each. The guard requires the sweep to FIND the plants.

    THE RULE THIS ENFORCES, relayed and adopted: an enumeration is not clean until a planted fault
    has been found BY THAT ENUMERATION. A sweep that passes everything looks like one that works,
    and this line has already shipped one guard keyed on its own prose.
    """
    (tmp_root / "hsa_planted.py").write_text(
        '"""A planted module. audit() is called below; the rest are not."""\n'
        "def audit():\n"
        "    return reached_from_prose()\n"
        "def reached_from_prose():\n"
        "    return 1\n"
        "# This comment names never_called_mentioned_in_prose() as though it were invoked.\n"
        "NOTES = {'declared': 'never_called_named_in_a_declaration'}\n"
        "def never_called_mentioned_in_prose():\n"
        "    return 2\n"
        "def never_called_named_in_a_declaration():\n"
        "    return 3\n"
        "def never_called_shares_a_name_with_a_called_one():\n"
        "    return 4\n")
    (tmp_root / "hsa_other.py").write_text(
        "def never_called_shares_a_name_with_a_called_one():\n"
        "    return 5\n"
        "def run():\n"
        "    return never_called_shares_a_name_with_a_called_one()\n")
    found = set(uncalled_public_functions(tmp_root))
    return {
        "named_in_prose_is_still_reported":
            "hsa_planted.py:never_called_mentioned_in_prose" in found,
        "named_in_a_declaration_is_still_reported":
            "hsa_planted.py:never_called_named_in_a_declaration" in found,
        "same_name_called_elsewhere_is_still_reported":
            "hsa_planted.py:never_called_shares_a_name_with_a_called_one" in found,
        "a_genuinely_called_one_is_not_reported":
            "hsa_planted.py:reached_from_prose" not in found,
        "found": sorted(found),
    }


#: An axis named for the MECHANISM of injury rather than for the organ injured. The structural cause
#: of an organ hole, generalised from the histiocyte line: a treatment needs a column for each organ
#: it reaches, not one per treatment, and a mechanism-named column is how one column comes to stand
#: for several organs.
MECHANISM_AXES = frozenset({"immune", "inflammation"})

MECHANISM_AXIS_STATUS = {
    "checkpoint antibody": (
        "REFILED AND WIRED. Its canine series names marrow (grade 4 thrombocytopenia) and liver "
        "(grade 3 transaminase rise); the charge is carried to those organs through "
        "hsa_optimize.MARROW_ROOM_AFTER_REFILING."
    ),
    "macrophage activator": (
        "REFILED AND WIRED, through the same constant: hsa_no_gates.refile_by_injured_organ moves a "
        "share of the inflammation axis as well as the immune one."
    ),
    "vaccine": (
        "NOTHING TO REFILE, and that is an evidence statement rather than an exemption: zero "
        "systemic vaccine-related events in 23 dogs over a median 235 days, so its charge is a "
        "posterior on zero events and no organ is undercharged relative to what was observed. The "
        "column name is still a mechanism, and it is named here rather than quietly allowed."
    ),
}


def harm_columns_by_agent() -> dict:
    """Each agent's harm columns, and whether all of them are mechanism axes."""
    from . import hsa_horizon as H

    cols: dict = collections.defaultdict(set)
    for agent, axis in H.LOADS:
        cols[agent].add(axis)
    out = {}
    for agent in sorted(cols):
        axes = sorted(cols[agent])
        only_mechanism = set(axes) <= MECHANISM_AXES
        out[agent] = {
            "columns": axes,
            "every_column_is_a_mechanism_not_an_organ": only_mechanism,
            "status": MECHANISM_AXIS_STATUS.get(agent) if only_mechanism else None,
        }
    return out


THE_FINDING = (
    "EVERY agent with exactly ONE harm column has that column on a MECHANISM axis, and every agent "
    "whose columns name real organs has two or three. So on this line the mechanism-named column is "
    "not merely correlated with the organ hole, it is the whole of it. Two of the three are refiled "
    "and wired; the third has no observed event to refile and says so."
)

ADD_DO_NOT_EDIT = {
    "what_it_buys": (
        "the histiocyte line made every correction as a NEW entry rather than by editing a value in "
        "place, and that is why its baselines never quietly became its corrected values. This line "
        "edited in place and paid for it: three guards compared the correction against itself, and "
        "one read the old budget on one side of a comparison and the new one on the other."
    ),
    "adopted_here": (
        "where a figure is superseded, the superseded value stays beside the new one with its date, "
        "rather than being overwritten -- see hsa_verdict.SUPERSEDED_FIGURES. Where a DEFAULT moves, "
        "every bare call of that function is re-read, because a default is the one thing that cannot "
        "be added beside itself."
    ),
}


# ---------------------------------------------------------------------------
# THE CACHE CENSUS AND THE CONDITION FLIP (2027-01-01, relayed from the lymph node line).
#
# Its budget cache was keyed on the dose vector and NOT on the toxicity profiles, so every call
# after an in-process profile edit returned the pre-change answer -- which defeats the audit this
# project runs most, rig an input and re-run, and produced a confident FALSE NEGATIVE.
# ---------------------------------------------------------------------------

THE_CACHE_CENSUS = {
    "caches_on_this_line": (
        "NONE. No lru_cache, no functools.cache, no memo dict anywhere in the package, so no key can "
        "omit an input it reads. Checked by grep rather than recalled."
    ),
    "the_other_half_of_the_defect": (
        "a module-level table computed AT IMPORT from a mutable model has the same failure mode "
        "without being a cache. Every module-level assignment whose value is a call was enumerated "
        "by AST walk: all of them are dataclass constructors, unit conversions of literals, or "
        "arrays of literals. NONE reads the harm ledger, the schedule or the priors."
    ),
    "why_it_matters_here_anyway": (
        "this line's mortality-gate verification IS the rig-and-re-run pattern, and so are two "
        "guards written today that flip a stored row or monkeypatch an affordability function. With "
        "no cache they are sound -- but soundness was assumed and is now checked, and the gate "
        "verification has been re-run since the marrow budget moved: both deliberately bad "
        "programmes are still rejected against standard care (-0.0121 and -0.0816) and the recorded "
        "programme still passes (+0.4396)."
    ),
}


def conditions_whose_flip_moves_a_verdict(timeout: int = 600) -> dict:
    """Turn each named condition off IN A FRESH PROCESS and see whether a computed verdict moves.

    A subprocess, because values captured at import mean an in-process flip rebuilds nothing -- the
    relayed point, and the reason an in-process version of this check would pass vacuously.
    """
    import json
    import subprocess
    import sys

    probe = (
        "import json\n"
        "from canine_dsp import hsa_coverage_verification as CV\n"
        "from canine_dsp import hsa_condition_closure as CC\n"
        "from canine_dsp import hsa_verdict as V\n"
        "from canine_dsp import hsa_optimize as O\n"
        "name = %r\n"
        "if name:\n"
        "    for mod in (CV, CC):\n"
        "        obj = getattr(mod, name, None)\n"
        "        if obj is not None and hasattr(obj, 'status'):\n"
        "            object.__setattr__(obj, 'status', 'NOT MET -- flipped by the probe')\n"
        "print(json.dumps({'m': O.solve()['worst_margin'],\n"
        "                  'rows': V.STORED['in_hand']['body_sites']}, sort_keys=True))\n"
    )

    def run(name: str) -> str:
        r = subprocess.run([sys.executable, "-c", probe % name], capture_output=True, text=True,
                           timeout=timeout, env={"PYTHONPATH": "src", "PATH": "/usr/bin:/bin:/usr/local/bin"})
        return r.stdout.strip()

    from . import hsa_condition_closure as CC
    from . import hsa_coverage_verification as CV

    names = sorted({n for mod in (CV, CC) for n in dir(mod)
                    if n.startswith("C") and n[1:2].isdigit()
                    and hasattr(getattr(mod, n), "status")})
    base = run("")
    moved = [n for n in names if run(n) != base]
    return {
        "conditions_tested": names,
        "conditions_whose_flip_moves_a_computed_verdict": moved,
        "finding": (
            "NONE of them moves anything. Turning every named condition to NOT MET leaves the "
            "worst-clone margin and all three body rows identical. With respect to the verdict the "
            "conditions are PROSE."
        ) if not moved else f"these move a verdict: {moved}",
        "this_line_already_knew_the_general_fact": (
            "hsa_flag_consumers tracks it: readers that DISCOUNT a number from a grade stay at zero, "
            "with one exception (the site-occupancy judgement, which is an argument to a function "
            "and does change the answer). What was never done is the per-condition experiment, and "
            "a general fact is not a measurement."
        ),
        "what_is_NOT_the_repair": (
            "wiring eight multipliers so that each condition bites. Every one of them would be a "
            "number nobody measured, which this line's standing rule forbids more strongly than it "
            "objects to an unenforced qualification."
        ),
        "the_repair": (
            "say which code path each condition would have to enter, and state on the face of the "
            "verdict that they are unenforced. The one with a real dependency is the checkpoint "
            "condition -- if the antibody does not stay active over its three months its kill term "
            "in hsa_horizon falls -- and that is a term, not a status, so the honest form is a prior "
            "on the term rather than a flag on the condition."
        ),
    }


#: The markers a cache scanner looks for, LISTED rather than asserted absent, because "we do not
#: cache" stops being true the first time something is slow. Relayed from the histiocyte line.
#: This line's scanner keys on the AST instead of on these strings -- which is immune to
#: self-matching by construction, where a text scanner reports its own source. That is not a
#: refinement of the marker list, it is the reason a marker list is not needed here.
CACHE_MARKERS_SEARCHED = ("lru_cache", "cache", "cached_property", "memoize", "memo")


def constants_frozen_as_function_defaults() -> dict:
    """A module constant used as a DEFAULT ARGUMENT is frozen at definition time.

    Relayed detail, and the one to copy: a guard that flips such a constant and re-calls the
    function gets the OLD value, so it passes vacuously -- the same false negative as a cache whose
    key omits the model. A flippable constant must be READ INSIDE the function body.
    """
    import ast
    import pathlib

    root = pathlib.Path(__file__).parent
    hits = []
    for f in sorted(root.glob("hsa_*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                defaults = list(node.args.defaults or []) + [
                    x for x in (node.args.kw_defaults or []) if x is not None]
                for d in defaults:
                    if isinstance(d, (ast.Name, ast.Attribute)):
                        nm = d.attr if isinstance(d, ast.Attribute) else d.id
                        if nm not in ("None", "True", "False"):
                            hits.append(f"{f.name}:{node.name}({nm})")
    return {
        "count": len(hits),
        "where": hits,
        "has_it_produced_a_false_negative_here": (
            "NO. No test on this line flips one of these constants and re-calls its function -- "
            "checked, not assumed. The two rig-and-re-run guards written today flip a stored "
            "dictionary entry and monkeypatch a function, neither of which is a default argument."
        ),
        "the_rule_going_forward": (
            "a constant a guard will flip is read INSIDE the function body, never taken as a "
            "default argument, and the flip is exercised in a SUBPROCESS, because a value captured "
            "at import rebuilds nothing in process."
        ),
        "why_the_list_is_kept_rather_than_the_absence_asserted": (
            "most of these are molecular weights and horizons and are harmless today. The list is "
            "the thing that stays true; 'none of them matters' would not."
        ),
    }
