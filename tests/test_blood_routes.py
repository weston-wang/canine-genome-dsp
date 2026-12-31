"""The route table: four answers kept apart, and the search that finds the worst occupiable dog."""

import math

import pytest

from canine_dsp import blood_catalogue as C
from canine_dsp import blood_escapes as E
from canine_dsp import blood_routes as R
from canine_dsp.blood_ledger import LEDGER
from canine_dsp.core.blood_regimen import Compartment, Effect, Regimen, Stratum


def test_every_cell_of_the_table_carries_exactly_one_of_the_four_answers():
    t = R.table(R.EVERYTHING)
    assert len(t) == 4 * len(Compartment)
    for cell, v in t.items():
        assert v["answer"] in R.ANSWERS, (cell, v["answer"])


def test_holding_the_disease_down_is_not_recorded_as_closing_it():
    """A ten-year remission on this line allows below one surviving cell, so a margin that merely
    beats the growth rate is a third answer and not a soft closure."""
    assert R.HOLDS in R.ANSWERS and R.HOLDS != R.CLOSED


def test_a_compartment_no_agent_reaches_is_not_called_open_or_closed():
    backbone = R.BACKBONE
    reached = {c for a in backbone.agents for c in a.access}
    missing = [c for c in Compartment if c not in reached]
    assert missing, "the backbone must miss some compartment or this guard tests nothing"
    for c in missing:
        assert R.answer(backbone, Stratum.B_ALL, c)["answer"] == R.NO_AGENT


def test_an_open_cell_names_the_dog_it_is_open_in_and_how_often_that_dog_occurs():
    # the spinal fluid, because the body is now answered by replacement rather than by a margin
    a = R.answer(R.EVERYTHING, Stratum.B_ALL, Compartment.CSF)
    assert a["answer"] == R.OPEN
    assert a["paid for"], "an open cell must name the mechanisms the dog pays for"
    assert 0.0 < a["share of dogs"] <= 1.0
    assert a["share of dogs"] >= LEDGER.for_a_verdict("dog_type_floor")


