"""The window that divides into every requirement, split by modality and read at four lengths."""

from canine_dsp.core import the_window as w


def test_the_divisor_belonged_to_an_agent_the_programme_does_not_give():
    s = w.what_binds_each_length()
    assert s["whose_length_that_was"].startswith("low-dose lomustine")
    assert "NOT IN THIS PROGRAMME" in s["by_modality"]["low-dose lomustine"]["source"]
    # and the longest length supported for an agent that IS given is longer than the divisor
    assert s["longest_supported_for_an_agent_the_programme_does_give"] > s["the_divisor_in_use_until_now"]


def test_each_length_says_whether_harm_follow_up_or_nobody_trying_binds_it():
    for name, row in w.BY_MODALITY.items():
        assert row["binds"].replace(",", " ").replace(".", " ").split()[0] in {"HARM", "FOLLOW-UP", "NOBODY", "NOTHING"}, name


def test_the_requirement_falls_exactly_as_one_over_the_window():
    r = w.the_requirement_is_one_over_the_window()
    assert abs(r["139 days"] / r["278 days"] - 2.0) < 0.01
    assert abs(r["556 days"] / r["278 days"] - 0.5) < 0.01


def test_the_open_rows_are_read_at_every_window_and_nothing_closes_by_lengthening_alone():
    t = w.every_open_row_across_the_window(n=3000)["by_window"]
    marrow = "bone marrow as a TUMOUR site"
    assert t[139][marrow]["rate_needed_at_the_strict_reading"] > t[556][marrow]["rate_needed_at_the_strict_reading"]
    assert t[139][marrow]["share_that_supplies_it"] <= t[556][marrow]["share_that_supplies_it"]


def test_the_four_definitions_of_the_divisor_agree_and_the_second_departed_window_is_named():
    d = w.the_divisor_has_four_definitions()
    assert d["all_equal"], d["values"]
    assert set(d["values"]) == set(w.WHERE_IT_IS_WRITTEN)
    name, days, why = d["a_second_departed_window"]
    assert days == 84.0 and "not given here" in why


def test_every_window_is_classified_four_ways_and_only_dose_limits_are_the_drugs_own():
    s = w.what_binds_each_length()
    assert set(s["by_what_binds_it"]) <= {"HARM", "FOLLOW-UP", "NOBODY TRIED", "NOTHING TO DO WITH THE DRUG"}
    # the two agents that run long are both ended by something other than the drug
    for name in w.LENGTH_PRIOR_DAYS:
        assert w.BY_MODALITY[name]["kind"] == "NOTHING TO DO WITH THE DRUG"
        lo, hi, why = w.LENGTH_PRIOR_DAYS[name]
        assert lo < hi and why
    # the only limited parts are the ones paid as dose
    assert s["by_what_binds_it"]["HARM"] == ["radiation, three fields", "the operation"]
    assert "protocol" in w.A_SECOND_DEPARTED_WINDOW_KIND


def test_the_older_machinery_is_read_on_the_same_test_and_its_contradiction_is_recorded():
    o = w.the_older_machinery_on_the_same_test()
    ccnu = o["found"]["mapk_scenarios.CCNU_EXPOSURE_DAYS"]
    assert ccnu["kind"] == "HARM" and "350" in ccnu["binds"]
    # the contradiction with the divisor is stated rather than quietly reconciled
    assert "400" in o["and_it_disagrees_with_the_divisor"]
    assert "none today" in o["live_consequence"]
