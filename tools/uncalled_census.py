"""M.122: the census of public functions that no COMPUTATION calls.

WHY. A guard that checks "every name the report cites has a caller" cannot see a repair that nothing cites at all,
and a consumer census built from functions that can THROW cannot see a repair that is merely unconnected -- an
unconnected function does not throw, it is simply never reached. Relayed from the spleen line, which found the same
hole. So the durable form is a SNAPSHOT kept as data, with the check biting on ADDITIONS: a newly uncalled public
function must be declared here with a reason, or the suite fails.

THE BUG THIS TOOL WAS BORN WITH, kept in the record because it is the more useful half. The first two versions of
this census reported ZERO uncalled functions out of 589 -- a clean bill for the whole package. The cause was one
character: the line-prefix test read `prefix.strip().startswith("def ")`, and `.strip()` removes the trailing space,
so the test NEVER MATCHED. Every function therefore counted its own definition line as a reference to itself, and
nothing could ever be flagged. A detector with the same shape as the hole it was hunting. It was caught only by
offering it a case it was known to fail -- this module's own guard-only functions -- which is the standing rule
about proving a stand-in works, and is the only reason the zero was not believed.
"""

from __future__ import annotations

import ast
import json
import os
import re

SRC = "src/canine_dsp"
COMPUTATION_ROOTS = ("src", "tools")     # where a real caller lives
TEST_ROOTS = ("tests",)                  # a reference here is NOT a caller


#: This module must not be part of its own corpus: DECLARED below names the very functions being censused, and a
#: name mentioned there would otherwise read as a caller -- so DECLARING a function would make it look called, which
#: is the same self-defeating shape as the .strip() bug above. Caught the same way, by a case known to fail.
SELF = os.path.join("tools", "uncalled_census.py")


def _py(base):
    out = []
    for dp, _, fns in os.walk(base):
        for fn in fns:
            if fn.endswith(".py") and os.path.join(dp, fn) != SELF:
                out.append(os.path.join(dp, fn))
    return out


def _public_defs() -> dict:
    """Every public function and method, keyed by (module, QUALIFIED name) -> the bare name used for matching.

    M.124 keyed by (module, name). M.127 qualifies it, because the same bug lives one level down: two classes in a
    module can carry a method of the same name and only one was censused -- `describe` on both Population and
    Measurement in core/evidence.py. Methods are included (ast.walk recurses into ClassDef), which is the scope
    variant the histiocyte line was blind to: its census walked module level only and never examined 62 methods.
    Between three lines a census has now been blind by SCOPE, by NAME RESOLUTION, by KEYING and by SELF-REFERENCE.

    Matching still happens on the BARE name, since `obj.describe()` carries no class, so a method is credited
    generously -- this census under-reports rather than over-reports, which is the safe direction for it.
    """
    out = {}
    for path in _py(SRC):
        tree = ast.parse(open(path).read())
        for n in ast.walk(tree):
            if isinstance(n, ast.ClassDef):
                for m in n.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and not m.name.startswith("_"):
                        out[(path, n.name + "." + m.name)] = m.name
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                out.setdefault((path, n.name), n.name)
    return out


def _module_aliases(path: str, tree: ast.AST) -> dict:
    """alias -> module file for this file's imports, so `M.foo()` resolves to the module M actually is."""
    alias, direct = {}, {}
    pkg = os.path.dirname(path)
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                cand = os.path.join(SRC, a.name.split(".")[-1] + ".py")
                if os.path.exists(cand):
                    alias[(a.asname or a.name).split(".")[-1]] = cand
        elif isinstance(n, ast.ImportFrom):
            base = pkg if (n.level or 0) >= 1 else SRC
            for a in n.names:
                cand = os.path.join(base, a.name + ".py")
                if os.path.exists(cand):
                    alias[a.asname or a.name] = cand                 # from . import mod [as M]
                elif n.module:
                    mod = os.path.join(base, n.module.replace(".", os.sep) + ".py")
                    if os.path.exists(mod):
                        direct[a.asname or a.name] = mod             # from .mod import foo
    return {"alias": alias, "direct": direct}


