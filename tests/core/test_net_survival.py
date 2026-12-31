"""Treatment mortality scored against the disease, not against a cap."""

import random

import pytest

from canine_dsp.core import net_survival as ns


def test_the_mortality_term_is_actually_consulted():
    """THE REGRESSION GUARD. If this ever passes trivially, the term has stopped being read."""
    r = ns.the_gate_bites(n=8000)
    assert r["the_term_is_read"]
    assert r["with_the_mortality_term_removed"] > r["with_the_mortality_term_present"]
    # And directly: removing every episode must change the answer.
    assert ns.score("x", 1.0, episodes=(), n=4000, include_marizomib=False
                    ).alive_under_the_programme > ns.score("y", 1.0, n=4000
                                                           ).alive_under_the_programme


def test_a_programme_that_should_fail_the_gate_is_rejected():
    """The same procedural burden with no effective agent behind it."""
    r = ns.the_gate_bites(n=8000)
    assert r["programme_of_record_passes"]
    assert not r["procedure_heavy_no_agent_passes"]
    assert r["procedure_heavy_no_agent_gain"] <= 0


def test_mortality_scales_with_the_schedule_and_not_only_with_the_drugs():
    """This is what a single cohort percentage cannot do."""
    rng = random.Random(3)
    few = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.times <= 1)
    many = ns.PROGRAMME_OF_RECORD
    a = sum(ns.treatment_death(few, rng) for _ in range(3000)) / 3000
    b = sum(ns.treatment_death(many, rng) for _ in range(3000)) / 3000
    assert b > a
    assert sum(e.times for e in many) > sum(e.times for e in few)


def test_no_component_is_a_bare_point_estimate():
    """Every episode carries a denominator or is drawn from the stratified anaesthetic range."""
    for e in ns.PROGRAMME_OF_RECORD:
        assert e.cohort > 0 or e.conditioning == (1.0, 1.0)
        assert len(e.why) > 40 and len(e.source) > 20
        if e.conditioning != (1.0, 1.0):
            assert e.conditioning[0] < e.conditioning[1] <= 1.0
            assert "cohort" in e.why or "selection" in e.why


def test_the_untreated_arm_is_anchored_at_both_ends_and_is_generous_to_itself():
    """The upper anchor is brain tumours of ALL types, which do better than this one."""
    lo, hi = ns.UNTREATED_MEDIAN_DAYS
    assert lo == 3.0 and hi == 69.0
    rng = random.Random(5)
    s = [ns.untreated_survival(rng) for _ in range(2000)]
    assert max(s) < 0.05, "a year on palliative care alone should be close to nobody"


def test_the_unresolvable_agent_is_swept_not_zeroed():
    assert ns.MARIZOMIB_RATE_RANGE[1] > 0
    assert "attributable" in ns.MARIZOMIB_UNRESOLVABLE
    rng = random.Random(1)
    with_it = sum(ns.treatment_death(rng=rng) for _ in range(2000)) / 2000
    without = sum(ns.treatment_death(rng=rng, include_marizomib=False)
                  for _ in range(2000)) / 2000
    assert with_it > without


def test_the_operation_is_scored_on_net_survival_rather_than_against_a_cap():
    d = ns.debulking_on_its_own_terms(n=6000)
    assert d["cost_of_the_operation_in_treatment_deaths"] > 0
    assert d["net_survival_gain_with_debulking"] > 0
    assert "0.055/day bar is measured in dogs who HAD the operation" in d["but_the_growth_bar_without_it"]
