"""The skeletal event scored as a death mode, and the marrow scored as one tissue."""

from canine_dsp import hsa_bone_coupling as bc


def test_the_route_is_classified_as_a_death_mode_not_a_kill_test():
    assert bc.WHAT_KIND_OF_ROUTE_IS_IT["decision"].startswith("NOT A KILL TEST")


def test_the_hazard_rises_with_disease_control():
    """The finding. Every other hazard here falls when control rises; this one does not."""
    r = bc.the_event_is_unmasked_by_success(n=50_000)
    levels = sorted(r["by_control_level"])
    values = [r["by_control_level"][k] for k in levels]
    assert values == sorted(values)          # monotonically increasing in control
    assert r["ratio_best_to_worst"] > 5


def test_the_dominant_unknown_is_named_and_swept_not_fixed():
    i = bc.INPUTS["share_of_dogs_who_develop_a_skeletal_deposit"]
    assert "DOMINANT UNKNOWN" in i["grade"]
    assert "prior" in i and "0.02" in i["prior"]


def test_the_stack_reduces_the_event_and_reports_its_tier_mix():
    s = bc.the_stack(n=30_000)
    losses = [v for _, v in s["lost_to_the_event_by_stack"]]
    assert losses == sorted(losses, reverse=True)      # each measure helps
    assert 0.2 < s["reduction_from_the_full_stack"] < 0.8
    assert set(s["tier_mix"]) == {"anti_RANKL", "local_field", "stabilisation_salvage"}
    assert s["tier_mix"]["anti_RANKL"] == "NEAR-FUTURE"


def test_net_survival_survives_the_new_term_charged_to_both_arms():
    r = bc.net_survival_with_the_skeletal_term(n=30_000)
    assert r["still_positive"] is True
    assert r["net_after"] < r["net_before_the_skeletal_term"]   # it costs something
    assert r["cost_of_the_asymmetry"] > 0


def test_the_marrow_coupling_moves_the_margin_and_not_only_the_budget():
    m = bc.the_marrow_drawn_together()
    g = m["and_it_moves_the_margin_rather_than_only_the_budget"]
    assert g["side_by_side"]["worst_margin"] > g["disease_charged"]["worst_margin"]
    assert (g["disease_charged"]["worst_margin"]
            > g["disease_charged_plus_the_bone_agent"]["worst_margin"])
    # nothing crosses zero, so the coupling costs margin without breaking the gate -- say so
    assert all(v["feasible"] for v in g.values())
    assert all(v["worst_margin"] > 0 for v in g.values())


def test_the_disease_takes_a_real_share_of_the_binding_budget():
    m = bc.the_marrow_drawn_together()
    assert 0.1 < m["share_of_the_room_the_disease_takes"] < 0.4
    assert m["marrow_room_once_the_disease_is_charged"] < m["marrow_room_scored_side_by_side"]


def test_the_bone_seeking_agent_is_the_one_dropped_and_for_a_stated_reason():
    m = bc.the_marrow_drawn_together()
    assert m["the_fix"].startswith("DROP THE BONE-SEEKING RADIOPHARMACEUTICAL")
    assert "17571994" in bc.INPUTS["bone_seeking_radiopharmaceutical"]["grade"]


def test_the_verdict_stays_partial_and_names_what_makes_it_structural():
    v = bc.verdict(n=30_000)
    assert v["route_16_status"].startswith("PARTIALLY CLOSED")
    assert "ALREADY EXISTS" in v["what_makes_it_STRUCTURAL"]
    assert v["net_survival_still_positive"] is True
    # the condition is decidable and stated, not expressed as odds
    assert "if and only if" in v["the_decidable_condition"]


def test_the_single_dog_is_not_quoted_as_a_rate():
    g = bc.INPUTS["stabilisation_rescues_the_event"]
    assert g["value"] == "EXISTENCE PROOF, NOT A RATE"
    assert "ONE DOG" in g["grade"]


def test_the_languages_and_axes_are_reported():
    doc = bc.__doc__
    assert "Japanese" in doc and "Chinese" in doc and "Korean" in doc
    assert "searched-and-empty" in doc


def test_the_strongest_local_measure_at_bone_is_recorded_with_what_it_bought():
    r = bc.WHAT_THE_STRONGEST_LOCAL_MEASURE_AT_BONE_BOUGHT
    assert "AMPUTATION" in r["the_strongest_measure"]
    assert "134 days" in r["what_it_bought"] and "17571994" in r["what_it_bought"]
    # the transfer runs the stronger way: a metastatic deposit is not the source
    assert "strengthens" in r["and_the_transfer_runs_the_STRONGER_way_here"]
    # and it does NOT dispose of the host-directed agent, which aims at the consequence
    assert "anti-RANKL" in r["what_it_does_NOT_dispose_of"]


