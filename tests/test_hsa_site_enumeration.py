"""The sites this model enumerates, and the guard against an absent site reading as closed."""

import pytest

from canine_dsp import hsa_deterministic_closure as dc
from canine_dsp import hsa_site_enumeration as se


def test_the_two_missing_sites_are_now_enumerated():
    assert "skeletal muscle / subcutis" in se.ENUMERATED_NOW
    assert "bone and marrow" in se.ENUMERATED_NOW
    assert len(se.ENUMERATED_NOW) == 8


def test_they_were_absent_not_rejected():
    absent = se.findings()["sites_that_were_ABSENT_not_closed"]
    assert set(absent) == {"skeletal muscle / subcutis", "bone and marrow"}


def test_every_mechanism_declares_every_site():
    r = dc.validate_reach_is_explicit()
    assert r["cells"] == len(dc.REACH) * len(dc.Site)
    for m in dc.REACH:
        assert set(dc.REACH[m]) == set(dc.Site), m


def test_the_guard_fires_when_a_site_is_granted_without_an_argument():
    """This is the whole point: a dict comprehension must not be able to close a new site."""
    saved = dc.REACH["losartan"]
    try:
        dc.REACH["losartan"] = {**saved, dc.Site.BONE: True}
        saved_basis = dc.REACH_BASIS["_added_sites_bone"]
        dc.REACH_BASIS["_added_sites_bone"] = "no argument here"
        with pytest.raises(dc.SiteNotDeclared):
            dc.validate_reach_is_explicit()
    finally:
        dc.REACH["losartan"] = saved
        dc.REACH_BASIS["_added_sites_bone"] = saved_basis
    dc.validate_reach_is_explicit()


def test_the_guard_fires_when_a_site_is_not_declared_at_all():
    saved = dc.REACH["surgery"]
    try:
        dc.REACH["surgery"] = {k: v for k, v in saved.items() if k is not dc.Site.MUSCLE}
        with pytest.raises(dc.SiteNotDeclared):
            dc.validate_reach_is_explicit()
    finally:
        dc.REACH["surgery"] = saved


def test_nothing_is_open_but_the_partial_count_went_from_two_to_four():
    f = se.findings()
    assert f["open_cells"] == []
    assert f["partials_before"] == 2
    assert f["partials_now"] == 4
    names = {(c[0], c[2]) for c in f["partially_closed_cells"]}
    assert ("16", "bone and marrow") in names
    assert ("5", "skeletal muscle / subcutis") in names


def test_the_skeletal_event_is_not_claimed_closed():
    assert dc.route_status(
        next(r for r in dc.ROUTES if r.number == "16"), dc.Site.BONE) == dc.PARTIALLY_CLOSED
    # and it is not applicable anywhere else -- the event is a property of bone
    for site in dc.Site:
        if site is not dc.Site.BONE:
            assert dc.route_status(
                next(r for r in dc.ROUTES if r.number == "16"), site) == dc.NOT_APPLICABLE


def test_the_bone_agent_is_credited_for_reach_and_not_for_the_event():
    basis = dc.REACH_BASIS["bone_seeking_agent"]
    assert "MEASURED NEGATIVE" in basis
    assert "19175734" in basis           # the randomised placebo-controlled canine trial
    assert "NOT for preventing the skeletal event" in basis


def test_the_antibody_is_credited_on_the_event_endpoint_and_only_as_a_delay():
    basis = dc.REACH_BASIS["anti_RANKL"]
    assert "22975218" in basis and "0.83" in basis
    assert "DELAYS the event, it does not abolish it" in basis
    assert "NEAR-FUTURE" in basis
    # reaches bone and nothing else
    assert dc.REACH["anti_RANKL"][dc.Site.BONE] is True
    assert not any(v for s, v in dc.REACH["anti_RANKL"].items() if s is not dc.Site.BONE)


def test_the_ratio_check_is_recorded_as_clean_with_its_direction():
    r = se.THE_RATIO_CHECK
    assert r["verdict"].startswith("NO DEFECT")
    # correcting the asymmetry makes access BETTER, which is the direction that matters
    assert r["ratio_if_corrected"] > 0.62


def test_the_margin_model_is_recorded_as_having_no_site_dimension():
    assert se.findings()["the_margin_model_enumerates_no_sites_at_all"] is True
