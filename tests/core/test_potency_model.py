"""Modelled potency in canine histiocytic cells, and the mebendazole forward path."""

import random

from canine_dsp.core import potency_model as pm


def test_species_shift_comes_from_the_measured_mebendazole_pair():
    assert 0.1 < 10 ** pm.species_shift_log10() < 0.8


def test_prediction_is_wider_than_the_human_range_and_centred_inside_it():
    r = pm.rgn3067_predicted(n=3000)
    q = r["predicted_ic50_nM"]
    assert q["p05"] < 117 < q["median"] < 616 < q["p95"]
    assert 0 < r["p_ic50_above_worst_human_line"] < 0.5


def test_rgn3067_clears_at_the_median_but_not_at_the_95th_percentile():
    r = pm.rgn3067_predicted(n=3000)
    assert min(r["edge_margin_at_median_prediction"]) > 0
    assert max(r["edge_margin_at_95th_percentile_prediction"]) < 0
    assert r["clears"] is False


def test_mebendazole_uses_dog_measured_levels_and_scales_with_dose():
    lo, hi = pm.mebendazole(100, n=1500), pm.mebendazole(200, n=1500)
    assert hi["csf_average_nM"]["median"] > lo["csf_average_nM"]["median"]
    assert hi["p_every_route_closes"]["invading_edge"] > lo["p_every_route_closes"]["invading_edge"]
    assert hi["p_every_route_closes"]["spinal_fluid"] >= hi["p_every_route_closes"]["invading_edge"]


def test_two_same_site_drugs_beat_either_alone():
    b = pm.both(200, n=1500)["p_every_route_closes_at_the_bar"]["invading_edge"]
    assert b > pm.mebendazole(200, n=1500)["p_every_route_closes_at_the_bar"]["invading_edge"]
    assert b > pm.rgn3067_predicted(n=1500)["p_every_route_closes_at_the_bar"]["invading_edge"]


def test_draw_is_reproducible():
    assert pm.draw_rgn3067_ic50(random.Random(1)) == pm.draw_rgn3067_ic50(random.Random(1))
