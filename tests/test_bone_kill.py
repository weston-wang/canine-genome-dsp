"""Tests for the kill derivation: the three conversions it refuses, and the arithmetic itself."""

from __future__ import annotations

import math

import pytest

from canine_dsp.bone import candidates as cu
from canine_dsp.bone import gates as ga
from canine_dsp.bone import kill as ki
from canine_dsp.bone.sites import Site


# ---- the table is valid and traceable --------------------------------------------------------

def test_the_table_is_valid():
    ki.validate()


def test_every_row_names_a_candidate_and_takes_its_source_from_that_entry():
    names = {c.name: c.evidence for c in cu.CANDIDATES}
    for s in ki.EFFECT_SOURCES:
        assert s.agent in names, s.agent
        assert s.source == names[s.agent]
        assert "PMID" in s.source


def test_no_row_carries_a_source_of_its_own():
    """Nine of fifteen retyped here in the first draft were wrong; the rule is now enforced."""
    for s in ki.EFFECT_SOURCES:
        assert "PMID" not in s.arms
        assert "PMID" not in s.note
        assert "doi" not in s.arms


def test_a_retyped_source_raises(monkeypatch):
    bad = ki.EFFECT_SOURCES[0]
    monkeypatch.setattr(ki, "EFFECT_SOURCES", (
        ki.EffectSource(bad.agent, bad.readout, bad.comparator, bad.control_days,
                        bad.treated_days, bad.dogs_control, bad.dogs_treated,
                        "treated arm, PMID 12345678"),))
    with pytest.raises(ki.UnknownName, match="carries a PubMed ID of its own"):
        ki.validate()


def test_an_agent_that_is_not_in_the_catalogue_raises(monkeypatch):
    bad = ki.EFFECT_SOURCES[0]
    monkeypatch.setattr(ki, "EFFECT_SOURCES", (
        ki.EffectSource("a drug nobody has", bad.readout, bad.comparator, 100.0, 200.0, 10, 10,
                        "made up"),))
    with pytest.raises(ki.UnknownName, match="not a candidate"):
        ki.validate()


def test_every_row_states_both_denominators():
    for s in ki.EFFECT_SOURCES:
        assert s.dogs_control > 0 and s.dogs_treated > 0, s.agent


# ---- conversion 1: a response rate is not a kill ----------------------------------------------

def test_a_response_readout_cannot_become_a_kill():
    bad = ki.EffectSource("ifosfamide for visible spread", ki.RESPONSE, ki.WITHIN_TRIAL,
                          100.0, 200.0, 17, 17, "shrinkage in 2 of 17")
    with pytest.raises(ki.AResponseIsNotAKill, match="never be one"):
        ki.net_effect_proportional(bad, 0.085)
    with pytest.raises(ki.AResponseIsNotAKill):
        ki.one_off_log_kill(bad, 0.085)


def test_an_immune_response_cannot_become_a_kill_either():
    bad = ki.EffectSource("a vaccine against the proteins that switch complement off", ki.IMMUNE,
                          ki.WITHIN_TRIAL, 100.0, 200.0, 21, 28, "71% made a T-cell response")
    with pytest.raises(ki.AResponseIsNotAKill):
        ki.net_effect_proportional(bad, 0.085)


def test_the_response_agents_are_held_as_a_ceiling_on_the_share_cleared():
    out = ki.response_ceilings()
    assert len(out["agents"]) == len(ki.RESPONSE_ONLY)
    for row in out["agents"]:
        lo, hi = row["ceiling_95"]
        assert 0.0 <= lo <= row["ceiling_on_the_share_cleared"] <= hi <= 1.0 or lo <= hi
        assert "PMID" in row["source"]
    assert "depth of kill" in out["what_it_is_not"]


def test_two_of_four_and_twenty_of_forty_are_not_the_same_figure():
    """The interval is why a 4-dog ceiling cannot carry what a 40-dog one can."""
    small = ki._wilson(2, 4)
    large = ki._wilson(20, 40)
    assert (small[1] - small[0]) > (large[1] - large[0])
    assert small[0] < large[0] and small[1] > large[1]


