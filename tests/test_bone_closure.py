"""A route may only be closed by an agent whose mechanism the escape does not remove."""

from __future__ import annotations

import pytest

from canine_dsp.bone import candidates as ca
from canine_dsp.bone import closure as cl
from canine_dsp.bone import escapes as es
from canine_dsp.bone import sites as si


def test_every_agent_with_an_effector_is_a_real_candidate_with_a_real_effector():
    names = {c.name for c in ca.CANDIDATES}
    for agent, effectors in cl.AGENT_EFFECTORS.items():
        assert agent in names, agent
        assert effectors
        for e in effectors:
            assert e in es.EFFECTORS, (agent, e)


def test_an_agent_with_no_recorded_effector_cannot_close_anything():
    with pytest.raises(cl.UnknownName, match="no recorded way of killing"):
        cl.effectors_of("trabectedin")


def test_the_pairing_guard_refuses_the_sibling_lines_defect():
    """An agent working through T cells, against an escape defined by losing what a T cell reads."""
    reasons = cl.why_this_pairing_fails("hidden_flags", "live bacterial vaccine carrying HER2")
    assert reasons and "T cell reading a flag" in reasons[0]
    with pytest.raises(cl.MechanismCannotBeTheThingTheEscapeRemoves):
        cl.assert_the_mechanism_survives_the_escape(
            "hidden_flags", "live bacterial vaccine carrying HER2")


def test_a_sound_pairing_is_not_refused():
    assert cl.why_this_pairing_fails("immune_desert",
                                    "carboplatin, six doses, after amputation") == ()
    out = cl.propose("immune_desert", si.Site.LUNG,
                     "carboplatin, six doses, after amputation", cl.ONE_OFF)
    assert isinstance(out, cl.ProposedClosure)


def test_the_guard_bites_on_a_fifth_of_every_pairing_in_the_catalogue():
    p = cl.pairings_this_guard_already_forbids()
    assert p["pairings_considered"] > 400
    assert 0.05 < p["share_refused"] < 0.5
    assert p["worst_agents"][0][1] >= 5


def test_a_closure_must_declare_its_reading_and_only_one_is_allowed():
    with pytest.raises(cl.ClosureNeedsAReading):
        cl.propose("immune_desert", si.Site.LUNG,
                   "carboplatin, six doses, after amputation", "whatever")
    with pytest.raises(cl.ClosureNeedsAReading, match="sensitivity"):
        cl.propose("immune_desert", si.Site.LUNG,
                   "carboplatin, six doses, after amputation", cl.PROPORTIONAL)


def test_the_attribution_is_declared_with_its_evidence_and_its_cost():
    a = cl.THE_ATTRIBUTION
    assert a["declared"] == cl.ONE_OFF
    assert "window" in a["why"]
    assert "47" in a["what_it_costs"]
    assert a["declared_before_any_margin"].startswith("yes")


def test_a_site_outside_the_enumeration_is_refused():
    with pytest.raises(cl.UnknownName, match="not a site"):
        cl.propose("immune_desert", "the moon",
                   "carboplatin, six doses, after amputation", cl.ONE_OFF)


def test_a_site_may_be_given_as_its_text():
    out = cl.propose("immune_desert", si.Site.LUNG.value,
                     "carboplatin, six doses, after amputation", cl.ONE_OFF)
    assert out.site is si.Site.LUNG


def test_every_guard_is_consulted():
    checks = cl.verify_the_guards_bite()
    assert len(checks) >= 6
    assert all(checks.values()), [k for k, v in checks.items() if not v]


# ---- an escape may not be charged at a site the chosen operation does not create ---------------

def test_a_site_that_depends_on_the_operation_is_checked_against_it():
    assert cl.the_site_exists_under(si.Site.LUNG, cl.AMPUTATED)
    assert cl.the_site_exists_under(si.Site.LUNG, cl.LIMB_KEPT)
    assert cl.the_site_exists_under(si.Site.AMPUTATION_BED, cl.AMPUTATED)
    assert not cl.the_site_exists_under(si.Site.AMPUTATION_BED, cl.LIMB_KEPT)
    assert cl.the_site_exists_under(si.Site.KEPT_LIMB, cl.LIMB_KEPT)
    assert not cl.the_site_exists_under(si.Site.KEPT_LIMB, cl.AMPUTATED)


def test_charging_an_escape_at_the_wrong_variant_is_refused():
    with pytest.raises(cl.TheSiteDoesNotExistUnderThisOperation):
        cl.propose("immune_desert", si.Site.KEPT_LIMB,
                   "carboplatin, six doses, after amputation", cl.ONE_OFF,
                   operation=cl.AMPUTATED)
    with pytest.raises(cl.TheSiteDoesNotExistUnderThisOperation):
        cl.propose("immune_desert", si.Site.AMPUTATION_BED,
                   "carboplatin, six doses, after amputation", cl.ONE_OFF,
                   operation=cl.LIMB_KEPT)


def test_an_unknown_operation_is_refused():
    with pytest.raises(cl.UnknownName, match="operation"):
        cl.propose("immune_desert", si.Site.LUNG,
                   "carboplatin, six doses, after amputation", cl.ONE_OFF, operation="a splint")
