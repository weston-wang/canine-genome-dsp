"""The metabolic-dependency axis: the route, the enumerated class, and the honest verdict."""

from canine_dsp.core import metabolic as mb
from canine_dsp.core.catalogue import ESCAPES, PARENCHYMA
from canine_dsp.core.regimen import Axis


def test_the_route_exists_in_the_catalogue_on_its_own_axis():
    e = next(e for e in ESCAPES if "metabolic dependency escape" in e.name)
    assert e.axis is Axis.METABOLIC_DEPENDENCY
    # Set at the persister rate, an order of magnitude above the mutational escapes, because the
    # silencing being reversed is epigenetic. That choice works against the agent, not for it.
    assert e.seeding_rate == 1e-7


def test_the_axis_is_not_an_alias_for_ferroptosis_or_autophagy():
    axes = {e.axis for e in ESCAPES}
    assert Axis.METABOLIC_DEPENDENCY in axes
    assert Axis.FERROPTOSIS in axes and Axis.AUTOPHAGY in axes
    assert len({Axis.METABOLIC_DEPENDENCY, Axis.FERROPTOSIS, Axis.AUTOPHAGY}) == 3


def test_the_class_is_enumerated_rather_than_asserted():
    s = mb.screen_summary()
    assert s["classes_enumerated"] >= 12
    # Nothing passes all four filters, which is the honest answer and the reason the corner narrows
    # rather than closes.
    assert s["pass_all_four"] == 0
    assert s["three_of_four"] >= 1
    assert "arginine" in s["best"]
    assert s["already_carried_elsewhere"] >= 2


def test_every_screened_class_carries_a_reason():
    for c in mb.METABOLIC_SCREEN:
        assert len(c.verdict) > 40, c.name
        assert 0 <= c.filters_met <= 4


def test_the_named_corner_is_scored_three_of_four_not_four():
    v = mb.against_the_named_corner()
    assert v["met"] == 3 and v["of"] == 4
    assert v["which_one_fails"] == "brain"
    assert v["spares_brain"] is False
    assert v["crosses_the_intact_barrier"] is True
    assert "glutamine" in v["what_would_close_it"].lower()


def test_the_new_route_does_not_open_a_hole_in_the_catalogue():
    r = mb.does_the_new_route_open(PARENCHYMA)
    assert r["covered_without_a_metabolic_agent"] is True
    assert r["kill_against_it"] > 0.0
    assert r["agents_found"]


def test_the_swept_rate_is_reported_rather_than_a_constant():
    s = mb.supplies_the_requirement(n=4_000)
    assert mb.POTENCY_RANGE[0] * mb.ACCESS_RANGE[0] <= s["p05"] <= s["median_kill"] <= s["p95"]
    assert 0.0 <= s["share_meeting_the_requirement"] <= 1.0
    assert s["required_per_day"] == 0.054


def test_the_agent_is_deliberately_absent_from_the_kill_rate_catalogue():
    """It was added there first and the regression tests caught what one assumed number did."""
    from canine_dsp.core import catalogue as cat

    names = [a.name for a in cat.agents_in(PARENCHYMA)]
    assert not any("arginine" in n for n in names)
    # The access constant stays, with the reason recorded beside it.
    assert cat.SUBSTRATE_DEPLETION_ACCESS[PARENCHYMA] == 0.60


def test_the_languages_and_axes_searched_are_recorded():
    joined = " ".join(mb.SEARCHED)
    for lang in ("ENGLISH", "JAPANESE", "CHINESE", "KOREAN"):
        assert lang in joined
    assert "DELIVERY" in joined


def test_the_depletion_is_rescored_against_todays_rows_and_charges_growth_where_the_drugs_do_not():
    r = mb.the_three_open_rows_on_a_depletion(n=4000)
    marrow = r["by_site"]["bone marrow as a TUMOUR site"]["by_cells_lost_reading"][1.0]
    soft = r["by_site"]["perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"][
        "by_cells_lost_reading"][1.0]
    # the marrow gets no margin from the drugs, so its requirement carries the growth bar too
    assert marrow["rate_still_needed_per_day"] > 0.12 > soft["rate_still_needed_per_day"]
    assert "never has to arrive" in r["no_delivery_condition"] or "destroys the substrate" in r["no_delivery_condition"]
    assert r["track"] == "FORWARD"


