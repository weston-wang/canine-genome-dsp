"""The marrow graft, restored as a candidate and scored on computed questions."""

from canine_dsp.core import the_marrow_graft_restored as g


def test_it_is_restored_in_wes_s_words_and_not_on_an_inference():
    assert g.WHAT_WES_SAID == "I didn't bar marrow, so long as it's obtainable"
    assert g.the_marrow_row()["obtainable"] is True


def test_the_donor_is_a_named_stratum_and_never_a_share():
    d = g.obtainability()["the_donor"]
    assert d["kind"] == "STRATUM, NAMED" and d["property_that_decides"]
    assert d["at_least_one_match_among"][1] == 0.25
    assert set(g.the_marrow_row()["by_stratum"]) == {
        "no matched sibling", "matched sibling, not in remission at transplant",
        "matched sibling, in remission at transplant"}


def test_the_cost_is_charged_from_the_allogeneic_cohort_and_splits_on_remission():
    gate = g.the_gate(n=4_000)
    assert gate["in remission at transplant"]["with_a_brain_mass_too"]["passes_the_gate"] is True
    assert gate["not in remission at transplant"]["with_a_brain_mass_too"]["passes_the_gate"] is False
    assert (gate["not in remission at transplant"]["without_a_brain_mass"]["treatment_death_at_a_year"]
            > gate["in remission at transplant"]["without_a_brain_mass"]["treatment_death_at_a_year"])
    c = g.ALLOGENEIC_COHORT
    assert c["in_remission"]["dogs"] + c["not_in_remission"]["dogs"] == c["dogs"]


def test_it_does_not_reach_zero_anywhere_in_the_radiosensitivity_prior():
    """If this ever fails the site may close and the mark must be recomputed, not inherited."""
    z = g.does_it_reach_zero()
    for state in z["by_state"].values():
        for key, row in state.items():
            if key == "logs_required":
                continue
            assert row["share_of_the_prior_at_or_above"] == 0.0
            assert row["alpha_needed_to_reach_zero_without_the_graft_effect"] > g.ALPHA_PER_GY[1]
            assert min(row["left_for_the_graft_s_immune_effect_logs"]) > 1.0
    row = g.the_marrow_row()
    assert row["shown_to_reach_zero_in_this_disease"] is False
    assert row["mark"].startswith("OPEN")
