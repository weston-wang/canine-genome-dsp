"""The horizon the verdict is read at, and whether every guard has a caller."""
from canine_dsp import hsa_horizon_and_guards as G
from canine_dsp import hsa_horizon as H


def test_five_years_and_ten_years_give_the_same_answer():
    """Which is what makes the cross-line horizon disagreement immaterial here."""
    for curve in G.SURVIVAL_BY_HORIZON.values():
        assert abs(curve[5.0] - curve[10.0]) <= 0.0011
        assert curve[1.5] > curve[3.0] > curve[5.0]      # and it is a real curve, not a constant
    assert G.audit()["five_year_and_ten_year_agree_within"] <= 0.0011


def test_the_model_horizon_is_ten_years_and_is_called_a_proxy_for_cure():
    assert H.HORIZON == 3650
    t = G.THE_HORIZON_IS_NOT_A_LIVE_ASSUMPTION
    assert "proxy for cure" in t["so_ten_years_from_treatment"]
    assert "Nothing here relaxes it" in t["the_bar_is_the_user_s_and_is_not_changed_here"]


def test_the_horizon_finding_is_not_presented_as_new():
    assert "ALREADY SETTLED HERE" in G.__doc__
    assert G.audit()["horizon_already_settled_in"].startswith("hsa_escape_audit")


def test_the_guard_census_runs_and_does_not_call_every_raise_a_defect():
    g = G.guard_census()
    assert g["functions_that_raise"] > 40
    assert 0 < g["with_no_production_caller"] < g["functions_that_raise"]
    assert "A RAISE ON BAD INPUT IS NOT A GUARD" in \
        G.THE_DISTINCTION_THAT_MAKES_THE_CENSUS_USEFUL["why"]


def test_the_lifespan_function_is_named_as_the_one_with_no_consumer():
    g = G.guard_census()
    assert "hsa_escape_audit.py:remaining_natural_lifespan" in g["uncalled"]
    assert any("remaining_natural_lifespan" in s for s in G.audit()["guards_proper_without_a_caller"])


def test_the_log_kill_check_is_scoped_away_from_the_operations():
    s = G.THE_SCOPE_LIMIT_ON_THE_LOG_KILL_CHECK
    assert "all-or-nothing" in s["where_it_must_NOT_be_applied_here"]
    assert "every margin in hsa_optimize" in s["where_it_applies_here"]
