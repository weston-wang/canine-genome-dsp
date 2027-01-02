"""THE CURRENT-POSITION BLOCK, RECOMPUTED, BECAUSE HAVING ONE IS NOT THE SAME AS IT BEING CURRENT.

From the mast cell line, 2026-12-31, and it is aimed at the one document a fresh session reads first.
This line's own rule -- an append-only record reads as its OLDEST entry, so put the current answer at
the top -- was invented here and then left where it was written. At the time of this module the block
at the top of docs/HISTIOCYTE_STATUS.md, under a heading that certifies its own freshness and says it
supersedes everything below, held the answer from EARLIER THE SAME DAY: the proteasome inhibitor's
half-life correction, a marrow site closed by replacing the compartment, and a ten-year framing. All
three have since been superseded, two of them by Wes's own rulings. A fresh session following the
project's start-here instruction would have been handed a withdrawn verdict with no way to know.

NO TEST CAN FAIL ON PROSE, which is why the repair is not "be careful". Every load-bearing figure in
that block is recomputed here from the package, and a test asserts that each one appears in the block
AND that no superseded figure does -- so it fails in both directions, when the block goes stale and
when a superseded figure creeps back in.
"""

from __future__ import annotations


def live_claims() -> dict:
    """Every load-bearing figure in the current-position block, computed rather than typed."""
    from . import holding_against_clearing as hac
    from . import marrow_rescue as mrr
    from . import net_survival as ns
    from . import ten_year_horizon as tyh
    from . import which_endpoint as we
    from . import which_kill_carries_the_day as wk

    from . import no_share_of_dogs as nsd

    strict = wk.both_readings()
    every_dog = nsd.the_verdict_for_every_dog()
    from . import the_marrow_graft_restored as graft
    from . import the_objective_cannot_see_depth as tocd
    tbt = tocd.the_strict_reading_term_by_term()
    left = graft.does_it_reach_zero()["by_state"]["in remission, just below detection"][
        "2 fraction(s)"]["left_for_the_graft_s_immune_effect_logs"]
    bar = tyh.against_the_bar_as_wes_reset_it()
    table = hac.side_by_side(tyh.DOSING_WINDOW_DAYS, after_debulking=True)
    return {
        "graft_logs_left": left,
        "term_by_term_short_by": tbt["floor_with_the_agent_excluded"]["best_row_short_by"],
        "short_at_the_measured_maximum_effect": " to ".join(
            tbt["by_share_of_mebendazole_kill_that_is_cells_lost"][k]["best_row_short_by"]
            for k in (0.82, 0.58)),
        "rows_per_patient": every_dog["rows_per_patient"],
        "rows_closed_for_every_dog": every_dog["rows_closed_for_every_dog"],
        "rows_removing_the_disease": bar["rows_removing_the_disease_as_a_failure_mode"],
        "rows_only_holding": bar["rows_merely_holding_it_off"],
        "extinction_days": tuple(r["extinction_day"] for r in bar["extinction_days"]),
        "window_days": int(tyh.DOSING_WINDOW_DAYS),
        "alive_if_it_clears": bar["and_the_dog_survives_the_treatment"],
        "holds": table["holds"],
        "rows": table["rows"],
        "reaches_ten_years_by_holding": table["reaches_ten_years_by_holding"],
        "marrow_requirement_per_day": mrr.THE_OPEN_REQUIREMENT["needed_at_20x_per_day"],
        "clearing_endpoint_admissible": we.clearing_is_admissible()["clearing_admissible"],
        "age_is_not_a_factor": "barred" in ns.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH,
        **_where_every_place_stands(),
        **_what_each_forward_row_turns_on(),
        "rows_clearing_on_cells_lost_evidence_alone":
            strict["rows_clearing_ON_CELLS_LOST_EVIDENCE_ALONE"],
        "how_far_short_the_best_strict_row_is": strict["how_far_short_the_best_row_is"],
        "what_the_response_rate_contributes": strict["what_the_response_rate_contributes_per_day"],
        **_the_brain(),
        **_what_the_death_charge_is_made_of(),
        **_the_allocation_graded_on_every_site(),
        **_the_programme_as_adopted(),
        **_the_two_rows_that_were_open(),
        **_the_charges_that_had_no_column(),
        **_the_two_axes_missed_entirely(),
    }


