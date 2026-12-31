"""The four imports from the platform branch, and the route gap it exposed."""

from canine_dsp import hsa_platform_imports as p


def test_every_import_carries_a_transfer_direction_and_a_limit():
    for name in ("CYTARABINE_CNS_ACCESS", "AUTOPHAGY_BLOCKER", "NON_SUBSTRATE_PREMISE",
                 "CHECKPOINT_HARM"):
        d = getattr(p, name)
        assert any("rule_15" in k for k in d), name
        assert d["verified_at_source"]


def test_the_access_figure_is_not_treated_as_an_agent():
    c = p.CYTARABINE_CNS_ACCESS
    assert "NONE" in c["tier_and_why_it_is_not_a_closing_agent"]
    assert "not a closure" in c["what_it_actually_buys_this_line"]
    # the correction to the secondary summary has to be recorded, not silently applied
    assert "FOUR dogs" in c["correction_to_the_secondary_summary"]
    # and the inflammatory-disease limit travels with the schedule result
    assert "INFLAMMATORY" in c["the_schedule_result_and_what_it_is_evidence_FOR"]


def test_the_autophagy_import_records_the_result_that_argues_against_it():
    a = p.AUTOPHAGY_BLOCKER
    assert "COMPARABLE" in a["the_omission_that_matters"]
    assert "NOT ADDED TO THE PROGRAMME" in a["status_on_this_line"]
    # the kill is explicitly not transferred, only the exposure
    assert "does not transfer" in a["rule_15_transfer_direction"]


def test_the_non_substrate_import_replaces_an_assertion_with_a_measurement():
    n = p.NON_SUBSTRATE_PREMISE
    assert "asserted" in n["what_this_line_had_before"]
    assert "not everywhere" in n["also_worth_recording"]


def test_charging_the_antibody_on_marrow_costs_margin_and_does_not_flip_the_verdict():
    r = p.checkpoint_marrow_recharge()
    assert 0.0 < r["hazard_charged"] < 0.2
    assert r["marrow_budget_left_for_the_drugs"] < 0.33
    assert r["margin_after"] < r["margin_before"]
    assert r["margin_lost"] > 0.05
    assert r["epigenetic_dose_after"] < r["epigenetic_dose_before"]
    assert r["margin_after"] > 0 and r["does_the_verdict_flip"] is False
    # the posterior, not the raw fraction
    assert "Not an observed 8.3%" in r["basis"]


def test_the_in_disease_exposure_is_recorded_as_an_exposure_not_a_negative():
    h = p.CHECKPOINT_HARM
    assert "ONE DOG WITH THIS" in h["the_dossier_did_not_say_this_and_it_matters"]
    assert "not as a negative" in h["the_dossier_did_not_say_this_and_it_matters"]
    assert "EXPOSURE" in h["the_dossier_did_not_say_this_and_it_matters"]


def test_the_metabolic_class_is_enumerated_and_excluded_for_stated_reasons():
    m = p.METABOLIC_DEPENDENCY_AS_A_CLASS
    assert "searched" in m["searched_not_recalled"]
    assert len(m["the_two_nodes_this_names"]) == 2
    # excluded on mechanism, never on absent canine data
    assert "rather than for absent canine data" in m["grade"]
    assert "DEFEATED BY THE VERY ROUTE" in m["the_obvious_agent_and_why_it_is_the_WRONG_one"]
    assert m["what_would_change_it"]


def test_the_lineage_note_is_kept_separate_from_the_clinical_rejection():
    n = p.ANTIANGIOGENIC_LINEAGE_NOTE
    assert "rejection stands" in n["why_it_is_recorded_although_the_class_still_fails"]
    assert "wrong reason" in n["why_it_is_recorded_although_the_class_still_fails"]


def test_nothing_was_pushed_the_other_way_and_the_citation_count_stays_out():
    assert "None of that was pushed" in p.NOTHING_GOES_THE_OTHER_WAY
    assert "NOT recorded as a measure" in p.NOTHING_GOES_THE_OTHER_WAY


def test_the_re_read_changes_nothing_excluded_and_says_why_structurally():
    d = p.WHAT_THE_DE_TRUNCATION_CHANGES
    assert "never" in d["scope_of_the_re_read"]
    ch = d["what_does_change_is_something_this_line_already_accepted"]
    # the one affected input is this line's own, and it does not move, for a stated direction
    assert ch["does_it_change_the_input"].startswith("NO")
    assert "already-conservative" in ch["does_it_change_the_input"]
    assert "HISTORICAL" in ch["the_qualifications_that_were_cut"]
    assert "NOT significant" in ch["the_qualifications_that_were_cut"]


def test_the_truncation_lesson_is_about_bias_not_loss():
    assert "BIASED" in p.WHAT_THE_DE_TRUNCATION_CHANGES["the_general_lesson"]


def test_the_precision_correction_about_the_grade_4_event_is_recorded():
    assert "PRECISION" in p.__doc__ and "conflated" in p.__doc__
