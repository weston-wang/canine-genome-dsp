"""Closing a route is not clearing the tumour: the log-kill arithmetic."""
import numpy as np

from canine_dsp import hsa_log_kill as L
from canine_dsp import hsa_horizon as H


def test_the_bar_is_about_eight_logs_and_it_is_the_post_operative_residual():
    r = L.required_logs(n=50_000)
    assert 7.8 <= r["median"] <= 8.4
    assert r["p5_p95"][0] > 6.0 and r["p5_p95"][1] < 9.6
    assert "already spent" in r["what_it_is"]


def test_the_clearance_statistic_agrees_with_the_log_arithmetic():
    for v in L.DELIVERED.values():
        assert abs(v["cleared"] - v["share_meeting_the_bar"]) < 0.02


def test_the_model_can_actually_reach_zero():
    """The structural reason the objection does not land: absolute counts and a Poisson regime."""
    src = open(H.__file__).read()
    assert "10.0 ** p[\"log_left\"]" in src
    assert "rng.poisson" in src
    r = H.simulate(H.RECOMMENDED, n=400, seed=41)
    assert 0.0 < r["tumour_died_out"] < 1.0


def test_the_pessimistic_attribution_puts_this_line_in_the_other_line_s_regime():
    span = L.DELIVERED["spread over the survival span (mammary)"]["median_logs"]
    window = L.DELIVERED["attributed to the dosing window (this line)"]["median_logs"]
    assert span < 4.0 < window           # their best was 1.8 logs
    assert "not a difference of programmes" in L.__doc__.replace("\n", " ")


def test_the_non_rate_elements_are_named_as_such():
    kinds = L.effects_by_kind()
    allornothing = kinds["ALL-OR-NOTHING"]
    assert "splenectomy" in allornothing
    assert any("pericardectomy" in e for e in allornothing)
    assert "CONDITIONING" in kinds


def test_the_three_relayed_checks_each_have_a_result():
    a = L.audit()
    assert a["compounding"].startswith("GUARDED")
    assert a["class_assumption_check"].startswith("PASSES")
    assert a["variant_check"].startswith("PASSES")
    assert "fallback" in L.THE_CLASS_ASSUMPTION_CHECK["rule"].lower()


def test_no_harm_row_carries_both_its_own_measurement_and_a_class_anchor():
    from canine_dsp import hsa_net_survival as N
    for r in N.DEATH_RISKS:
        own = r.get("deaths") is not None and r.get("n") is not None
        assert not (own and r.get("class_anchor")), r["agent"]
