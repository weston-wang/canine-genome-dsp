"""C3, C4 and C8 run to the ground."""

import numpy as np

from canine_dsp import hsa_conditions as c
from canine_dsp import hsa_routes as r


def test_the_margin_never_crosses_zero_in_the_feasible_dose_range():
    """This is the whole C3/C4 correction: the dose was never the binding thing."""
    d = c.dose_is_not_the_binding_constraint()
    margins = d["worst_clone_margin_by_dose_fraction"]
    assert all(m > 0 for m in margins.values()), margins
    assert d["margin_there"] > 0.7   # 0.758 after the kill prior was re-centred; was 0.850
    # and it is monotone in dose, so there is no interior dose that does better
    xs = sorted(margins)
    assert [margins[x] for x in xs] == sorted(margins[x] for x in xs)


def test_what_separates_a_failing_draw_is_the_activator_not_the_dose():
    s = c.sweep()
    d = s["what_separates_a_failure_from_a_pass"]
    # Ranked on STANDARDISED separation, because the priors have different widths and a raw
    # difference of means ranks them by prior width instead. On the raw statistic the probit
    # slope comes first purely because its prior is 1.5 wide against the activator's 1.0.
    gap = {k: abs(v["standardised_separation"]) for k, v in d.items()}
    assert max(gap, key=gap.get) == "activator_effect"
    assert gap["activator_effect"] > 1.0
    # CORRECTED 2026-12-31. This test used to assert that the closing agent's own potency
    # ranked behind additivity as well as behind the activator. That was an ARTEFACT of its
    # prior being centred on its own upper bound: with half the mass above the bound almost
    # every draw had enough kill, so the kill could not separate anything. Re-centred onto the
    # bound, the kill is the SECOND most separating input, at 1.15 against the slope's 0.44.
    # The activator is still first, so the decisive condition is unchanged.
    assert gap["closing_agent_kill"] < gap["activator_effect"]
    assert gap["closing_agent_kill"] > gap["radioligand_independence"]
    assert gap["closing_agent_kill"] > gap["probit_slope"]


def test_both_levers_are_real_and_neither_closes_anything():
    w = c.what_the_levers_buy()
    base = w["as_recorded_continuous_budget_0_33"]
    for k in ("platelet_support_frees_budget_to_0_40",
              "platelet_support_frees_budget_to_0_45",
              "intermittent_effect_persists_through_the_gap",
              "both_together"):
        assert w[k] >= base            # each is a gain
        assert w[k] - base < 0.01      # and each gain is under one point
        # (under 0.005 before the kill prior was re-centred; the levers buy slightly more
        #  once the kill is lower, which is the expected direction and still not closure)
    # scored honestly in the direction that hurts: if the kill does not survive the gap,
    # intermittent dosing is a net LOSS, and that is recorded rather than dropped
    assert w["intermittent_kill_strictly_dose_x_time"] < base


def test_a_bigger_budget_raises_the_dose_it_is_supposed_to_raise():
    """Guards the lever itself, so a null result cannot be an artefact of a dead parameter."""
    lo = c.sweep(budget=0.33)["median_allowed_dose_fraction"]
    hi = c.sweep(budget=0.45)["median_allowed_dose_fraction"]
    assert hi > lo
    assert c.sweep(duty=2 / 3)["median_allowed_dose_fraction"] > lo


def test_the_platelet_agonist_carries_a_direction_against_it():
    agonist = [l for l in c.LEVERS_ON_THE_MARROW_BUDGET if "thrombopoietin" in l["lever"]][0]
    assert "CEILING" in agonist["rule_15_direction"]
    assert "upstream" in agonist["rule_15_direction"] or "DOWNSTREAM" in agonist["rule_15_direction"]
    # the cruder substitute is excluded on measured grounds in this disease, not on a hunch
    assert "0.04" in agonist["the_cruder_version_carries_a_measured_penalty"]


def test_c8_heart_closes_mechanically_and_the_drug_axis_is_a_measured_negative():
    h = c.C8_HEART_SAC
    assert h["grade"].startswith("CLOSED")
    neg = h["the_drug_axis_is_a_measured_negative_in_this_exact_compartment"]
    assert "67 dogs" in neg["finding"]
    assert "proxy" in neg["why_this_counts_as_closing_the_search_rather_than_leaving_it_open"]
    # the one-time vs per-session distinction is the point, so it has to be stated
    assert "ONCE" in h["what_does_close_it"]["the_toxicity_charge_and_how_it_differs"]