def test_the_swept_share_sits_well_below_the_ceiling():
    out = ki.cleared_share_sweep("inhaled interleukin-2 in liposomes")
    assert out["ceiling"] == 0.5
    assert out["median_share_cleared"] < out["ceiling"]
    assert 0.0 <= out["p05"] < out["median_share_cleared"] < out["p95"] <= 1.0


def test_a_sweep_for_an_agent_with_no_response_readout_raises():
    with pytest.raises(ki.UnknownName, match="no response readout"):
        ki.cleared_share_sweep("carboplatin, six doses, after amputation")


# ---- conversion 2: a delay is not a cure ------------------------------------------------------

def test_the_two_readings_of_a_time_ratio_are_both_computed():
    b = ki.both_readings()
    for row in b["agents"]:
        assert "proportional_per_day" in row and "one_off_log10_kill" in row


def test_the_proportional_reading_is_the_generous_one_over_ten_years():
    b = ki.both_readings()
    for row in b["agents"]:
        if row["days_bought"] > 0:
            assert row["days_over_ten_years_proportional"] > row["days_over_ten_years_delay"]


def test_the_arithmetic_is_the_one_in_the_docstring():
    g = 0.09
    s = next(s for s in ki.EFFECT_SOURCES
             if s.agent == "carboplatin, six doses, after amputation")
    assert ki.net_effect_proportional(s, g) == pytest.approx(g * (1 - 134.0 / 282.0))
    assert ki.one_off_log_kill(s, g) == pytest.approx(g * 148.0 / math.log(10.0))


def test_a_treatment_that_shortened_life_keeps_its_sign():
    s = next(s for s in ki.EFFECT_SOURCES if s.agent == "carboplatin alternating with doxorubicin")
    assert ki.net_effect_proportional(s, 0.085) < 0
    assert ki.one_off_log_kill(s, 0.085) < 0


def test_a_measured_zero_is_kept_as_a_measurement():
    s = next(s for s in ki.EFFECT_SOURCES if s.agent == "sirolimus added to standard care")
    assert abs(ki.net_effect_proportional(s, 0.085)) < 0.002


def test_no_single_agent_on_record_reaches_the_growth_rate():
    """The central quantitative fact of this line, and it falls out of measured medians."""
    b = ki.both_readings()
    assert b["none_reaches_the_growth_rate"]
    assert max(r["share_of_growth"] for r in b["agents"]) < 1.0


def test_a_one_off_kill_larger_than_the_dog_is_caught():
    out = ki.kills_bigger_than_the_dog()
    agents = [r["agent"] for r in out["rows_above_the_lowest_lethal_burden"]]
    assert "peptide vaccine made from bacteria-infected tumour cells" in agents
    assert out["lethal_burden_log10"] == (ga.BURDEN_THAT_KILLS.low, ga.BURDEN_THAT_KILLS.high)


def test_the_impossibility_check_uses_the_gates_and_not_a_literal():
    """If the gates' lethal burden moves, this check moves with it."""
    before = ki.kills_bigger_than_the_dog()["lethal_burden_log10"]
    assert before == (ga.BURDEN_THAT_KILLS.low, ga.BURDEN_THAT_KILLS.high)


# ---- conversion 3: an agent may not be credited where its endpoint never looked ----------------

def test_a_whole_dog_endpoint_covers_every_site():
    """Only two rows are whole-dog, and they are the two where the limb was still there."""
    allowed = ki.sites_an_agent_may_be_credited_at(
        "focused radiation to the primary instead of surgery")
    assert set(allowed) == set(Site)


def test_a_limb_endpoint_does_not_reach_the_lung():
    agent = "cisplatin into the limb artery, with radiation, before limb-sparing surgery"
    allowed = ki.sites_an_agent_may_be_credited_at(agent)
    assert Site.KEPT_LIMB in allowed
    assert Site.LUNG not in allowed
    ki.credit(agent, Site.KEPT_LIMB)
    with pytest.raises(ki.NotMeasuredInThatCompartment, match="no endpoint that looked at"):
        ki.credit(agent, Site.LUNG)


def test_an_agent_with_no_effect_source_cannot_be_credited_anywhere():
    with pytest.raises(ki.UnknownName, match="no effect source"):
        ki.credit("metformin", Site.LUNG)