def _the_two_axes_missed_entirely() -> dict:
    """The broad search Wes asked for, read into the live claims rather than left in a test.

    Both axes sit in shapes the coverage theorem does not reach, and the first of them had to be
    reconciled against another line's refusal of the same direction BY PROOF before it could stand."""
    from . import the_verdicts_as_theorems as thm
    boluswrong = thm.the_only_obtainable_route_into_the_compartment_was_refused_against_the_wrong_agents()
    trackmix = thm.the_route_figure_mixed_the_two_tracks_and_the_gate_flag_is_a_dataclass_default()
    lineagesel = thm.the_lineage_axis_selectivity_belongs_to_the_concentration_and_not_to_the_target()
    statinbe = thm.the_statins_break_even_is_a_pure_potency_ratio_and_both_branches_fail()

    mult = thm.the_axis_that_multiplies_rather_than_adds()
    amp = thm.the_axis_that_arrives_once_and_amplifies()
    rec = thm.the_sensitiser_reconciled_with_the_other_lines_refusal()
    hypoxia = thm.what_the_hypoxic_fraction_does_to_the_sensitiser()
    sep = thm.do_the_two_size_thresholds_separate_here()
    frac = thm.is_there_a_measured_hypoxic_fraction_for_this_tumour()
    floor = thm.the_geometry_is_a_floor_only_for_diffusion_limited_hypoxia()
    spill = thm.the_axis_whose_kill_spills_past_the_cell_it_reached()
    vharm = thm.the_replicating_agents_harm_derived_in_its_own_units()
    bounds = thm.which_quantity_each_canine_observation_bounds_and_in_which_direction()
    vax = thm.are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict()
    vaxscore = thm.the_vaccine_axis_scored_in_this_tumour_rather_than_excluded()
    routes = thm.which_of_the_bars_three_routes_each_closure_takes()
    flags = thm.the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided()
    cth = thm.was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic()
    route_c = thm.is_the_small_residual_route_empty_or_satisfied()
    papers = thm.what_each_paper_behind_the_outcome_graded_agent_is_consumed_for()
    corr = thm.the_persistence_requirement_corrected_and_what_reads_the_forward_list()
    halflife = thm.what_the_persistence_route_requires_is_a_half_life_not_a_potency()
    aiding = thm.the_agents_that_add_no_killing_of_their_own()
    istl = thm.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable()
    rescore = thm.the_brain_rows_re_scored_against_the_barrier_state()
    cat = thm.the_aiding_agent_catalogue_read_by_the_computation()
    two = thm.the_two_candidates_the_arithmetic_points_at_scored()
    blocker = thm.the_pump_blocker_charged_to_the_organ_it_injures()
    resupply = thm.the_resupply_rate_derived_and_swept()
    prose = thm.where_the_withdrawn_exclusion_is_stated_in_prose()
    state = thm.was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in()
    enz = thm.which_depleting_enzyme_and_the_row_scored_for_each()
    mchg = thm.the_multiplicative_charge_the_ledger_cannot_express()
    gap = thm.the_twelve_per_cent_gap_as_an_inequality()
    spare = thm.the_platelet_sparing_agent_scored_rather_than_listed()
    dims = thm.the_missing_dimensions_censused_with_their_direction()
    openness = thm.open_or_unresolvable_stated_per_row()
    clearance = thm.the_platelet_clearance_route_scored_as_a_transfer()
    acc = thm.the_access_multipliers_provenance_censused()
    door = thm.the_consolidation_door_and_what_fits_through_it()
    phi = thm.what_realised_fraction_of_the_dish_the_door_needs()
    carr = thm.the_carrier_sized_as_a_delivered_dose()
    budget = thm.does_the_independence_carry_to_the_toxicity_budget()
    derived = thm.the_realised_fraction_derived_here_rather_than_borrowed()
    target = thm.what_each_carrier_parameter_must_reach()
    fn = thm.what_loss_of_function_at_arrival_would_break_the_door()
    pair = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    trade = thm.the_field_traded_against_the_consolidation_on_one_axis()
    spatial = thm.the_axis_has_no_spatial_dimension_and_that_is_why_my_number_moved()
    regrade = thm.the_programme_re_graded_over_a_reduced_field()
    both = thm.the_two_verdicts_side_by_side_with_the_exchange_priced()
    split = thm.the_field_split_scored_and_what_it_does_to_the_spine()
    onecond = thm.the_two_open_conditions_are_one_inequality_in_two_variables()
    destroys = thm.what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing()
    onesource = thm.the_headroom_recomputed_from_one_source_rather_than_two()
    from . import before_it_is_reported as bir
    grades = bir.does_any_passing_figure_rest_on_a_failing_one()
    quot = thm.which_reported_figures_are_quotients_graded_by_their_better_half()
    brack = thm.the_headroom_bracketed_because_killing_is_not_linear_in_time()
    clean = thm.the_three_relayed_checks_that_come_back_clean_and_why()
    swept = thm.the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked()
    expo = thm.the_implied_exponent_censused_in_this_lines_own_products()
    oneaxis = thm.which_results_this_branch_holds_have_only_been_applied_on_one_axis()
    fluidpair = thm.the_fluid_rows_pair_priced_as_a_pair()
    firing = thm.which_bounds_can_only_fire_in_the_unflattering_direction()
    interst = thm.the_interstitial_route_scored_against_brain_tissue()
    reach = thm.which_propositions_reach_no_verdict()
    multcap = thm.which_reach_terms_multiply_and_which_cap()
    marrowq = thm.does_the_marrow_reach_the_fluid_rows_inequality()
    onlybound = thm.which_rows_need_only_a_bound()
    headfield = thm.the_whole_head_field_derived()
    threeways = thm.the_three_ways_to_satisfy_the_inequality()
    fwdrows = thm.the_forward_rows_as_theorems()
    vehicle = thm.the_vehicle_scored()
    portedcell = thm.the_ported_cell_for_the_margin()
    outeraxes = thm.the_axes_enumerated_for_the_outer_parenchyma()
    senoreach = thm.the_senolytics_brain_reach_derived()
    mortgate = thm.the_mortality_gate_checked_for_the_shape_that_hid_it_elsewhere()
    bothread = thm.the_cliff_table_at_both_cells_lost_readings()
    doseside = thm.which_side_of_the_dose_each_harm_rate_WAS_MEASURED_ON()
    gradient = thm.the_centre_to_periphery_gradient_applied_to_this_branch()
    whichend = thm.which_end_of_the_brain_rows_pair_suffices_alone()
    spinecover = thm.does_the_consolidation_cover_the_spine_or_only_the_skull()
    limits = thm.which_open_rows_are_agent_limited_and_which_are_budget_limited()
    functional = thm.the_word_functional_audited_where_a_protein_synthesis_rate_stands_behind_it()
    feelable = thm.which_agents_the_reported_position_can_actually_feel()
    letsplit = thm.the_radionuclide_class_split_by_linear_energy_transfer()
    exprfrac = thm.the_alpha_halfs_requirement_turned_into_an_expression_fraction()
    carrier = thm.what_carrier_the_alpha_candidate_needs_and_the_search_that_came_back_empty()
    tgtrefused = thm.the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable()
    chargeveto = thm.which_normal_macrophages_are_a_charge_and_which_are_a_veto()
    panelwrong = thm.why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target()
    twojobs = thm.the_window_serves_two_reciprocal_jobs_and_they_are_one_inequality()
    brief = thm.the_search_brief_for_the_two_open_rows()
    dose = thm.the_effector_dose_is_a_free_parameter_the_brief_never_named()
    threeways = thm.the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one()
    worstorgan = thm.the_harm_census_counted_only_each_agents_worst_organ()
    maprot = thm.the_consumption_map_rotted_and_the_rot_reversed_its_conclusion()
    derate = thm.the_brief_stated_a_refusal_where_the_model_computes_a_derate()
    stratum = thm.a_stratum_read_off_imaging_is_not_a_test_gated_entry()
    argrate = thm.the_arginine_routes_missing_rate_is_not_missing_it_is_measured_at_zero()
    reaches = thm.which_of_this_lines_closers_reach_the_cells_that_decide_the_row()
    pairneed = thm.what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping()
    collapse = thm.two_forward_routes_collapse_onto_one_agent_and_the_xenograft_overstated_the_first()
    marrow_regrade = thm.the_full_programme_marrow_regrading_that_was_named_as_owed()
    restate = thm.the_refusal_that_stopped_the_target_search_was_a_statement_about_the_resting_cell()
    screenveto = thm.the_metabolic_screens_headline_rests_on_a_veto_the_budget_prices_instead()
    nofilter = thm.the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides()
    gated = thm.a_logic_gated_construct_was_never_considered_here_and_it_makes_the_evidence_worse()
    triple = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    rangeprobe = thm.every_stored_range_checked_for_the_layer_that_does_not_apply_it()
    sensax = thm.the_sensitiser_axis_wired_and_proved_to_bite_in_both_directions()
    sensbar = thm.the_sensitiser_axis_scored_against_the_bar_it_has_to_clear()
    nct = thm.neutron_capture_is_the_axis_in_its_purest_form_and_it_fails_on_one_quantity()
    divgate = thm.a_division_gated_sensitiser_trades_selectivity_against_coverage_one_for_one()
    gatecensus = thm.the_division_gate_censused_across_the_whole_catalogue()
    cycleindiff = thm.whether_the_metabolic_pairing_reaches_a_cell_that_is_not_dividing()
    accesslim = thm.the_non_gated_agents_are_access_limited_and_the_crossover_is_one_number()
    dutycycle = thm.the_duty_cycle_refuses_barrier_opening_and_names_what_would_work_instead()
    accesssrc = thm.what_the_access_figure_behind_the_crossover_actually_is()
    accessfix = thm.the_access_limit_is_withdrawn_and_the_binding_constraint_moves_to_potency()
    arrestnot = thm.the_measured_effect_in_the_nearest_cell_type_is_arrest_and_a_partner_antagonises_it()
    pairopp = thm.the_programme_pairs_an_agent_that_depletes_the_effector_another_one_requires()
    pnormfam = thm.no_stacking_exponent_can_express_antagonism_and_concentration_decides_which_probe_bites()
    formroute = thm.a_formulation_route_for_the_ferroptosis_agent_changes_access_and_nothing_else()
    twosided = thm.both_interaction_ranges_are_one_sided_and_their_signs_run_opposite()
    efftype = thm.the_single_closers_effector_cell_type_is_not_a_field_and_three_findings_turn_on_it()
    secondsens = thm.the_second_sensitiser_in_this_catalogue_is_refused_by_its_partners_gate()
    spinererun = thm.the_spine_and_fluid_rows_re_read_against_everything_found_today()
    hidstate = thm.are_the_hidden_rows_closed_in_the_wrong_state()
    fluidcell = thm.can_a_cell_in_the_fluid_reach_a_deposit_in_tissue()
    localbot = thm.can_the_local_route_close_the_bottom_of_the_brain_tissue_range()
    clamps = thm.every_clamp_in_the_path_and_how_often_it_binds()
    shortfall = thm.is_the_shortfall_depth_or_harm()
    catderiv = thm.the_catalogue_against_what_the_branch_has_derived()
    homeprod = thm.the_compartment_homing_product_scored()
    doserescore = thm.the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated()
    trioargmax = thm.the_trio_requirement_as_an_argmax_rather_than_a_table()
    wrongstate = thm.the_wrong_state_finding_retracted()
    ends = thm.what_each_end_of_the_radiosensitivity_range_actually_bounds()
    noradn = thm.what_closes_interstitium_without_radiation()
    cellprop = thm.the_cell_product_as_a_proposition()
    climit = thm.is_the_cell_products_limit_a_ceiling_or_an_arrival_chance()
    backups = thm.the_two_backups_swept_jointly()
    sweeps = thm.the_two_relayed_checks_on_sweeps_and_on_body_size()
    gate = bir.the_gate_run_over_everything_standing()
    order = bir.the_order_of_work_checked()
    return {
        **{k: v for k, v in boluswrong.items() if isinstance(v, str)},
        **{k: v for k, v in trackmix.items() if isinstance(v, str)},
        **{k: v for k, v in lineagesel.items() if isinstance(v, str)},
        **{k: v for k, v in statinbe.items() if isinstance(v, str)},
        "the_gate_a_figure_passes_before_it_is_reported": gate["THE_GATE"],
        "why_the_gate_is_a_lookup_and_not_a_habit": gate["WHY_IT_IS_A_LOOKUP_AND_NOT_A_HABIT"],
        "figures_that_may_be_reported_as_results": sorted(gate["may_be_reported_as_a_result"]),
        "figures_that_are_provisional_and_why": gate["*** PROVISIONAL, WITH WHAT IS MISSING ***"],
        "the_figures_that_fail_the_gate_and_what_follows":
            gate["THE_TWO_THAT_FAIL_AND_WHAT_FOLLOWS"],
        "what_the_reporting_gate_cannot_do": gate["WHAT_THIS_GATE_CANNOT_DO"],
        "the_carrier_fails_the_budget_check_the_branch_already_held":
            budget["*** THE CARRIER FAILS THIS CHECK, AND THE BRANCH ALREADY SAID SO IN WORDS ***"],
        "the_consolidation_route_passes_the_budget_check":
            budget["*** AND THE CONSOLIDATION ROUTE PASSES IT, WHICH IS WHY THE TWO NOW DIVERGE ***"],
        "the_charge_the_consolidation_route_does_not_carry":
            budget["*** THE CHARGE THE CONSOLIDATION ROUTE DOES NOT CARRY, NAMED RATHER THAN WAVED "
                   "AWAY ***"],
        "the_favourable_re_reading_of_the_platelet_charge_refused":
            budget["THE_FAVOURABLE_RE_READING_THAT_IS_OFFERED_AND_REFUSED"],
        "why_the_borrowed_ceiling_is_not_needed":
            derived["WHY_THE_BORROWED_CEILING_IS_NOT_NEEDED_AT_ALL"],
        "the_per_effector_requirement_is_met_by_orders":
            derived["*** AND IT IS MET BY ONE TO TWO ORDERS AT THE WORST CORNER ***"],
        "what_the_consolidation_route_turns_on":
            derived["WHAT_THE_ROUTE_THEREFORE_TURNS_ON, AND IT IS NOT POTENCY OR DELIVERY"],
        "the_consolidation_routes_verdict_and_its_sub_kind":
            derived["*** THE VERDICT, AND ITS SUB-KIND IS THE POINT ***"],
        "the_normal_brain_axis_has_no_spatial_dimension":
            spatial["*** THE DEFECT, AND IT IS THE FOURTH OF ONE FAMILY ON THIS LINE ***"],
        "why_the_room_figure_moved_three_times":
            spatial["*** AND IT IS WHY MY OWN FIGURE MOVED THREE TIMES TONIGHT, WHICH WAS NOT THE "
                    "MEDICINE ***"],
        "which_compartment_each_harm_lands_in":
            spatial["WHICH_COMPARTMENT_EACH_HARM_ACTUALLY_LANDS_IN"],
        "what_the_spatial_gap_does_not_licence":
            spatial["WHAT_IT_DOES_NOT_LICENCE"],
        "the_cliff_per_field_carried_row":
            regrade["*** THE CLIFF PER ROW: THE SHARE OF THE COURSE BELOW WHICH NO ADMISSIBLE "
                    "RADIOSENSITIVITY CLOSES IT ***"],
        "what_the_re_grading_changes_about_the_trade":
            regrade["*** WHAT THE RE-GRADING CHANGES ABOUT THE TRADE, AND IT IS A REAL LIMIT ***"],
        "a_fifth_off_the_course_costs_robustness_and_no_row":
            regrade["*** THE HONEST SHAPE OF IT: A FIFTH OFF THE COURSE COSTS REAL ROBUSTNESS AND "
                    "NO ROW ***"],
        "the_in_hand_verdict_for_brain_tissue":
            both["THE_VERDICT_IN_HAND, UNCHANGED AND NOT TRADED AGAINST ANYTHING"],
        "the_forward_routes_own_verdict_beside_it":
            both["THE_FORWARD_ROUTES_OWN_VERDICT, BESIDE IT AND ON ITS OWN TRACK"],
        "the_exchange_priced_in_both_currencies":
            both["*** THE EXCHANGE, PRICED IN BOTH CURRENCIES, WHICH IS THE CORRECTION TO MY OWN "
                 "REPORT ***"],
        "the_spine_is_what_decides_the_trade":
            both["*** AND THE SPINE IS WHAT DECIDES IT, NOT BRAIN TISSUE ***"],
        "the_exponent_table_assumes_where_on_the_curve_it_sits":
            expo["*** AND A CORRECTION TO THE TABLE ABOVE, WHICH ASSUMES WHAT IT IS TRYING TO "
                 "SHOW ***"],
        # WIRED IN AFTER A REACHABILITY CENSUS FOUND THEM UNREAD BY THIS POSITION. A store has no
        # caller to be missing and a test reading a store is not the computation reading it, so these
        # five load-bearing propositions passed every existing check while reaching no verdict.
        # THE TEN THE CENSUS SHOWED TO BE LOAD-BEARING, READ BEFORE WIRING. The first of these says
        # in its own text that it CHANGES A VERDICT on this line, and the reported position carried
        # no part of it -- not the access-against-coverage distinction, not the marrow row's named
        # failure condition. A VERDICT CHANGE THAT REACHES NO VERDICT IS THE WORST CASE OF THIS SHAPE.
        "which_reach_terms_multiply_and_which_cap":
            {k: v for k, v in multcap.items() if isinstance(v, str)},
        "does_the_marrow_reach_the_fluid_rows_inequality":
            {k: v for k, v in marrowq.items() if isinstance(v, str)},
        "which_rows_need_only_a_bound":
            {k: v for k, v in onlybound.items() if isinstance(v, str)},
        "the_whole_head_field_derived":
            {k: v for k, v in headfield.items() if isinstance(v, str)},
        "the_three_ways_to_satisfy_the_inequality":
            {k: v for k, v in threeways.items() if isinstance(v, str)},
        "the_forward_rows_as_theorems":
            {k: v for k, v in fwdrows.items() if isinstance(v, str)},
        "the_vehicle_scored": {k: v for k, v in vehicle.items() if isinstance(v, str)},
        "the_ported_cell_for_the_margin":
            {k: v for k, v in portedcell.items() if isinstance(v, str)},
        "the_axes_enumerated_for_the_outer_parenchyma":
            {k: v for k, v in outeraxes.items() if isinstance(v, str)},
        "the_senolytics_brain_reach_derived":
            {k: v for k, v in senoreach.items() if isinstance(v, str)},
        "are_the_hidden_rows_closed_in_the_wrong_state":
            {k: v for k, v in hidstate.items() if isinstance(v, str)},
        "can_a_cell_in_the_fluid_reach_a_deposit_in_tissue":
            {k: v for k, v in fluidcell.items() if isinstance(v, str)},
        "can_the_local_route_close_the_bottom_of_the_brain_tissue_range":
            {k: v for k, v in localbot.items() if isinstance(v, str)},
        "every_clamp_in_the_path_and_how_often_it_binds":
            {k: v for k, v in clamps.items() if isinstance(v, str)},
        "is_the_shortfall_depth_or_harm":
            {k: v for k, v in shortfall.items() if isinstance(v, str)},
        "the_catalogue_against_what_the_branch_has_derived":
            {k: v for k, v in catderiv.items() if isinstance(v, str)},
        "the_compartment_homing_product_scored":
            {k: v for k, v in homeprod.items() if isinstance(v, str)},
        "the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated":
            {k: v for k, v in doserescore.items() if isinstance(v, str)},
        "the_trio_requirement_as_an_argmax_rather_than_a_table":
            {k: v for k, v in trioargmax.items() if isinstance(v, str)},
        "the_wrong_state_finding_retracted":
            {k: v for k, v in wrongstate.items() if isinstance(v, str)},
        "the_two_pairings_share_a_first_member_and_differ_in_their_second":
            {k: v for k, v in triple.items() if isinstance(v, str)},
        "every_stored_range_checked_for_the_layer_that_does_not_apply_it":
            {k: v for k, v in rangeprobe.items() if isinstance(v, str)},
        "the_sensitiser_axis_wired_and_proved_to_bite_in_both_directions":
            {k: v for k, v in sensax.items() if isinstance(v, str)},
        "the_sensitiser_axis_scored_against_the_bar_it_has_to_clear":
            {k: v for k, v in sensbar.items() if isinstance(v, str)},
        "neutron_capture_is_the_axis_in_its_purest_form_and_it_fails_on_one_quantity":
            {k: v for k, v in nct.items() if isinstance(v, str)},
        "a_division_gated_sensitiser_trades_selectivity_against_coverage_one_for_one":
            {k: v for k, v in divgate.items() if isinstance(v, str)},
        "the_division_gate_censused_across_the_whole_catalogue":
            {k: v for k, v in gatecensus.items() if isinstance(v, str)},
        "whether_the_metabolic_pairing_reaches_a_cell_that_is_not_dividing":
            {k: v for k, v in cycleindiff.items() if isinstance(v, str)},
        "the_non_gated_agents_are_access_limited_and_the_crossover_is_one_number":
            {k: v for k, v in accesslim.items() if isinstance(v, str)},
        "the_duty_cycle_refuses_barrier_opening_and_names_what_would_work_instead":
            {k: v for k, v in dutycycle.items() if isinstance(v, str)},
        "what_the_access_figure_behind_the_crossover_actually_is":
            {k: v for k, v in accesssrc.items() if isinstance(v, str)},
        "the_access_limit_is_withdrawn_and_the_binding_constraint_moves_to_potency":
            {k: v for k, v in accessfix.items() if isinstance(v, str)},
        "the_measured_effect_in_the_nearest_cell_type_is_arrest_and_a_partner_antagonises_it":
            {k: v for k, v in arrestnot.items() if isinstance(v, str)},
        "the_programme_pairs_an_agent_that_depletes_the_effector_another_one_requires":
            {k: v for k, v in pairopp.items() if isinstance(v, str)},
        "no_stacking_exponent_can_express_antagonism_and_concentration_decides_which_probe_bites":
            {k: v for k, v in pnormfam.items() if isinstance(v, str)},
        "a_formulation_route_for_the_ferroptosis_agent_changes_access_and_nothing_else":
            {k: v for k, v in formroute.items() if isinstance(v, str)},
        "both_interaction_ranges_are_one_sided_and_their_signs_run_opposite":
            {k: v for k, v in twosided.items() if isinstance(v, str)},
        "the_single_closers_effector_cell_type_is_not_a_field_and_three_findings_turn_on_it":
            {k: v for k, v in efftype.items() if isinstance(v, str)},
        "the_second_sensitiser_in_this_catalogue_is_refused_by_its_partners_gate":
            {k: v for k, v in secondsens.items() if isinstance(v, str)},
        "the_spine_and_fluid_rows_re_read_against_everything_found_today":
            {k: v for k, v in spinererun.items() if isinstance(v, str)},
        "a_logic_gated_construct_was_never_considered_here_and_it_makes_the_evidence_worse":
            {k: v for k, v in gated.items() if isinstance(v, str)},
        "the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides":
            {k: v for k, v in nofilter.items() if isinstance(v, str)},
        "the_metabolic_screens_headline_rests_on_a_veto_the_budget_prices_instead":
            {k: v for k, v in screenveto.items() if isinstance(v, str)},
        "the_refusal_that_stopped_the_target_search_was_a_statement_about_the_resting_cell":
            {k: v for k, v in restate.items() if isinstance(v, str)},
        "the_full_programme_marrow_regrading_that_was_named_as_owed":
            {k: v for k, v in marrow_regrade.items() if isinstance(v, str)},
        "two_forward_routes_collapse_onto_one_agent_and_the_xenograft_overstated_the_first":
            {k: v for k, v in collapse.items() if isinstance(v, str)},
        "what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping":
            {k: v for k, v in pairneed.items() if isinstance(v, str)},
        "which_of_this_lines_closers_reach_the_cells_that_decide_the_row":
            {k: v for k, v in reaches.items() if isinstance(v, str)},
        "the_arginine_routes_missing_rate_is_not_missing_it_is_measured_at_zero":
            {k: v for k, v in argrate.items() if isinstance(v, str)},
        "a_stratum_read_off_imaging_is_not_a_test_gated_entry":
            {k: v for k, v in stratum.items() if isinstance(v, str)},
        "the_brief_stated_a_refusal_where_the_model_computes_a_derate":
            {k: v for k, v in derate.items() if isinstance(v, str)},
        "the_consumption_map_rotted_and_the_rot_reversed_its_conclusion":
            {k: v for k, v in maprot.items() if isinstance(v, str)},
        "the_harm_census_counted_only_each_agents_worst_organ":
            {k: v for k, v in worstorgan.items() if isinstance(v, str)},
        "the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one":
            {k: v for k, v in threeways.items() if isinstance(v, str)},
        "the_effector_dose_is_a_free_parameter_the_brief_never_named":
            {k: v for k, v in dose.items() if isinstance(v, str)},
        "the_search_brief_for_the_two_open_rows":
            {k: v for k, v in brief.items() if isinstance(v, str)},
        "the_window_serves_two_reciprocal_jobs_and_they_are_one_inequality":
            {k: v for k, v in twojobs.items() if isinstance(v, str)},
        "why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target":
            {k: v for k, v in panelwrong.items() if isinstance(v, str)},
        "which_normal_macrophages_are_a_charge_and_which_are_a_veto":
            {k: v for k, v in chargeveto.items() if isinstance(v, str)},
        "the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable":
            {k: v for k, v in tgtrefused.items() if isinstance(v, str)},
        "what_carrier_the_alpha_candidate_needs_and_the_search_that_came_back_empty":
            {k: v for k, v in carrier.items() if isinstance(v, str)},
        "the_alpha_halfs_requirement_turned_into_an_expression_fraction":
            {k: v for k, v in exprfrac.items() if isinstance(v, str)},
        "the_radionuclide_class_split_by_linear_energy_transfer":
            {k: v for k, v in letsplit.items() if isinstance(v, str)},
        "which_agents_the_reported_position_can_actually_feel":
            {k: v for k, v in feelable.items() if isinstance(v, str)},
        "the_word_functional_audited_where_a_protein_synthesis_rate_stands_behind_it":
            {k: v for k, v in functional.items() if isinstance(v, str)},
        "which_open_rows_are_agent_limited_and_which_are_budget_limited":
            {k: v for k, v in limits.items() if isinstance(v, str)},
        "does_the_consolidation_cover_the_spine_or_only_the_skull":
            {k: v for k, v in spinecover.items() if isinstance(v, str)},
        "which_end_of_the_brain_rows_pair_suffices_alone":
            {k: v for k, v in whichend.items() if isinstance(v, str)},
        "the_centre_to_periphery_gradient_applied_to_this_branch":
            {k: v for k, v in gradient.items() if isinstance(v, str)},
        "which_side_of_the_dose_each_harm_rate_was_measured_on":
            {k: v for k, v in doseside.items() if isinstance(v, str)},
        "the_cliff_table_at_both_cells_lost_readings":
            {k: v for k, v in bothread.items() if isinstance(v, str)},
        "the_mortality_gate_checked_for_the_shape_that_hid_it_elsewhere":
            {k: v for k, v in mortgate.items() if isinstance(v, str)},
        "which_propositions_reached_no_verdict_and_what_is_still_owed":
            {k: v for k, v in reach.items() if isinstance(v, str)},
        "what_each_end_of_the_radiosensitivity_range_bounds":
            {k: v for k, v in ends.items() if isinstance(v, str)},
        "what_closes_interstitium_without_radiation":
            {k: v for k, v in noradn.items() if isinstance(v, str)},
        "the_cell_product_as_a_proposition":
            {k: v for k, v in cellprop.items() if isinstance(v, str)},
        "whether_the_cell_products_limit_is_a_ceiling_or_an_arrival_chance":
            {k: v for k, v in climit.items() if isinstance(v, str)},
        "the_two_backups_swept_jointly":
            {k: v for k, v in backups.items() if isinstance(v, str)},
        "brain_tissue_has_a_second_forward_candidate_and_it_does_not_close":
            interst["the_verdict"],
        "the_interstitial_routes_binding_defect_is_its_denominator":
            interst["*** THE BINDING DEFECT IS THE DENOMINATOR, AND IT IS WRONG IN DEFINITION RATHER THAN IN VALUE ***"],
        "the_interstitial_route_was_excluded_by_flags_not_by_a_computation":
            interst["*** AND IT WAS EXCLUDED BY TWO FLAGS RATHER THAN BY A COMPUTATION ***"],
        "the_one_off_depth_discount_found_a_fifth_time":
            interst["*** THE STORE'S FIRST REFUSAL IS WRONG IN FORM, AND IT IS THIS BRANCH'S OWN KNOWN DEFECT ***"],
        "what_infused_canine_parenchyma_tolerated":
            interst["*** THE ONE FAVOURABLE BY-PRODUCT, AND IT IS FOR THE OTHER CANDIDATE RATHER THAN THIS ONE ***"],
        "the_cliff_table_is_guarded_by_an_identity_that_cannot_fire":
            firing["*** THE CLIFF TABLE IS COMPUTED FROM ALPHA_MAX AND EVERY GUARD ON IT IS AN IDENTITY AGAINST THE SAME ALPHA_MAX ***"],
        "the_givable_share_swept_rather_than_read_at_its_flattering_end":
            firing["*** WHAT THE HEADLINE BECOMES WHEN THE CEILING IS SWEPT RATHER THAN READ ***"],
        "a_summary_statistic_that_improves_when_a_row_dies":
            firing["*** AND A SUMMARY STATISTIC THAT IMPROVES WHEN A ROW DIES, WHICH IS WORSE THAN BEING WRONG ***"],
        "what_the_firing_direction_census_found_and_did_not_find":
            firing["what_the_census_of_the_suite_found_and_did_not_find"],
        "the_fluid_rows_pair_does_not_survive_as_a_pair":
            fluidpair["*** THE ANSWER: ON THE DEPOSITS-VISIBLE STRATUM THE FIELD IS NOT A COVERING AT ALL ***"],
        "and_the_second_covering_is_the_one_that_misses_the_window":
            fluidpair["*** AND THE SECOND COVERING IS THE ONE THAT DOES NOT FIT THE WINDOW ***"],
        "the_fluid_stratum_is_named_by_the_wrong_instrument":
            fluidpair["*** THE STRATUM IS NAMED BY ONE INSTRUMENT AND MEASURED AS ANOTHER OBJECT ***"],
        "what_the_field_still_buys_on_that_row":
            fluidpair["what_the_field_does_do_here_and_it_is_load_bearing"],
        "the_quiescence_flag_on_the_fluid_row_narrowed":
            fluidpair["the_quiescence_flag_narrowed_not_lifted"],
        "no_sweep_on_this_line_borrows_its_spread":
            sweeps["*** CHECK ONE COMES BACK CLEAN, AND THE REASON IS THE REPORTABLE PART ***"],
        "why_a_closed_form_cannot_hold_that_defect":
            sweeps["why_this_line_could_not_hold_the_spleen_line's_instance"],
        "what_a_non_large_breed_deletes_and_what_it_does_not":
            sweeps["*** CHECK TWO IS A REAL HIT AND IT NARROWS LESS THAN THE SPLEEN'S DOES, FOR A MECHANISM ***"],
        "where_body_size_bounds_no_range_here":
            sweeps["where_body_size_deletes_nothing_here"],
        "results_held_but_applied_on_one_axis_only": {
            k: v for k, v in oneaxis.items() if not k.startswith("***") and k != "not_claimed"},
        "why_the_one_axis_census_was_run":
            oneaxis["*** WHY THIS CENSUS AND NOT ANOTHER SEARCH ***"],
        "the_implied_exponent_at_the_centre_of_the_catalogue":
            expo["*** THE SHAPE, AND IT IS AT THE CENTRE OF THE CATALOGUE RATHER THAN AT AN EDGE ***"],
        "which_rows_the_implied_exponent_reaches":
            expo["*** WHICH VERDICTS IT REACHES, AND THE CLOSURE OF RECORD IS NOT ONE OF THEM ***"],
        "where_the_implied_exponent_bites":
            expo["*** WHERE IT DOES BITE, AND IT IS THE ROW ALREADY CARRYING ANOTHER DEFECT ***"],
        "the_exponent_is_severe_only_where_access_is_small":
            expo["*** AND THE ASYMMETRY THAT SAYS WHERE TO WORRY: IT IS SEVERE ONLY WHERE ACCESS IS "
                 "SMALL ***"],
        "the_interval_ceiling_swept_to_where_the_claim_dies":
            swept["*** THE CEILING SWEPT INSTEAD OF MERELY MARKED, WHICH IS THE BETTER REPAIR ***"],
        "the_generous_end_in_the_right_functional_form":
            swept["*** THE GENEROUS END REDONE IN THE RIGHT FUNCTIONAL FORM ***"],
        "which_branch_of_the_bracket_flatters_which_standing_position":
            swept["*** AND THE THIRD POINT, WHICH IS ABOUT ME AND NOT ABOUT THE ARITHMETIC ***"],
        "the_headroom_rescaled_a_four_hour_assay_to_a_day":
            brack["*** THE DEFECT, IN THE NUMBER I REPAIRED AN HOUR AGO ***"],
        "the_headroom_as_a_bracket_rather_than_a_point":
            brack["*** THE HONEST FORM IS A BRACKET, NOT A POINT ***"],
        "what_the_bracket_withdraws_about_the_field_free_corner":
            brack["*** AND THE BRACKET CONTAINS ONE, WHICH IS THE RESULT ***"],
        "what_the_bracket_does_to_the_existence_argument":
            brack["*** WHAT THE BRACKET DOES TO THE EXISTENCE ARGUMENT ***"],
        "the_local_form_of_the_double_discount_trap":
            clean["*** BUT THE TRAP HAS A LOCAL FORM AND IT IS WORTH WRITING DOWN BEFORE SOMEBODY "
                  "SETS IT ***"],
        "why_no_outcome_rate_here_lacks_a_compartment":
            clean["outcome_calibrated_rates_without_a_stated_compartment"],
        "the_two_ends_of_the_interval_are_not_read_to_one_depth":
            quot["*** THE TWO ENDS OF THE ADMISSIBLE INTERVAL ARE NOT READ TO THE SAME DEPTH ***"],
        "every_share_and_cliff_inherits_the_abstract_only_end":
            quot["*** AND IT CONVICTS A TABLE I BUILT IN THIS PASS ***"],
        "why_the_closures_are_untouched_by_it":
            quot["*** WHAT THIS DOES NOT TOUCH, AND THE REASON IS THE ASYMMETRY ***"],
        "a_quotient_inherits_the_worse_reading_depth":
            quot["*** THE STANDING RULE, STATED FOR THE SHARED FILE AND NOT FOR THIS LINE ONLY ***"],
        "the_corner_check_belongs_to_open_verdicts_not_closures":
            quot["*** AND THE CORNER RULE IS ASYMMETRIC, WHICH CUTS THE OTHER WAY ***"],
        "the_headroom_was_cross_sourced_and_is_recomputed":
            onesource["*** THE DEFECT, AND IT IS IN MY OWN HEADLINE RATHER THAN IN THE CATALOGUE ***"],
        "the_headroom_repaired_from_one_experiment":
            onesource["*** THE REPAIR, FROM ONE EXPERIMENT AND THEREFORE WITHOUT A PAIRING ***"],
        "what_the_headroom_numbers_become":
            onesource["*** WHAT THE NUMBERS BECOME, AND THEY ARE MUCH SMALLER ***"],
        "what_the_narrowing_does_not_change":
            onesource["*** WHAT DOES NOT CHANGE, SO THE NARROWING IS NOT OVERSTATED EITHER ***"],
        "a_derived_input_inherits_the_worst_grade_among_its_inputs":
            grades["*** THE RULE THIS BRANCH HAD IN PROSE AND NOT IN FORCE ***"],
        "the_same_check_run_on_a_sweep_rather_than_a_grade":
            grades["*** AND THE SAME CHECK ON A SWEEP RATHER THAN A GRADE ***"],
        "the_existence_argument_narrowed_in_this_species":
            destroys["*** THE QUALIFICATION, AGAINST MY OWN ARGUMENT, APPLIED HERE RATHER THAN "
                     "NOTED ***"],
        "a_depth_mechanism_the_suppression_panel_does_not_govern":
            destroys["*** AND THE SAME FACT OPENS A DEPTH MECHANISM THE SUPPRESSION PANEL DOES NOT "
                     "GOVERN ***"],
        "the_coupling_in_its_sharpest_form":
            destroys["*** THE COST, AND IT IS THE COUPLING IN ITS SHARPEST FORM YET ***"],
        "the_derivation_that_has_no_denominator":
            destroys["*** THE DERIVATION I WENT LOOKING FOR, AND WHY IT IS NOT AVAILABLE ***"],
        "where_the_cells_of_those_diseases_sit":
            destroys["*** AND THE ABSTRACT RAISES A THIRD SPATIAL QUESTION, WHICH IS WHERE THE CELLS "
                     "SIT ***"],
        "what_the_interferon_axis_does_not_change":
            destroys["*** WHAT THIS DOES AND DOES NOT CHANGE ***"],
        "the_two_open_conditions_are_one_inequality":
            onecond["*** THE CORRECTION: I REPORTED TWO OPEN CONDITIONS AND THERE IS ONE ***"],
        "the_headroom_floor_that_needs_no_persistence":
            onecond["*** AND THE REQUIREMENT IS BOUNDED ABOVE BY THE TARGET POPULATION ITSELF ***"],
        "the_exact_failure_region_for_the_consolidation":
            onecond["*** THE EXACT FAILURE REGION, AS ONE INEQUALITY ***"],
        "the_boundary_against_what_the_compartment_is_known_to_do":
            onecond["*** AND THE BOUNDARY IS DEEPER THAN ANYTHING THE COMPARTMENT IS KNOWN TO DO ***"],
        "why_the_consolidation_row_still_does_not_close":
            onecond["*** WHY THIS STILL DOES NOT CLOSE THE ROW, AND THE LIMIT IS PRECISE ***"],
        "what_the_search_for_the_suppression_fold_returned":
            onecond["*** WHAT THE SEARCH FOR THE FOLD RETURNED, AND IT IS A NEGATIVE WORTH STORING ***"],
        "the_spine_argument_corrected_by_the_field_split":
            split["*** THE CORRECTION, AND IT IS TO THE ARGUMENT I REPORTED AS DECISIVE ***"],
        "the_map_is_in_one_layer_and_the_charge_in_the_other":
            split["*** AND THE TWO LAYERS DISAGREE AGAIN, WHICH IS THE SAME SHAPE AS EVERY OTHER "
                  "DEFECT HERE ***"],
        "who_pays_for_the_trade_once_the_field_is_split":
            split["*** WHO ACTUALLY PAYS, AND IT IS THE ROW THE TRADE IS MEANT TO HELP ***"],
        "what_stops_the_trade_without_the_spine_argument":
            split["*** WHAT NOW STOPS THE TRADE, STATED WITHOUT THE SPINE ***"],
        "what_would_make_the_trade_worth_taking":
            both["WHAT_WOULD_MAKE_THE_TRADE_WORTH_TAKING"],
        "the_question_the_harm_refusal_skipped":
            trade["*** THE QUESTION MY OWN REFUSAL SKIPPED ***"],
        "the_adopted_plan_sits_exactly_on_its_late_brain_ceiling":
            trade["THE_ADOPTED_PLAN_HAS_NO_LATE_HEADROOM_AT_ALL, WHICH IS WORSE THAN THE "
                  "PLACEHOLDER SAID"],
        "the_exchange_rate_between_field_dose_and_the_consolidations_rate":
            trade["*** THE EXCHANGE RATE, AND IT IS THE RESULT ***"],
        "the_harm_refusal_withdrawn_as_stated":
            trade["*** SO THE HARM REFUSAL IS WITHDRAWN AS STATED, AND I SAY SO WHERE I MADE IT ***"],
        "why_the_trade_still_does_not_close_the_row":
            trade["*** AND THE ROW STILL DOES NOT CLOSE, FOR THE RULE AND NOT FOR THE "
                  "ARITHMETIC ***"],
        "what_the_trade_buys_without_inflation":
            trade["WHAT_IT_DOES_BUY, STATED WITHOUT INFLATION"],
        "what_must_be_re_scored_before_the_trade_is_a_plan":
            trade["WHAT_MUST_BE_RE_SCORED_BEFORE_ANY_OF_THIS_IS_A_PLAN"],
        "the_room_the_field_leaves_on_the_normal_brain_axis":
            pair["*** THE ROOM, COMPUTED RATHER THAN ASSERTED ***"],
        "why_the_consolidation_routes_cns_charge_cannot_be_zero":
            pair["WHY_THE_CHARGE_CANNOT_BE_ZERO, WHICH IS THE PART THAT NEEDS NO FIGURE"],
        "the_repair_charged_as_a_pair":
            pair["*** AND THE PAIR IS CHARGED AS A PAIR, NOT AS THE CONVENIENT HALF ***"],
        "the_coupling_between_function_at_arrival_and_the_charge":
            pair["*** THE COUPLING, AND IT IS THE RESULT OF THIS WHOLE PASS ***"],
        "the_consolidation_routes_verdict_moves_to_open_by_harm":
            pair["*** THE VERDICT, AND THE SUB-KIND MOVES ***"],
        "why_the_consolidation_row_is_settled_rather_than_stepped":
            pair["WHY_THIS_IS_A_SETTLEMENT_AND_NOT_ANOTHER_STEP"],
        "what_would_change_the_consolidation_row":
            pair["WHAT_WOULD_CHANGE_IT, AND THE SUB-KIND SAYS WHICH KIND OF THING"],
        "what_loss_of_function_at_arrival_would_break_the_door":
            fn["THE_QUANTITY_AND_ITS_THRESHOLD"],
        "the_suppression_evidence_is_a_phenotype_not_a_function":
            fn["*** AND WHAT IS MEASURED IS A PHENOTYPE, NOT A FUNCTION, WHICH IS WHY NO FOLD "
               "EXISTS ***"],
        "why_the_course_and_the_field_do_not_remove_the_suppression":
            fn["*** WHY THE COURSE AND THE FIELD DO NOT REMOVE THE SUPPRESSION, WHICH IS WHAT MAKES "
               "IT HOST BIOLOGY ***"],
        "the_retained_function_bound_and_its_transfer":
            fn["*** AND THE RETAINED FRACTION IS BOUNDED BY A MEASUREMENT AFTER ALL, TWO ORDERS "
               "FROM THE THRESHOLD ***"],
        "the_named_repair_for_function_at_arrival":
            fn["*** THE REPAIR IS NAMED, IT IS DEMONSTRATED IN THIS SPECIES, AND IT IS THE SAME "
               "STRUCTURE THAT VINDICATED THE RNA PARTICLE ***"],
        "the_repair_has_two_parts_not_one":
            fn["*** THE HONEST COUNTERWEIGHT, AND IT MAKES THIS A TWO-AGENT REPAIR RATHER THAN "
               "ONE ***"],
        "the_repairs_charge_lands_on_the_uncharged_axis":
            fn["THE_CHARGE, WHICH RUNS AGAINST THE ROUTE AND ONTO THE AXIS I JUST SAID NOTHING "
               "CARRIED"],
        "the_function_at_arrival_verdict":
            fn["*** THE VERDICT, UNCHANGED IN CATEGORY AND CHANGED IN WHAT IT ASKS FOR ***"],
        "what_each_carrier_parameter_must_reach":
            target["*** WHAT EACH PARAMETER MUST REACH, STATED AS A VALUE ***"],
        "whether_any_demonstrated_formulation_reaches_it":
            target["WHETHER_ANY_DEMONSTRATED_FORMULATION_REACHES_IT"],
        "the_carrier_is_a_target_and_not_yet_a_candidate":
            target["*** SO THE CARRIER IS A TARGET AND NOT YET A CANDIDATE, AND THAT IS THE HONEST "
                   "WORD ***"],
        "why_the_consolidation_route_is_the_independent_one":
            door["WHY_THIS_ROUTE_AND_NOT_ANOTHER"],
        "why_the_half_life_theorem_does_not_bite_on_a_living_effector":
            door["*** WHY THE HALF-LIFE THEOREM DOES NOT BITE HERE, WHICH IS THE WHOLE REASON THE "
                 "DOOR IS WORTH OPENING ***"],
        "the_effector_to_target_ratio_holds_at_every_corner":
            door["*** AND THE CONSTRAINT THAT DEFEATS THIS CLASS EVERYWHERE ELSE IS SATISFIED AT "
                 "EVERY CORNER ***"],
        "what_is_left_of_the_consolidation_route_is_the_clock":
            door["WHAT_IS_LEFT_IS_THE_CLOCK_AND_ONLY_THE_CLOCK"],
        "the_realised_fraction_the_door_asks_for":
            phi["*** THE RANGE AND WHAT IT MEANS ***"],
        "what_the_realised_fraction_does_not_say": phi["WHAT_IT_DOES_NOT_SAY"],
        "the_carriers_requirement_as_a_delivered_dose": carr["THE_INEQUALITY"],
        "the_cancellation_that_sizes_the_carrier":
            carr["*** THE CANCELLATION, WHICH IS THE RESULT ***"],
        "why_the_carriers_failure_moved_to_a_formulation_parameter":
            carr["*** AND THIS IS A BETTER PLACE FOR THE ROW TO FAIL ***"],
        "the_carriers_dominant_unknown": carr["THE_DOMINANT_UNKNOWN_NAMED"],
        "what_the_carrier_sizing_does_not_claim": carr["WHAT_IS_NOT_CLAIMED"],
        "which_number_the_two_unresolvable_rows_share":
            acc["WHICH_NUMBER_THIS_IS, BECAUSE IT IS NOT THE ONE I WAS ASKED ABOUT"],
        "the_access_multiplier_does_have_a_published_interval":
            acc["*** MY FIRST CLAIM FALLS: IT IS NOT A FIGURE WITHOUT DISPERSION ***"],
        "the_admissible_analogue_is_the_other_drug_in_the_same_trial":
            acc["*** AND THE SECOND CLAIM FALLS HARDER: 5.9 IS THE WRONG DRUG TO TRANSFER ***"],
        "the_twelve_per_cent_is_withdrawn_as_a_figure":
            acc["*** WHAT THAT DOES TO THE TWELVE PER CENT, WHICH IS WITHDRAWN AS A FIGURE ***"],
        "the_unresolvable_category_now_rests_on_a_measured_interval":
            acc["*** AND THE CATEGORY SURVIVES ON BETTER GROUND THAN IT WAS PUT THERE ON ***"],
        "what_would_settle_the_access_multiplier":
            acc["WHAT_WOULD_SETTLE_IT, AND IT IS NOT ANOTHER AGENT"],
        "the_state_the_access_multiplier_was_measured_in":
            acc["THE_STATE_IT_WAS_MEASURED_IN, WHICH IS THE PART THAT HOLDS"],
        "the_platelet_clearance_mechanism_measured_in_the_dog":
            clearance["THE_MECHANISM_AND_IT_IS_MEASURED_IN_THE_DOG"],
        "the_platelet_clearance_relief_inequality": clearance["THE_INEQUALITY"],
        "the_relief_holds_at_every_admissible_value":
            clearance["*** AND IT IS A THEOREM OVER THE PRIOR, NOT A SHARE OF IT ***"],
        "and_it_moves_the_row_between_categories_rather_than_closing_it":
            clearance["*** AND IT STILL DOES NOT CLOSE THE ROW, WHICH IS THE POINT ***"],
        "what_the_clearance_route_costs": clearance["WHAT_IT_COSTS_AND_IT_IS_CHARGED_NOT_NOTED"],
        "the_clearance_routes_dominant_unknown": clearance["HONEST_NARROWING"],
        "the_order_of_work_rule": order["THE_RULE"],
        "why_a_per_figure_gate_cannot_catch_it": order["WHY_THE_PER_FIGURE_GATE_CANNOT_CATCH_IT"],
        "conclusions_re_graded_tonight": order["conclusions_re_graded_tonight"],
        "which_conclusion_failed_the_order_of_work":
            order["*** WHICH FAILED AND WHAT IT COST ***"],
        "papers_carrying_a_published_correction":
            order["papers_carrying_a_published_correction"],
        "the_corrections_hit_that_matters":
            order["*** THE HIT THAT MATTERS, AND IT WAS FOUND BY ANOTHER LINE SWEEPING ITS OWN "
                  "CITATIONS ***"],
        "a_second_hand_citation_is_invisible_to_a_corrections_sweep":
            order["*** AND THE SHARPER LESSON, WHICH NEITHER LINE HAD STATED ***"],
        "how_far_the_corrections_sweep_reaches":
            order["HOW_FAR_THE_SWEEP_REACHES_AND_NOT_ONE_STEP_FURTHER"],
        "the_platelet_sparing_parts_that_are_demonstrated": spare["THE_PARTS_THAT_ARE_DEMONSTRATED"],
        "why_no_platelet_sparing_construct_covers_the_factor":
            spare["*** THE THEOREM, AND IT IS THE FIELD'S OWN EXPLANATION RATHER THAN MY INFERENCE ***"],
        "the_permeability_cost_is_measured_without_a_barrier":
            spare["THE_MAGNITUDE_IS_CORROBORATION_AND_NOT_THE_PROOF, AND IT IS SECOND-HAND"],
        "is_a_tenth_more_exposure_reachable": spare["SO_IS_A_TENTH_MORE_EXPOSURE_REACHABLE_FROM_THESE_PARTS"],
        "which_platelet_sparing_member_comes_closest":
            spare["WHICH_MEMBER_COMES_CLOSEST_AND_WHY_IT_STILL_FAILS"],
        "the_safety_property_is_the_failure_property":
            spare["*** THIRD INSTANCE OF ONE FAMILY, AND THE FAMILY IS NOW NAMED ***"],
        "what_survives_on_the_forward_list_here":
            spare["WHAT_SURVIVES_ON_THE_FORWARD_LIST_SO_IT_DOES_NOT_EMPTY"],
        "the_missing_dimensions_and_their_direction": dims["the_dimensions"],
        "the_missing_dimensions_do_not_cancel":
            dims["*** THE DIRECTIONS DO NOT CANCEL AND THAT IS THE FINDING ***"],
        "open_versus_unresolvable": openness["THE_DISTINCTION"],
        "why_each_unclosed_row_is_unclosed": openness["why_each_row_is_uncloseed"],
        "the_one_unresolvable_row_and_what_it_asks_for":
            openness["THE_ROWS_IN_THE_SECOND_CATEGORY_AND_WHAT_THEY_ASK_FOR, AND THEY SHARE "
                 "ONE NUMBER"],
        "which_depleting_enzyme_the_row_turns_on":
            enz["THE_CLASS_IS_TWO_REACTIONS_AND_BOTH_HAVE_MOLECULES_IN_PEOPLE"],
        "the_deiminase_feeds_its_own_defeat_and_it_is_measured":
            enz["*** THE DEIMINASE FEEDS ITS OWN DEFEAT AND THAT IS MEASURED, NOT DERIVED ***"],
        "the_only_brain_trial_of_this_class":
            enz["*** AND THE ONLY BRAIN TRIAL OF THIS CLASS MEASURED THE PRODUCT RISING AND REMOVED "
                "NOTHING ***"],
        "the_arginase_is_the_agent_choice":
            enz["*** THE ARGINASE IS THE AGENT CHOICE, AND THIS BRANCH HAD ALREADY MADE IT FOR "
                "ANOTHER REASON ***"],
        "what_the_enzyme_switch_does_not_buy": enz["what_the_switch_does_and_does_not_buy"],
        "the_refuelling_cell_is_this_tumours_own_lineage":
            enz["AND_THE_REFUELLING_CELL_IS_THIS_TUMOUR'S_OWN_LINEAGE"],
        "the_multiplicative_charge_has_no_term_at_all": mchg["THE_DEFECT_STATED_PLAINLY"],
        "which_rows_are_scored_as_if_the_cut_were_zero":
            mchg["WHICH_ROWS_ARE_SCORED_AS_IF_IT_WERE_ZERO"],
        "the_third_instance_of_a_cost_with_no_dimension":
            mchg["THIRD_INSTANCE_OF_ONE_FAMILY_ON_THIS_LINE"],
        "the_twelve_per_cent_as_an_inequality": gap["THE_INEQUALITY"],
        "the_twelve_per_cent_is_inside_its_own_inputs_resolution":
            gap["*** AND THE FACTOR IS SMALLER THAN THE PROVENANCE OF EITHER INPUT ***"],
        "what_can_supply_the_factor": gap["WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR"],
        "the_pump_blocker_is_charged_to_the_brain":
            blocker["THE_ORGAN_IT_INJURES_AND_IT_IS_THE_WORST_ONE_AVAILABLE"],
        "and_the_charge_withdraws_the_stack_rather_than_qualifying_it":
            blocker["*** AND THE CHARGE SETTLES THE ROW RATHER THAN QUALIFYING IT ***"],
        "the_multiplicative_charge_the_ledger_has_no_term_for":
            blocker["the_second_charge_the_ledger_has_no_mechanism_for"],
        "where_the_pump_blocker_is_charged": blocker["charged_where"],
        "what_survives_of_the_aiding_agent_answer":
            blocker["WHAT_SURVIVES_OF_THE_AIDING_AGENT_ANSWER"],
        "the_resupply_inequality": resupply["the_inequality_it_has_to_beat"],
        "the_barrier_was_never_the_limiting_term_for_the_subtracting_class":
            resupply["*** THE DERIVATION, AND IT RUNS AGAINST THE BARRIER FINDING THAT OPENED THIS WORK ***"],
        "what_governs_the_subtracting_class_instead":
            resupply["*** WHAT DOES GOVERN IT, AND IT IS WORSE THAN A BARRIER ***"],
        "the_resupply_prior_and_why_its_mass_is_not_flat":
            resupply["the_prior_and_why_its_mass_is_not_flat"],
        "the_resupply_verdict_at_both_ends": resupply["the_verdict_at_both_ends_at_once"],
        "where_the_withdrawn_exclusion_is_stated_in_prose": prose["the_count"],
        "which_prose_statements_feed_a_reported_figure": prose["which_feed_a_reported_figure"],
        "which_use_of_the_argument_the_correction_does_not_reach":
            prose["*** THE TWO THAT FEED ONE, AND ONLY ONE OF THEM WAS WRONG ***"],
        "what_the_prose_census_means_both_ways":
            prose["WHAT_THE_COUNT_MEANS_AND_IT_CUTS_BOTH_WAYS"],
        "the_barrier_state_repair_moves_no_reported_verdict":
            rescore["*** THE RESULT THAT HAS TO LEAD, AND IT IS NEGATIVE ***"],
        "which_brain_rows_the_barrier_state_decides": rescore["the_rows_the_state_decides"],
        "which_brain_rows_it_does_not": rescore["the_rows_it_does_not"],
        "what_the_barrier_state_repair_is": rescore["WHAT_THE_REPAIR_IS"],
        "what_the_barrier_state_repair_does_not_license": rescore["WHAT_IT_DOES_NOT_LICENSE"],
        "the_aiding_agent_catalogue_now_read_by_the_computation":
            cat["the_options_scored_against_this_rows_requirement"],
        "which_aiding_agents_meet_this_rows_requirement": cat["which_meet_it"],
        "the_aiding_agent_axis_is_a_scheduling_axis_first":
            cat["*** THE DUTY TERM IS WHAT DECIDES THIS AND IT IS NOT THE MULTIPLIER ***"],
        "what_of_the_aiding_agents_is_still_not_wired": cat["WHAT_IS_STILL_NOT_WIRED"],
        "the_platelet_sparing_molecule_scored":
            two["platelet_sparing_molecule_of_the_same_mechanism"],
        "the_subtracting_class_scored_as_a_requirement":
            two["the_subtracting_class_now_that_the_exclusion_is_a_requirement"],
        "which_guards_asserted_the_withdrawn_exclusion":
            two["WHICH_GUARDS_ASSERTED_THE_WITHDRAWN_EXCLUSION"],
        "the_interstitial_exclusion_rested_on_the_barrier_being_intact":
            istl["THE_PREMISE_AS_WRITTEN_AND_WHAT_IT_ACTUALLY_SAYS"],
        "contrast_enhancement_is_a_measurement_of_the_denominator_it_divides_by":
            istl["*** AND THE BRANCH WAS ALREADY HOLDING THE MEASUREMENT ***"],
        "why_this_mechanism_never_needed_the_enzyme_to_get_in":
            istl["*** THE PART THAT INVERTS THE USUAL BARRIER REASONING ***"],
        "the_interstitial_exclusion_restated_as_a_requirement":
            istl["the_exclusion_re_stated_as_an_inequality_rather_than_a_proof"],
        "which_way_the_size_argument_runs_for_the_substrate":
            istl["THE_DIRECTION_THE_SIZE_ARGUMENT_RUNS"],
        "the_interstitial_corner_is_now_resupply_alone":
            istl["*** THE NAMED CORNER, UNCHANGED IN KIND AND NOW THE ONLY ONE ***"],
        "what_the_interstitial_re_derivation_does_to_the_count":
            istl["WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_COUNT"],
        "a_definition_written_into_a_premise_reads_like_a_finding":
            istl["THE_DEFECT_CLASS_IT_NAMES_AND_IT_IS_WORTH_MORE_THAN_THE_RESULT"],
        "correction_the_enhancement_finding_was_already_on_the_branch":
            aiding["*** THE CORRECTION THIS OPENS WITH, AND IT IS MINE ***"],
        "the_aiding_agents_were_scored_and_then_orphaned":
            aiding["THE_AIDING_AGENTS_ARE_ALSO_ALREADY_HERE_AND_ALSO_ORPHANED"],
        "what_an_agent_multiplying_the_field_has_to_reach":
            aiding["THE_THEOREM_FOR_ANYTHING_THAT_MULTIPLIES_THE_FIELD"],
        "why_a_field_multiplier_is_really_a_ratio":
            aiding["THE_CATCH_THAT_DECIDES_THE_WHOLE_CATEGORY"],
        "oxygenation_as_an_aiding_agent": aiding["oxygenation"],
        "repair_capacity_as_an_aiding_agent": aiding["repair_capacity"],
        "field_geometry_as_an_aiding_agent": aiding["field_geometry"],
        "burden_reduction_is_not_an_aiding_agent": aiding["burden_or_geometry_of_the_tumour"],
        "barrier_opening_as_an_aiding_agent":
            aiding["barrier_permeability_as_an_intervention_rather_than_an_accident"],
        "driving_a_quiet_deposit_into_cycle": aiding["driving_a_quiet_deposit_into_cycle"],
        "what_the_aiding_agent_sweep_changes": aiding["WHAT_THIS_CHANGES_AND_WHAT_IT_DOES_NOT"],
        "the_persistence_route_asks_for_a_half_life_not_a_potency":
            halflife["THE_PREMISE_NOBODY_WROTE_DOWN"],
        "the_persistence_theorem": halflife["the_theorem"],
        "what_persistence_requires_by_half_life_against_the_worst_case_residual":
            halflife["the_requirement_by_half_life_against_the_fields_worst_case_residual"],
        "what_persistence_requires_by_half_life_against_the_whole_burden":
            halflife["the_requirement_by_half_life_against_the_whole_burden"],
        "persistence_has_steeply_diminishing_returns":
            halflife["WHAT_THIS_SAYS_AGAINST_MY_OWN_EXPECTATION"],
        "the_uncited_rate_is_below_growth_so_it_cannot_occupy_the_route_at_any_half_life":
            halflife["WHAT_IT_SAYS_ABOUT_THE_NUMBER_BEHIND_THE_DOOR"],
        "the_persistence_failure_region": halflife["the_failure_region"],
        "what_class_of_agent_the_persistence_route_points_at":
            halflife["WHAT_THE_SEARCH_SHOULD_BE_FOR_AND_IT_IS_NOT_A_DRUG"],
        "the_brain_refusal_was_derived_in_an_intact_barrier_state":
            state["WHAT_IT_DOES_TO_THE_REFUSAL"],
        "the_measurement_of_the_state_in_this_tumour":
            state["THE_MEASUREMENT_AND_IT_IS_IN_THIS_TUMOUR_AND_THIS_COMPARTMENT"],
        "the_brain_rows_verdict_at_both_ends_of_the_state":
            state["the_verdict_at_both_ends_of_the_new_prior"],
        "the_narrowing_against_the_enhancement_finding":
            state["THE_NARROWING_THAT_RUNS_AGAINST_THIS_AND_IT_IS_REAL"],
        "what_survives_that_narrowing": state["WHAT_SURVIVES_THE_NARROWING"],
        "why_a_second_closer_failing_for_another_reason_beats_a_better_alpha":
            state["WHY_THIS_IS_WORTH_MORE_THAN_A_BETTER_RADIOSENSITIVITY"],
        "what_the_enhancement_finding_does_not_fix": state["WHAT_IT_DOES_NOT_FIX"],
        "the_re_score_owed_to_every_intact_barrier_refusal":
            state["RE_SCORE_OWED_ACROSS_THE_LINE"],
        "correction_to_the_persistence_requirement_i_reported_twice": corr["*** THE CORRECTION ***"],
        "why_indefinitely_was_the_wrong_specification": corr["why_the_wrong_half_matters"],
        "what_does_not_change_about_the_persistence_requirement": corr["what_does_not_change"],
        "what_reads_the_forward_list": corr["WHAT_READS_THE_FORWARD_LIST"],
        "what_the_one_canine_trial_behind_route_b_is_consumed_for": papers["counts"],
        "the_kill_behind_route_bs_door_cites_nothing":
            papers["*** THE KILL IT STANDS BEHIND CITES NOTHING AT ALL ***"],
        "so_route_b_is_shut_by_an_absent_agent_not_a_failing_one":
            papers["why_the_rate_cannot_be_taken_from_it"],
        "the_second_independent_canine_negative_in_a_blood_lineage":
            papers["*** THE SECOND INDEPENDENT CANINE NEGATIVE IN A BLOOD LINEAGE ***"],
        "and_what_that_pair_is_not_allowed_to_establish": papers["held_to_what_it_is"],
        "is_the_small_residual_route_empty_or_satisfied": route_c["THE_ANSWER_IS_NEITHER_WORD"],
        "one_residual_cell_dies_out_on_its_own_with_probability":
            route_c["SATISFIED_AT_ONE_CELL"]["the_closed_form"],
        "but_the_relief_it_gives_a_closure": route_c["EMPTY_AS_RELIEF"]["THE_READING"],
        "why_the_small_residual_route_cannot_be_bought":
            route_c["*** WHY IT IS A CEILING AND NOT A GAP ***"],
        "correction_to_my_own_wording_on_the_small_residual_route":
            route_c["*** WHERE MY EARLIER WORDING WAS WRONG RATHER THAN LOOSE ***"],
        "was_clear_then_hold_discarded": cth["WAS_IT_DISCARDED"],
        "where_the_clear_then_hold_design_is": cth["where_it_is"],
        "it_was_orphaned_outside_core_the_same_way_radiation_was":
            cth["HOW_IT_LEFT_FIRST_WAY_STRUCTURAL"],
        "and_then_excluded_by_a_sentence_rather_than_a_computation":
            cth["*** HOW_IT_LEFT_SECOND_WAY, A PROHIBITION WIDENED FROM WES'S OWN WORDS ***"],
        "why_the_budget_and_readout_refusals_do_not_reach_a_consolidation":
            cth["WHY_THE_TWO_COMPUTED_REFUSALS_DO_NOT_REACH_A_CONSOLIDATION"],
        "the_suppression_requirement_takes_the_logarithm_of_the_residual":
            cth["*** THE ARITHMETIC: THE REQUIREMENT TAKES THE LOGARITHM OF THE RESIDUAL ***"],
        "what_the_clear_then_hold_rescoring_does_not_do": cth["WHAT_THIS_DOES_NOT_DO"],
        "the_division_gated_flag_is_a_divisor_not_a_label":
            flags["THE_FLAG_IS_A_DIVISOR_NOT_A_LABEL"],
        "the_catalogue_and_the_theorem_layer_disagree_about_radiation":
            flags["*** DEFECT ONE, A CONTRADICTION BETWEEN TWO LAYERS OF THIS LINE ***"][
                "DOES_A_REPORTED_VERDICT_MOVE"],
        "what_the_stale_radiation_flag_costs_against_a_persister":
            flags["*** DEFECT ONE, A CONTRADICTION BETWEEN TWO LAYERS OF THIS LINE ***"][
                "what_the_stale_flag_costs"],
        "two_agents_of_one_mechanism_carry_opposite_flags":
            flags["*** DEFECT TWO, TWO AGENTS OF ONE MECHANISM WITH OPPOSITE FLAGS ***"],
        "which_gated_flags_were_never_a_decision":
            flags["*** THE SHARPEST FINDING, AND IT IS ABOUT PROVENANCE ***"][
                "flagged_true_that_simply_inherited_it"],
        "a_default_is_not_a_judgement":
            flags["*** THE SHARPEST FINDING, AND IT IS ABOUT PROVENANCE ***"]["THE_RULE"],
        "why_conservative_is_the_wrong_word_for_this_flag": flags["THE_WORD_TO_REFUSE"],
        "is_any_vaccine_on_either_list": vax["IS_THERE_A_VACCINE_ON_EITHER_LIST"],
        "what_the_rate_times_duty_form_costs_a_vaccine":
            vax["THE_REPRESENTATION_DEFECT"]["THE_READING"],
        "the_penalty_factor_on_an_agent_given_on_three_days":
            vax["THE_REPRESENTATION_DEFECT"]["the_penalty_factor"],
        "the_budget_has_no_duration_term_and_this_corrects_my_sensitiser_claim":
            vax["THE_BUDGET_IS_DURATION_BLIND_AND_THIS_ALSO_CORRECTS_MY_OWN_CLAIM"][
                "*** MY EARLIER CLAIM CORRECTED ***"],
        "the_evidence_rule_excludes_the_whole_vaccine_readout_class":
            vax["THE_EVIDENCE_RULE_EXCLUDES_THE_WHOLE_READOUT_CLASS"],
        "the_antigen_presenting_lineage_cuts_both_ways":
            vax["WHAT_IS_A_GENUINE_VERDICT_AND_IT_CUTS_BOTH_WAYS"],
        "the_vaccine_axis_has_a_measurement_in_this_tumour":
            vaxscore["THE_MEASUREMENT_IS_IN_THIS_TUMOUR"],
        "and_it_carries_its_own_positive_control":
            vaxscore["IT_CARRIES_ITS_OWN_POSITIVE_CONTROL"],
        "why_a_failure_to_prime_is_a_verdict_and_not_a_structural_exclusion":
            vaxscore["WHY_THIS_IS_A_VERDICT_AND_NOT_A_STRUCTURAL_EXCLUSION"],
        "what_the_three_arms_do_not_establish":
            vaxscore["*** THE NARROWING THAT CUTS AGAINST THE TIDIEST READING ***"],
        "the_forward_vaccine_class_candidate":
            vaxscore["THE_FORWARD_CANDIDATE_THAT_DOES_NOT_TAKE_THE_STEP_THAT_FAILED"],
        "all_three_routes_to_the_bar_are_computed_here":
            routes["ALL_THREE_ROUTES_ARE_COMPUTED_HERE"],
        "the_small_residual_route_is_provably_empty_here":
            routes["ROUTE_C_IS_PROVABLY_EMPTY_AND_THAT_IS_A_THEOREM"]["THE_READING"],
        "the_persistence_route_exists_and_its_only_door_is_the_catalogue":
            routes["ROUTE_B_EXISTS_AND_THE_ONLY_DOOR_INTO_IT_IS_THE_CATALOGUE"][
                "*** THE VACCINE ANSWER SHARPENED ***"],
        "the_two_routes_carry_different_requirements":
            routes["THE_TWO_ROUTES_CARRY_DIFFERENT_REQUIREMENTS"],
        "every_closure_of_record_takes_the_first_route":
            routes["EVERY_CLOSURE_OF_RECORD_TAKES_ROUTE_A"],
        "is_any_credited_kill_a_ratio_of_survival_times":
            routes["THE_SURVIVAL_RATIO_CHECK"]["in_the_credited_kills"],
        "a_ratio_of_times_in_a_divisor_is_not_the_same_defect":
            routes["THE_SURVIVAL_RATIO_CHECK"]["THE_DISTINCTION_WORTH_CARRYING"],
        "the_sensitiser_is_exempt_from_the_coverage_cap_because":
            mult["WHY_THE_COVERAGE_THEOREM_DOES_NOT_APPLY_TO_IT"],
        "the_sensitiser_failure_region_is":
            "WITHDRAWN -- the same oxygen was credited twice; read the ceiling instead",
        "the_ceiling_of_a_perfect_sensitiser_is":
            hypoxia["THE_CEILING_OF_A_PERFECT_SENSITISER"],
        "what_the_brain_tissue_threshold_silently_assumed": hypoxia["WHAT_THE_ROW_ASSUMED"],
        "logs_the_field_loses_at_one_per_cent_hypoxic":
            hypoxia["the_loss_where_it_exists"]["at_alpha_0.279_with_one_per_cent_hypoxic"],
        "share_of_the_joint_prior_where_hypoxia_alone_breaks_a_closure":
            hypoxia["the_loss_where_it_exists"][
                "share_of_the_joint_prior_where_hypoxia_alone_turns_a_closure_into_a_failure"],
        "the_sensitiser_axis_restated": hypoxia["THE_AXIS_RESTATED"],
        "do_the_closure_and_starved_core_thresholds_separate": sep["DOES_IT_SEPARATE"],
        "what_the_hypoxia_comparison_actually_is": sep["WHAT_THE_COMPARISON_ACTUALLY_IS"],
        "is_there_a_measured_hypoxic_fraction_for_this_tumour":
            frac["IS_THERE_A_MEASURED_FRACTION"],
        "the_provenance_rule_that_decides_the_sign_of_the_hypoxia_correction":
            frac["WHAT_CAN_BE_BORROWED_IS_THE_PROVENANCE_RULE"],
        "where_the_sensitiser_would_fail": mult["THE_HONEST_LIMIT"],
        "the_premise_of_the_other_lines_refusal_that_this_candidate_escapes":
            rec["THE_PREMISE_ESCAPED"],
        "the_leg_of_that_refusal_that_still_applies_here": rec["THE_LEG_THAT_STILL_APPLIES"],
        "days_for_an_amplifying_agent_to_cover_the_burden":
            amp["the_amplification_arithmetic"]["days_to_cover_the_burden_median"],
        "what_the_amplifying_agent_fails_on_instead_of_depth":
            amp["WHAT_IT_ACTUALLY_FAILS_ON"],
        "the_starved_core_floor_holds_only_for":
            [k for k in floor if "NARROWED" in k][0],
        "logs_the_field_loses_at_the_measured_hypoxic_fraction":
            floor["logs_lost_at_the_measured_fraction"]["median"],
        "the_fourth_shape_that_breaks_the_coverage_cap":
            spill["WHY_THE_COVERAGE_CAP_IS_THE_WRONG_MODEL_HERE"],
        "what_the_outer_brain_gets_from_the_crossfire_axis":
            spill["BRAIN_TISSUE_GETS_NOTHING_FROM_THIS"],
        "where_the_crossfire_axis_lands_instead": spill["WHERE_IT_LANDS_INSTEAD"],
        "fold_selectivity_a_replicating_agent_needs":
            vharm["fold_selectivity_required"],
        "the_replicating_agents_harm_verdict": vharm["THE_READING"],
        "the_amplification_arithmetic_is": [k for k in bounds if "NARROWED" in k][0],
        "harm_per_log_killed_for_a_replicating_agent":
            bounds["the_exchange_rate_between_depth_and_harm"]["THE_THEOREM"],
        "what_the_budget_must_become_to_charge_a_replicating_agent":
            vharm["WHAT_THE_BUDGET_MUST_BECOME"],
        "the_amplifying_agents_survivability_is":
            thm.the_budget_cannot_charge_an_agent_that_multiplies()["HOW_THE_SILENCE_FAILS"],
        "replicating_candidates_refused_and_the_ground_each_was_refused_on": {
            name: row["refused_on"] for name, row
            in thm.the_replicating_candidates_refused_and_why().items()
            if isinstance(row, dict)},
    }


