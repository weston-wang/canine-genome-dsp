"""EVERY SWEPT SHARE MUST DECLARE THE AXIS IT SWEEPS.

From the soft tissue line, which caught two of its own numbers being paired when they are not a pair:
its 43% and 33% are the share of drawn worlds in which every ORGAN LOAD stays under budget -- the
toxicity axis -- while its counts of twelve are tumour residual at the central estimate. Two different
GATES, so they neither multiply nor compare. A TOXICITY SHARE AND A CLOSURE SHARE READ ALIKE AND ARE
NOT COMPARABLE, and that is the thing to guard. It wrote the guard expecting to confirm four
declarations and IT FAILED ON FIRST RUN: eight shares across three axes, four of them undeclared.
That is the argument for a guard over a note -- the list in hand was wrong, and re-reading it would
not have shown that.

THIS LINE'S RECORD CARRIES AT LEAST FOUR AXES AT ONCE and a reader cannot currently tell them apart.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Axis:
    """What a swept share is a share OF. Two shares on different axes never compare or multiply."""

    name: str
    what_is_drawn: str
    what_the_share_counts: str
    kind: str  # "epistemic" (our ignorance) or "aleatory" (variation between dogs)


AXES: dict[str, Axis] = {
    "TOXICITY": Axis(
        "TOXICITY",
        "every organ's load, from its own rate distribution",
        "the share of drawn worlds in which NO organ exceeds one serious event in three",
        "epistemic"),
    "RADIOSENSITIVITY": Axis(
        "RADIOSENSITIVITY",
        "the tumour's alpha in the linear-quadratic model, over the class prior 0.15-0.60/Gy, "
        "because no canine histiocytic figure exists and the one case bounds it only from below",
        "the share of that class prior in which the field removes the burden, reported as the "
        "robustness of a verdict and never as a share of dogs",
        "epistemic"),
    "ARREST_FRACTION": Axis(
        "ARREST_FRACTION",
        "the fraction of the growth rate the arrest agent removes, uniform on 0 to 1",
        "the share of that prior in which a named row's margin turns positive",
        "epistemic"),
    "RESISTANCE_FOLD": Axis(
        "RESISTANCE_FOLD",
        "how many times less sensitive the dog's cells are than the reference line",
        "NOT A SHARE AT ALL: discrete verdicts at 1x, 4x and 20x, reported row by row",
        "epistemic"),
    "RESIDUAL_BURDEN": Axis(
        "RESIDUAL_BURDEN",
        "the number of cells left after debulking, and the dog's response state",
        "the share of DOGS whose burden and state jointly permit clearance",
        "aleatory"),
    "QUIESCENT_FRACTION": Axis(
        "QUIESCENT_FRACTION",
        "the share of the burden that is not cycling, swept because no measurement exists in any "
        "species this line has found",
        "the share of the ARREST prior still closing a row once the multiplier is denied the "
        "non-cycling share",
        "epistemic"),
    "GENOTYPE_PREVALENCE": Axis(
        "GENOTYPE_PREVALENCE",
        "how many dogs carry the molecular feature an agent depends on",
        "the share of DOGS eligible for that agent, which is not a share of worlds",
        "aleatory"),
    "POTENCY_AND_EXPOSURE": Axis(
        "POTENCY_AND_EXPOSURE",
        "the target IC50, the barrier transfer, the assay window and the duty cycle",
        "the share of drawn worlds in which a compartment's margin is positive",
        "epistemic"),
}

#: Every swept share this line publishes, and the axis it is a share of. A share absent from here is
#: undeclared and the guard fails on it.
DECLARED: dict[str, str] = {    "the_verdicts_as_theorems.the_sensitiser_reconciled_with_the_other_lines_refusal": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_budget_cannot_charge_an_agent_that_multiplies": "TOXICITY",
    "the_verdicts_as_theorems.what_the_hypoxic_fraction_does_to_the_sensitiser": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.do_the_two_size_thresholds_separate_here": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_geometry_is_a_floor_only_for_diffusion_limited_hypoxia": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_axis_whose_kill_spills_past_the_cell_it_reached": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_replicating_agents_harm_derived_in_its_own_units": "TOXICITY",
    "the_verdicts_as_theorems.which_quantity_each_canine_observation_bounds_and_in_which_direction": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict": "TOXICITY",
    "the_verdicts_as_theorems.the_vaccine_axis_scored_in_this_tumour_rather_than_excluded": "RESISTANCE_FOLD",
    "the_verdicts_as_theorems.which_of_the_bars_three_routes_each_closure_takes": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided": "ARREST_FRACTION",
    "the_verdicts_as_theorems.was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.is_the_small_residual_route_empty_or_satisfied": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.what_each_paper_behind_the_outcome_graded_agent_is_consumed_for": "TOXICITY",
    "the_verdicts_as_theorems.the_persistence_requirement_corrected_and_what_reads_the_forward_list": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.what_the_persistence_route_requires_is_a_half_life_not_a_potency": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_agents_that_add_no_killing_of_their_own": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_brain_rows_re_scored_against_the_barrier_state": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_aiding_agent_catalogue_read_by_the_computation": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_two_candidates_the_arithmetic_points_at_scored": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_pump_blocker_charged_to_the_organ_it_injures": "TOXICITY",
    "the_verdicts_as_theorems.the_resupply_rate_derived_and_swept": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_depleting_enzyme_and_the_row_scored_for_each": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_multiplicative_charge_the_ledger_cannot_express": "TOXICITY",
    "the_verdicts_as_theorems.the_twelve_per_cent_gap_as_an_inequality": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_platelet_sparing_agent_scored_rather_than_listed": "TOXICITY",
    "the_verdicts_as_theorems.the_missing_dimensions_censused_with_their_direction": "TOXICITY",
    "the_verdicts_as_theorems.open_or_unresolvable_stated_per_row": "RESIDUAL_BURDEN",
    "before_it_is_reported.the_gate_run_over_everything_standing": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_access_multipliers_provenance_censused":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_consolidation_door_and_what_fits_through_it":
        "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.what_realised_fraction_of_the_dish_the_door_needs":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_carrier_sized_as_a_delivered_dose": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_two_backups_swept_jointly": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.does_the_independence_carry_to_the_toxicity_budget": "TOXICITY",
    "the_verdicts_as_theorems.the_realised_fraction_derived_here_rather_than_borrowed":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.what_each_carrier_parameter_must_reach": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.what_loss_of_function_at_arrival_would_break_the_door":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_pair_charged_and_what_the_field_leaves_on_that_axis":
        "TOXICITY",
    "the_verdicts_as_theorems.the_field_traded_against_the_consolidation_on_one_axis":
        "TOXICITY",
    "the_verdicts_as_theorems.the_axis_has_no_spatial_dimension_and_that_is_why_my_number_moved":
        "TOXICITY",
    "the_verdicts_as_theorems.the_programme_re_graded_over_a_reduced_field":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_two_verdicts_side_by_side_with_the_exchange_priced":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_field_split_scored_and_what_it_does_to_the_spine":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_two_open_conditions_are_one_inequality_in_two_variables":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_headroom_recomputed_from_one_source_rather_than_two":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.which_reported_figures_are_quotients_graded_by_their_better_half":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_headroom_bracketed_because_killing_is_not_linear_in_time":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_implied_exponent_censused_in_this_lines_own_products":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.which_results_this_branch_holds_have_only_been_applied_on_one_axis":
        "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_fluid_rows_pair_priced_as_a_pair": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_interstitial_route_scored_against_brain_tissue":
        "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_propositions_reach_no_verdict": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_bounds_can_only_fire_in_the_unflattering_direction":
        "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_two_relayed_checks_on_sweeps_and_on_body_size": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_platelet_clearance_route_scored_as_a_transfer": "TOXICITY",
    "before_it_is_reported.the_order_of_work_checked": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.where_the_withdrawn_exclusion_is_stated_in_prose": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.is_there_a_measured_hypoxic_fraction_for_this_tumour": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_replicating_candidates_refused_and_why": "RESIDUAL_BURDEN",
    "current_position._the_two_axes_missed_entirely": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_axis_that_multiplies_rather_than_adds": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_axis_that_arrives_once_and_amplifies": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_ocular_charge_as_a_verdict": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.no_memoised_verdict_hides_the_model_it_reads": "RESIDUAL_BURDEN",
    "current_position._the_charges_that_had_no_column": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_harm_table_censused_both_directions": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_trio_requirement_as_an_argmax_rather_than_a_table": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_eye_charged_against_the_fields_that_irradiate_it": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.every_clamp_in_the_path_and_how_often_it_binds": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.is_the_shortfall_depth_or_harm": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_catalogue_against_what_the_branch_has_derived": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_reach_terms_multiply_and_which_cap": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_whole_head_field_derived": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_axes_enumerated_for_the_outer_parenchyma": "RESIDUAL_BURDEN",
    "current_position._the_two_rows_that_were_open": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.what_covers_the_outer_parenchyma": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_marrow_by_swept_volume": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_margin_row_in_proof_form": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_ported_cell_for_the_margin": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_wrong_state_finding_retracted": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_fluid_delivered_cell_scored": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_compartment_homing_product_scored": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.are_the_hidden_rows_closed_in_the_wrong_state": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.is_the_cell_products_limit_a_ceiling_or_an_arrival_chance": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.can_a_cell_in_the_fluid_reach_a_deposit_in_tissue": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_vehicle_scored": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_senolytics_brain_reach_derived": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.what_each_end_of_the_radiosensitivity_range_actually_bounds": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.what_closes_interstitium_without_radiation": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.can_the_local_route_close_the_bottom_of_the_brain_tissue_range": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_cell_product_as_a_proposition": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.does_the_marrow_reach_the_fluid_rows_inequality": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_three_ways_to_satisfy_the_inequality": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_radiation_rows_as_theorems": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_forward_rows_as_theorems": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_rows_need_only_a_bound": "RESIDUAL_BURDEN",
    "current_position._the_programme_as_adopted": "RESIDUAL_BURDEN",
    "the_cns_stress_test.the_window_as_the_dominant_unknown": "POTENCY_AND_EXPOSURE",
    "the_cns_stress_test.the_new_window_censused": "POTENCY_AND_EXPOSURE",
    "the_cns_stress_test.the_whole_programme_graded_again": "RESIDUAL_BURDEN",
    "the_cns_stress_test.the_breed_correction_applied": "TOXICITY",
    "the_cns_stress_test.the_sparing_plan_as_delivered": "TOXICITY",
    "the_cns_stress_test.the_spinal_share_derived_for_a_dog": "TOXICITY",
    "the_cns_stress_test.the_option_under_both_derivations": "TOXICITY",

    "the_cns_stress_test.the_marrow_harm_of_complete_removal": "TOXICITY",

    "the_cns_stress_test.both_closers_at_once": "TOXICITY",

    "the_cns_stress_test.the_local_depletion_route_charged": "POTENCY_AND_EXPOSURE",

    "the_cns_stress_test.the_radiosensitivity_derived": "RADIOSENSITIVITY",
    "the_cns_stress_test.which_part_carries_each_ceiling": "POTENCY_AND_EXPOSURE",

    "the_cns_stress_test.the_pause_made_affordable": "QUIESCENT_FRACTION",

    "the_cns_stress_test.the_allocation_graded_on_every_site": "RESIDUAL_BURDEN",
    "the_cns_stress_test.the_feasible_block_per_dose": "TOXICITY",
    "the_cns_stress_test.the_growth_term_charged_at_every_site": "QUIESCENT_FRACTION",
    "the_cns_stress_test.does_the_second_closer_inherit_the_same_unknown": "RADIOSENSITIVITY",

    "metabolic.the_three_open_rows_on_a_depletion": "POTENCY_AND_EXPOSURE",
    "metabolic.the_marrow_on_a_depletion_and_a_targeted_product": "POTENCY_AND_EXPOSURE",
    "metabolic.the_marrow_row_settled": "POTENCY_AND_EXPOSURE",
    "metabolic.does_the_antibody_ceiling_bite": "POTENCY_AND_EXPOSURE",
    "metabolic.the_marrow_under_the_length_prior": "POTENCY_AND_EXPOSURE",
    "metabolic.the_forward_half_after_the_antibody_question": "POTENCY_AND_EXPOSURE",
    "lineage_receptor.re_read_in_full": "POTENCY_AND_EXPOSURE",
    "select_on_reaching_zero.the_test_every_line_runs": "POTENCY_AND_EXPOSURE",
    "select_on_reaching_zero.the_margin_pick_is_arbitrary_about_clearing": "RADIOSENSITIVITY",
    "select_on_reaching_zero.does_the_chosen_point_move": "POTENCY_AND_EXPOSURE",
    "select_on_reaching_zero.chance_constrained_clearing": "RADIOSENSITIVITY",
    "select_on_reaching_zero.the_objective_as_it_should_read": "RADIOSENSITIVITY",
    "all_sites.the_harm_in_the_fluid_priced": "TOXICITY",
    "all_sites.the_vehicle_rather_than_the_drug": "TOXICITY",
    "metabolic.the_rate_derived": "POTENCY_AND_EXPOSURE",
    "metabolic.the_polyamine_partner": "GENOTYPE_PREVALENCE",
    "metabolic.the_exposure_priced": "POTENCY_AND_EXPOSURE",
    "metabolic.the_gradient_as_an_axis": "POTENCY_AND_EXPOSURE",
    "metabolic.the_soft_organs_closed": "ARREST_FRACTION",
    "metabolic.the_dose_limit_raised": "TOXICITY",
    "the_death_charge_itemised.itemised": "TOXICITY",
    "the_verdicts_as_theorems.the_mortality_gate_checked_for_the_shape_that_hid_it_elsewhere": "TOXICITY",
    "the_verdicts_as_theorems.the_cliff_table_at_both_cells_lost_readings": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.which_side_of_the_dose_each_harm_rate_WAS_MEASURED_ON": "TOXICITY",
    "the_verdicts_as_theorems.the_centre_to_periphery_gradient_applied_to_this_branch": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.which_end_of_the_brain_rows_pair_suffices_alone": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.does_the_consolidation_cover_the_spine_or_only_the_skull": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.which_open_rows_are_agent_limited_and_which_are_budget_limited": "TOXICITY",
    "the_verdicts_as_theorems.the_word_functional_audited_where_a_protein_synthesis_rate_stands_behind_it": "TOXICITY",
    "the_verdicts_as_theorems.which_agents_the_reported_position_can_actually_feel": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_radionuclide_class_split_by_linear_energy_transfer": "RADIOSENSITIVITY",
    "the_verdicts_as_theorems.the_alpha_halfs_requirement_turned_into_an_expression_fraction": "GENOTYPE_PREVALENCE",
    "the_verdicts_as_theorems.what_carrier_the_alpha_candidate_needs_and_the_search_that_came_back_empty": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable": "TOXICITY",
    "the_verdicts_as_theorems.which_normal_macrophages_are_a_charge_and_which_are_a_veto": "TOXICITY",
    "the_verdicts_as_theorems.why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_window_serves_two_reciprocal_jobs_and_they_are_one_inequality": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_search_brief_for_the_two_open_rows": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_effector_dose_is_a_free_parameter_the_brief_never_named": "TOXICITY",
    "the_verdicts_as_theorems.the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one": "TOXICITY",
    "the_verdicts_as_theorems.the_harm_census_counted_only_each_agents_worst_organ": "TOXICITY",
    "the_verdicts_as_theorems.the_consumption_map_rotted_and_the_rot_reversed_its_conclusion": "TOXICITY",
    "the_verdicts_as_theorems.the_brief_stated_a_refusal_where_the_model_computes_a_derate": "TOXICITY",
    "the_verdicts_as_theorems.a_stratum_read_off_imaging_is_not_a_test_gated_entry": "RESIDUAL_BURDEN",
    "the_verdicts_as_theorems.the_arginine_routes_missing_rate_is_not_missing_it_is_measured_at_zero": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.which_of_this_lines_closers_reach_the_cells_that_decide_the_row": "QUIESCENT_FRACTION",
    "the_verdicts_as_theorems.what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.two_forward_routes_collapse_onto_one_agent_and_the_xenograft_overstated_the_first": "POTENCY_AND_EXPOSURE",
    "the_verdicts_as_theorems.the_full_programme_marrow_regrading_that_was_named_as_owed": "TOXICITY",
    "the_verdicts_as_theorems.the_refusal_that_stopped_the_target_search_was_a_statement_about_the_resting_cell": "GENOTYPE_PREVALENCE",
    "the_verdicts_as_theorems.the_metabolic_screens_headline_rests_on_a_veto_the_budget_prices_instead": "TOXICITY",
    "the_verdicts_as_theorems.the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides": "ARREST_FRACTION",
    "the_verdicts_as_theorems.a_logic_gated_construct_was_never_considered_here_and_it_makes_the_evidence_worse": "GENOTYPE_PREVALENCE",
    "the_verdicts_as_theorems.the_two_pairings_share_a_first_member_and_differ_in_their_second": "POTENCY_AND_EXPOSURE",
    "the_late_cost_priced.the_fractionation_solved": "RADIOSENSITIVITY",
    "the_late_cost_priced.the_operation_scored_in_and_out": "RESIDUAL_BURDEN",
    "the_late_cost_priced.both_readings_of_the_ceiling": "RADIOSENSITIVITY",
    "the_late_cost_priced.the_anchored_schedule_scored": "RADIOSENSITIVITY",
    "the_cns_stress_test.the_joint_space": "RADIOSENSITIVITY",
    "the_cns_stress_test.the_weakest_link": "RADIOSENSITIVITY",
    "the_cns_stress_test.the_dose_lever_joined_to_the_budget": "POTENCY_AND_EXPOSURE",
    "the_cns_stress_test.the_second_closers_derived": "POTENCY_AND_EXPOSURE",
    "the_cns_stress_test.the_device_or_the_punctures": "TOXICITY",
    "the_cns_stress_test.the_two_pairings_scheduled": "ARREST_FRACTION",
    "the_cns_stress_test.the_driving_agent_derived": "ARREST_FRACTION",
    "the_late_cost_priced.a_schedule_at_the_ceiling_is_not_a_protocol": "RADIOSENSITIVITY",
    "the_cns_stress_test.the_ceiling_can_be_raised_which_is_the_pairing_inverted": "ARREST_FRACTION",
    "the_late_cost_priced.the_verdict_at_both_ends_of_the_late_transfer": "RADIOSENSITIVITY",
    "the_late_cost_priced.against_the_one_canine_comparison": "RADIOSENSITIVITY",
    "the_death_charge_itemised.the_variant_that_maximises_net_survival": "RADIOSENSITIVITY",
    "the_anaesthetic_count.the_orbital_field_on_the_brain": "TOXICITY",
    "escape_by_escape.where_each_row_stands_on_the_whole_programme": "POTENCY_AND_EXPOSURE",
    "one_anaesthetic_or_two.one_episode_or_two": "TOXICITY",
    "one_anaesthetic_or_two.the_episode_count_charged": "TOXICITY",
    "the_anaesthetic_count.every_schedule": "RADIOSENSITIVITY",
    "the_anaesthetic_count.the_count_solved": "RADIOSENSITIVITY",
    "the_evidence_register.what_the_cell_therapy_would_have_to_supply": "POTENCY_AND_EXPOSURE",
    "the_evidence_register.the_engager_outside_the_skull": "POTENCY_AND_EXPOSURE",
    "the_marrow_graft_restored.does_it_reach_zero": "POTENCY_AND_EXPOSURE",
    "the_objective_cannot_see_depth.the_strict_reading_term_by_term": "POTENCY_AND_EXPOSURE",
    "arrest_then_senolytic.brain_tissue": "POTENCY_AND_EXPOSURE",
    "arrest_then_senolytic.what_it_closes_at_the_ceiling": "POTENCY_AND_EXPOSURE",
    "the_objective_cannot_see_depth.what_a_forward_construct_must_now_supply":
        "POTENCY_AND_EXPOSURE",
    "survivable.closes_and_survivable": "TOXICITY",
    "survivable.share_of_sweep_survivable": "TOXICITY",
    "sites.marrow_gates_coupled": "TOXICITY",
    "arrest_not_kill.share_of_the_prior_that_closes": "ARREST_FRACTION",
    "holding_against_clearing.does_a_flatter_distribution_make_the_last_two_rows_robust":
        "ARREST_FRACTION",
    "adjuvant_route.the_row_the_enumeration_was_missing": "ARREST_FRACTION",
    "log_kill.share_of_dogs_that_clear": "RESIDUAL_BURDEN",
    "log_kill.sweep_the_residual_burden": "RESIDUAL_BURDEN",
    "edge_monte_carlo": "POTENCY_AND_EXPOSURE",
    "potency_model": "POTENCY_AND_EXPOSURE",
    "independent_mechanism.share_of_the_prior_that_closes_it": "POTENCY_AND_EXPOSURE",
    "metabolic.share_of_the_metabolic_prior_that_closes_it": "POTENCY_AND_EXPOSURE",
    "sites.with_the_standard_drug_at_a_reduced_dose": "RESISTANCE_FOLD",
    "holding_against_clearing.side_by_side": "RESISTANCE_FOLD",
    "which_endpoint.verdict_under_the_strict_reading": "RESISTANCE_FOLD",
    # FOUND BY THE GUARD ON ITS FIRST RUN, every one of them undeclared, which is the soft tissue
    # line's whole point: the list I had in hand named fifteen and the code publishes twenty-seven.
    "chosen_programme.comparison": "TOXICITY",
    "optimise.optimise_chance_constrained": "TOXICITY",
    "survivable.closure_ceiling": "TOXICITY",
    "survivable.phase_report": "TOXICITY",
    "sites.verify_the_coupling_binds": "TOXICITY",
    "target_resynthesis.price_of_a_denser_schedule": "TOXICITY",
    "pulsed_kill.schedule_table": "POTENCY_AND_EXPOSURE",
    "reachability.how_much_of_the_corner_was_never_occupiable": "POTENCY_AND_EXPOSURE",
    "target_resynthesis.the_brain_corner_with_the_pairing": "POTENCY_AND_EXPOSURE",
    "target_resynthesis.the_brain_with_the_transfer_priced": "POTENCY_AND_EXPOSURE",
    "target_resynthesis.the_marrow_site_requirement": "POTENCY_AND_EXPOSURE",
    "stain_prior.what_the_gate_was_worth": "GENOTYPE_PREVALENCE",
    # Caught by this guard on the first run after it was written, which is the point of having it.
    "arrest_not_kill.what_quiescence_costs_the_arrest_dependent_rows": "QUIESCENT_FRACTION",
}


def undeclared_axes() -> list[str]:
    """Any axis named in DECLARED that is not defined, which would make a declaration meaningless."""
    return sorted({a for a in DECLARED.values() if a not in AXES})


def pairs_that_must_never_be_combined() -> list[tuple[str, str]]:
    """Every pair of published shares on DIFFERENT axes. Neither multiply nor compare."""
    keys = sorted(DECLARED)
    return [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:]
            if DECLARED[a] != DECLARED[b]]


def summary() -> dict:
    by: dict[str, list[str]] = {}
    for k, a in DECLARED.items():
        by.setdefault(a, []).append(k)
    return {
        "axes": len(AXES),
        "declared_shares": len(DECLARED),
        "by_axis": {a: sorted(v) for a, v in by.items()},
        "undeclared_axes": undeclared_axes(),
        "incomparable_pairs": len(pairs_that_must_never_be_combined()),
        "the_two_that_read_most_alike": (
            "The TOXICITY share and any closure share. Both are 'the share of drawn worlds in which "
            "the programme is acceptable', and they answer different questions: one asks whether the "
            "dog survives the treatment, the other whether the treatment beats the tumour. This line "
            "reports closure only as closes AND survivable precisely because the two had once been "
            "read as interchangeable."),
        "the_one_that_is_not_a_share": (
            "RESISTANCE_FOLD. Verdicts are reported as discrete rows at 1x, 4x and 20x on Wes's own "
            "instruction that results be discrete routes rather than percentages, so anything "
            "quoting a percentage 'over resistance' is mixing a verdict with a sweep."),
        "the_one_that_is_about_DOGS": (
            "RESIDUAL_BURDEN, which is aleatory. It never multiplies with an epistemic share, "
            "because clearing is binary: the parameter draw decides whether a world clears at all, "
            "the per-dog draw decides which dogs an operation failed to cure."),
    }