def test_a_route_rarer_than_the_floor_does_not_make_a_cell_open():
    """The corner that occurs in one dog in a thousand is not a state to design against, and saying
    so is the whole reason the first route table was wrong."""
    floor = LEDGER.for_a_verdict("dog_type_floor")
    w = R.worst_occupiable_route(R.EVERYTHING, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert w is not None
    assert w.occupiable is (w.share_of_dogs >= floor)


def test_the_verdict_is_a_conjunction_and_not_a_share():
    c = R.conjunction(R.EVERYTHING)
    assert set(c["by answer"]) == set(R.ANSWERS)
    assert sum(c["by answer"].values()) == c["cells"]
    assert c["closes"] is (c["by answer"][R.CLOSED] == c["cells"])
    assert isinstance(c["closes"], bool)


def test_the_open_count_is_reported_per_stratum_and_not_only_for_the_binding_cell():
    """A mixture can hide a difference in the open-cell count while the binding cell barely moves,
    so the counts are kept per lineage."""
    c = R.conjunction(R.EVERYTHING)
    assert set(c["by stratum"]) == {s.name for s in C.ALL_FOUR}
    for counts in c["by stratum"].values():
        assert sum(counts.values()) == len(Compartment)


def test_adding_an_agent_never_makes_a_cell_worse():
    """A sanity property of the search: a programme that contains another programme cannot fail in
    a commoner dog."""
    small = Regimen("two", tuple(C.BY_KEY[k] for k in ("vincristine", "prednisolone")))
    big = Regimen("three", small.agents + (C.BY_KEY["doxorubicin"],))
    a = R.worst_occupiable_route(small, Stratum.B_ALL, Compartment.SYSTEMIC)
    b = R.worst_occupiable_route(big, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert a is not None
    assert b is None or b.share_of_dogs <= a.share_of_dogs


def test_the_course_length_is_declared_provisional_and_is_not_a_literal_in_the_code():
    e = LEDGER._entries["course_days_provisional"]
    assert "PROVISIONAL" in e.statement
    assert "toxicity" in e.statement
    assert R.answer(R.EVERYTHING, Stratum.B_ALL, Compartment.CSF)["course allowed"] == \
        LEDGER.for_a_verdict("course_days_provisional")


def test_a_mutation_is_free_to_a_route_only_because_the_clone_is_large_enough_to_hold_it():
    """Every single resistance mutation pre-exists in a tumour of this size, which is the classical
    argument and is why clearance needs agents whose escapes do not overlap. The burden that makes
    it so is a prior read at its hardest end, and it is the dominant unknown behind this table."""
    burden = LEDGER.for_a_verdict("burden_early_cells")
    assert burden == pytest.approx(1e11)
    costs = E.escape_costs(Stratum.B_ALL, burden, "conservative")
    tiny = E.escape_costs(Stratum.B_ALL, 1e3, "conservative")
    free_at_scale = {k for k, v in costs.items() if v == 0.0}
    free_when_small = {k for k, v in tiny.items() if v == 0.0}
    assert free_when_small < free_at_scale


def test_the_search_reports_rather_than_hides_a_ceiling_it_could_not_finish_under():
    """If the set ceiling ever bit, the answer would be a missing route rather than a closure, so
    the ceiling is a declared convention and the search settles far inside it."""
    assert LEDGER.value("route_sets_searched_at_most") >= 1000
    w = R.worst_occupiable_route(R.EVERYTHING, Stratum.AML, Compartment.SYSTEMIC)
    assert w is None or len(w.priced) < 20


# ---- what the solver consumes is what the ledger records, through the stated transformation ----
# Another line's pinning guard passed clean while its solver consumed a kill three times the
# recorded one. On this line the two are NOT equal by construction: a potency is recorded as a
# multiple of the growth bar and consumed as a rate per day, so a naive equality check passes
# whatever happens. The check has to recompute the consumed value from the recorded ones.

def test_every_agents_consumed_kill_is_the_recorded_one_through_the_stated_transformation():
    from canine_dsp.blood_growth import reported_bar
    get = LEDGER.for_a_verdict
    for stratum in C.ALL_FOUR:
        bar = reported_bar(stratum)
        displayed = C.displayed_antigens(stratum)
        for agent in C.CATALOGUE:
            if not agent.applies_in(stratum):
                continue
            if agent.effect is not Effect.RATE:
                # a one-off clearance and a conditioning agent have no rate at all, which is the
                # whole point of the distinction; assert that rather than recomputing one
                for compartment in agent.access:
                    assert Regimen("one", (agent,)).kill_against(
                        frozenset(), stratum, compartment, get, displayed) == 0.0
                continue
            for compartment, access_key in agent.access.items():
                one = Regimen("one agent", (agent,))
                consumed = one.kill_against(frozenset(), stratum, compartment, get, displayed)
                # FOUR factors now, not three: the dog's own immune competence is applied in
                # Agent.kill_against, which is the single chokepoint the route search and the
                # arithmetic both pass through. It is 1.0 for everything that does not ask the dog
                # for an effector, so it changes nothing for most of the catalogue -- but it is
                # part of the stated transformation and this test states the whole of it.
                from canine_dsp.blood_immune_competence import kept_by
                recorded = (get(agent.potency[stratum]) * get(access_key) * get(agent.duty)
                            * kept_by(agent.key, get))
                assert consumed == pytest.approx(recorded, rel=1e-9), (
                    agent.key, stratum.name, compartment.name, consumed, recorded)
                assert bar * consumed == pytest.approx(bar * recorded, rel=1e-9)


def test_a_partial_escape_reduces_the_consumed_kill_by_exactly_the_recorded_fraction():
    get = LEDGER.for_a_verdict
    for agent in C.CATALOGUE:
        for tag, key in agent.retains.items():
            carriers = [e for e in E.ESCAPES if tag in e.confers
                        and any(agent.applies_in(s) for s in e.strata)]
            if not carriers:
                continue
            e = carriers[0]
            stratum = next(s for s in e.strata if agent.applies_in(s))
            compartment = next(iter(agent.access))
            displayed = C.displayed_antigens(stratum)
            one = Regimen("one agent", (agent,))
            clean = one.kill_against(frozenset(), stratum, compartment, get, displayed)
            under = one.kill_against(frozenset({e}), stratum, compartment, get, displayed)
            if under == 0.0:
                continue                      # something else in that escape defeats it outright
            assert under == pytest.approx(clean * get(key), rel=1e-9), (agent.key, tag.name)


def test_no_agent_consumes_a_potency_that_is_not_in_the_ledger():
    for agent in C.CATALOGUE:
        for key in agent.potency.values():
            assert key in LEDGER._entries, (agent.key, key)
        assert agent.duty in LEDGER._entries, agent.key
        for key in agent.access.values():
            assert key in LEDGER._entries, (agent.key, key)
        for key in agent.retains.values():
            assert key in LEDGER._entries, (agent.key, key)