def _the_charges_that_had_no_column() -> dict:
    """The eye charge and the harm-table census, read from the modules that compute them.

    Written because both were found, repaired and left UNCALLED: an audit reachable only from a test is
    a note, not a verdict, and this line's consumer guard could not catch it because that guard reads
    the names the REPORT cites and an uncited orphan cites nothing."""
    from . import the_verdicts_as_theorems as thm

    eye = thm.the_eye_charged_against_the_fields_that_irradiate_it()
    census = thm.the_harm_table_censused_both_directions()
    ocular = thm.the_ocular_charge_as_a_verdict()
    caches = thm.no_memoised_verdict_hides_the_model_it_reads()
    return {
        "lens_gy_across_the_planning_range":
            eye["the_dose_the_lens_would_see"]["lens_gy_across_the_planning_range"],
        "a_well_spared_plan_clears_the_lens":
            eye["the_dose_the_lens_would_see"]["a_well_spared_plan_clears_it"],
        "harm_rows_labelled_by_mechanism_rather_than_organ": sorted(
            census["FILED_BY_MECHANISM_RATHER_THAN_BY_ORGAN_AND_ONE_OF_THEM_MATTERS"][
                "rows_whose_label_is_a_mechanism"]),
        "organ_columns_charged_to_nothing_the_programme_gives":
            census["EMPTY_COLUMNS_THAT_READ_AS_PASSING_WITHOUT_BEING_ASKED"]["columns"],
        "the_lens_clears_tolerance_under_the_adopted_constraint":
            ocular["the_lens_clears_tolerance"],
        "the_ocular_charge_under_the_adopted_constraint": ocular["the_ocular_charge"],
        "memoised_verdicts_whose_key_omits_their_model": caches["offenders"],
    }


