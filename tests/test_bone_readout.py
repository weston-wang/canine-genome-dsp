"""Two readouts shared one label, and the kills derived from it were overstated."""
import math

import pytest

from canine_dsp.bone import clearance as cl
from canine_dsp.bone import gates as g
from canine_dsp.bone import kill as ki
from canine_dsp.bone import readout as rd
from canine_dsp.bone import scoring as sc


def test_the_two_readouts_are_never_one_constant():
    assert rd.TIME_TO_RELAPSE != rd.OVERALL_SURVIVAL
    # The bundled constant is still in kill.py as the historical label; what must not happen is
    # a NEW constant that covers both, so the two here each name exactly one quantity.
    assert " or " not in rd.TIME_TO_RELAPSE
    assert " or " not in rd.OVERALL_SURVIVAL
    assert " or " in ki.SURVIVAL      # the defect itself, kept visible


def test_every_agent_carrying_a_kill_has_its_readout_named():
    carried = {s.agent for s in ki.EFFECT_SOURCES if s.agent not in ki.NOT_IN_DAYS}
    missing = carried - set(rd.WHICH_READOUT)
    assert not missing, f"readout not declared for {sorted(missing)}"


def test_both_cohorts_that_report_both_readouts_show_the_survival_one_is_larger():
    gap = rd.the_gap_is_life_after_relapse()
    assert len(gap) == 2
    for agent, v in gap.items():
        assert v["days_lived_after_relapse"] > 0, agent
        assert 0.0 < v["share_of_the_treated_arm_spent_with_visible_disease"] < 1.0


def test_the_vaccine_is_overstated_fivefold_by_the_survival_reading():
    gr = g.growth_bar()["per_day"]["median"]
    k = rd.kill_from_each_readout(gr)["peptide vaccine made from bacteria-infected tumour cells"]
    assert k["logs_from_overall_survival"] > k["logs_from_time_to_relapse"]
    ratio = k["logs_from_overall_survival"] / k["logs_from_time_to_relapse"]
    assert 4.5 < ratio < 5.5, ratio
    # 308 against 240 days to metastasis, 621 against 278 to death, in the same dogs.
    assert pytest.approx(k["logs_from_time_to_relapse"], abs=0.05) == gr * 68 / math.log(10)


def test_the_old_figure_is_the_ceiling_of_the_bracket_not_a_value():
    gr = g.growth_bar()["per_day"]["median"]
    br = rd.bracket_for_an_agent_with_only_a_survival_reading(180.0, 134.0, gr)
    assert br["logs"]["floor"] < br["logs"]["ceiling"]
    assert pytest.approx(br["delay_days"]["ceiling"]) == 148.0   # the figure carried before
    assert pytest.approx(br["delay_days"]["floor"]) == 46.0
    assert br["the_old_figure_sits_at"] == "the ceiling"


def test_no_agent_may_assert_clearance_and_the_course_may():
    o = rd.what_each_kill_may_be_used_for()
    assert len(o["agents_that_may_assert_clearance"]) == 1
    assert len(o["agents_that_may_only_assert_holding"]) == 10
    for row in o["rows"]:
        if row["may_assert_clearance"]:
            assert row["class_of_evidence"] == rd.CLEARING_EVIDENCE
        else:
            assert row["class_of_evidence"] == rd.HOLDING_EVIDENCE
            assert row["may_assert_holding"]


def test_the_cure_fraction_implies_a_kill_without_touching_a_median():
    o = cl.the_kill_the_cure_fraction_implies()
    lo, hi = o["implied_log_kill_interval"]
    assert lo < o["implied_log_kill"] < hi
    assert 2.0 < o["implied_log_kill"] < 3.2
    # It has to be read far enough past the last dose that an arrest cannot explain it.
    assert o["course_lengths_after_the_last_dose"] > 5.0
    assert o["basis"] == rd.CLEARING_EVIDENCE


def test_three_independent_derivations_agree_near_two_and_a_half_logs():
    gr = g.growth_bar()["per_day"]["median"]
    from_the_tail = cl.the_kill_the_cure_fraction_implies()["implied_log_kill"]
    from_the_vaccines_own_relapse_reading = rd.kill_from_each_readout(gr)[
        "peptide vaccine made from bacteria-infected tumour cells"]["logs_from_time_to_relapse"]
    floor = rd.bracket_for_an_agent_with_only_a_survival_reading(180.0, 134.0, gr)["logs"]["floor"]
    assert abs(from_the_tail - from_the_vaccines_own_relapse_reading) < 0.3
    lo, _hi = cl.the_kill_the_cure_fraction_implies()["implied_log_kill_interval"]
    assert abs(floor - lo) < 0.3


def test_the_check_no_longer_picks_its_anchor_by_list_order():
    o = cl.the_arm_matched_check()
    assert o["at_day"] == 730          # the latest, not the first at 365
    assert o["in_dogs"] == 157         # and the largest cohort
    assert o["violates_the_inequality_a_cure_must_satisfy"] is True
    assert (o["logs_delivered_reading_the_relapse_interval"]
            < o["logs_delivered_reading_the_survival_difference"])


def test_the_condition_is_not_charged_twice_in_the_ledger():
    o = cl.the_clearing_ledger()
    cond = cl.what_the_condition_is_worth()
    assert o["logs_required_of_the_adjuvant_course"] == cond["what_the_requirement_is"]
    assert o["the_gap"] > 3.0
    assert o["the_gap_at_the_generous_end"] > 2.0


def test_the_closure_does_not_survive_a_measured_pre_relapse_share():
    o = sc.sweep_the_pre_relapse_share()
    assert o["closure_survives_every_share"] is False
    best = o["best_programme_at_each_share"]
    assert best["as carried, the whole survival difference"]["closed"] > 300
    for label in ("measured", "bounded_below"):
        assert best[label]["closed"] == 0, label
        # and the cells become SHORT rather than unreachable: the delivery picture is unchanged.
        assert best[label]["short"] > 500
