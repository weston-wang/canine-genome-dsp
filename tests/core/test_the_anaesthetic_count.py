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
