"""The audit must read the same object the solver reads."""
from canine_dsp import hsa_optimize as O
from canine_dsp import hsa_two_collections as T


def test_every_solver_constant_is_compared_against_the_simulations_own_draws():
    d = T.divergences(n=20_000)
    for name in ("VACCINE", "BRAKE_ARREST", "ACTIVATOR_IN_CORNER", "EPI_KILL_AT_FULL_DOSE"):
        assert name in d
        assert d[name]["solver_consumes"] == round(float(getattr(O, name)), 4)


def test_only_the_declared_divergences_diverge():
    """The guard. A fifth divergence appearing quietly is what this fails on."""
    d = T.divergences(n=20_000)
    diverging = {k for k, v in d.items() if not v["agrees_within_5_percent"]}
    allowed = {"BRAKE_ARREST", "_the_interaction_rule"}
    assert diverging == allowed, f"undeclared divergence: {sorted(diverging - allowed)}"


def test_the_activator_constant_matches_the_corners_own_median():
    d = T.divergences(n=50_000)
    row = d["ACTIVATOR_IN_CORNER"]
    assert row["agrees_within_5_percent"], row
    assert "verified" in row["note"]


def test_the_interaction_rule_is_a_rule_not_a_value():
    t = T.THE_FIFTH_DIVERGENCE
    assert "ARITHMETIC RULE" in t["why_no_earlier_check_saw_it"]
    assert "TWO COLLECTIONS CAN DIFFER IN HOW THEY COMBINE" in t["why_no_earlier_check_saw_it"]


def test_the_margin_falls_with_the_interaction_rule_and_fires_the_recorded_trigger():
    m = T.margin_under_each_interaction_rule()
    assert m["full_addition_as_consumed"] > m["mix_0_5"] > m["winner_takes_all"] > 0.0
    assert m["winner_takes_all"] < 0.4 < m["mix_0_5"]
    assert m["nothing_opens"] is True


def test_the_solver_declares_its_own_position_in_the_sweep():
    import inspect
    src = inspect.getsource(O._worst_margin)
    assert "FULL ADDITION" in src
    assert "GENEROUS END" in src
    assert "hsa_two_collections" in src


def test_the_mislabelled_field_was_corrected():
    from canine_dsp import hsa_distant_credit as C
    row = [r for r in C.WHERE_THE_RATES_WERE_MEASURED if "ACTIVATOR_IN_CORNER" in r["input"]][0]
    assert "NOT its hazard ratio" in row["input"]