def test_the_marrow_pairing_asks_less_of_the_construct_than_the_construct_alone():
    from canine_dsp.core import the_marrow_graft_restored as graft
    pair = mb.the_marrow_on_a_depletion_and_a_targeted_product(n=4000)
    alone = graft.the_graft_for_budget_and_a_targeted_product_for_depth()
    assert pair["product_kill_at_which_it_closes_in_95_percent"] < alone["kill_per_day_the_product_must_reach"]
    shares = list(pair["share_that_closes_by_product_kill_per_day"].values())
    assert shares == sorted(shares)          # more product kill never closes less
    assert "OPEN on measurement" in pair["what_is_still_unmeasured"]


def test_the_marrow_row_is_stated_one_way_and_its_blocker_is_not_the_unmeasured_rates():
    s = mb.the_marrow_row_settled(n=5000)
    assert s["verdict"].startswith("CLOSES ON THE FORWARD TRACK")
    assert "NOT open for want of a measurement" in s["verdict"]
    # every declared range it rests on is named
    assert set(s["declared_ranges_swept"]) == {
        "depletion kill at full depletion", "depletion access in a blood-filled site",
        "targeted product kill"}
    # the harm is charged to the organ injured and graded as the assumption it is
    h = s["the_harm_that_decides_it"]
    assert "immune" in h["charged_to"] and "CLASS ASSUMPTION" in h["grade"]
    assert all(v["passes_at_every_horizon"] for v in h["net_survival"].values())
    # the graft's stratum is not smuggled back in
    assert "matched-sibling stratum is GONE" in s["verdict"]


def test_the_antibody_ceiling_is_priced_per_site_against_the_week_it_appears():
    r = mb.does_the_antibody_ceiling_bite(n=4000)
    soft = r["by_site"]["perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"]
    marrow = r["by_site"]["bone marrow as a TUMOUR site"]
    # the cheapest answer works at the favourable reading and not at the strict one
    assert soft[1.0]["share_clearing_before_day_28"] == 1.0
    assert soft[0.58]["share_clearing_before_day_28"] == 0.0
    # the marrow runs past the day the trials stopped measuring, and that is said
    assert not marrow[1.0]["clears_inside_what_was_measured"]
    assert "unevidenced" in r["what_the_evidence_bounds"]
    assert r["the_answer_if_it_bites"]["same_substrate"] is True


def test_the_marrow_verdict_is_restated_at_every_length_in_the_prior():
    s = mb.the_marrow_under_the_length_prior(n=4000)
    shares = [s["by_days"][k]["share_with_the_targeted_product"] for k in sorted(s["by_days"])]
    assert shares == sorted(shares)           # a longer course never closes less
    assert s["verdict"].startswith("CLOSES ON THE FORWARD TRACK")
    assert "unchanged and examined, not assumed" in s["the_other_seven_rows"]


def test_the_antibody_ceiling_is_answered_by_the_molecule_and_not_by_the_dose():
    r = mb.the_forward_half_after_the_antibody_question(n=4000)
    # every row the depletion carries needs a course shorter than the longest course run without
    # immunogenicity, so the ceiling moves no verdict
    assert all(v["inside_the_course_run_without_immunogenicity"] for v in r["by_site"].values())
    # and at least one needs dosing past the week the antibodies appear, so it was a real question
    assert any(v["needs_dosing_past_the_fourth_week"] for v in r["by_site"].values())
    # the species match is kept as the residual rather than waved through
    assert "foreign to a dog" in mb.THE_SAME_SUBSTRATE_WITHOUT_THE_ANTIBODIES[
        "what_is_still_a_transfer"]


def test_the_rate_is_derived_per_site_rather_than_swept_flat():
    r = mb.the_rate_derived(n=4000)
    # the derivation is a fraction of the SITE'S OWN growth bar, so it is per site, not one number
    rows = r["by_site_under_the_in_vivo_cap"]
    bars = {v["site_growth_bar_per_day"] for v in rows.values()}
    assert len(bars) > 1
    for v in rows.values():
        assert v["rate_under_the_in_vivo_cap_per_day"][2] <= v["site_growth_bar_per_day"] + 1e-9, (
            "the in-vivo readouts are growth delay, so the capped reading may never exceed the bar")
    # the top half of the old flat range is supported by nothing that was found
    assert "NOTHING" in r["which_part_of_the_old_range_each_source_supports"]["0.08 to 0.20"]
    # and the answer is reported as three decisions, one of which is a refusal
    assert len(r["the_three_decisions"]) == 3
    assert "DOES NOT CLOSE" in r["the_three_decisions"]["the marrow"]


def test_the_failing_stratum_has_a_named_answer_rather_than_being_a_stopping_point():
    r = mb.the_rate_derived(n=1000)
    assert "inhibitor of that enzyme restored suppression" in r["term_4_stratum"]
    # the delay in reaching full depletion costs a few per cent of the window and decides nothing
    assert max(r["term_1_share_of_the_window_it_costs"]) < 0.06


