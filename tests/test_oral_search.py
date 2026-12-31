"""The closing search: a computed requirement, four axes, and no class excluded for absent data."""

from __future__ import annotations

import numpy as np
import pytest

from canine_dsp import oral_agents as ag
from canine_dsp import oral_closure as cl
from canine_dsp import oral_growth as gr
from canine_dsp import oral_search as se
from canine_dsp import oral_toxicity as tox


def _state():
    return cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)


def test_the_requirement_is_computed_from_the_engine_not_typed():
    r = se.requirement("gingiva_mandible", _state(), np.random.default_rng(0), 2000)
    assert r["deficit_per_day"] > 0.0
    # The base programme's continuous kill is about HALF the growth bar, which is what makes the
    # requirement a number rather than a wish.
    assert 0.3 < r["continuous_kill_the_base_programme_has"] / r["growth_bar_per_day"] < 0.7


def test_the_deficit_is_the_same_wherever_the_bar_is_the_same():
    # A per-stage bar and a systemic programme: the deficit should not differ between two sites that
    # the same agents reach. A difference here would mean an access factor is being double-applied.
    a = se.requirement("gingiva_mandible", _state(), np.random.default_rng(1), 2000)
    b = se.requirement("node_mandibular_ipsi", _state(), np.random.default_rng(1), 2000)
    assert abs(a["deficit_per_day"] - b["deficit_per_day"]) < 0.005


def test_the_spent_organs_agree_with_the_gate():
    # Two paths read the same programme: one resolves each agent's charge entry, the other scores the
    # programme. They disagreed at 0.554 against 1.202 until a mis-aimed proxy was removed.
    spent = se.organs_already_spent()
    given = tuple(tox.Given(ag.AGENT_BY_KEY[k].charged_as or ag.AGENT_BY_KEY[k].name, 1)
                  for k in se.BASE_PROGRAMME
                  if any(c.agent == (ag.AGENT_BY_KEY[k].charged_as or ag.AGENT_BY_KEY[k].name)
                         for c in tox.CHARGES))
    r = tox.gate(tox.Programme("same programme", given, anaesthetics=33), n=4000)
    for organ, load in spent.items():
        assert abs(load - r["per_organ"][organ]["median_load"]) < 0.05, organ


def test_no_agent_is_charged_twice():
    assert tox.no_agent_is_charged_twice() == ()


def test_the_free_organs_are_what_the_search_aims_at():
    spent = set(se.organs_already_spent())
    assert "MARROW" not in spent, "the marrow is the budget the search is trying to spend"
    assert {"JAW", "MUCOSA"} <= spent


def test_all_four_axes_were_worked():
    s = se.screen()
    assert set(s["axes_worked"]) == set(se.AXES)
    for axis in se.AXES:
        assert s["candidates_by_axis"][axis], axis


def test_every_candidate_has_a_verdict_and_a_reason():
    for c in se.CANDIDATES:
        assert c.verdict in ("SUPPLIES_IT", "PARTLY", "FAILS", "NOT_YET_SCREENED"), c.key
        assert len(c.why) >= 120, c.key


def test_a_class_is_never_excluded_for_absent_canine_data():
    for c in se.CANDIDATES:
        if c.verdict == "FAILS":
            assert "not on absent canine data" in c.why or "stated scientific ground" in c.why, c.key


def test_an_unscreened_class_is_not_reported_as_an_exclusion():
    s = se.screen()
    absent = set(s["modality_classes_absent_from_the_model"])
    assert absent, "three modality classes are absent from this model"
    excluded = set(s["by_verdict"]["FAILS"])
    unscreened = set(s["by_verdict"]["NOT_YET_SCREENED"])
    assert absent & unscreened, "an absent class with no reason must read NOT_YET_SCREENED"
    assert not (absent - excluded - unscreened), "an absent class must be one or the other"


def test_a_candidate_with_no_verdict_raises():
    from dataclasses import replace
    real = se.CANDIDATES
    try:
        se.CANDIDATES = real + (replace(real[0], key="planted", verdict="PROBABLY"),)
        with pytest.raises(se.SearchError, match="no verdict"):
            se.screen()
    finally:
        se.CANDIDATES = real


def test_the_first_thing_to_try_needs_no_new_agent():
    s = se.screen()
    assert s["the_one_that_needs_no_new_agent"] in s["by_verdict"]["SUPPLIES_IT"]
    assert "marrow" in s["why_that_one_is_first"].lower()


def test_closing_the_deficit_does_not_clear_every_dog():
    r = se.what_the_deficit_buys(n=2000)
    rows = r["rows"]
    shares = [row["share_clearing"] for row in rows]
    assert shares == sorted(shares), "more kill must never clear fewer dogs"
    assert shares[0] < 0.10
    # Meeting the bar at the median dog loses the dogs whose growth and burden are both high.
    at_the_deficit = next(row for row in rows
                          if abs(row["extra_continuous_kill_per_day"] - 0.021) < 1e-9)
    assert 0.35 < at_the_deficit["share_clearing"] < 0.80
