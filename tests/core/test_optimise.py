"""The programme as a constrained optimization, and the two methodological answers."""

from canine_dsp.core import interaction_and_states as ias, optimise as op


def test_the_optimizer_beats_the_enumerated_programme_at_the_central_estimate():
    c = op.against_the_enumerated_programme()
    assert c.optimised_margin > c.enumerated_margin


def test_but_the_central_optimum_sits_on_the_constraint_and_is_fragile():
    x = op.optimise(restarts=4)["decisions"]
    enumerated = {"mebendazole_dose": 0.5, "marizomib_dose": 1.0, "adjuncts": 1.0,
                  "delivery_gain": 4.95, "sessions": 6.0}
    assert op.survivable_share(x, n=500) < op.survivable_share(enumerated, n=500)


def test_only_one_organ_has_a_nonzero_shadow_price():
    prices = op.shadow_prices(restarts=3)
    nonzero = [p for p in prices if p["shadow_price_per_unit_budget"] > 0]
    assert len(nonzero) == 1
    assert "CNS" in nonzero[0]["organ"]


def test_the_gate_stays_hard_inside_the_optimizer():
    bad = {"mebendazole_dose": 1.0, "marizomib_dose": 1.5, "adjuncts": 1.0,
           "delivery_gain": 5.9, "sessions": 12.0}
    if not op.feasible(bad):
        assert op.objective(bad) == float("-inf")


def test_the_conclusion_does_not_depend_on_the_agents_being_additive():
    rows = ias.additivity_sweep()
    worst = min(rows, key=lambda r: r["worst_margin_per_day"])
    assert worst["interaction"] == 0.0
    assert worst["verdict"] == "CLOSED"


def test_redistribution_between_closed_compartments_cannot_reopen_the_verdict():
    t = ias.redistribution_theorem()
    assert "conserves" in t.proof or "conserve" in t.proof
    assert "CANNOT change a verdict" in t.consequence


def test_the_lotka_volterra_parameter_count_is_stated_against_what_is_measured():
    d = ias.why_not_lotka_volterra()
    assert d["coefficients_measured_for_this_tumour"] == 0
    assert d["coefficients_a_full_model_needs"] > 50


def test_the_delivery_gain_requires_a_sonication_per_drug_cycle():
    assert op.effective_gain(5.9, 0) == 1.0
    assert op.effective_gain(5.9, 3) < op.effective_gain(5.9, 6)
    assert op.effective_gain(5.9, 6) == op.effective_gain(5.9, 12) == 5.9


def test_the_optimizer_no_longer_takes_the_gain_for_free():
    s = op.optimise(restarts=6)["decisions"]["sessions"]
    assert 5.5 <= s <= 6.5


def test_extra_sessions_past_the_cycle_count_are_never_preferred():
    six = {"mebendazole_dose": 0.5, "marizomib_dose": 1.0, "adjuncts": 1.0,
           "delivery_gain": 5.9, "sessions": 6.0}
    twelve = dict(six, sessions=12.0)
    assert op.objective(six) > op.objective(twelve)


def test_the_record_names_the_organ_the_shadow_prices_actually_support():
    from canine_dsp.core import other_axes
    d = other_axes.the_one_worth_building()
    assert "LOCAL CNS" in d["which_organ"]
    assert "correction" in d