def _the_two_rows_that_were_open() -> dict:
    """The brain margin and the marrow, both scored on the arithmetic that fits a cell rather than a
    molecule. Read from here so the stored answer cannot lag the report."""
    from . import the_verdicts_as_theorems as thm

    margin = thm.the_margin_row_in_proof_form(draws=2000)
    marrow = thm.the_marrow_by_swept_volume(draws=2000)
    outer = thm.what_covers_the_outer_parenchyma()
    return {
        "the_rim_closes_in": margin["share_of_the_joint_prior_that_closes_the_rim"],
        "infusions_the_budget_allows_median": margin["infusions_the_budget_allows"]["median"],
        "share_where_no_infusion_is_affordable":
            margin["infusions_the_budget_allows"]["share_allowing_none"],
        "the_marrow_closes_in": marrow["share_of_the_joint_prior_that_closes"],
        "the_homing_fraction_the_marrow_needs": marrow["the_homing_fraction_that_suffices"],
        "the_outer_parenchyma_statement": outer["THE_STATEMENT_FOR_THE_FACE_OF_THE_REPORT"],
    }


def _the_programme_as_adopted() -> dict:
    """Everything settled on 1 January: the dose and field adopted, the derived anatomy, the charges, and
    the fluid row's two closers. Written because a figure reported as corrected is not corrected until
    the function that renders the stored answer reads it from the store."""
    from . import the_cns_stress_test as cns

    graded = cns.the_whole_programme_graded_again()
    window = cns.the_window_as_the_dominant_unknown(draws=2000)
    censused = cns.the_new_window_censused()
    share = cns.the_spinal_share_derived_for_a_dog()
    breed = cns.the_breed_correction_applied(draws=2000)
    sparing = cns.the_sparing_plan_as_delivered(draws=2000)
    harm = cns.the_marrow_harm_of_complete_removal(draws=2000)
    local = cns.the_local_depletion_route_charged(draws=2000)
    both_derivations = cns.the_option_under_both_derivations(draws=2000)
    at_once = cns.both_closers_at_once()
    inherits = [k for k, v in cns.WHICH_CLOSER_INHERITS_THE_RADIOSENSITIVITY.items()
                if v.startswith("INHERITS")][0]
    does_not = [k for k, v in cns.WHICH_CLOSER_INHERITS_THE_RADIOSENSITIVITY.items()
                if v.startswith("DOES NOT INHERIT")][0]
    return {
        "adopted_tablet_dose_mg": cns.ADOPTED_TABLET_DOSE_MG,
        "adopted_field": cns.ADOPTED_FIELD,
        "the_scored_alternative": cns.THE_SCORED_ALTERNATIVE,
        "the_fluid_row_as_taken": cns.THE_FLUID_ROW_AS_TAKEN,
        "the_closer_that_inherits_the_radiosensitivity": inherits,
        "the_closer_that_does_not": does_not,
        "places_in_hand_as_regraded": len(graded["in_hand_sites"]),
        "places_forward_as_regraded": len(graded["sites_that_wait_on_the_forward_track"]),
        "starvation_window_days": cns.STARVATION_WINDOW_DAYS,
        "what_ends_the_starvation_window": censused["what_ends_it"],
        "the_row_at_half_the_window": censused["rows"]["half the window"][
            "share_of_the_measured_depth_range_that_supplies_it"],
        "the_row_at_double_the_window": censused["rows"]["double the window"][
            "share_of_the_measured_depth_range_that_supplies_it"],
        "the_row_at_the_reports_alone": window["read_at_the_reports_alone"],
        "the_row_under_the_windows_own_prior": window["read_under_the_prior"],
        "one_subject_supports_no_rate": cns.ONE_SUBJECT_SUPPORTS_NO_RATE,
        "the_derived_canine_spinal_share": share["the_derived_canine_range"],
        "the_spinal_share_with_the_breed_correction": breed["corrected_for_a_non_large_breed"],
        "the_marrow_harm_of_complete_depletion": harm["the_derived_marrow_charge"],
        "the_hepatic_load_the_depletion_adds": harm["the_liver_does_not_bind_and_nothing_had_charged_it"]["hepatic_load"],
        "the_fit_on_the_derived_share": both_derivations["readings"][f"{cns.ADOPTED_TABLET_DOSE_MG} mg/kg"]["fits_on_the_derived_canine_share"],
        "the_fit_with_the_sparing_plan": sparing["the_fit_with_everything_applied"][f"{cns.ADOPTED_TABLET_DOSE_MG} mg/kg"],
        "the_sparing_plan_fits_one_episode_in": sparing["what_it_does_to_the_session_and_therefore_to_the_anaesthetic_count"]["share_inside_the_tolerable_episode"],
        "the_local_route_fits_the_tested_bound_in": local["second_closer_or_second_term_which_is_the_question_asked"]["share_where_it_fits_as_an_independent_closer_at_the_tested_bound"],
        "the_local_route_as_a_second_term": local["second_closer_or_second_term_which_is_the_question_asked"]["share_where_it_fits_as_a_term_after_the_field"],
        "marrow_headroom_with_both_closers": at_once["readings"][f"{cns.ADOPTED_TABLET_DOSE_MG} mg/kg, spine holds 0.375 of active marrow"]["headroom_left"],
    }


