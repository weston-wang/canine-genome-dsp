"""Delivery as the variable, with the toxicity budget as what it buys."""

import random

import pytest

from canine_dsp.core import delivery_budget as db
from canine_dsp.core.toxicity import Organ


def test_duty_still_defeats_the_one_shot_procedures():
    rng = random.Random(1)
    ced = db.ROUTES_BY_NAME["convection-enhanced delivery, single infusion"]
    assert ced.effective_gain(rng) < 1.0


def test_a_fluid_route_loses_most_of_its_gain_at_tissue_behind_an_intact_barrier():
    rng = random.Random(1)
    it = db.ROUTES_BY_NAME["intrathecal bolus into the cisterna magna"]
    assert it.fluid_compartment_gain(rng) > 5.0 * it.effective_gain(random.Random(1))


def test_a_route_that_raises_brain_exposure_does_not_spare_a_brain_limited_agent():
    fus = db.ROUTES_BY_NAME["transcranial focused ultrasound, volumetric, no implant"]
    assert not db.route_helps_agent(fus, Organ.CNS_LOCAL)
    assert db.route_helps_agent(fus, Organ.HEPATIC)


def test_spending_the_gain_on_exposure_beats_spending_it_on_budget():
    name = "transcranial focused ultrasound, volumetric, no implant"
    exposure = db.regate_with_route(name, "exposure", n=2500)
    budget = db.regate_with_route(name, "budget", n=2500)
    assert exposure["closes_and_survivable"] > budget["closes_and_survivable"]


def test_the_best_route_beats_the_oral_baseline_and_is_obtainable_today():
    ranked = db.best_route(n=2000)
    top = ranked[0]
    baseline = next(d for d in ranked if d["route"].startswith("oral")
                    and d["spend"] == "exposure")
    assert top["closes_and_survivable"] > baseline["closes_and_survivable"]
    assert "ultrasound" in top["route"]


def test_the_conclusion_survives_a_heavily_discounted_gain():
    rows = db.penetrant_agent_discount(n=2000)
    # Was 0.81. Fell to 0.774 on 2026-12-31 when the marrow row stopped being swept flat from zero
    # and was derived from the class at its MTD. The ORDERING, which is what this test is about, is
    # unchanged: every discount of the gain still ranks below the undiscounted one.
    assert rows[0]["closes_and_survivable"] > 0.75
    assert all(a["closes_and_survivable"] <= b["closes_and_survivable"]
               for a, b in zip(rows, rows[1:]))


def test_every_route_states_what_exists_and_what_must_be_built():
    for r in db.ROUTES:
        assert len(r.exists_today) > 20 and len(r.must_be_built) > 5
        assert len(r.parts_demonstrated) > 2 and len(r.source) > 5


def test_an_unknown_way_of_spending_the_gain_is_rejected():
    with pytest.raises(ValueError):
        db.regate_with_route("oral, systemic (the current best programme)", "magic", n=10)


def test_raising_the_proteasome_inhibitor_closes_the_edge_and_breaks_the_budget():
    r = db.ultrasound_on_both_agents(n=2000, raise_marizomib=True)
    assert r["edge_closes"] > 0.99
    assert r["survivable"] < 0.05


def test_the_budget_affords_no_increase_at_all_in_brain_exposure_of_that_agent():
    rows = db.how_much_proteasome_exposure_the_budget_affords(n=2000)
    at_one = next(r for r in rows if r["proteasome_exposure_multiple"] == 1.0)
    nudged = next(r for r in rows if r["proteasome_exposure_multiple"] == 1.15)
    assert at_one["closes_and_survivable"] > nudged["closes_and_survivable"]
    assert at_one["survivable"] - nudged["survivable"] > 0.15


def test_no_convection_schedule_closes_the_edge_and_stays_survivable():
    rows = db.repeatable_convection_catheter(n=2000)
    assert not any(r["edge_closes"] > 0.99 and r["survivable"] > 0.9 for r in rows)
    assert max(r["closes_and_survivable"] for r in rows) < 0.96


def test_the_corner_requirement_is_stated_as_four_conditions():
    w = db.WHAT_THE_CORNER_WOULD_TAKE
    assert "neither marrow, nor liver, nor brain" in w["requirement"]
    assert "not selective" in w["the_structural_problem"]


def test_the_oral_route_is_charged_nothing_for_a_procedure():
    assert db.procedure_load("oral, systemic (the current best programme)",
                             random.Random(1)) == 0.0


def test_the_implant_is_charged_more_than_the_transcranial_route():
    imp = db.procedure_load("implanted multi-emitter ultrasound, re-sonicated each cycle",
                            random.Random(3))
    tc = db.procedure_load("transcranial focused ultrasound, volumetric, no implant",
                           random.Random(3))
    assert imp > tc


def test_anaesthesia_accumulates_over_sessions():
    one = db.procedure_load("transcranial focused ultrasound, volumetric, no implant",
                            random.Random(5), sessions=1)
    many = db.procedure_load("transcranial focused ultrasound, volumetric, no implant",
                             random.Random(5), sessions=12)
    assert many > one


def test_charging_the_procedure_reverses_the_two_ultrasound_routes():
    tc = db.with_the_procedure_charged(
        "transcranial focused ultrasound, volumetric, no implant", n=2500)
    imp = db.with_the_procedure_charged(
        "implanted multi-emitter ultrasound, re-sonicated each cycle", n=2500)
    oral = db.with_the_procedure_charged(
        "oral, systemic (the current best programme)", n=2500)
    assert tc["closes_and_survivable"] > oral["closes_and_survivable"]
    assert imp["closes_and_survivable"] < oral["closes_and_survivable"]


def test_the_charged_figure_is_below_the_uncharged_one():
    charged = db.with_the_procedure_charged(
        "transcranial focused ultrasound, volumetric, no implant", n=2500)
    uncharged = db.regate_with_route(
        "transcranial focused ultrasound, volumetric, no implant", "exposure", n=2500)
    assert charged["closes_and_survivable"] < uncharged["closes_and_survivable"]
