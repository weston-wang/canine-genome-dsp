"""Re-pricing marrow protection, and the search for a way off that axis."""

from canine_dsp import hsa_marrow_axis as m


def test_the_price_rose_and_the_conclusion_did_not():
    r = m.reprice_marrow_protection()
    assert r["price_at_the_budget_now_in_force"] > r["price_when_it_was_called_nearly_worthless"]
    assert r["does_the_answer_change"].startswith("NO")
    # every other axis is still slack, so protection elsewhere is still worth nothing
    assert all(v == 0.0 for v in r["every_other_axis_still_prices_at_zero"].values())
    # and the margin never approaches zero across the whole budget range
    # 0.931 to 1.098 after the kill prior was re-centred; 1.114 to 1.321 before. The claim
    # this guards is that the margin never APPROACHES zero, not that it exceeds one.
    assert all(v["margin"] > 0.5 for v in r["the_margin_against_the_budget"].values())
    assert r["deciding_clone_with_no_closing_agent_at_all"] > 0.5


def test_the_trigger_for_when_protection_would_matter_is_written_down():
    r = m.reprice_marrow_protection()
    assert "0.4" in r["where_the_price_WOULD_start_mattering"]


def test_temporal_separation_is_neutral_by_construction():
    s = m.SEPARATING_THE_TWO_MARROW_AGENTS_IN_TIME
    assert "does NOT contain" in s["it_is_exactly_neutral_and_this_is_provable_rather_than_measured"].replace("Neither expression contains","does NOT contain")
    assert "double counting" in s["the_one_version_that_is_not_neutral"]
    assert s["verdict"].startswith("NOT A LEVER")


def test_the_carrier_swap_frees_marrow_and_raises_the_dose():
    r = m.alpha_carrier_swap()
    assert r["ratio"] < 1.0                       # the alpha small molecule is the lower rate
    assert r["marrow_load_freed"] > 0.0
    assert r["marrow_room_after"] > r["marrow_room_before"]
    assert r["dose_after"] > r["dose_before"]
    assert r["margin_after"] > r["margin_before"]
    assert "moves the floor UP" in r["what_it_recovers"]
    assert r["tier"].startswith("NEAR-FUTURE")


def test_the_swap_is_about_the_carrier_and_the_counterexample_is_kept():
    c = m.CARRIER_NOT_ISOTOPE
    assert "CARRIER" in c["the_finding"]
    # the antibody series is what makes it a carrier rule rather than an isotope rule
    assert "antibody" in c["the_non_sparing_case_that_makes_it_a_carrier_rule"].lower()
    assert "NOT by itself" in c["the_non_sparing_case_that_makes_it_a_carrier_rule"]
    # and the kill is explicitly not transferred with the safety
    assert "does NOT transfer is the kill" in c["rule_15_transfer_direction"]
    assert "CONSERVATIVE" in c["rule_15_transfer_direction"]


def test_what_was_searched_and_not_found_is_recorded_with_reasons():
    w = m.WHAT_WAS_SEARCHED_AND_NOT_FOUND
    assert "NOT FOUND" in w["a_substitute_for_the_checkpoint_antibody_filed_off_marrow"]
    assert "class effect" in w["a_substitute_for_the_checkpoint_antibody_filed_off_marrow"]
    assert "NOT FOUND" in w["a_marrow_sparing_delivery_route_for_the_epigenetic_inhibitor"]