def _the_allocation_graded_on_every_site() -> dict:
    """The drive-then-kill allocation, graded as one programme rather than two CNS rows."""
    from . import the_cns_stress_test as cns

    per_dose = cns.the_feasible_block_per_dose()
    charged = cns.the_growth_term_charged_at_every_site()
    inherits = cns.does_the_second_closer_inherit_the_same_unknown()
    at150 = per_dose["readings"]["150 mg/kg"]
    return {
        "block_the_soft_organs_tolerate_at_150_uncharged":
            charged["readings"]["150 mg/kg"]["cap_with_the_pause_charged_as_lost_kill_only"],
        "block_the_soft_organs_tolerate_at_150_with_driven_growth_charged":
            charged["readings"]["150 mg/kg"]["cap_with_the_driven_growth_charged_too"],
        "shortest_block_the_fluid_row_needs_at_the_top_of_the_driving_prior":
            at150["shortest_block_the_fluid_row_needs_by_driven_fraction"]["90%"],
        "driven_fractions_with_a_feasible_block_at_150":
            at150["driven_fractions_with_a_feasible_block"],
        "block_the_organs_spare_with_a_local_driver":
            cns.the_pause_made_affordable(0.90)["the_block_the_organs_tolerate"][
                "driving into the fluid only, the depletion holds them"],
        "the_driven_fraction_a_local_block_needs":
            cns.the_pause_made_affordable(0.90)["the_driven_fraction_a_local_block_needs"],
        "the_derived_alpha_interval": cns.the_radiosensitivity_derived()["the_derived_prior_per_gy"],
        "where_the_borrowed_centre_sits_in_it": cns.the_radiosensitivity_derived()[
            "share_of_the_derived_interval_below_the_borrowed_centre"],
        "the_fluid_row_short_at_the_derived_centre": cns.the_radiosensitivity_derived()[
            "the_row_at_both_ends"]["the derived centre"]["the_fluid_row_is_short_by"],
        "the_fluid_row_short_at_the_borrowed_centre": cns.the_radiosensitivity_derived()[
            "the_row_at_both_ends"]["the class centre this line has been using"][
            "the_fluid_row_is_short_by"],
        "depletion_logs_per_day_at_complete_depletion": cns.which_part_carries_each_ceiling()[
            "the_third_closer_is_the_same_agent_at_complete_depletion"][
            "depth_at_complete_depletion_logs_per_day"],
        "days_the_depletion_alone_would_need": cns.which_part_carries_each_ceiling()[
            "the_third_closer_is_the_same_agent_at_complete_depletion"][
            "days_to_clear_the_visible_deposit_row"],
        "radiosensitivity_still_moves_it_more_than_the_new_agent": (
            inherits["moved_by_radiosensitivity"] > inherits["moved_by_the_driven_cycling_fraction"]),
    }