def _resolved_references(path: str) -> set:
    """The (module, name) pairs this file references, resolved through its own imports.

    Read from the SYNTAX TREE, so a name in a docstring is not a reference (bug 3). Resolved PER FILE through
    imports, so a name defined in several modules is not credited to all of them (bug 4). A receiver that cannot be
    resolved yields (None, name), which is credited to ANY module -- deliberately generous, so this census can
    under-report but not over-report an uncalled function.
    """
    tree = ast.parse(open(path).read())
    imports = _module_aliases(path, tree)
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            mod = imports["alias"].get(n.value.id)
            out.add((mod, n.attr) if mod else (None, n.attr))
        elif isinstance(n, ast.Name):
            if n.id in imports["direct"]:
                out.add((imports["direct"][n.id], n.id))
            out.add((path, n.id))
    return out


def census() -> dict:
    defs = _public_defs()
    comp = set().union(*(_resolved_references(p) for base in COMPUTATION_ROOTS for p in _py(base)))
    test = set().union(*(_resolved_references(p) for base in TEST_ROOTS for p in _py(base)))
    comp_any = {n for m, n in comp if m is None}
    test_any = {n for m, n in test if m is None}
    never, tests_only = [], []
    for (home, qual), bare in sorted(defs.items()):
        c = (home, bare) in comp or bare in comp_any
        t = (home, bare) in test or bare in test_any
        row = {"name": qual, "module": home.replace(SRC + "/", "")}
        if not c and not t:
            never.append(row)
        elif not c:
            tests_only.append(row)
    return {"public_functions": len(defs),
            "referenced_nowhere": never,
            "referenced_only_by_tests": tests_only}


def the_detector_catches_a_known_case() -> bool:
    """Offer it cases it MUST get right. FOUR bugs have been caught only this way, each reporting a cleaner bill
    than the truth; without this probe a clean result means nothing.
      (a) a function referenced nowhere does not count as referencing itself;
      (b) a name appearing only in a DOCSTRING is not a reference;
      (c) a real call IS a reference;
      (d) a call to `other.foo` does NOT mark `this.foo` as called -- the package-wide blind spot (M.124).
    """
    import tempfile
    d = tempfile.mkdtemp()

    def write(fn, src):
        path = os.path.join(d, fn)
        with open(path, "w") as fh:
            fh.write(src)
        return path

    a = write("a_mod.py", "def foo():\n    pass\n")
    b = write("b_mod.py", "def foo():\n    pass\n")
    caller = write("caller.py", "import b_mod\n\nb_mod.foo()\n")
    self_only = write("s_mod.py", "def foo_bar():\n    pass\n")
    prose = write("p_mod.py", '\"\"\"mentions foo_bar in prose.\"\"\"\n')
    a_call = write("c_mod.py", "def baz():\n    pass\n\nbaz()\n")

    global SRC
    keep, SRC = SRC, d
    try:
        refs = _resolved_references(caller)
        ok_d = (b, "foo") in refs and (a, "foo") not in refs
        ok_a = "foo_bar" not in {n for _, n in _resolved_references(self_only)}
        ok_b = "foo_bar" not in {n for _, n in _resolved_references(prose)}
        ok_c = (a_call, "baz") in _resolved_references(a_call)
    finally:
        SRC = keep
    return bool(ok_a and ok_b and ok_c and ok_d)


if __name__ == "__main__":
    print(json.dumps(census(), indent=1))


#: Functions whose lack of a computation caller is DECLARED, with the reason. The three kinds matter:
#:   REPORT   -- describes a number, changes none. Harmless, and a reader is meant to call it.
#:   GUARD    -- exists for the suite to assert an invariant. Correct that only a test calls it.
#:   UNCONNECTED REPAIR -- computes a value nothing consumes. THIS IS THE DEFECT the census exists to find.
_M146_GUARD = (
    "GUARD, declared in bulk at M.146. Asserts WHY a stored figure holds and is called by the suite rather than by the computation path, which is what a guard IS -- so 'referenced_only_by_tests' is the correct state for it, not a defect. Declared in bulk because the first COMPLETE run of the suite (M.146) found 67 of these accumulated across M.12x-M.145: this census had been RED and UNRUN for many sections, the fourth standing guard tonight found failing rather than absent. A bulk declaration is not a blanket exemption -- the census still bites on the NEXT addition."
)

