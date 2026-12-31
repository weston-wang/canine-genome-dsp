"""The one kill here measured by colonies that never formed, and the aimed-route gate."""
import pytest

from canine_dsp.bone import clearance as cl
from canine_dsp.bone import cytotoxic as cy
from canine_dsp.bone import harms as hm
from canine_dsp.bone import reach as rc
from canine_dsp.bone import scoring as sc
from canine_dsp.bone import sites as si


def test_the_curve_is_solved_from_the_two_measured_numbers():
    alpha, beta = cy.alpha_and_beta()
    assert pytest.approx(alpha / beta, abs=1e-9) == cy.ALPHA_OVER_BETA
    # It must reproduce the measured surviving fraction at 2 Gy, which is the whole point.
    import math
    assert pytest.approx(math.exp(-(alpha * 2 + beta * 4)), abs=1e-9) == \
        cy.SURVIVING_FRACTION_AT_2_GY
    assert "clonogenic" in cy.CLONOGENIC_SOURCE
    assert "PMID 18764694" in cy.CLONOGENIC_SOURCE


def test_the_repair_term_is_charged_and_cuts_the_kill():
    g = cy.lea_catcheside()
    assert 0.0 < g < 0.1, g            # a slow dose spares almost all of the quadratic term
    # Charging repair must LOWER the kill, never raise it.
    import math
    alpha, beta = cy.alpha_and_beta()
    with_repair = cy.logs_from_absorbed_dose(11.5)
    without = (alpha * 11.5 + beta * 11.5 ** 2) / math.log(10.0)
    assert with_repair < without


def test_doses_multiply_and_the_total_dose_is_never_squared():
    one = cy.what_a_bone_seeker_delivers(1)["logs"]["median"]
    four = cy.what_a_bone_seeker_delivers(4)["logs"]["median"]
    assert pytest.approx(four, abs=1e-9) == 4 * one
    # The wrong way round would credit interaction the split-dose experiment measured as absent.
    assert four < cy.logs_from_absorbed_dose(4 * cy.BONE_SURFACE_DOSE_GY[0])


def test_the_credited_figure_is_held_to_the_doses_the_dogs_got():
    o = cy.credited_contribution()
    assert o["doses_credited"] == 2
    assert o["doses_the_budget_would_allow"] > o["doses_credited"]
    assert o["logs_credited"] < o["logs_if_the_budget_count_held"]
    assert 1.5 < o["logs_credited"] < 1.9
    # It pays about half the shortfall and does not close it.
    assert 0.4 < o["share_of_the_gap_credited"] < 0.6
    assert o["still_missing_at_the_bone_sites"] > 1.5
    assert "microscopic" in o["only_where_the_deposit_is_microscopic"].lower()
    # The record must say, in the text itself, that a result running FOR the programme is held
    # to a stricter standard than one that costs something.
    assert "COST THE PROGRAMME" in o["and_the_direction_is_a_warning"]
    assert "three conditions" in o["and_the_direction_is_a_warning"]


def test_the_marrow_is_no_longer_uncharged_for_this_agent():
    rows = [h for h in hm.HARMS if "samarium" in h.agent]
    organs = {h.organ for h in rows}
    assert hm.MARROW in organs, "the limiting organ for a bone-seeker must be charged"
    marrow = next(h for h in rows if h.organ == hm.MARROW)
    # A transient depression that recovered is not charged as a serious event; the bound is.
    assert pytest.approx(marrow.rate, abs=1e-9) == 0.075
    assert marrow.dogs == 40
    assert "transient" in marrow.what_was_counted


def test_an_aimed_route_reaches_only_what_can_be_seen():
    beam = "focused radiation to the primary instead of surgery"
    mech = sc._mechanism_of(beam)
    hits = [s for s in si.Site if rc.reaches(mech, s, beam)]
    assert len(hits) == 4
    for bad in (si.Site.BRAIN, si.Site.LUNG, si.Site.DISTANT_BONE, si.Site.VERTEBRA):
        assert not rc.reaches(mech, bad, beam), bad
    # And a probe placed in the chest does not inherit the leg because the leg is visible.
    lung = "microwave heating of a lung deposit"
    assert not any(rc.reaches(sc._mechanism_of(lung), s, lung) for s in si.Site)


def test_an_unaimed_route_keeps_every_bone_site():
    sam = "bone-seeking samarium-153"
    mech = sc._mechanism_of(sam)
    for good in (si.Site.DISTANT_BONE, si.Site.VERTEBRA, si.Site.MARROW):
        assert rc.reaches(mech, good, sam), good
    assert not rc.reaches(mech, si.Site.BRAIN, sam)


def test_an_aimed_agent_with_no_recorded_placement_is_refused():
    with pytest.raises(rc.UnknownName, match="no recorded placement"):
        rc.reaches(rc.LOCAL_FIELD, si.Site.PRIMARY, "a beam nobody has declared")


def test_the_only_agent_that_may_assert_clearance_is_still_not_an_agent():
    from canine_dsp.bone import readout as rd
    o = rd.what_each_kill_may_be_used_for()
    # cytotoxic.py adds a DERIVED kill from a permitted readout, which is a different thing from
    # a catalogue row: the readout ledger still shows no catalogue agent entitled to clearance.
    assert len(o["agents_that_may_assert_clearance"]) == 1
    assert "course" in o["agents_that_may_assert_clearance"][0]
    assert cy.credited_contribution()["logs_credited"] > 0


def test_the_response_pattern_is_recorded_with_its_cohort():
    assert len(cy.WHERE_IT_WORKED_IN_DOGS) == 5
    assert "PMID 2384798" in cy.WHERE_IT_WORKED_SOURCE
    assert "40 dogs" in cy.WHERE_IT_WORKED_SOURCE
    assert "COMPLETE INVOLUTION" in cy.AND_ONE_DOG_CLEARED
    assert "not a rate" in cy.AND_ONE_DOG_CLEARED
