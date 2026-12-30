"""The unsourced preset inputs are either ignored by the result or taken out of the verdict."""
import pytest

from canine_dsp import hsa_input_ledger as il


def test_the_inputs_the_result_ignores_move_it_by_less_than_six_points():
    for name in ("seeding rate x0.25 .. x4", "initial burden 0.03 .. 0.3",
                 "exposure jitter 0.15 .. 0.6", "sensitive-clone kill ceiling x0.5 .. x2"):
        lo, hi = il.SWEEP_RESULT[name]
        assert hi - lo < 0.06


def test_the_inputs_the_result_turns_on_move_it_by_more_than_twenty_points():
    for name in ("resistant-clone kill ceilings x0.5 .. x2", "reference exposure x0.2 .. x2",
                 "growth rates x0.9 .. x1.5"):
        lo, hi = il.SWEEP_RESULT[name]
        assert hi - lo > 0.2


def test_removing_the_unsourced_kill_terms_leaves_less_headroom_not_more():
    r = il.conservative_requirement()
    assert r["removal_needed_on_vaccine_visible_clones"] == pytest.approx(0.025, abs=1e-4)
    assert r["removal_delivered"]["proportional"] == pytest.approx(0.0353, abs=5e-4)
    assert r["headroom"]["proportional"] == pytest.approx(1.41, abs=0.02)
    assert r["headroom"]["additive"] < r["headroom_before_the_fix"][0]
    assert r["net_margin_vaccine_visible"]["proportional"] == pytest.approx(-0.0103, abs=5e-4)
    assert r["vaccine_visible_closes"] is True


def test_the_pair_alone_does_not_shrink_a_vaccine_invisible_clone_on_the_strict_reading():
    r = il.conservative_requirement()
    assert r["net_margin_vaccine_invisible"]["proportional"] > 0
    assert r["pair_alone_closes_vaccine_invisible"] is False
    assert "does not show them closed" in r["vaccine_invisible_reading"]


def test_the_conservative_model_has_no_first_drug_kill_and_no_growth_discount():
    model, _, _ = il.conservative_model()
    assert not model.max_kill.any()
    assert model.growth[4] == model.growth.max()


def test_growth_tolerance_sits_between_the_bar_in_use_and_the_tumorgraft_ceiling():
    g = il.growth_tolerance()
    assert g["bar_in_use_per_day"] < g["closes_up_to_per_day"] < g["range_the_data_allow_per_day"][1]
    assert g["closes_up_to_per_day"] == pytest.approx(0.0839, abs=5e-4)
    assert g["closes_up_to_per_day"] < g["closes_up_to_per_day_additive_reading"]
    assert g["closes_up_to_factor"] == pytest.approx(1.52, abs=0.01)
    assert g["doubling_time_days_at_tolerance"] == pytest.approx(8.3, abs=0.1)


def test_every_copied_input_has_its_origin_recorded():
    assert len(il.ORIGIN) >= 7
    assert "histiocytic sarcoma" in il.ORIGIN["kill ceilings"]
