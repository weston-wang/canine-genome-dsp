"""The course has an end, agents stop inside it, and the growth bar is not what decides a verdict."""

import math

import pytest

from canine_dsp import blood_routes as R
from canine_dsp import blood_schedule as S
from canine_dsp import blood_toxicity as T
from canine_dsp import blood_growth as G
from canine_dsp.blood_ledger import LEDGER
from canine_dsp.core.blood_regimen import Compartment, Effect, Stratum


def _every_cell():
    return [(p, s, c) for p in R.PROGRAMMES for s in Stratum for c in Compartment]


def test_the_growth_bar_cancels_from_the_open_or_closed_verdict(monkeypatch):
    """THE ANSWER TO A FAULT ANOTHER LINE FOUND IN THIS SAME DESIGN. Where every agent's kill is a
    MULTIPLE of growth, the bar multiplies the kill and the regrowth alike, so it cancels from the
    sign of the margin -- and the sign of the margin is what OPEN and CLOSED mean. A shared bar
    across four strata therefore cannot hand any stratum an easier verdict. The test exists so
    that the day somebody adds an agent with an absolute per-day rate, this fails and says that
    the bar has become load-bearing."""
    before = {}
    for prog, st, cp in _every_cell():
        try:
            before[(prog.name, st, cp)] = R.answer(prog, st, cp)["answer"]
        except Exception as exc:                      # an agent with no access here
            before[(prog.name, st, cp)] = type(exc).__name__
    original = G.reported_bar
    monkeypatch.setattr(G, "reported_bar", lambda s: original(s) * 2.0)
    R._CACHE.clear()
    try:
        for prog, st, cp in _every_cell():
            try:
                now = R.answer(prog, st, cp)["answer"]
            except Exception as exc:
                now = type(exc).__name__
            assert now == before[(prog.name, st, cp)], (
                f"doubling the growth bar changed the answer at {prog.name}/{st.name}/{cp.name}: "
                f"{before[(prog.name, st, cp)]} -> {now}. The bar has become load-bearing for the "
                "verdict, which it is not supposed to be in a design where potency is a multiple "
                "of it.")
    finally:
        R._CACHE.clear()


def test_a_faster_bar_flatters_eradication_even_though_it_cannot_move_the_verdict(monkeypatch):
    """THE OTHER HALF, AND IT IS NOT CANCELLED. Eradication compares a bar-scaled quantity, the
    logs removed less the logs regrown, against a bar-FREE one, the logs the burden needs. So a
    faster bar does flatter eradication once a margin is positive. It is masked today only
    because no programme on this line has a positive margin at the body, and a guard has to be in
    place before that changes rather than after."""
    original = G.reported_bar
    nets = {}
    for mult in (1.0, 2.0, 4.0):
        monkeypatch.setattr(G, "reported_bar", lambda s, m=mult: original(s) * m)
        R._CACHE.clear()
        a = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC)
        nets[mult] = (a.net, a.needed)
    R._CACHE.clear()
    needed = {n for _net, n in nets.values()}
    assert len(needed) == 1, "the logs eradication needs must not depend on the growth bar"
    assert nets[2.0][0] == pytest.approx(nets[1.0][0] * 2.0, rel=1e-6)
    assert nets[4.0][0] == pytest.approx(nets[1.0][0] * 4.0, rel=1e-6)


def test_the_marrow_graft_is_never_turned_into_a_log_kill():
    """Eight of nine dogs alive past four years IS the long-horizon measurement. Converting it to
    a per-day rate and integrating would trade a measurement for assumptions no series supplies,
    so the graft is reported beside the arithmetic and never inside it."""
    a = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert any(k == "allogeneic_graft" for k, _key, _p in a.one_off)
    assert all(k != "allogeneic_graft" for k, *_ in a.per_agent)


def test_an_agent_is_credited_only_for_as_long_as_it_is_given():
    course = LEDGER.value("course_days_measured_backbone")
    stops = {k: d for k, d, _course in S.agents_that_stop_early(course)}
    assert "doxorubicin" in stops and stops["doxorubicin"] < course
    a = S.arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC)
    for key, _m, days, _logs in a.per_agent:
        assert days <= course
        if key == "doxorubicin":
            assert days == pytest.approx(stops["doxorubicin"])
    # and the piecewise integration must have a piece in which it has stopped
    assert any("doxorubicin" not in agents for _lo, _hi, agents, _m in a.intervals)


def test_the_duty_audit_names_the_agents_whose_whole_course_duty_is_inherited():
    """An agent credited for the whole course because a trial gave it that way is EARNED; one
    credited because the donor line's convention said so is INHERITED, and the coordinator named
    an inherited figure that reads as measured as the worst defect class this project has found."""
    audit = S.duty_audit()
    assert set(audit["earned"]) <= S.anchored_agents()
    assert audit["inherited"], "the audit must name them rather than return an empty list"
    for key, _delivery in audit["inherited"]:
        assert key not in S.anchored_agents()
