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


def test_removing_the_unsourced_kill_terms_raises_the_requirement_it_does_not_lower_it():
    r = il.conservative_requirement()
    assert r["required_per_day"] == pytest.approx(0.0856, abs=5e-4)
    assert r["required_per_day"] > r["required_before_the_fix"]
    assert r["required_for_vaccine_invisible_clones"] > r["required_for_vaccine_visible_clones"]
    assert r["headroom_against_measured"] == pytest.approx((1.28, 1.67), abs=0.02)
    assert r["headroom_against_measured"][0] < r["headroom_before_the_fix"][0]
    assert r["closes"] is True


def test_the_conservative_model_has_no_first_drug_kill_and_no_growth_discount():
    model, _, _ = il.conservative_model()
    assert not model.max_kill.any()
    assert model.growth[4] == model.growth.max()


def test_growth_tolerance_sits_between_the_bar_in_use_and_the_tumorgraft_ceiling():
    g = il.growth_tolerance()
    assert g["bar_in_use_per_day"] < g["closes_up_to_per_day"] < g["range_the_data_allow_per_day"][1]
    assert g["closes_up_to_per_day"] == pytest.approx(0.0707, abs=5e-4)
    assert g["closes_up_to_factor"] == pytest.approx(1.28, abs=0.01)


def test_every_copied_input_has_its_origin_recorded():
    assert len(il.ORIGIN) >= 7
    assert "histiocytic sarcoma" in il.ORIGIN["kill ceilings"]
