"""The computed model: growth, harm, the catalogue, and the conjunction.

Each test here exists because running the code produced a wrong number first. The comments say which.
"""

import math

import pytest

from canine_dsp.mast_cell import agents, closure, evidence, harm, kinetics, sites


# ---------------------------------------------------------------------------------------------------- growth
def test_the_two_derivations_of_growth_agree_within_a_factor_of_about_two():
    r = kinetics.reconciliation()
    assert 0.3 < r.ratio < 3.0, r.reading


def test_the_anchor_that_refutes_its_own_assumption_is_kept_and_flagged():
    """The first version read every cohort as regrowing from a surgical residual, which asked one tumour to cross
    seven logs in two months. The anchors now declare whether the tumour was left in place, and the one that still
    implies an impossible rate is KEPT and labelled rather than dropped."""
    flagged = kinetics.anchors_that_refute_their_own_assumption()
    assert flagged, "a flagged anchor was silently removed"
    for name, a in flagged.items():
        assert a["reading"], name
        assert a["implied_rate_per_day"] > a["fastest_the_count_allows"]


def test_one_survivor_reaches_a_lethal_burden_inside_the_ten_year_goal():
    """This is the arithmetic that makes 'ten years disease free' mean 'no survivor', rather than asserting it."""
    r = closure.a_single_survivor_is_lethal_inside_the_goal()
    assert r["one_survivor_is_lethal_inside_the_goal"]
    assert 1.0 < r["years"] < 5.0


# ------------------------------------------------------------------------------------------------------ harm
def test_a_load_is_a_probability_and_never_exceeds_one():
    """Summing entries inside an organ put the gut at 1.9. Entries now combine as a union."""
    totals = harm.organ_totals({a: 6.0 for a in {h.agent for h in harm._LEDGER}})
    for organ, load in totals.items():
        assert 0.0 <= load <= 1.0, (organ, load)


def test_three_readings_of_one_risk_are_not_three_risks():
    """Three cohorts measuring vinblastine marrow suppression are one risk. Added, they put the marrow at 0.80 for
    a four-cycle course whose own trial reports one severe event in seventeen."""
    grouped = harm.organ_totals({"vinblastine": 4.0}, include_disease=False)["marrow"]
    level = evidence.value("chance_constraint_quantile")
    alone = max(harm.whole_course_rate(evidence.fact(h.fact_name).upper(level), 4.0)
                for h in harm.harms_of("vinblastine") if h.organ == "marrow" and h.kind in harm.SERIOUS_KINDS)
    assert math.isclose(grouped, alone, rel_tol=1e-9), (grouped, alone)


def test_the_budget_counts_serious_kinds_only():
    """Four of six healthy dogs on a steroid grew an endoscopic ulcer with no clinical signs. Counted as serious,
    it spent the gut budget before any drug acted, so the kind-of-event field has to change a number here."""
    with_all = harm.organ_totals({"prednisolone": 1.0}, include_disease=False, serious_only=False)["gut"]
    serious = harm.organ_totals({"prednisolone": 1.0}, include_disease=False, serious_only=True)["gut"]
    assert with_all > serious
    assert "prednisone_gut" in harm.reported_beside_the_budget({"prednisolone": 1.0})


def test_a_reduced_dose_is_derived_through_the_probit_and_is_monotone():
    full = 1.0 / 17.0
    rates = [harm.reduced_dose_rate(full, d) for d in (1.0, 0.8, 0.64, 0.5)]
    assert rates[0] > rates[1] > rates[2] > rates[3]
    assert math.isclose(rates[0], full, rel_tol=1e-9)


def test_every_organ_in_the_ledger_is_declared_and_an_unknown_one_raises():
    """The lymph node line keyed its budget by one name while the model stored another, so it matched nothing and
    passed in silence. An unrecognised organ has to raise."""
    assert set(h.organ for h in harm._LEDGER) <= set(harm.ORGANS)
    with pytest.raises(harm.UnknownOrgan):
        harm._h("planted", "planted agent", "an organ nobody declared", "treatment", "once",
                "severe clinical event", "vinblastine_febrile_neutropenia_per_cycle")


# -------------------------------------------------------------------------------------------------- catalogue
def test_an_undeclared_compartment_raises_rather_than_reading_as_reach():
    with pytest.raises(agents.ReachNotDeclared):
        agents.agent("masitinib").reaches_compartment("somewhere_else")