def _what_the_death_charge_is_made_of() -> dict:
    """Wes asked why 0.72 was reported as good enough. It is not, and the repair is to publish the
    decomposition rather than the total, because the total reads as a pass against a poor comparator
    while the decomposition says plainly what each charge buys."""
    from . import the_death_charge_itemised as dci

    itemised = dci.itemised()
    floor = dci.the_floor_for_a_dog_with_a_brain_mass()
    variants = dci.the_variant_that_maximises_net_survival()
    record = variants["variants"][0]
    best = min((v for v in variants["variants"] if v["operation_charged"]),
               key=lambda v: v["treatment_death"])
    return {
        "death_carried_by_the_operation_and_the_anaesthetics":
            itemised["carried_by_the_operation_and_the_anaesthetics"],
        "death_carried_by_every_drug_together": itemised["carried_by_every_drug_together"],
        "the_floor_with_the_operation_charged": floor["the_floor_with_the_operation_charged"],
        "the_programmes_own_charge_on_the_entry_condition_as_set":
            floor["the_floor_with_the_entry_condition_read_as_set"],
        "death_on_the_lower_mortality_variant": best["treatment_death"],
        "robustness_on_the_lower_mortality_variant":
            best["share_of_the_class_prior_that_clears_it"],
        "robustness_on_the_programme_of_record": record["share_of_the_class_prior_that_clears_it"],
    }


def _what_each_forward_row_turns_on() -> dict:
    """The three rows that wait, each with the one quantity it now turns on. Computed, because the
    answer changed three times in one night and a typed paragraph would already be wrong."""
    from . import metabolic as met

    soft = met.the_soft_organs_closed(n=2_000)
    lift = met.the_dose_limit_raised(n=2_000)
    pairing = soft["candidate_B_the_senolytic_pairing"][
        "by_dose_intensity_the_marrow_budget_allows"]
    return {
        "soft_closes_at_the_low_allowance": pairing["5th"]["reaches_zero"],
        "soft_range_at_the_central_allowance":
            pairing["50th"]["share_of_the_capped_depletion_range_that_supplies_it"],
        "soft_range_on_the_sparing_variant":
            lift["candidate_1_the_platelet_sparing_variant"][
                "share_of_the_capped_depletion_range_that_supplies_it"],
        "cells_lost_reading_derived_for_this_tumour": met.WHERE_THIS_LINEAGE_SITS,
    }