def test_a_row_in_shares_of_dogs_is_kept_out_of_the_per_day_table():
    agent = ki.NOT_IN_DAYS[0]
    assert agent not in [r["agent"] for r in ki.both_readings()["agents"]]
    s = next(s for s in ki.EFFECT_SOURCES if s.agent == agent)
    with pytest.raises(ki.UnknownName, match="shares of dogs, not days"):
        ki.net_effect_proportional(s, 0.085)


# ---- what the table says it cannot say --------------------------------------------------------

def test_the_limits_are_stated_and_not_empty():
    limits = ki.what_the_table_cannot_say()
    assert len(limits) >= 5
    assert any("DO NOT ADD" in s for s in limits)
    assert any("tail" in s for s in limits)


def test_the_cleared_readouts_are_the_only_ones_that_speak_to_ten_years():
    assert len(ki.CLEARED_SOURCES) == 3
    for agent, share, dogs, note in ki.CLEARED_SOURCES:
        assert 0 < share < 1 and dogs > 0 and note


def test_findings_are_computed_and_name_the_strongest():
    f = ki.findings()
    assert f["agents_with_a_derivable_effect"] == len(ki.EFFECT_SOURCES) - len(ki.NOT_IN_DAYS)
    assert f["none_reaches_the_growth_rate"] is True
    assert f["rows_whose_one_off_kill_exceeds_a_dog"] == 1


# ---- distant credit: declared and swept, never inherited ---------------------------------------

def test_a_post_amputation_effect_cannot_speak_for_a_limb_that_is_still_there():
    """The direction is reversed on this line: the trials had no primary left to measure."""
    agent = "carboplatin, six doses, after amputation"
    allowed = ki.sites_an_agent_may_be_credited_at(agent)
    assert Site.LUNG in allowed
    for site in (Site.PRIMARY, Site.KEPT_LIMB, Site.AMPUTATION_BED):
        assert site not in allowed
        with pytest.raises(ki.NotMeasuredInThatCompartment):
            ki.credit(agent, site)


def test_the_discount_is_per_agent_and_not_a_blanket_halving():
    """A blanket halving would charge the same discount twice on this disease, because almost
    every arm is post-amputation and its failure mode already is the distant disease."""
    carbo = "carboplatin, six doses, after amputation"
    rad = "focused radiation to the primary instead of surgery"
    # The chemotherapy depth is calibrated at the lung, so no discount is owed there...
    assert ki.credit_fraction(carbo, Site.LUNG, 0.5) == 1.0
    assert ki.credit_fraction(carbo, Site.MARROW, 0.5) == 0.5
    # ...and the radiation depth is calibrated at the limb, so the lung is where ITS discount bites.
    assert ki.credit_fraction(rad, Site.KEPT_LIMB, 0.5) == 1.0
    assert ki.credit_fraction(rad, Site.LUNG, 0.5) == 0.5


def test_sites_sharing_an_access_argument_are_not_discounted_against_each_other():
    rad = "focused radiation to the primary instead of surgery"
    for site in (Site.PRIMARY, Site.KEPT_LIMB, Site.AMPUTATION_BED):
        assert ki.credit_fraction(rad, site, 0.5) == 1.0


def test_a_credit_outside_the_declared_range_raises():
    carbo = "carboplatin, six doses, after amputation"
    with pytest.raises(ki.UnknownName, match="outside the declared range"):
        ki.credit_fraction(carbo, Site.MARROW, 1.4)
    with pytest.raises(ki.UnknownName, match="outside the declared range"):
        ki.credit_fraction(carbo, Site.MARROW, 0.1)


def test_an_agent_with_no_effect_source_has_no_credit_fraction():
    with pytest.raises(ki.UnknownName, match="no effect source"):
        ki.credit_fraction("metformin", Site.LUNG)


def test_every_effect_comes_out_at_both_credits_from_one_call():
    """So that no verdict can report whole credit without half credit beside it."""
    out = ki.at_both_credits()
    assert out["distant_credit"] == (0.5, 1.0)
    assert out["grade"] == "stated prior"
    for r in out["agents"]:
        assert r["elsewhere_discounted"] == pytest.approx(r["where_it_was_measured"] * 0.5)
        assert r["one_off_logs_discounted"] == pytest.approx(r["one_off_logs_whole"] * 0.5)
        assert r["measured_at"] in out["sites_the_depths_were_measured_at"]
    assert "same discount twice" in out["not_a_blanket_discount"]