def test_c8_brain_stays_open_for_a_reason_and_not_for_a_missing_measurement():
    b = c.C8_BRAIN
    assert b["grade"].startswith("OPEN")
    assert "MULTIFOCAL" in b["why_the_mechanical_answer_does_not_transfer"]
    # an open leg must not be reported as "nobody has measured it"
    assert "unmeasured" not in str(b).lower()


def test_the_routes_ledger_was_updated_and_no_condition_is_left_unanswered():
    assert r.ledger()["with_no_answer_at_all"] == []
    by = r.verdict()["conditions_by_grade"]
    assert by["NOT MET"] == 3 and "UNKNOWN" not in by


def test_every_condition_reworked_here_records_what_changed():
    for k, v in c.conditions_after_this_pass().items():
        assert v["was"] and v["now"] and v["change"] and v["closing_path"]
        assert v["was"] != v["now"], k


def test_the_language_pass_records_the_korean_search_as_empty_not_as_skipped():
    k = c.JAPANESE_AND_KOREAN_PASS["korean"]
    assert "searched and empty" in k


def test_the_japanese_local_procedure_is_carried_as_one_dog_not_as_a_rate():
    j = c.JAPANESE_AND_KOREAN_PASS[
        "japanese_local_procedure_FOUND_AND_IT_IS_BETTER_THAN_WHAT_WAS_RECORDED"]
    assert "434" in j["finding"]
    assert "one dog" in j["why_it_matters"] and "not a rate" in j["why_it_matters"]
    # the paper's own counter-evidence has to travel with it
    assert "arrhythmia" in j["the_catch_is_in_the_same_paper"]


def test_the_fatal_mode_is_recorded_without_being_quoted_as_a_rate():
    ch = c.C8_HEART_SAC_CHARGE_CORRECTED
    assert "14 OF THE 16" in ch["the_fatal_mode"]
    assert "NO DENOMINATOR" in ch["how_it_must_be_read"]
    assert "forbids" in ch["how_it_must_be_read"]
    # and the grade does not flip on a complication series
    assert "stays CLOSED" in ch["effect_on_the_grade"]


def test_every_item_disqualified_on_procedural_risk_was_rechecked():
    r_ = c.ONE_OFF_VERSUS_PER_SESSION_RESCORE
    items = r_["items_checked"]
    assert len(items) >= 4
    for it in items:
        assert it["how_it_was_scored"] and it["is_that_right"] and it["rescored"]
    # exactly one moves, and it moves outside the closure programme
    moved = [it for it in items if it["rescored"] != "no change."]
    assert len(moved) == 1
    assert "chemoembolization" in moved[0]["item"]
    assert "closure verdict is unchanged" in moved[0]["rescored"]


def test_the_budget_prices_a_ten_year_hold_and_refuses_it():
    """Blood's defect run here: a per-course-only budget returns the same load for any duration."""
    from canine_dsp import hsa_horizon as H
    r = H.can_this_budget_price_a_ten_year_course(n=8_000)
    assert r["the_budget_answers_differently"], (
        "the budget returned the same verdict for an 18-month and a ten-year course; if the loads "
        "no longer scale with days given, the exposure dimension has been lost")
    assert r["ten_year_course"]["loads"]["inflammation"] > r["recorded_course"]["loads"][
        "inflammation"]
    # the per-course rows must NOT scale: they are fixed-episode agents
    assert r["ten_year_course"]["loads"]["heart"] == r["recorded_course"]["loads"]["heart"]
    assert r["ten_year_course"]["loads"]["circulation"] == r["recorded_course"]["loads"][
        "circulation"]


def test_the_ten_year_figure_is_extinction_not_a_rate_read_past_its_course():
    """Bladder's diagnostic: find the day the course ends, ask what is credited after it."""
    from canine_dsp import hsa_horizon as H
    r = H.when_does_the_tumour_actually_die_out(n=3_000)
    assert r["share_of_cleared_dogs_that_reached_zero_BEFORE_the_last_dose"] > 0.90, (
        "most cleared dogs must reach zero while an agent is still being given; a figure built from "
        "extinctions after the last dose is a while-dosing kill carried past its course")
    assert r["median_day_the_tumour_reached_zero"] < r["last_dose_day"]
    # and the pessimistic persistence branch must need NO post-course credit at all
    strict = H.when_does_the_tumour_actually_die_out(n=3_000, persistence_max_days=84.0)
    assert strict["share_that_needed_a_kill_read_PAST_its_own_course"] == 0.0