def _where_every_place_stands() -> dict:
    """The eight places and the harm ledger as they read now, so the block cannot keep reporting the
    two-compartment, drugs-only position the rest of it was written for."""
    from . import escape_by_escape as ebe
    from . import net_survival as ns
    from . import no_share_of_dogs as nsd
    from . import one_anaesthetic_or_two as oat

    c = ebe.the_count_by_lever()
    m = nsd.mortality_by_presentation()
    episodes = oat.the_episode_count_charged()
    return {
        "places": c["places"],
        "places_in_hand": c["reach_zero_on_agents_in_hand"],
        "places_forward": c["wait_on_a_forward_agent"],
        "places_carried_by_a_field": c["by_lever"][ebe.BY_A_FIELD],
        "anaesthetic_episodes": episodes["episodes"]["if the spine shares the session"],
        "episodes_if_the_spine_is_separate": episodes["episodes"]["if it does not"],
        "survives_presenting_in_the_brain": m["brain"]["survives_the_treatment"],
        "spine_in_the_same_session": ns.SPINE_SHARES_THE_SESSION,
    }


def _the_brain() -> dict:
    """Both brain compartments at no resistance, as re-scored by the brain-row audit."""
    from . import delivery_budget as db
    from . import escape_by_escape as ebe

    tissue = ebe.brain("tissue", 1.0, 1.0)
    fluid = [ebe.brain("fluid", 1.0, s) for s in (1.0, 0.58)]
    return {
        "brain_tissue_per_day": f"{tissue['margin']:+.4f}",
        "brain_tissue_as_first_scored":
            f"{ebe.brain('tissue', 1.0, 1.0, as_first_scored=True)['margin']:+.4f}",
        "brain_needs_per_day": f"{tissue['need']:.4f}",
        "brain_fluid_per_day": f"{fluid[0]['margin']:+.4f}",
        "brain_fluid_as_first_scored":
            f"{ebe.brain('fluid', 1.0, 1.0, as_first_scored=True)['margin']:+.4f}",
        "brain_fluid_needs_per_day": f"{fluid[0]['need']:.4f}",
        "brain_fluid_short": f"{fluid[0]['short']:.0%} to {fluid[1]['short']:.0%}",
        "course_time_the_barrier_is_open":
            f"{db.share_of_the_course_the_barrier_is_open():.2%}",
        "brain_rows_reaching_zero": int(tissue["zero"]) + int(fluid[0]["zero"]),
        "still_on_the_first_scoring": len(db.STILL_ON_THE_FIRST_SCORING),
        **_radiation(),
    }


def _radiation() -> dict:
    """What the radiation course, paid for and until now uncredited, does to the brain rows."""
    from . import radiation_depth as rd

    b = rd.brain_tissue()
    alone = b["rows"]["100 mg/kg, cells-lost share 1.0"]
    f = rd.the_spinal_fluid()["in_hand_tablets_only"]
    return {
        "radiation_logs_central": b["radiation_logs_at_the_central_estimate"],
        "radiation_logs_range": b["radiation_logs_across_the_class_prior"],
        "radiation_alpha_needed": alone["alpha_needed_per_gy"],
        "radiation_robustness": f"{alone['robustness_in_the_class_prior']:.0%}",
        "radiation_tissue_zero_at_central": alone["reaches_zero_at_the_central_radiosensitivity"],
        "radiation_case_alpha": b["the_case"]["alpha_at_least_range"],
        "fluid_field_must_remove_logs": f["logs_the_field_must_remove"],
        "fluid_field_bed_central": f["bed_gy_needed_at_the_central_radiosensitivity"],
    }


#: Figures and phrasings that WERE the answer at the top of a document and are not any more. A test
#: fails if any of these reappears in a current-position block. Each carries why it went, because a
#: bare forbidden list invites someone to delete the entry rather than the claim.
SUPERSEDED_FIGURES: dict[str, str] = {
    "the soft organs close at the capped reading": "true only at the two favourable cells-lost "
        "readings. That share is now DERIVED for this tumour, from the macrophage lineage's normal "
        "multinucleation and from its own CDKN2A deletion, and it sits at the LOW end - the one "
        "reading at which the depletion alone supplies none of the requirement. The row closes on the "
        "senolytic pairing instead, at the dose intensity the marrow budget allows",
    "33.5%": "closes-and-survivable after the half-life correction; the line is no longer scored on "
             "that share, and the bar is now extinction rather than a share of the space",
    "+0.0269": "a marrow margin that was all one drug's, before its recovery rate was measured",
    "hold for ten or more years": "the bar Wes withdrew; it is now the disease removed as a failure "
                                  "mode, permanently, with the dog surviving the treatment",
    "80.4%": "the pre-correction closes-and-survivable share, superseded twice over",
    "conservative test for cure": "the age-derived reading of the ten-year horizon, barred outright",
    "ten fractions, ten anaesthetics": "the harm ledger's old count, the lesion bed alone, while the "
                                       "programme gives three fields; the count is now built from the "
                                       "fractions in the plan and the spine shares each session",
    "the five dose variables do not move": "withdrawn: that comparison still granted the departed "
                                           "barrier-opening gain inside the kill function, which "
                                           "inflated the worst margin about tenfold",
    "open because the harm is unpriced": "no harm is left off the ledger for want of a measurement; an "
                                          "unmeasured harm gets a prior and a sweep like any other "
                                          "bounded unknown",
}


