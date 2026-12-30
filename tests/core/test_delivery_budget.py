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
    assert rows[0]["closes_and_survivable"] > 0.81
    assert all(a["closes_and_survivable"] <= b["closes_and_survivable"]
               for a, b in zip(rows, rows[1:]))


def test_every_route_states_what_exists_and_what_must_be_built():
    for r in db.ROUTES:
        assert len(r.exists_today) > 20 and len(r.must_be_built) > 5
        assert len(r.parts_demonstrated) > 2 and len(r.source) > 5


def test_an_unknown_way_of_spending_the_gain_is_rejected():
    with pytest.raises(ValueError):
        db.regate_with_route("oral, systemic (the current best programme)", "magic", n=10)
