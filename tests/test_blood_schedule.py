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


def test_an_arresting_agent_contributes_nothing_to_going_below_one_cell():
    """KILLING SUBTRACTS FROM A RATE, ARREST MULTIPLIES IT. A multiplier can never take a rate
    below zero, so an arresting agent cannot contribute to eradication however good it looks. What
    it does is lower a bar every route and site share. Another line scored an arresting agent as a
    kill against a shrinking baseline, got a negative number, and credited an agent that removed
    most of a growth rate with nothing at all."""
    from canine_dsp.blood_catalogue import BY_KEY
    from canine_dsp.blood_ledger import LEDGER as L
    agent = BY_KEY["kinase_inhibitor_receptor"]
    assert agent.effect is Effect.ARREST
    assert agent.arrest_key
    # it has no kill at all
    assert agent.kill(L.for_a_verdict, Stratum.B_ALL, Compartment.SYSTEMIC) == 0.0
    # and it appears in the arrest column of the arithmetic, not among the killers
    a = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert any(k == "kinase_inhibitor_receptor" for k, _key, _share in a.arresting)
    assert all(k != "kinase_inhibitor_receptor" for k, *_ in a.per_agent)


def test_arrest_enters_the_bar_as_a_multiplier_and_is_worth_zero_at_a_verdict():
    """The other half, and the answer is sharper than expected. Arrest enters as a multiplier on
    the bar, so at the centre of its own prior it helps every agent at every site at once. But KILL
    is in MUST_HOLD_IN_EVERY_DOG and this prior's unflattering end is ZERO, so A VERDICT READS THIS
    AGENT AT NOTHING. Both halves are asserted, because the first without the second would let an
    unmeasured cytostatic effect flatter every margin on the line."""
    from canine_dsp.blood_ledger import LEDGER as L
    from canine_dsp.blood_growth import reported_bar
    key = "arrest_share_of_growth_kinase_inhibitor"
    assert L.for_a_verdict(key) == 0.0, "an unsigned prior read for a verdict sits at its floor"
    assert L.value(key) > 0.0, "and it is a real effect at its centre, or there is nothing to carry"
    conservative = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert conservative.regrowth == reported_bar(Stratum.B_ALL) * conservative.course_days
    central = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC, mode="central")
    assert central.regrowth < reported_bar(Stratum.B_ALL) * central.course_days


def test_no_programme_sums_the_same_calibration_over_many_agents():
    """A sibling line carried ONE measured killing rate on three agents and summed it three times,
    overstating a programme up to fivefold. This line's potency is a SHARED multiple by design, so
    the fault is available here in its worst form: 47 agent-compartment pairs read the same key.

    What prevents it is not the ledger but the ROUTE SEARCH. A verdict is read against the worst
    occupiable route, and the escapes on that route strip the catalogue to a handful, so no
    programme ever sums the shared calibration over more than a few agents. This test pins that,
    because the protection is structural and invisible: if the route search ever stopped stripping,
    the all-agents programme would start adding the same measurement seventeen times."""
    from canine_dsp.blood_catalogue import CATALOGUE
    sharing = sum(1 for a in CATALOGUE if a.effect is Effect.RATE
                  for k in a.potency.values() if k == "kill_multiple_of_the_bar")
    assert sharing > 10, "the shared-multiple design is the premise of this test"
    for prog in R.PROGRAMMES:
        a = S.arithmetic(prog, Stratum.B_ALL, Compartment.SYSTEMIC)
        assert len(a.per_agent) <= 8, (
            f"{prog.name} delivers through {len(a.per_agent)} agents on its worst route; past a "
            "handful the shared calibration is being added to itself")


def test_winner_takes_all_leaves_the_best_single_agent_cancelling_growth_and_no_more():
    """At winner-takes-all the combination equals its strongest member, and this line's strongest
    member sits at exactly 1.0 times the growth bar, so it cancels growth over the course and
    delivers nothing beyond it -- a net of exactly zero. That is an arithmetic identity rather than
    a coincidence, and it agrees with the only upper anchor the line has: 0 of 6 dogs responded to
    any single agent in this disease."""
    a = S.arithmetic(R.EVERYTHING_TODAY, Stratum.B_ALL, Compartment.SYSTEMIC, q=50.0)
    assert a.net == 0.0
    assert max(m for _k, m, _d, _l in a.per_agent) == 1.0
    assert math.isclose(a.delivered, a.regrowth)


def test_the_additivity_combination_does_not_underflow_at_a_large_exponent():
    """A latent bug found while checking the above, and fixed although it changed no number here:
    the naive (sum v^q)^(1/q) returns 0.0 for q=50 when every v is below 1.0, which reads as 'these
    agents deliver no kill at all' where the intended answer is 'credit only the strongest'. A
    conservative-looking wrong number is still wrong."""
    small = [0.001, 0.002, 0.004]
    got = S._combine(small, 50.0)
    assert got > 0.0
    assert math.isclose(got, max(small), rel_tol=1e-6)
    assert math.isclose(S._combine(small, 1.0), sum(small))