def test_the_canine_time_course_makes_the_question_an_exposure_one():
    r = mb.the_canine_time_course()
    rates = r["implied_rate_per_day_lower_bound"]
    # in dog cells the enzyme is far faster than any requirement on this line
    assert min(v for k, v in rates.items() if "marrow" not in k) > 8 * 0.1345
    # deprivation alone is cytostatic and the enzyme is what kills: that is the whole resolution
    assert "8 of 12" in r["deprivation_alone_is_cytostatic"]
    assert "LAST TRACE" in r["the_resolution"]
    # the healthy control is measured in the dog rather than assumed from a class
    assert "IN THE DOG" in r["the_harm_side_in_the_same_experiment"]
    # and the two readings are regimes, not a range
    assert "CONCENTRATION, not a rate" in r["what_it_does_to_the_three_decisions"]


def test_the_polyamine_blocker_is_scored_as_a_partner_not_recorded_as_an_explanation():
    r = mb.the_polyamine_partner()
    # it removes a negative rather than adding depth, and the marrow row is told so plainly
    assert "REMOVES A NEGATIVE" in r["what_it_buys"]
    assert r["so_does_the_marrow_row_move"].startswith("NO")
    # the stratum has a frequency from this line's own lesion, not a coin toss
    lo, hi = r["stratum_and_its_frequency"]["share_of_canine_histiocytic_sarcomas"]
    assert 0.0 < lo < hi <= 0.628
    # its cost is a bound from a zero-event cohort, charged to the organ the class injures
    assert r["what_it_costs"]["rule_of_three_bound"] == round(3.0 / 15.0, 3)
    assert "hearing" in r["what_it_costs"]["charged_to"]
    # and the make-your-own question is answered by measurement, not by co-deletion
    assert "measured rather than inferred" in r["can_the_cell_remake_the_substrate"]["so"]


def test_the_exposure_is_priced_and_duration_is_not_what_binds():
    r = mb.the_exposure_priced(n=4_000)
    # the dish's requirement is in days and the trial answers in days, with room to spare
    assert r["is_duration_the_binding_term"]["multiple"] > 4.0
    assert r["is_duration_the_binding_term"]["verdict"].startswith("NO")
    # the deiminase does not reach the floor the arginase holds
    assert r["which_enzyme"]["ratio"] > 5.0
    # a second enzyme on the same substrate is refused for a mechanistic reason, not a harm reason
    assert r["which_enzyme"]["is_a_second_enzyme_wanted"].startswith("NO")
    # what binds is where the enzyme is, and the gradient runs the unfavourable way
    site = r["what_actually_binds"]["implied_site_concentration_um"]
    assert site[0] >= mb.TRACE_ARGININE_IN_THE_TRIALS_UM and site[-1] > site[0]
    # and the row this agent is needed for is the row with no gradient to close
    assert "marrow" in r["so_which_rows_can_use_it_now"]["no_gradient_to_close"]
    # the harm is a bound from a zero-event cohort and is not split between organs by invention
    assert r["the_normal_tissue_charge_over_that_window"]["rule_of_three_bound"] == round(3.0 / 23.0, 3)
    # the capped reading is still on the record
    assert "capped reading is the honest answer" in r["the_capped_reading_stays_on_the_record"]


def test_the_gradient_moves_the_three_rows_in_three_different_directions():
    r = mb.the_gradient_as_an_axis()
    rows = r["the_three_forward_rows_restated"]
    # the marrow gains the reading, the fluid is untouched, the soft organs lose it
    assert rows["bone marrow"]["reads_now"].startswith("CLOSES ON A STATED EXPOSURE CONDITION")
    assert rows["the fluid inside the skull"]["what_the_gradient_does"].startswith("NOTHING")
    assert "THE WEAK ROW" in rows["perfused soft organs"]["reads_now"]
    # and the weak row is weak for a stated reason: it fails at the least favourable cells-lost reading
    assert rows["perfused soft organs"]["capped_reading_supplies"]["0.58"] == 0.0
    assert rows["bone marrow"]["capped_reading_supplies"]["1.0"] == 0.0
    # the fix is scored, cheap against the device record, and recorded as being in the wrong place
    s = r["shutting_the_gradient_where_it_can_be_shut"]
    assert max(s["punctures_to_hold_the_required_days"]) < mb.DEVICE_MEDIAN_PUNCTURES
    assert s["the_honest_limit"].startswith("THE ROW THIS FIX SERVES IS ALREADY CLOSED")
    # the local release is named as something measurable, not as a mystery
    assert "protein turnover" in mb.WHAT_KEEPS_A_TISSUE_TOPPED_UP


