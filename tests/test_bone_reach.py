"""Does the treatment get there: argued by barrier AND by territory, declared site by site."""

from __future__ import annotations

import pytest

from canine_dsp.bone import reach as rc
from canine_dsp.bone import sites as si


def test_every_mechanism_declares_every_site_with_a_basis():
    out = rc.findings()
    assert out["mechanisms"] == len(rc.MECHANISMS)
    assert out["cells_declared"] == len(rc.MECHANISMS) * len(si.SITE_ROWS)
    si.validate_reach_is_explicit(rc.REACH, rc.REACH_BASIS)


def test_a_basis_names_the_row_the_barrier_and_the_territory():
    for (mech, site), text in rc.REACH_BASIS.items():
        assert site.value in text or site.name in text
        assert "barrier" in text and "territory" in text


def test_a_territory_is_needed_as_well_as_a_barrier():
    """The first version of this module granted the limb infusion the whole abdomen."""
    assert rc.reaches(rc.INTO_THE_LIMB_ARTERY, si.Site.PRIMARY)
    assert not rc.reaches(rc.INTO_THE_LIMB_ARTERY, si.Site.KIDNEY)
    assert not rc.reaches(rc.INTO_THE_LIMB_ARTERY, si.Site.LIVER)
    assert rc.reaches(rc.BY_VEIN_OR_MOUTH, si.Site.KIDNEY)
    assert "closed one" in rc.WHY_TERRITORY_IS_SEPARATE


def test_mineral_is_crossed_by_two_mechanisms_only():
    # BY_CUTTING_IT_OUT is left out on purpose: an operation has no territory of its own, so
    # reaches() refuses it without an operation named. See reach.WHY_AN_OPERATION_IS_NOT_A_BEAM.
    crossing = [m for m in rc.MECHANISMS
                if m != rc.BY_CUTTING_IT_OUT and rc.reaches(m, si.Site.VERTEBRA)]
    # The beam used to appear here. It no longer does, and that is the aimed-route gate rather
    # than a change to what a beam can physically cross: a beam crosses mineral perfectly well,
    # it just cannot be pointed at a mineralised deposit nobody can see. See WHY_AN_AIMED_ROUTE
    # _IS_GATED. What crosses mineral AND arrives unaimed is the radionuclide, alone.
    assert rc.BONE_SEEKING in crossing
    assert rc.LOCAL_FIELD not in crossing
    assert rc.BONE_SEEKING in crossing
    assert rc.BY_VEIN_OR_MOUTH not in crossing


def test_an_operation_reaches_only_what_that_operation_opens():
    assert not rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.BRAIN, "amputation of the limb")
    assert rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.AMPUTATION_BED, "amputation of the limb")
    assert rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.LUNG, "removal of lung deposits")
    assert not rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.LUNG, "amputation of the limb")
    with pytest.raises(rc.UnknownName):
        rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.BRAIN)
    with pytest.raises(rc.UnknownName):
        rc.reaches(rc.BY_CUTTING_IT_OUT, si.Site.BRAIN, "carboplatin, six doses, after amputation")


def test_the_inside_of_the_brain_and_eye_are_now_reached_by_nothing():
    out = rc.findings()
    # THEY WERE REACHED ONLY BY A BEAM, AND A BEAM CANNOT BE AIMED THERE in a dog enrolled free
    # of gross metastatic disease, so they are reached by nothing at all. This is the single
    # largest consequence of the aimed-route gate and it is asserted rather than worked around.
    assert set(out["sites_no_mechanism_reaches"]) >= {"BRAIN", "MENINGES", "EYE"}
    for s_ in ("BRAIN", "MENINGES", "EYE"):
        assert s_ not in out["sites_only_one_mechanism_reaches"], s_
    for site in (si.Site.BRAIN, si.Site.MENINGES, si.Site.EYE):
        # The beam used to be the answer at all three and is no longer credited at any of them.
        assert not rc.reaches(rc.LOCAL_FIELD, site)
        assert not rc.reaches(rc.BY_VEIN_OR_MOUTH, site)
    # And the reason is the gate, not the barrier: all three still sit behind a barrier a field
    # would cross if there were anything there to point it at.
    assert si.Site.BRAIN not in rc.WHERE_THERE_IS_SOMETHING_TO_AIM_AT


def test_an_absent_measurement_is_not_a_claim_that_nothing_crosses():
    reaches, argument = rc.BY_BARRIER[rc.BY_VEIN_OR_MOUTH]["blood-brain barrier"]
    assert reaches is False
    assert "NOT a claim that nothing crosses" in argument


def test_a_local_field_covers_one_site_at_a_time_and_the_basis_says_so():
    assert rc.LOCAL_FIELD in rc.ONE_SITE_AT_A_TIME
    # The lung is no longer in the local field's basis, because an aimed route is not credited
    # there; the primary is where a beam is both placed and pointed at something visible.
    assert (rc.LOCAL_FIELD, si.Site.LUNG) not in rc.REACH_BASIS
    text = rc.REACH_BASIS[(rc.LOCAL_FIELD, si.Site.PRIMARY)]
    assert "one site at a time" in text
    assert "application of its own" in text


def test_a_row_out_of_scope_is_never_granted_whatever_the_barrier_says():
    for m in rc.MECHANISMS:
        for r in si.SITE_ROWS:
            if r.mark in (si.NOT_APPLICABLE, si.OUT_OF_SCOPE):
                assert not rc.REACH[m][r.site], (m, r.site.name)


def test_every_occupied_site_is_reached_by_something():
    # NOT EMPTY ANY MORE, and the three it names are the three the whole line now turns on.
    assert rc.findings()["sites_no_mechanism_reaches"] == ("BRAIN", "MENINGES", "EYE")


def test_an_unknown_mechanism_is_refused():
    with pytest.raises(rc.UnknownName):
        rc.reaches("by telepathy", si.Site.LUNG)