def test_the_ratio_correction_is_scoped_to_secreted_compartments():
    k = bc.WHICH_KIND_OF_COMPARTMENT_IS_IT
    assert "ultrafiltrate" in k["why_the_ratio_correction_does_not_generalise"]
    assert "SECRETED" in k["this_line_s_compartments"]["cerebrospinal fluid"]
    assert "no barrier at all" in k["this_line_s_compartments"]["bone and marrow"]


def test_the_marrow_constraint_actually_binds_rather_than_passing_silently():
    """Another line's first version of this fix keyed the budget by a name the model did not store,
    so it matched nothing and passed silently. Check the LOAD, not the margin."""
    r = bc.the_constraint_binds()
    assert r["the_load_tracks_the_budget_exactly"] is True
    for row in r["rows"].values():
        assert row["load_sits_at_the_bound"], row
    assert r["an_unknown_organ_name_now_raises"] is True


def test_an_unknown_organ_budget_raises_instead_of_being_ignored():
    import pytest
    from canine_dsp import hsa_optimize as opt
    with pytest.raises(KeyError):
        opt.solve(budgets={"bone_marrow_typo": 0.05})


def test_the_price_rises_with_the_tighter_budget_and_no_reversal_is_manufactured():
    r = bc.the_constraint_binds()
    prices = [r["rows"][k]["shadow_price"]
              for k in ("side_by_side", "disease_charged", "plus_the_bone_agent")]
    assert prices == sorted(prices)
    assert "DOES_NOT_APPLY_HERE" in "".join(r.keys())


def test_the_verdict_is_reported_across_the_state_and_not_at_one_mixture():
    """Another line's single figure hid a failure point because the mixture's mass sat below it."""
    a = bc.across_the_state()
    shares = sorted(a["by_share_of_the_marrow_consumed"])
    margins = [a["by_share_of_the_marrow_consumed"][s]["worst_margin"] for s in shares]
    assert margins == sorted(margins, reverse=True)      # monotone, no cliff
    assert a["fails_anywhere"] is False
    assert a["margin_at_the_extremes"][1] > 0.5          # still positive at 95% consumed
    assert "+0.568" in a["and_the_reason_is_structural_rather_than_lucky"]


def test_the_size_of_the_gain_from_dropping_an_agent_is_scoped_to_its_provenance():
    p = bc.THE_PROVENANCE_POINT
    assert "class assumption" in p["the_same_shape_on_this_line"].lower()
    assert "width of an assumption" in p["what_follows_for_the_recommendation"]


def test_the_route_closes_by_prevention_and_the_earlier_figure_was_inconsistent():
    r = bc.does_prevention_close_it(n=50_000)
    assert r["does_the_route_close_by_PREVENTION"] is True
    assert r["share_of_dogs_lost_to_a_skeletal_event_on_this_programme"] < 0.01
    assert r["fold_difference"] > 5
    # the three readings are ordered from pessimistic to consistent
    med = [r["readings"][k]["median"] for k in
           ("A_the_programme_does_not_touch_bone_seeding",
            "C_B_plus_a_deposit_that_outruns_the_induction",
            "B_only_the_uncontrolled_share_keeps_a_deposit")]
    assert med == sorted(med, reverse=True)


def test_my_own_earlier_figure_is_recorded_as_wrong_rather_than_replaced():
    e = bc.THE_ERROR_IN_MY_OWN_EARLIER_FIGURE
    assert "0.0879" in e["what_skeletal_event_mortality_computed"]
    assert "assumes control twice over" in e["why_that_is_inconsistent"]
    # and the finding the error did not touch survives
    assert "survives the correction" in e["the_unmasking_finding_survives_the_correction"].lower() \
        or "still rises with control" in e["the_unmasking_finding_survives_the_correction"]


def test_route_16_is_marked_closed_by_prevention_but_the_cell_stays_partial():
    r = bc.does_prevention_close_it(n=30_000)
    assert r["SO_THE_MARK_ON_ROUTE_16"].startswith("CLOSED BY PREVENTION")
    assert "stays PARTIALLY CLOSED" in r["SO_THE_MARK_ON_ROUTE_16"]
    assert "DEATH-MODE MITIGATION" in r["SO_THE_MARK_ON_ROUTE_16"]


def test_the_corrected_net_survival_keeps_the_earlier_figure_on_the_record():
    r = bc.net_survival_with_the_corrected_skeletal_term(n=30_000)
    assert r["net_after"] > 0
    assert "0.5248" in r["the_earlier_figure_stays_on_the_record"]