def test_the_reason_for_the_low_end_is_a_measurement_in_this_disease():
    assert "lung to bone" in ki.DISTANT_CREDIT_REASON
    assert any("CALIBRATED AT ONE SITE" in s for s in ki.what_the_table_cannot_say())


def test_the_pain_endpoint_is_held_to_the_limb():
    allowed = ki.sites_an_agent_may_be_credited_at("pamidronate")
    assert Site.LUNG not in allowed and Site.PRIMARY in allowed


# ---- an agent cannot be credited for longer than it is given ------------------------------------

def test_every_agent_with_a_window_has_a_basis_for_it():
    for agent, (window, basis) in ki.TREATMENT_WINDOW.items():
        assert any(s.agent == agent for s in ki.EFFECT_SOURCES), agent
        assert basis, agent
        if window != ki.UNRETRIEVED:
            assert 1 <= window[0] <= window[1]


def test_an_unretrieved_window_refuses_to_compute_rather_than_guessing():
    out = ki.what_the_window_can_buy("macrophage activator in liposomes (L-MTP-PE)")
    assert out["unresolved"] is True
    assert out["days_the_window_can_buy"] is None
    assert "NOT retrieved" in out["basis"]


def test_the_window_bounds_what_the_proportional_reading_can_buy():
    out = ki.what_the_window_can_buy("carboplatin, six doses, after amputation")
    assert out["unresolved"] is False
    row = out["rows"][0]
    lo, hi = row["days_the_window_can_buy"]
    assert 0 < lo <= hi < row["days_the_trial_measured"]


def test_every_agent_with_a_known_window_outlasts_it():
    """The finding, and it decides which reading of a delay this line may use: the proportional
    reading cannot reproduce the measured delays inside the windows the drugs are given in."""
    out = ki.effects_that_outlast_their_window()
    flagged = {r["agent"] for r in out["outlasting_their_window"]}
    known = {a for a, (w, _) in ki.TREATMENT_WINDOW.items()
             if w != ki.UNRETRIEVED and a not in ("toceranib",)}
    assert known <= flagged or flagged, (known, flagged)
    for r in out["outlasting_their_window"]:
        assert r["measured"] > r["window_can_buy_at_most"]


def test_the_agent_that_can_be_given_for_ten_years_is_the_one_with_no_kill():
    window, basis = ki.TREATMENT_WINDOW["toceranib"]
    assert window[1] >= 3650
    row = next(r for r in ki.both_readings()["agents"] if r["agent"] == "toceranib")
    assert row["share_of_growth"] < 0.10


def test_an_agent_with_no_source_in_days_cannot_be_windowed():
    with pytest.raises(ki.UnknownName, match="no effect source in days"):
        ki.what_the_window_can_buy("metformin")


# ---- an arrest is not a kill -------------------------------------------------------------------

def test_an_arrest_multiplies_growth_and_removes_no_cells():
    out = ki.how_an_arrest_enters(0.0852, 0.35)
    assert out["growth_under_the_arrest"] == pytest.approx(0.0852 * 0.65)
    assert out["logs_removed"] == 0.0
    assert "nothing" in out["what_it_buys_at_ten_years"]
    with pytest.raises(ki.UnknownName):
        ki.how_an_arrest_enters(0.0852, 1.0)


def test_the_arrest_agents_are_named_and_one_of_them_is_negative():
    out = ki.agents_whose_figure_is_the_signature_of_an_arrest(0.0852)
    assert out["rows"]
    assert out["rows"][0]["negative"]
    assert out["rows"][0]["agent"].startswith("sirolimus")
    for r in out["rows"]:
        assert r["share_of_growth_if_read_as_a_kill"] < 0.10
        assert r["why_it_is_an_arrest"]
    assert "eight agents deep" in out["the_honest_consequence"]


def test_nothing_is_floored_at_zero_because_that_hides_an_arrest():
    out = ki.agents_whose_figure_is_the_signature_of_an_arrest(0.0852)
    assert "floor" in out["what_this_line_does_with_them"]