def test_an_assumed_kill_rate_stays_out_of_the_catalogue():
    """The histiocyte line watched one assumed rate become the best answer to ten of eleven routes at a stroke."""
    assumed = [a.key for a in agents.AGENTS.values() if a.kill_is_assumed]
    assert assumed
    for key in assumed:
        assert key not in [a.key for a in agents.catalogue()]
        assert key in [a.key for a in agents.catalogue(include_assumed=True)]


def test_a_beam_crosses_a_barrier_and_an_antibody_does_not():
    assert agents.agent("ocular_radiation").reach_fraction("barrier") == 1.0
    assert agents.agent("checkpoint_antibody").reach_fraction("barrier") == 0.0
    assert 0.0 < agents.agent("masitinib").reach_fraction("barrier") < 1.0


def test_two_agents_of_one_class_are_not_two_kills():
    """Found by running the search: it returned toceranib, masitinib AND the anti-KIT antibody together, adding
    their logs as though blocking one receptor three ways killed three times over."""
    one = {"masitinib": 1.0}
    three = {"masitinib": 1.0, "toceranib": 1.0, "imatinib": 1.0}
    reach_one = closure._reaching(one, "spleen", set())
    reach_three = closure._reaching(three, "spleen", set())
    assert math.isclose(closure.surviving_fraction(one, reach_one),
                        closure.surviving_fraction(three, reach_three), rel_tol=1e-9)


# ------------------------------------------------------------------------------------------------- conjunction
def test_each_compartment_takes_its_founder_count_from_its_own_failure_rate():
    for compartment, (fact_name, _why) in closure.BURDEN_FROM_OUTCOMES.items():
        expected = -math.log(1.0 - evidence.value(fact_name))
        assert math.isclose(closure.founders(compartment), expected, rel_tol=1e-9)


def test_the_marks_cover_every_cell_exactly_once():
    table = closure.conjunction({"excision": 1.0, "vinblastine": 1.0})
    assert sum(table["counts"].values()) == table["routes"] * table["sites"]
    for mark in table["counts"]:
        assert mark in closure.MARKS


def test_the_toxicity_gate_rejects_a_programme_that_should_fail():
    """The gate has to bite. Everything in the catalogue at full dose must fail, and it must fail on an organ."""
    everything = {a.key: 1.0 for a in agents.catalogue()}
    result = closure.survivable(everything)
    assert not result["passes"]
    assert result["over_budget"]


def test_nothing_is_reported_as_closing_unless_it_is_survivable():
    everything = {a.key: 1.0 for a in agents.catalogue()}
    assert closure.conjunction(everything)["survivable"] is False


# ------------------------------------------------------------------------------------------------- calibration
def test_the_model_matches_a_cohort_it_was_not_built_from():
    """A response is not a cleared site. Without the correction the model predicted 90% cleared where 46% of the
    dogs were merely alive at one year, so the calibration is load-bearing and this test is what proves it."""
    rows = [r for r in closure.calibration()["rows"] if r.get("scored")]
    assert rows
    for r in rows:
        assert abs(r["model_over_predicts_by"]) < 0.02, r


def test_without_the_calibration_the_model_out_runs_the_cohort():
    """The guard on the guard: flip the switch and the over-prediction must come back."""
    closure.UNCALIBRATED = True
    closure._SCALE_CACHE.clear()
    try:
        rows = [r for r in closure.calibration()["rows"] if r.get("scored")]
        assert max(r["model_over_predicts_by"] for r in rows) > 0.30
    finally:
        closure.UNCALIBRATED = False
        closure._SCALE_CACHE.clear()


def test_the_calibration_is_not_a_tuning():
    """A tuning makes a closure appear. This one makes every drug weaker, so it must REDUCE what closes."""
    programme = {"excision": 1.0, "masitinib": 1.0, "vinblastine": 0.75, "prednisolone": 1.0}
    calibrated = closure.conjunction(programme)["counts"][closure.CLOSED]
    closure.UNCALIBRATED = True
    closure._SCALE_CACHE.clear()
    try:
        uncalibrated = closure.conjunction(programme)["counts"][closure.CLOSED]
    finally:
        closure.UNCALIBRATED = False
        closure._SCALE_CACHE.clear()
    assert calibrated < uncalibrated