def test_the_soft_organ_row_closes_on_the_pairing_at_the_reading_this_lineage_sits_at():
    r = mb.the_soft_organs_closed(n=4_000)
    # the reading is derived, not swept, and it is the unfavourable end
    assert r["the_reading_this_lineage_actually_sits_at"]["derived"] == 0.58
    assert "CDKN2A" in r["the_reading_this_lineage_actually_sits_at"]["why"]
    # at that reading the depletion alone supplies none of the requirement
    assert r["its_requirement_by_cells_lost_reading"]["0.58"] > 0.02
    # the pairing closes it at the central and upper allowed intensity and NOT at the lower
    p = r["candidate_B_the_senolytic_pairing"]["by_dose_intensity_the_marrow_budget_allows"]
    assert p["5th"]["reaches_zero"] is False
    assert p["50th"]["reaches_zero"] is True and p["95th"]["reaches_zero"] is True
    # concurrency is forced by the genotype, not chosen
    assert r["candidate_B_the_senolytic_pairing"]["must_be_concurrent"] is True
    # the cell product closes on rate but its harm is in the same tissue as its target
    assert r["candidate_A_the_cell_product"]["share_of_its_declared_range_that_supplies_each_reading"]["0.58"] > 0.9
    assert "IN THE SAME TISSUE" in r["candidate_A_the_cell_product"]["but_the_harm_gets_WORSE_here_not_better"]
    # radiation contributes zero WITH a reason rather than being omitted
    assert r["candidate_D_radiation"]["contribution"] == 0.0
    assert "three different body cavities" in r["candidate_D_radiation"]["why_zero_rather_than_omitted"]
    # and the row no longer turns on the cells-lost share
    assert r["what_the_row_turns_on_after_this_pass"].startswith("NOT the cells-lost share")


def test_the_sparing_variant_lifts_the_limit_past_the_allowance_the_row_needed():
    r = mb.the_dose_limit_raised(n=4_000)
    c = r["candidate_1_the_platelet_sparing_variant"]
    # it is a lifted DOSE LIMIT, not a lifted ceiling: its own load is far below the parent's
    assert min(c["fold_lower"]) > 5.0
    assert c["intensity_it_permits"] == 1.0 and c["is_it_past_the_allowance_the_row_needed"] is True
    assert c["share_of_the_capped_depletion_range_that_supplies_it"] == 1.0
    # and it stays on the forward track, so the in-hand count does not move
    assert c["track"].startswith("FORWARD")
    # the burst argument is recorded as directional and refused for the reason the line already gave
    assert "NOT QUANTIFIABLE ON THIS RECORD" in r["candidate_2_the_burst_schedule"]["why_it_is_not_credited"]
    # platelet support is refused on mechanism, not on paperwork
    assert "A MECHANISTIC REASON" in r["candidate_3_platelet_support"]["why_it_is_not_credited"]
    # concurrency does not restrict the schedule, because the arrest is continuous
    assert r["does_concurrency_restrict_the_schedule"]["answer"].startswith("NO")
    # and the gap at the low allowance is stated in dog-measurable terms
    assert "platelet count" in r["the_answer_asked_for"]


def test_the_sparing_variant_does_not_move_the_in_hand_count():
    """The newest thing on the forward side is doing real work there, so the two tracks are checked
    again: the row's whole-range closure is attributed to a FORWARD agent and the in-hand total is
    unchanged by it."""
    from canine_dsp.core import escape_by_escape as ebe

    lift = mb.the_dose_limit_raised(n=2_000)
    c = ebe.the_count_by_lever()
    assert lift["candidate_1_the_platelet_sparing_variant"]["track"].startswith("FORWARD")
    assert c["reach_zero_on_agents_in_hand"] == 5 and c["wait_on_a_forward_agent"] == 3
    assert c["places"] == c["reach_zero_on_agents_in_hand"] + c["wait_on_a_forward_agent"]
    # and the in-hand reading of the soft-organ row is the CENTRAL allowance, not the whole range
    soft = mb.the_soft_organs_closed(n=2_000)["candidate_B_the_senolytic_pairing"][
        "by_dose_intensity_the_marrow_budget_allows"]
    assert soft["50th"]["share_of_the_capped_depletion_range_that_supplies_it"] < 1.0
    assert lift["candidate_1_the_platelet_sparing_variant"][
        "share_of_the_capped_depletion_range_that_supplies_it"] == 1.0
