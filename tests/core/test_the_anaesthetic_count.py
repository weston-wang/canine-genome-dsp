from canine_dsp.core import net_survival as ns
from canine_dsp.core import the_anaesthetic_count as ac


def test_the_largest_charge_is_computed_rather_than_assumed():
    r = ac.the_count_solved()
    # it is the schedule the ledger charges, not a figure of its own
    assert r["as_charged_now"]["episodes"] == (
        10 + ns.FRACTIONS_BY_PART["whole brain"] + ac.SPINE_FRACTIONS)
    # and the verdict is that nothing documented lowers it
    assert r["verdict"].startswith("THE COUNT STAYS AT 26")
    assert r["nested_schedules_that_keep_the_depth_and_the_brain_ceiling"] == []


def test_nesting_is_refused_for_a_stated_reason_and_not_for_want_of_evidence():
    rows = ac.every_schedule()
    # nesting into a ten-fraction plan keeps the depth, so the refusal is the brain ceiling
    ten = rows["10 fractions, 11% simultaneous boost"]
    assert ten["robustness_in_the_class_prior"] > 0.5
    assert not ten["inside_the_whole_brain_ceiling"]
    # and where the ceiling holds, the boost cannot carry the bed's dose
    six = rows["6 fractions, 11% simultaneous boost"]
    assert six["inside_the_whole_brain_ceiling"]
    assert six["bed_biologically_effective_dose_gy"] < rows["6 fractions, none"][
        "bed_biologically_effective_dose_gy"]


def test_the_one_saving_available_is_labelled_a_transfer_and_not_taken():
    r = ac.the_count_solved()
    s = r["the_only_saving_available_and_it_is_a_transfer"]
    assert s["episodes"] < r["as_charged_now"]["episodes"]
    assert s["death_at_a_year"] < r["as_charged_now"]["death_at_a_year"]
    assert "no canine craniospinal series" in s["why_it_is_not_charged"]


def test_the_eye_field_was_missing_from_the_count_and_nests_for_nothing():
    r = ac.every_field_in_the_count()
    assert r["missing_and_why_it_matters"]["the globe"]["in_the_episode_count_before"] is False
    # sharing sessions costs nothing; taking its own course costs ten
    assert r["episodes_if_the_eye_nests_in_the_bed_sessions"] < r[
        "episodes_if_the_eye_takes_its_own_course"]
    # and the reason it differs from the whole brain is stated, not asserted
    assert "share sessions at full" in ac.THE_EYE_FIELD["why_it_nests_where_the_whole_brain_did_not"]
    assert ac.THE_EYE_FIELD["the_named_condition"].startswith("dose to normal brain")


def test_the_spine_saving_is_recorded_with_what_would_settle_it_and_is_not_charged():
    s = ac.THE_SPINE_SAVING
    assert s["charged"] is False
    assert s["death_at_a_year"][1] < s["death_at_a_year"][0]
    assert "planning report" in s["what_would_settle_it"]


def test_the_orbital_field_is_priced_rather_than_named_as_a_condition():
    r = ac.the_orbital_field_on_the_brain(n=4000)
    # the physical dose to the nearest brain can reach the prescription, and the volume is what saves it
    assert r["dose_to_the_nearest_brain_gy"][2] >= r["prescription_gy"] - 1e-6
    assert not r["breaches_the_ceiling_at_the_95th"]
    assert r["whole_brain_geud_gy_at_the_largest_volume_share"][1] < r["ceiling_gy"]
    # the zero-event cohort is carried as a bound, and both readings of it are reported, because at
    # face value it does not fit
    both = r["the_harm_charged_both_ways"]
    assert not both["at_the_bound_face_value"]["fits_inside_one_organ_budget"]
    assert "dose-scaled" in both["the_reading_used"]
    # and the term that is not geometry is named with the thing that removes it
    assert r["share_of_draws_where_the_field_edge_reaches_brain"] > 0.0
    assert "image guidance" in r["what_removes_it"]