DECLARED = {
    "the_gate_prices_an_imid_and_the_effector_gap_is_recorded_as_unrun": _M146_GUARD,
    "the_antibody_strips_the_cart_target_and_the_binding_lineage_is_immune_anyway": _M146_GUARD,
    "the_enhancement_needs_the_drug_present_so_the_member_fails_and_the_class_does_not": _M146_GUARD,
    "antagonism_is_unreachable_by_the_sweep_but_reachable_by_the_agent_model": _M146_GUARD,
    "the_fold_has_to_be_delivered_and_the_access_is_what_binds": _M146_GUARD,
    "a_real_sensitiser_exists_and_the_fold_is_the_whole_question": _M146_GUARD,
    "nothing_could_multiply_and_now_something_can_with_both_controls_passing": _M146_GUARD,
    "the_repair_is_a_schedule_not_an_agent_and_two_things_run_against_it": _M146_GUARD,
    "the_binding_axis_is_immune_not_marrow_and_m225_is_withdrawn": _M146_GUARD,
    "the_third_sensitisation_form_is_modelled_and_does_not_close_this_row": _M146_GUARD,
    "the_record_already_held_the_control_and_the_rodent_kp_agrees_with_it": _M146_GUARD,
    "the_gate_runs_and_my_diagnosis_of_why_it_did_not_was_wrong": _M146_GUARD,
    "the_marrow_objection_is_untested_and_the_rig_test_was_invalid": _M146_GUARD,
    "the_relay_was_confirmed_its_strong_form_refuted_and_a_third_repair_found": _M146_GUARD,
    "the_body_gave_the_number_and_an_escape_the_abstract_did_not": _M146_GUARD,
    "the_requirement_is_a_curve_and_the_budget_gate_did_not_run": _M146_GUARD,
    "the_row_reduces_to_a_boolean_and_an_access_figure_and_two_numbers_were_withdrawn": _M146_GUARD,
    "the_survival_protein_question_is_answered_and_the_candidate_is_unscored": _M146_GUARD,
    "the_routes_collapse_into_five_and_the_CD47_candidate_is_not_a_sixth": _M146_GUARD,
    "the_predicted_refusal_did_not_appear_and_the_candidate_is_provisional": _M146_GUARD,
    "the_E10_gap_was_refuted_and_the_CD47_candidate_is_unscored_with_its_likely_refusal_named": _M146_GUARD,
    "the_efflux_exclusion_is_measured_on_both_legs_and_the_workaround_is_refuted": _M146_GUARD,
    "every_route_to_e5_is_antigen_directed_and_the_remainder_is_a_ceiling": _M146_GUARD,
    "the_saturation_is_the_stand_ins_and_E5_is_the_binding_lineage": _M146_GUARD,
    "the_nominal_and_charged_loads_are_distinguished_and_the_refusal_is_withdrawn": _M146_GUARD,
    "the_canine_anchor_is_withdrawn_and_the_human_one_is_quarantined": _M146_GUARD,
    "the_growth_freeze_is_conservative_and_the_spent_axis_is_mostly_assumed": _M146_GUARD,
    "the_duty_is_inert_here_and_the_T_CNS_robustness_is_recorded_not_reported": _M146_GUARD,
    "marizomib_is_refused_on_the_spent_axis_and_the_marrow_sparing_stands": _M146_GUARD,
    "the_candidate_is_recorded_with_its_negative_and_neither_is_scored": _M146_GUARD,
    "methotrexate_is_refused_on_kill_and_the_derivation_is_not_owed": _M146_GUARD,
    "the_rows_do_not_share_an_inequality_and_the_thin_margin_is_not_reported": _M146_GUARD,
    "the_engager_closure_is_refused_and_the_stratum_defect_is_recorded": _M146_GUARD,
    "the_specification_is_computed_and_the_below_growth_scope_correction_stands": _M146_GUARD,
    "the_wrong_door_reason_is_recorded_and_the_forward_item_is_not_scored": _M146_GUARD,
    "fus_is_refused_on_mechanism_and_the_product_is_forbidden": _M146_GUARD,
    "the_lead_is_recorded_with_its_negative_and_neither_is_scored": _M146_GUARD,
    "the_ceiling_is_recorded_as_belonging_to_a_different_effector": _M146_GUARD,
    "the_pointer_is_wrong_the_figure_is_conservative_and_the_tail_is_flat": _M146_GUARD,
    "the_uncharged_procedure_makes_the_threshold_an_underestimate": _M146_GUARD,
    "the_withdrawal_stands_and_the_inequality_is_not_read_as_a_closure": _M146_GUARD,
    "the_proxy_is_measured_and_is_refused_on_compartment_not_on_absence": _M146_GUARD,
    "the_censored_remissions_are_not_read_as_cures": _M146_GUARD,
    "the_class_is_open_and_the_first_agent_is_refused_on_its_own_authors": _M146_GUARD,
    "the_lever_is_refuted_and_my_framing_correction_stands": _M146_GUARD,
    "the_candidate_is_not_reported_as_closing_and_the_prior_is_named_as_dominant": _M146_GUARD,
    "the_forward_targets_are_recorded_as_unscored_rather_than_excluded_or_claimed": _M146_GUARD,
    "the_substitution_is_scoped_and_the_candidate_carries_its_reason": _M146_GUARD,
    "the_convention_question_is_closed_against_the_favourable_reading": _M146_GUARD,
    "the_ceiling_is_not_read_as_the_naive_rate_and_the_threshold_is_inside_the_interval": _M146_GUARD,
    "the_bound_is_not_read_as_a_level_and_the_unfavourable_fork_is_carried": _M146_GUARD,
    "the_withdrawal_and_the_missing_axis_both_stand": _M146_GUARD,
    "the_refuted_mechanism_is_recorded_as_refuted_and_the_adverse_half_is_present": _M146_GUARD,
    "the_depletion_depth_is_the_binding_question_and_is_unanswered": _M146_GUARD,
    "the_metabolic_gap_is_recorded_as_a_gap_and_nothing_is_scored_on_it": _M146_GUARD,
    "the_row_is_out_of_budget_rather_than_short_of_agents": _M146_GUARD,
    "the_shape_free_enumeration_is_complete_and_every_candidate_has_a_reason": _M146_GUARD,
    "the_quotient_is_not_a_residual_blood_artefact": _M146_GUARD,
    "the_shape_is_sufficient_alone_and_the_access_is_not": _M146_GUARD,
    "the_resected_tissue_reading_is_used_for_geometry_and_not_as_an_access_ratio": _M146_GUARD,
    "the_fourth_access_figure_is_bounded_and_not_replaced": _M146_GUARD,
    "the_non_detection_is_never_transferred_to_another_compound": _M146_GUARD,
    "every_bound_is_pushed_the_way_it_points": _M146_GUARD,
    "the_binding_horizon_identity_is_stable_under_the_splice": _M146_GUARD,
    # M.176: the three-routes item is called by failing(); no declaration needed, listed for the record.
    # M.174: the measured canine floor, compared across the import boundary core/ forbids.
    'the_core_profiles_carry_the_measured_floor_and_not_a_literal': _M146_GUARD,
    # M.171: the floor's single definition and its two guards.
    'the_floor_is_derived_from_the_prior_and_not_restated': _M146_GUARD,
    'no_module_keeps_its_own_copy_of_the_floor': _M146_GUARD,
    # M.167: the f sweep on the T CNS closure.
    'the_closure_requires_the_second_infusion_to_be_fully_effective': _M146_GUARD,
    # M.165: scope of the concavity result, after the Spleen line refused the transfer.
    'the_concavity_result_is_scoped_to_this_line': _M146_GUARD,
    # M.164: bracket census.
    'the_bracket_was_asymmetrically_checked_and_says_so': _M146_GUARD,
    'the_census_does_not_convert_into_a_closure': _M146_GUARD,
    'm161s_stated_reason_is_corrected_rather_than_repeated': _M146_GUARD,
    'the_hazard_is_named_before_the_edit_not_after': _M146_GUARD,
    # M.163: antigen-density inertness across rows.
    'the_inconsistency_is_inert_on_every_row_in_both_directions': _M146_GUARD,
    'the_adverse_direction_was_tested_not_just_the_favourable_one': _M146_GUARD,
    'the_stored_and_rescheduled_figures_are_not_conflated': _M146_GUARD,
    # M.162: the requirement as one inequality.
    'the_exponent_floors_are_one_requirement_in_three_coordinates': _M146_GUARD,
    'every_reading_is_decided_by_that_one_inequality': _M146_GUARD,
    'the_row_is_close_to_its_threshold_in_both_directions': _M146_GUARD,
    'a_decidable_condition_is_not_a_verdict': _M146_GUARD,
    # M.161: access inside the law.
    'access_inside_never_lowers_kill': _M146_GUARD,
    'no_reported_closure_can_be_broken_by_the_fix': _M146_GUARD,
    'the_two_readings_agree_at_full_access': _M146_GUARD,
    'the_blast_radius_was_enumerated_and_the_first_count_was_wrong': _M146_GUARD,
    'the_favourable_flip_is_not_reported_as_a_verdict': _M146_GUARD,
    'the_law_is_the_one_the_store_actually_uses': _M146_GUARD,
    # M.160: concentration-effect shape.
    'the_derivation_sits_below_the_ic50_which_is_what_sets_the_direction': _M146_GUARD,
    'the_linear_form_is_inside_the_bracket_not_at_an_end': _M146_GUARD,
    'the_verdict_is_not_invariant_over_the_bracket': _M146_GUARD,
    'at_a_steep_exponent_the_closer_contributes_nothing': _M146_GUARD,
    'the_deciding_input_is_the_shape_not_the_denominator': _M146_GUARD,
    'the_patient_range_is_recorded_even_though_the_mean_was_right': _M146_GUARD,
    'both_extrapolations_are_known_non_linear': _M146_GUARD,
    'nothing_is_re_graded_as_contradicted': _M146_GUARD,
    # M.159: autophagy class successors.
    'the_class_was_searched_not_assumed_exhausted': _M146_GUARD,
    'it_is_excluded_on_two_stated_reasons_not_on_absent_canine_data': _M146_GUARD,
    'the_contrary_finding_is_recorded': _M146_GUARD,
    'a_brain_trial_measuring_no_brain_concentration_is_evidence_about_the_measurement': _M146_GUARD,
    'the_human_threshold_is_not_transferred_to_the_dog': _M146_GUARD,
    'the_missing_condition_is_narrowed_but_not_cleared': _M146_GUARD,
    # M.158: outcome-factor census guards.
    'the_largest_term_is_clean_for_a_stated_reason': _M146_GUARD,
    'the_linearity_assumption_is_named_rather_than_called_clean': _M146_GUARD,
    'the_discrepancy_contradicts_a_rule_in_its_own_module': _M146_GUARD,
    'it_is_inert_here_and_that_was_measured': _M146_GUARD,
    'the_favourable_change_was_not_made': _M146_GUARD,
    # M.157: CNS-local budget guards.
    'the_class_was_tested_in_every_arrangement': _M146_GUARD,
    'the_kill_side_closed_and_the_toxicity_side_did_not': _M146_GUARD,
    'the_axis_does_not_come_down_with_dose': _M146_GUARD,
    'the_budget_is_spent_before_radiation_is_considered': _M146_GUARD,
    'the_corner_question_is_recorded_not_resolved': _M146_GUARD,
    # M.156: HDAC class-closure guards.
    'the_class_is_excluded_for_a_stated_scientific_reason': _M146_GUARD,
    'the_refutation_is_an_inequality_needing_no_access_figure': _M146_GUARD,
    'the_b_row_reads_the_unfavourable_end_of_the_target': _M146_GUARD,
    'the_measurement_is_an_over_estimate_so_the_inequality_is_safe': _M146_GUARD,
    'removing_a_candidate_does_not_move_the_verdict': _M146_GUARD,
    # M.155: brain-access quotient guards.
    'the_row_state_is_unchanged_and_nothing_is_reported_as_closed': _M146_GUARD,
    'the_missing_condition_is_named_with_the_finding': _M146_GUARD,
    'the_access_is_a_quotient_and_both_halves_are_graded': _M146_GUARD,
    'the_quotient_would_close_the_row_which_is_why_it_is_held': _M146_GUARD,
    'the_old_range_is_corroborated_not_contradicted': _M146_GUARD,
    'the_row_is_open_for_want_of_a_reading_not_of_evidence': _M146_GUARD,
    # M.154: delivery-axis guards.
    'the_delivery_axis_was_searched_before_the_class_was_set_aside': _M146_GUARD,
    'concentration_is_not_what_limits_this_route': _M146_GUARD,
    'nothing_here_is_scored_because_the_bodies_were_not_served': _M146_GUARD,
    'the_route_is_not_dropped_from_the_forward_list': _M146_GUARD,
    # M.153: the census was RED for every guard written at M.147-M.152 -- they were added without being
    # declared, and only a run caught it. Declared here in one pass; `decompose` is M.150's exact budget
    # attribution, which the suite calls to reproduce the total rather than the verdict path calling it.
    'decompose': _M146_GUARD,
    'my_two_m148_claims_are_withdrawn_rather_than_edited_away': _M146_GUARD,
    'no_row_is_re_reported_as_closed_on_this': _M146_GUARD,
    'the_agent_carrying_the_axis_was_backed_off_rather_than_replaced': _M146_GUARD,
    'the_binding_axis_migrates_rather_than_simply_rising': _M146_GUARD,
    'the_closer_conclusion_survives_both_withdrawals': _M146_GUARD,
    'the_corner_is_two_disjoint_intervals': _M146_GUARD,
    'the_corner_widens_rather_than_closes_at_the_posterior': _M146_GUARD,
    'the_counts_lookup_must_not_be_made_to_raise': _M146_GUARD,
    'the_counts_question_no_longer_decides_the_row': _M146_GUARD,
    'the_decomposition_reproduces_the_budget_total': _M146_GUARD,
    'the_flip_is_explained_rather_than_called_an_artefact': _M146_GUARD,
    'the_frontier_is_swept_in_both_directions': _M146_GUARD,
    'the_graft_carries_none_of_the_phase_two_axis': _M146_GUARD,
    'the_load_does_not_move_when_the_systemic_dose_does': _M146_GUARD,
    'the_m149_withdrawal_is_itself_withdrawn': _M146_GUARD,
    'the_posterior_reading_does_not_cover_the_whole_programme': _M146_GUARD,
    'the_row_is_open': _M146_GUARD,
    'the_row_was_open_across_its_admissible_range_at_the_old_dose': _M146_GUARD,
    'the_schedule_axis_is_not_the_wrong_axis': _M146_GUARD,
    'the_shortfall_is_misattributed_to_the_closer': _M146_GUARD,
    'the_sweep_covers_exactly_the_range_the_source_supports': _M146_GUARD,
    'the_t_row_cannot_be_closed_by_the_posterior_reading': _M146_GUARD,
    'the_two_paths_disagree_and_the_direction_is_stated': _M146_GUARD,
    'the_window_defect_is_applied_before_the_search': _M146_GUARD,
    # M.153: the panobinostat access refutation. Guards, called by the suite rather than by the verdict path.
    'the_access_is_a_measurement_in_the_compartment_not_a_rodent_ratio': _M146_GUARD,
    'the_ceiling_is_arithmetic_on_the_measurement': _M146_GUARD,
    'the_candidate_needed_an_access_the_measurement_excludes': _M146_GUARD,
    'an_agent_that_cannot_reach_the_compartment_makes_the_row_worse': _M146_GUARD,
    'the_programme_now_has_a_single_cns_closer': _M146_GUARD,
    'the_row_state_did_not_change': _M146_GUARD,
    'clear_then_hold_was_never_refused': _M146_GUARD,
    'every_ratio_derived_potency_is_below_growth': _M146_GUARD,
    'five_are_open_and_one_stays_gated_for_a_mechanism': _M146_GUARD,
    'it_is_not_credited_to_a_persistent_effector': _M146_GUARD,
    'my_backwards_schedule_claim_is_withdrawn_with_the_right_source_named': _M146_GUARD,
    'no_affordable_point_is_a_verdict_and_no_verdict_point_is_affordable': _M146_GUARD,
    'no_vaccine_out_paces_growth_in_the_brain_at_any_access': _M146_GUARD,
    'nothing_here_is_claimed_as_fixed': _M146_GUARD,
    'route_a_is_refuted_as_parameterised_and_the_reason_is_the_window': _M146_GUARD,
    'the_access_fix_is_reported_as_worth_nothing': _M146_GUARD,
    'the_agents_refused_for_depth_or_harm_are_not_rescored': _M146_GUARD,
    'the_alkylator_lead_is_recorded_and_not_claimed': _M146_GUARD,
    'the_antibody_potency_reconstructs_and_is_graded_downward': _M146_GUARD,
    'the_b_cns_row_is_improved_and_still_open': _M146_GUARD,
    'the_budget_binds_before_the_access_does': _M146_GUARD,
    'the_budget_gain_is_unscored_and_the_reason_is_a_named_search_defect': _M146_GUARD,
    'the_canine_negative_is_scoped_to_the_construct_that_produced_it': _M146_GUARD,
    'the_clock_moves_even_where_the_rate_does_not': _M146_GUARD,
    'the_closure_carries_its_window_condition': _M146_GUARD,
    'the_closure_does_not_depend_on_the_stored_rule_of_three_bound': _M146_GUARD,
    'the_closure_holds_for_every_admissible_value': _M146_GUARD,
    'the_conditional_closure_is_stated_rather_than_absorbed': _M146_GUARD,
    'the_confirmed_bound_reconstructs_from_its_own_counts': _M146_GUARD,
    'the_corner_is_stated_at_the_central_estimate_too': _M146_GUARD,
    'the_corner_is_superseded_rather_than_deleted': _M146_GUARD,
    'the_cure_fraction_has_no_kill_consumer': _M146_GUARD,
    'the_cure_fraction_is_clearing_evidence_not_holding_evidence': _M146_GUARD,
    'the_cytarabine_charge_reconstructs_and_its_omission_is_named': _M146_GUARD,
    'the_cytarabine_figure_is_measured_and_my_gap_claim_is_withdrawn': _M146_GUARD,
    'the_deciding_lineage_stays_shut_for_a_measured_reason': _M146_GUARD,
    'the_denominator_asymmetry_runs_against_the_dog_and_is_stated': _M146_GUARD,
    'the_duty_defect_is_recorded_without_taking_the_credit': _M146_GUARD,
    'the_erratum_is_recorded_as_unread_rather_than_as_checked': _M146_GUARD,
    'the_failure_region_is_stated_as_inequalities_and_includes_the_unfavourable_ones': _M146_GUARD,
    'the_favourable_end_is_reported_as_unverified_not_as_closing': _M146_GUARD,
    'the_gain_is_real_and_its_cost_is_stated': _M146_GUARD,
    'the_hard_caps_are_split_by_what_the_cap_actually_limits': _M146_GUARD,
    'the_harm_of_the_second_infusion_is_charged_and_the_overcharge_credit_is_not_taken': _M146_GUARD,
    'the_implied_kill_exceeds_the_open_rows_requirement': _M146_GUARD,
    'the_lymphodepletion_route_is_dropped_rather_than_charged': _M146_GUARD,
    'the_measured_canine_table_is_read_and_sets_the_floor': _M146_GUARD,
    'the_naive_addition_result_is_labelled_as_a_search_artefact': _M146_GUARD,
    'the_prior_is_ordered_and_its_measured_part_is_identified': _M146_GUARD,
    'the_proof_holds_by_an_inequality_no_dose_can_overturn': _M146_GUARD,
    'the_protocol_is_not_sitting_on_its_constraint': _M146_GUARD,
    'the_radiation_gate_is_contradicted_by_a_measurement_in_the_resting_cell': _M146_GUARD,
    'the_refusal_now_rests_on_evidence_and_not_only_on_principle': _M146_GUARD,
    'the_refused_closure_is_recorded_with_its_reason': _M146_GUARD,
    'the_repair_is_labelled_a_correction_to_a_bound_not_progress_in_the_medicine': _M146_GUARD,
    'the_replacement_mechanism_is_not_in_the_model': _M146_GUARD,
    'the_row_closes_at_the_conservative_quantile_and_the_failure_region_is_an_inequality': _M146_GUARD,
    'the_row_closing_is_not_claimed_to_close_what_still_fails': _M146_GUARD,
    'the_saturation_claim_is_tested_in_both_directions': _M146_GUARD,
    'the_scope_correction_is_recorded_rather_than_papered_over': _M146_GUARD,
    'the_second_infusion_and_not_the_window_is_what_closes_it': _M146_GUARD,
    'the_store_contradiction_is_named_rather_than_silently_harmonised': _M146_GUARD,
    'the_stored_figure_is_a_bound_sitting_in_the_tail_of_its_own_posterior': _M146_GUARD,
    'the_stored_zero_was_a_chosen_value_not_an_absence': _M146_GUARD,
    'the_ten_year_share_and_the_clearing_day_disagree': _M146_GUARD,
    'the_third_antigen_route_is_closed_on_canine_sequence_and_not_re_raised': _M146_GUARD,
    'the_threshold_is_far_above_anything_measured': _M146_GUARD,
    'the_transfer_states_its_direction': _M146_GUARD,
    'the_two_m141_claims_are_withdrawn_rather_than_edited_away': _M146_GUARD,
    'the_verdict_is_invariant_across_the_grafts_measured_range': _M146_GUARD,
    'the_verdict_turns_on_this_parameter_and_the_sweep_shows_it': _M146_GUARD,
    'two_defects_are_absent_and_two_are_present': _M146_GUARD,
    'which_conditions_were_ruling_vaccines_out': _M146_GUARD,
    "derive_species_factor": "UNCONNECTED REPAIR. 'The species factor, derived from the mechanism instead of "
                             "assumed' -- and it is the ONLY occurrence of a species factor anywhere in the "
                             "package, so nothing consumes its output. The derivation was written and never "
                             "connected, while this line's own owed-list still names that factor as outstanding. "
                             "Same shape as CLAUDE.md rule 10: writing the guard is not running the guard. "
                             "Found by this census on its first correct run (M.122).",
    "death_ledger": "UNDER REVIEW. Reads the DEATHS table and returns per-agent death probabilities; nothing "
                    "calls it. Echoes the cross-line finding of a cap in one module and the quantity it caps in "
                    "another with no call between them. Not yet resolved either way.",
    "caveat_consumption": "REPORT, and a pointed one: it answers the cross-line question 'does a caveat change a "
                          "number' by listing live against inert caveats. Nothing calls it, which is harmless, "
                          "but it is the function a reader should run before trusting any caveat list.",
    "unknowns_monte_carlo": "REPORT, and CORRECTLY uncalled. It is explicitly a SENSITIVITY statement, which "
                            "CLAUDE.md rule 12 forbids quoting as the verdict. A caller would be the defect.",
    "the_multiplier_axis_was_searched_and_closed_then_withdrawn": "REPORT (M.120).",
    "the_replicating_axis_was_searched": "REPORT (M.121).",
    "the_load_bearing_figures_are_still_found": "GUARD (M.122). Asserts the frozen-default census still finds the figures CLAUDE.md names as load-bearing; only the suite should call it.",
}


def undeclared(snapshot: dict, current: dict) -> dict:
    """The check bites on ADDITIONS. A newly uncalled public function must be declared above with a reason."""
    was = set(snapshot["referenced_nowhere"]) | set(snapshot["referenced_only_by_tests"])
    now = {d["name"] for d in current["referenced_nowhere"]} | {d["name"] for d in current["referenced_only_by_tests"]}
    return {"new_and_undeclared": sorted(n for n in now - was if n not in DECLARED),
            "no_longer_uncalled": sorted(was - now)}