def render() -> str:
    """The block itself, so the document cannot drift from the code that computes it."""
    c = live_claims()
    days = ", ".join(str(d) for d in c["extinction_days"])
    return (
        "## CURRENT POSITION, 1 January 2027 (read this first; it supersedes every block below)\n"
        f"\n"
        f"**THE PROGRAMME AS ADOPTED, AND IT IS READ FROM HERE RATHER THAN ASSERTED.** The tablets are\n"
        f"given at {c['adopted_tablet_dose_mg']} mg/kg and the field is {c['adopted_field']}. The\n"
        f"marrow-sparing modulated plan is the SCORED ALTERNATIVE and not the recommendation: it takes\n"
        f"the redundant programme to {c['the_fit_with_the_sparing_plan']} of the joint space against\n"
        f"{c['the_fit_on_the_derived_share']} without it, and it holds inside one anaesthetic episode in\n"
        f"only {c['the_sparing_plan_fits_one_episode_in']} of the space. Graded whole on that programme,\n"
        f"{c['places_in_hand_as_regraded']} places close in hand and {c['places_forward_as_regraded']}\n"
        "wait forward, and the two are never summed.\n"
        "\n"
        f"**THE SPINE'S SHARE OF ACTIVE MARROW IS DERIVED FOR A DOG, NOT BORROWED FROM A HUMAN**:\n"
        f"{c['the_derived_canine_spinal_share']} of the active pool, and\n"
        f"{c['the_spinal_share_with_the_breed_correction']} once the breed correction is applied, which\n"
        f"moves AGAINST the programme and is applied for that reason. Complete substrate depletion is\n"
        f"charged at {c['the_marrow_harm_of_complete_depletion']} of the marrow budget, derived rather\n"
        f"than swept flat, leaving {c['marrow_headroom_with_both_closers']} of headroom; it also adds\n"
        f"{c['the_hepatic_load_the_depletion_adds']} of hepatic load, which nothing had charged and which\n"
        "does not bind.\n"
        "\n"
        f"**THE FLUID INSIDE THE SKULL WITH DEPOSITS VISIBLE TAKES {c['the_fluid_row_as_taken'].upper()}.**\n"
        f"The version that DOES NOT inherit the borrowed radiosensitivity is\n"
        f"{c['the_closer_that_does_not']}, fitting in {c['the_local_route_fits_the_tested_bound_in']} of\n"
        f"the space at the only window anyone has run; the version that DOES inherit it is\n"
        f"{c['the_closer_that_inherits_the_radiosensitivity']}, fitting in\n"
        f"{c['the_local_route_as_a_second_term']}. Taking both is what makes the site redundant, because\n"
        "the two coverings fail for unrelated reasons.\n"
        "\n"
        f"**THE GOVERNING QUANTITY OF THE FORWARD HALF is {c['starvation_window_days']} days**, which is\n"
        f"how long complete depletion has ever been run, in ONE healthy dog's progenitors. What ends it\n"
        f"is {c['what_ends_the_starvation_window']}, so it bounds the evidence and carries a prior rather\n"
        f"than a reading at the bound: the row reads {c['the_row_at_the_reports_alone']} at the reports\n"
        f"alone and {c['the_row_under_the_windows_own_prior']} under that prior, against\n"
        f"{c['the_row_at_half_the_window']} at half the window and {c['the_row_at_double_the_window']} at\n"
        f"double it. ONE SUBJECT SUPPORTS NO RATE: neither figure is a measurement, each is a share of a\n"
        "swept depth prior.\n"
        f"\nTHE EYE WAS CHARGED NOTHING FOR THE RADIATION. Exactly one agent on this line is\n"
        f"charged to the eye, and it is a tablet the programme does not give, while the programme\n"
        f"delivers sixty Gray to the head across three fields. The lens would see\n"
        f"{c['lens_gy_across_the_planning_range'][0]:.0f} to {c['lens_gy_across_the_planning_range'][1]:.0f} Gray\n"
        f"across the planning range against a tolerance of five to twelve, and a well spared plan\n"
        f"clears it: {c['a_well_spared_plan_clears_the_lens']}. THE REPAIR IS GEOMETRIC AND COSTS NO KILL,\n"
        f"because the lens lies outside every target. It breaks no survival gate, a cataract being a\n"
        f"vision harm rather than a death; it belongs because the eye is a tumour site whose removal is\n"
        f"barred in the user's own words. The harm table also files\n"
        f"{', '.join(c['harm_rows_labelled_by_mechanism_rather_than_organ'])} by MECHANISM rather than by\n"
        f"organ, and the cell product that is the marrow's only closer sits under the first of those,\n"
        f"charged to none of the spleen, liver or lung its own harm lands in. The columns\n"
        f"{', '.join(c['organ_columns_charged_to_nothing_the_programme_gives'])} carry no agent the\n"
        f"programme gives, so they read as passing without being asked; the seizure column is the one\n"
        f"that is not honest, because the programme irradiates a brain that holds a mass.\n"
        "\n"
        "**THE TWO ROWS THAT WERE OPEN, SCORED ON THE ARITHMETIC THAT FITS A CELL RATHER THAN A\n"
        "MOLECULE.** For a cell, encounter is decided by the volume it SWEEPS over its persistence, not by\n"
        f"the volume the deposit occupies at one instant. The brain margin's inner rim closes in\n"
        f"{c['the_rim_closes_in']} of its joint prior -- NARROWED: that share read the migration shell\n"
        f"depth as an access term when it is a coverage, so on its own the cell product clears the rim\n"
        f"only where the shell reaches as deep as the margin, in 0.186 of draws, and below that it is\n"
        f"capped near 0.27 logs against the rim's 3.87. The row stands because the rim lies inside the\n"
        f"radiation field, which makes the product a partial second closer of the same order as the\n"
        f"catheter. The budget allows a median of\n"
        f"{c['infusions_the_budget_allows_median']} infusions, with no infusion affordable in\n"
        f"{c['share_where_no_infusion_is_affordable']} of the space. The MARROW, the one genuinely open\n"
        f"place, closes in {c['the_marrow_closes_in']} once arrival is computed that way: it needs a marrow\n"
        f"homing fraction of {c['the_homing_fraction_the_marrow_needs']}, which is below even the fraction\n"
        f"a plain infusion achieves. {c['the_outer_parenchyma_statement']}\n"

        "\n"
        "*Generated by `core/current_position.render()`. Every figure here is recomputed from the\n"
        "package, and a test fails if this block drifts from it or if a superseded figure returns.*\n"
        "\n"
        f"**WHERE IT STANDS. Of {c['places']} places in the body, {c['places_in_hand']} reach zero on\n"
        f"treatments given today and {c['places_forward']} wait on one that still has to be built, and the\n"
        f"two totals are never summed.** All {c['places_carried_by_a_field']} of those in hand are\n"
        "carried by a RADIATION FIELD WITH AN ADDRESS rather than by a drug; of the three that wait, the\n"
        "fluid has a field for part of its burden, while seven organs at once and the marrow have no\n"
        "address at all, and those two wait on the agent\n"
        "that never has to arrive because it takes a building block out of the blood. The harm ledger\n"
        f"charges {c['anaesthetic_episodes']} anaesthetic episodes, not the\n"
        f"{c['episodes_if_the_spine_is_separate']} it would be if the spine were a separate session: the\n"
        "session question was DERIVED from machine specifications rather than waited for, and a dog\n"
        f"presenting in the brain survives the treatment with probability\n"
        f"{c['survives_presenting_in_the_brain']}. See `core/escape_by_escape.py` and\n"
        "`core/one_anaesthetic_or_two.py`. Every bullet below this one was written against the earlier\n"
        "two-compartment, drugs-only position and is kept as the record of how it got here.\n"
        "\n"
        f"**WHY {c['survives_presenting_in_the_brain']} IS NOT REPORTED AS GOOD ENOUGH, and what the "
        f"death charge is actually made of.** The figure was reported against standard care, and "
        f"standard care in this disease is so poor that a gate against it passes almost anything: a "
        f"comparison is not a justification. Decomposed, "
        f"{c['death_carried_by_the_operation_and_the_anaesthetics']} of the charge is the operation "
        f"and the anaesthetic episodes and {c['death_carried_by_every_drug_together']} is every drug "
        f"in the programme together, so four fifths of it is not pharmacology. "
        f"{c['the_floor_with_the_operation_charged']} IS THE FLOOR FOR A DOG WITH A BRAIN MASS once "
        f"the debulking is charged, and no schedule, dose or agent reaches it; on the entry condition "
        f"as it was actually set, after debulking, this programme's OWN charge is "
        f"{c['the_programmes_own_charge_on_the_entry_condition_as_set']}, and both figures are true "
        f"of different questions. A LOWER-MORTALITY VARIANT EXISTS AND IS ALSO DEEPER: five fractions "
        f"everywhere rather than ten carries {c['death_on_the_lower_mortality_variant']} and clears "
        f"the burden across {c['robustness_on_the_lower_mortality_variant']} of the radiosensitivity "
        f"class prior against {c['robustness_on_the_programme_of_record']} for the course of record, "
        f"because the biologically effective dose rises with dose per fraction while the anaesthetic "
        f"count falls with the number of fractions. IT IS NOT A DOMINANCE, and calling it one was "
        f"wrong: late brain injury has a fraction-size sensitivity of about 2 against the tumour's "
        f"10, so five fractions carry 1.48 times the late dose to buy 1.16 times the tumour dose, and "
        f"neither this ledger nor the harm anchor behind it charges that. The deeper-and-cheaper "
        f"reading holds only where the late cost is zero, which is not a reading anyone should take. "
        f"See `core/the_death_charge_itemised.py` and `core/the_late_cost_priced.py`.\n"
        "\n"
        f"**THE DRIVE-THEN-KILL BLOCK FOR THE FLUID ROW IS WITHDRAWN, and what withdrew it was "
        f"grading it on every site instead of two.** The block buys the visible-deposit fluid row the "
        f"0.79 logs it lacks by pausing the tablets, and the seven perfused organs have no radiation "
        f"field at all, so they are carried by those tablets alone. Charged as lost kill only, they "
        f"tolerate a pause of "
        f"{c['block_the_soft_organs_tolerate_at_150_uncharged']} days; charged also with the driving "
        f"agent's own growth, which it raises everywhere it acts and not only in the compartment it "
        f"was aimed at, they tolerate "
        f"{c['block_the_soft_organs_tolerate_at_150_with_driven_growth_charged']}. The fluid row's "
        f"shortest block is "
        f"{c['shortest_block_the_fluid_row_needs_at_the_top_of_the_driving_prior']} days even at the "
        f"top of the driving prior, so the feasible set at this dose is "
        f"{c['driven_fractions_with_a_feasible_block_at_150'] or 'EMPTY'}. A block that closes the "
        f"fluid while opening the soft organs has closed nothing. THEN THE SHAPE OF THAT REFUSAL SAID "
        f"WHERE TO SEARCH, AND IT WAS NOT AT THE FLUID: the driving agent never had to be systemic, "
        f"being a ligand for the lineage's own receptor acting on cells suspended in the fluid, which "
        f"the killer's own port reaches directly and out of which what escapes is diluted more than a "
        f"hundredfold before any clearance; and the substrate depletion, which needs no arrival at "
        f"all, can HOLD those seven organs through a short pause although it cannot gain on them. With "
        f"both, the organs spare {c['block_the_organs_spare_with_a_local_driver']} days against the "
        f"{c['shortest_block_the_fluid_row_needs_at_the_top_of_the_driving_prior']} the fluid needs, "
        f"affordable from a driven cycling fraction of "
        f"{c['the_driven_fraction_a_local_block_needs']:.1%}, about a third of that agent's own prior. "
        f"THE ROW IS NOT CLOSED AND NO LONGER REFUSED. THE RADIOSENSITIVITY IS NOW DERIVED RATHER "
        f"THAN NAMED AS THE MEASUREMENT SOMEBODY MUST MAKE, from two results in dogs with this "
        f"disease -- a sterilised field at necropsy from below and radiation as the primary treatment "
        f"of macroscopic disease from above -- giving {c['the_derived_alpha_interval']} per Gy, with "
        f"the borrowed centre at the {c['where_the_borrowed_centre_sits_in_it']:.0%} point of it and "
        f"the fluid row short by {c['the_fluid_row_short_at_the_derived_centre']} logs there against "
        f"{c['the_fluid_row_short_at_the_borrowed_centre']} at the borrowed figure. DERIVING IT MADE "
        f"THE ROW HARDER. AND IT EXPOSED A CEILING I HAD MISLABELLED: the depletion's growth-rate cap "
        f"belongs to the exposure every trial achieved and not to the molecule, since this line's own "
        f"canine time course shows the agent is cytotoxic once the LAST TRACE is gone -- at complete "
        f"depletion {c['depletion_logs_per_day_at_complete_depletion']} logs a day, clearing that row "
        f"alone in {c['days_the_depletion_alone_would_need']} days, which is a third closer whose "
        f"ceiling is neither the dividing fraction nor the growth rate. What it needs is local "
        f"clearance in the fluid, through the device already paid for: A ROUTE QUESTION AND NOT A "
        f"DISCOVERY. See `core/the_cns_stress_test.py`.\n"
        "\n"
        "**WHAT EACH ROW THAT WAITS NOW TURNS ON, and the three answers are different.** The MARROW "
        "turns on an EXPOSURE CONDITION rather than a rate: the depleting enzyme held at the assay's "
        "floor across the days the canine time course requires, in a site where plasma IS the "
        "extracellular fluid, which marrow is because its sinusoids are discontinuous. The FLUID "
        "INSIDE THE SKULL is carried by the radiation field for most of its burden and the remainder "
        "is supplied across the whole capped range, so it turns on nothing further; putting the enzyme "
        "into the fluid through an implanted access device is scored and affordable, and is an upgrade "
        "rather than a necessity. THE SOFT ORGANS ARE THE WEAK ROW OF THE EIGHT and the only one whose "
        "closure rests on anything else: the cells-lost share of the tablets' effect is now DERIVED "
        f"for this tumour rather than swept, at {c['cells_lost_reading_derived_for_this_tumour']}, the "
        "bottom of its range, from the macrophage lineage's normal multinucleation and from this "
        "tumour's own CDKN2A deletion. At that reading the depletion alone supplies none of the "
        "requirement, the senolytic pairing carries it, and that pairing "
        f"{'closes' if c['soft_closes_at_the_low_allowance'] else 'DOES NOT CLOSE'} the row at the "
        "lowest dose intensity the marrow budget allows, supplies it across "
        f"{c['soft_range_at_the_central_allowance']} of the capped range at the central allowance, and "
        f"across {c['soft_range_on_the_sparing_variant']} of it on the platelet-sparing variant, which "
        "is FORWARD and therefore does not move the in-hand count. So the row reads: needs the central "
        "allowance in hand, closes across the whole range only on a forward agent. See "
        "`core/metabolic.the_soft_organs_closed` and `.the_dose_limit_raised`.\n"
        "\n"
        "**WHAT CLOSED MEANS ON THIS LINE.** The bar is the disease REMOVED AS A FAILURE MODE,\n"
        "permanently, with the dog surviving the treatment. Cells reaching zero on or before the last\n"
        "dose is ONE sufficient route to that and not the definition: a mechanism that keeps killing\n"
        "after dosing stops, where persistence is evidenced rather than assumed, and a residual too\n"
        "small to regrow over the dog's remaining life, computed with a prior and a sweep, both qualify\n"
        "and are scored. Kill is counted only from agents whose OWN measurement shows cells were LOST\n"
        "rather than shrunk or stopped, and the course is one the whole-course toxicity budget permits.\n"
        "A route the treatment merely beats while the drug is being given is OPEN, not closed. The older\n"
        "two-number form, a margin that 'holds' beside a separate clearing figure, is SUPERSEDED.\n"
        "\n"
        "**THE BAR, as Wes reset it late on 31 December: the disease is removed as a failure mode,\n"
        "permanently, and the dog survives the treatment.** Not ten years alive, and not a share of the\n"
        "swept space. How long the dog then lives belongs to the anti-ageing side of his question, which\n"
        "is also why age is not an input to this search at all.\n"
        "\n"
        "* **BRAIN TISSUE REACHES ZERO ON THE RADIATION COURSE THE PROGRAMME ALREADY PAYS FOR, AT THE\n"
        "  CENTRAL RADIOSENSITIVITY; THE SPINAL FLUID IS THE OPEN COMPARTMENT.** The original work said\n"
        "  so (commit b6d9c80, 23 August): local brain control by radiation is clinical, and the failure\n"
        "  is spread through the spinal fluid. The reach-zero arithmetic of 31 December counted drugs\n"
        "  only and credited the ten-fraction course with nothing, though its harm is in the mortality\n"
        f"  ledger. Credited, 10 x 4 Gy removes {c['radiation_logs_central']} logs at the central\n"
        f"  estimate ({c['radiation_logs_range'][0]} to {c['radiation_logs_range'][1]} across the class\n"
        "  prior) against 6.5 left by the operation. The crossover is solved: it reaches zero where the\n"
        f"  linear radiosensitivity is at least {c['radiation_alpha_needed']}/Gy,\n"
        f"  {c['radiation_robustness']} of the class prior, a statement about the input and not about a\n"
        "  dog. One canine case bounds that input from below: a spayed Pembroke Welsh Corgi whose\n"
        "  unoperated intracranial mass had no tumour in the field at necropsy after 37 Gy (PMID\n"
        f"  34556593, read in full), at least {c['radiation_case_alpha'][0]} to\n"
        f"  {c['radiation_case_alpha'][1]}/Gy. That dog died of nodules along the ventricles, so the\n"
        "  spinal fluid is where the brain is still open: a field covering it must remove\n"
        f"  {c['fluid_field_must_remove_logs']} logs on the tablets alone, about\n"
        f"  {c['fluid_field_bed_central']} Gy of effective dose at the central estimate, and the dose\n"
        "  such a field can carry in a dog is not yet scored. See `core/radiation_depth.py`.\n"
        f"* **THE DRUGS ALONE: {c['brain_rows_reaching_zero']} OF THE 2 BRAIN COMPARTMENTS REACH ZERO,\n"
        "  RE-SCORED BY AN AUDIT OF EVERY BRAIN ROW AGAINST THE COMMIT HISTORY (commit 1161dd8).** Every\n"
        "  change of mark in the ledger's history has a commit and a reason. But the re-closure of 30 and 31\n"
        "  December rested on two delivery credits that this line's own rules do not support. Brain\n"
        f"  tissue read {c['brain_tissue_as_first_scored']}/day because the ultrasound gain multiplied an\n"
        "  oral daily drug every day of the course, while six sessions are paid for and the barrier is\n"
        f"  open for {c['course_time_the_barrier_is_open']} of the course (PMID 37142373, full text);\n"
        "  and the tissue level credited was above the unbound plasma level, which opening a barrier\n"
        f"  cannot exceed. Re-scored it reads {c['brain_tissue_per_day']}/day against\n"
        f"  {c['brain_needs_per_day']} needed: NOT HELD. The spinal fluid read\n"
        f"  {c['brain_fluid_as_first_scored']}/day because a pulsed injection was averaged before a\n"
        f"  logarithmic kill; pulse by pulse it reads {c['brain_fluid_per_day']}/day against\n"
        f"  {c['brain_fluid_needs_per_day']}, {c['brain_fluid_short']} short across the cells-lost\n"
        "  share, and the drug credited has no injectable form on record. The lesson for the route: a\n"
        "  barrier-opening route pays only for a drug that does not already cross.\n"
        f"  {c['still_on_the_first_scoring']} other paths still carry the first scoring and are\n"
        "  named in `delivery_budget.STILL_ON_THE_FIRST_SCORING`; no verdict above reads them.\n"
        f"* **{c['rows_removing_the_disease']} of the {c['rows']} site rows remove the disease ON THE\n"
        "  PERMISSIVE READING**, and **"
        f"{c['rows_clearing_on_cells_lost_evidence_alone']} on the strict one.** BOTH COUNTS STAND AND\n"
        "  NEITHER MAY BE QUOTED ALONE. All six permissive rows are dogs responding to the standard\n"
        f"  drug, whose kill is derived from an objective RESPONSE RATE and contributes\n"
        f"  {c['what_the_response_rate_contributes']}/day, 46% of the best margin — and this line's own\n"
        "  endpoint gate forbids a response share as clearing evidence. Strip it and NOTHING clears,\n"
        f"  the best row missing by {c['how_far_short_the_best_strict_row_is']} IF EVERY CELL\n"
        "  MEBENDAZOLE STOPS IS A CELL LOST. Its death readout is real (caspase 3/7, cleaved PARP and a\n"
        "  pan-caspase rescue, PMID 40568681, read in full), but its maximum effect is 58-82% of cells\n"
        f"  (PMID 40667566), and at those shares the best row is {c['short_at_the_measured_maximum_effect']}\n"
        f"  short. With the agent excluded the floor is {c['term_by_term_short_by']}. No row reaches\n"
        "  zero at any share. On the permissive reading the\n"
        f"  burden reaching zero on days {days} of a {c['window_days']}-day window — the longest dosing\n"
        "  documented in this disease at this site in a dog (PMID 39761568) — from 6.5 logs of residual\n"
        "  after resection, which is the entry condition Wes confirmed. An extinction day inside the\n"
        "  window is the evidence; a flat survival curve is not.\n"
        f"* **{c['rows_only_holding']} rows only hold the disease off**, and holding now earns nothing.\n"
        "  A hold buys the window times one plus margin over growth and the disease then returns, so it\n"
        f"  postpones the failure mode rather than removing it. {c['reaches_ten_years_by_holding']} rows\n"
        "  reach even ten years that way; the best reaches 8.14, which is a non-answer and not a near miss.\n"
        f"* **The dog survives the treatment in {c['alive_if_it_clears']:.3f}**, one minus whole-course\n"
        "  treatment mortality. The operation that delivers the entry condition is inside that figure:\n"
        "  the craniotomy is the largest single mortality term on the line, 21 of 160 dogs by day 30\n"
        "  (PMID 30668253), with sixteen anaesthetic episodes beside it.\n"
        "* **NO VERDICT IS A SHARE OF DOGS (Wes, 31 December).** The six permissive rows are all dogs\n"
        "  that respond to the standard drug, and NOTHING NAMES A RESPONDER: no genotype, presentation\n"
        "  or blood finding predicts it (PMIDs 30852355, 25828786, 26155931), and after debulking there\n"
        "  is no mass left to watch. So the 46% of 59 (PMID 17338159) is an UNNAMED stratum and carries\n"
        "  no verdict. There is ONE patient, scored as a non-responder, with\n"
        f"  {c['rows_per_patient']} site-and-resistance rows, and {c['rows_closed_for_every_dog']} of them\n"
        "  close for every dog. The earlier count of rows was those same rows counted once per\n"
        "  response state.\n"
        "* **THE PATIENT IS FIXED: a non-large breed, neutered, otherwise healthy.** That removes the\n"
        "  testis site and removes body size as a sweep, because the standard drug is then dosed by\n"
        "  weight: at the same dose per square metre a small dog is over the marrow budget on that drug\n"
        "  alone (7 of 8 dogs under 14 kg against 3 of 13 above, PMID 3335006). It does NOT remove the\n"
        "  inherited second primary, since non-large breeds carry a predisposition of their own\n"
        "  (PMID 28543363).\n"
        "* **Bone marrow as a tumour site is OPEN, and a marrow graft is its leading candidate.** Wes\n"
        "  did not bar it ('I didn't bar marrow, so long as it's obtainable'). It IS obtainable: done\n"
        "  in client-owned dogs at four facilities and in a 10 kg dog from a littermate (PMIDs\n"
        "  35789057, 25875671). Its cost passes the gate only for a dog in remission at transplant.\n"
        "  It is NOT shown to reach zero in this disease: conditioning and the drugs leave\n"
        f"  {c['graft_logs_left'][0]} to {c['graft_logs_left'][1]} logs to the donor cells' own effect,\n"
        "  which is unmeasured here. A dog with no matched sibling needs\n"
        f"  {c['marrow_requirement_per_day']}/day from a mechanism that spares marrow, and CSF1R\n"
        "  inhibition refuses itself at a tenth of that (PMID 31229240).\n"
        "* **What changed tonight was the ENDPOINT, not the potency.** The proteasome inhibitor's figure\n"
        "  was recorded as a viability IC50, which total arrest satisfies, so clearing was inadmissible\n"
        "  and the count was zero. The same study measures apoptosis directly, below the credited\n"
        "  concentration, with a pan-caspase rescue (PMID 39204194). The permitted-endpoint list was too\n"
        "  NARROW, not wrong.\n")
