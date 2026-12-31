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
    assert rc.LOCAL_FIELD in crossing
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


def test_the_inside_of_the_brain_and_eye_are_reached_only_by_a_beam():
    out = rc.findings()
    assert set(out["sites_only_one_mechanism_reaches"]) >= {"BRAIN", "MENINGES", "EYE"}
    for site in (si.Site.BRAIN, si.Site.MENINGES, si.Site.EYE):
        assert rc.reaches(rc.LOCAL_FIELD, site)
        assert not rc.reaches(rc.BY_VEIN_OR_MOUTH, site)


def test_an_absent_measurement_is_not_a_claim_that_nothing_crosses():
    reaches, argument = rc.BY_BARRIER[rc.BY_VEIN_OR_MOUTH]["blood-brain barrier"]
    assert reaches is False
    assert "NOT a claim that nothing crosses" in argument


def test_a_local_field_covers_one_site_at_a_time_and_the_basis_says_so():
    assert rc.LOCAL_FIELD in rc.ONE_SITE_AT_A_TIME
    text = rc.REACH_BASIS[(rc.LOCAL_FIELD, si.Site.LUNG)]
    assert "one site at a time" in text
    assert "application of its own" in text


def test_a_row_out_of_scope_is_never_granted_whatever_the_barrier_says():
    for m in rc.MECHANISMS:
        for r in si.SITE_ROWS:
            if r.mark in (si.NOT_APPLICABLE, si.OUT_OF_SCOPE):
                assert not rc.REACH[m][r.site], (m, r.site.name)


def test_every_occupied_site_is_reached_by_something():
    assert rc.findings()["sites_no_mechanism_reaches"] == ()


def test_an_unknown_mechanism_is_refused():
    with pytest.raises(rc.UnknownName):
        rc.reaches("by telepathy", si.Site.LUNG)
