"""The site table of the Bone line: every guard is broken on purpose and must raise."""

import dataclasses

import pytest

from canine_dsp.bone import sites as st
from canine_dsp.bone.sites import Site


def test_every_site_has_exactly_one_row_in_enum_order():
    assert [r.site for r in st.SITE_ROWS] == list(Site)
    assert st.validate_rows() == {"rows": len(Site)}


def test_marks_partition_the_rows_and_the_headline_is_computed():
    counts = st.marks_cover_every_row_exactly_once()
    assert sum(counts.values()) == len(Site)
    h = st.headline()
    assert h["rows"] == len(Site)
    assert h["occupied_and_not_yet_scored"] == sum(
        1 for r in st.SITE_ROWS if r.mark == st.NOT_YET_SCORED)
    assert (h["occupied_and_not_yet_scored"] + h["not_shown_occupied"] + h["not_applicable"]
            + h["out_of_scope"]) == h["rows"]
    assert sum(h["occupied_by_grade_of_evidence"].values()) == len(st.occupied_sites())


def test_nothing_claims_a_verdict_before_the_closing_work():
    assert st.rows_claiming_a_verdict() == ()
    assert st.headline()["closed"] == 0


def test_a_row_with_two_marks_raises(monkeypatch):
    broken = dict(st.MARK_SETS)
    broken[st.NOT_SHOWN_OCCUPIED] = broken[st.NOT_SHOWN_OCCUPIED] | {Site.LUNG}
    monkeypatch.setattr(st, "MARK_SETS", broken)
    with pytest.raises(st.MarksDoNotPartition, match="two marks"):
        st.marks_cover_every_row_exactly_once()


def test_a_row_with_no_mark_raises(monkeypatch):
    broken = dict(st.MARK_SETS)
    broken[st.NOT_YET_SCORED] = broken[st.NOT_YET_SCORED] - {Site.ADRENAL}
    monkeypatch.setattr(st, "MARK_SETS", broken)
    with pytest.raises(st.MarksDoNotPartition, match="no mark"):
        st.marks_cover_every_row_exactly_once()


def test_the_two_declarations_of_a_mark_must_agree(monkeypatch):
    broken = dict(st.MARK_SETS)
    broken[st.NOT_SHOWN_OCCUPIED] = broken[st.NOT_SHOWN_OCCUPIED] - {Site.PANCREAS}
    broken[st.NOT_YET_SCORED] = broken[st.NOT_YET_SCORED] | {Site.PANCREAS}
    monkeypatch.setattr(st, "MARK_SETS", broken)
    with pytest.raises(st.MarksDoNotPartition, match="disagree"):
        st.marks_cover_every_row_exactly_once()


def test_a_site_without_a_row_raises(monkeypatch):
    monkeypatch.setattr(st, "SITE_ROWS", st.SITE_ROWS[:-1])
    with pytest.raises(st.SiteNotDeclared, match="no row"):
        st.validate_rows()
    with pytest.raises(st.SiteNotDeclared):
        st.headline()


def test_a_site_with_two_rows_raises(monkeypatch):
    monkeypatch.setattr(st, "SITE_ROWS", st.SITE_ROWS + (st.SITE_ROWS[0],))
    with pytest.raises(st.SiteNotDeclared, match="more than one row"):
        st.validate_rows()


@pytest.mark.parametrize("field, value", [
    ("mark", "PROBABLY FINE"), ("grade", "believed"), ("barrier", "a wall"),
    ("group", "elsewhere"), ("exists", "sometimes"),
])
def test_an_unrecognised_name_in_a_row_raises(monkeypatch, field, value):
    rows = list(st.SITE_ROWS)
    rows[8] = dataclasses.replace(rows[8], **{field: value})
    monkeypatch.setattr(st, "SITE_ROWS", tuple(rows))
    with pytest.raises(st.UnknownName):
        st.validate_rows()


def test_an_occupied_row_must_carry_a_grade_and_an_unoccupied_row_must_not(monkeypatch):
    rows = list(st.SITE_ROWS)
    i = [r.site for r in rows].index(Site.LUNG)
    rows[i] = dataclasses.replace(rows[i], grade=st.NO_GRADE)
    monkeypatch.setattr(st, "SITE_ROWS", tuple(rows))
    with pytest.raises(st.SiteNotDeclared, match="no grade"):
        st.validate_rows()
    rows = list(st.SITE_ROWS)
    rows[i] = dataclasses.replace(st.row(Site.LUNG), grade=st.MEASURED)
    j = [r.site for r in rows].index(Site.GONADS)
    rows[j] = dataclasses.replace(rows[j], grade=st.MEASURED)
    monkeypatch.setattr(st, "SITE_ROWS", tuple(rows))
    with pytest.raises(st.SiteNotDeclared, match="not occupied"):
        st.validate_rows()


def test_unknown_site_names_raise():
    with pytest.raises(st.UnknownName):
        st.site_named("thyroid")
    with pytest.raises(st.UnknownName):
        st.row("LUNG")
    assert st.site_named("LUNG") is Site.LUNG
    assert st.site_named("lung tissue") is Site.LUNG


def test_a_site_the_literature_names_with_no_row_raises(monkeypatch):
    monkeypatch.setattr(st, "LITERATURE_SITES",
                        st.LITERATURE_SITES + (("thyroid gland", "an imagined series", ()),))
    with pytest.raises(st.SiteMissingFromEnumeration, match="thyroid"):
        st.every_documented_site_is_enumerated()


def test_a_literature_entry_must_map_to_a_real_site(monkeypatch):
    monkeypatch.setattr(st, "LITERATURE_SITES",
                        st.LITERATURE_SITES + (("lung", "an imagined series", ("LUNG",)),))
    with pytest.raises(st.UnknownName):
        st.every_documented_site_is_enumerated()


def test_an_occupied_row_no_source_names_raises(monkeypatch):
    without_adrenal = tuple(e for e in st.LITERATURE_SITES if Site.ADRENAL not in e[2])
    assert len(without_adrenal) < len(st.LITERATURE_SITES)
    monkeypatch.setattr(st, "LITERATURE_SITES", without_adrenal)
    with pytest.raises(st.SiteNotDeclared, match="ADRENAL"):
        st.every_documented_site_is_enumerated()


def test_every_occupied_row_has_a_traceable_source():
    assert st.rows_without_a_traceable_source() == ()


def test_the_reach_table_is_empty_until_the_closing_work():
    assert st.REACH == {} and st.REACH_BASIS == {}
    assert st.validate_reach_is_explicit() == {"mechanisms": 0, "cells": 0}


def test_a_reach_table_built_by_comprehension_is_refused():
    reach = {"a drug": {s: True for s in Site}}
    with pytest.raises(st.SiteNotDeclared):
        st.validate_reach_is_explicit(reach, {})


def test_a_reach_table_must_declare_every_row():
    with pytest.raises(st.SiteNotDeclared, match="does not declare"):
        st.validate_reach_is_explicit({"a drug": {Site.LUNG: False}}, {})


def test_reach_needs_a_written_basis_that_names_the_row():
    reach = {"a drug": {s: (s is Site.LUNG) for s in Site}}
    with pytest.raises(st.SiteNotDeclared, match="no written basis"):
        st.validate_reach_is_explicit(reach, {})
    with pytest.raises(st.SiteNotDeclared, match="no written basis"):
        st.validate_reach_is_explicit(reach, {("a drug", Site.LUNG): "it gets everywhere"})
    ok = st.validate_reach_is_explicit(
        reach, {("a drug", Site.LUNG): "measured in lung tissue of treated dogs"})
    assert ok == {"mechanisms": 1, "cells": len(Site)}


def test_reach_cannot_be_claimed_for_a_row_that_is_absent_or_out_of_scope():
    for site in (Site.GONADS, Site.AXIAL_PRIMARY):
        reach = {"a drug": {s: (s is site) for s in Site}}
        with pytest.raises(st.SiteNotDeclared, match="claims reach"):
            st.validate_reach_is_explicit(reach, {("a drug", site): f"reaches {site.value}"})


def test_reach_values_must_be_true_or_false():
    reach = {"a drug": {s: "partly" for s in Site}}
    with pytest.raises(st.UnknownName):
        st.validate_reach_is_explicit(reach, {})


def test_the_two_ways_of_treating_the_limb_leave_different_rows():
    h = st.headline()
    # Five rows are inside the limb and leave with it; see sites.WHAT_LEAVES_WITH_THE_LIMB.
    assert h["rows_that_exist_only_if_the_limb_is_kept"] == (
        "PRIMARY", "PRIMARY_SOFT_TISSUE", "SAME_BONE_CAVITY", "ACROSS_THE_JOINT", "KEPT_LIMB")
    assert h["rows_that_exist_only_if_the_limb_is_amputated"] == ("AMPUTATION_BED",)
    assert st.row(Site.AMPUTATION_BED).mark == st.NOT_SHOWN_OCCUPIED
    assert Site.KEPT_LIMB in st.occupied_sites()


def test_the_eye_is_an_occupied_row_that_has_to_close_by_treatment():
    assert Site.EYE in st.occupied_sites()
    assert st.row(Site.EYE).mark not in (st.NOT_APPLICABLE, st.OUT_OF_SCOPE)


def test_out_of_scope_is_its_own_mark_and_not_a_kind_of_not_applicable():
    assert st.row(Site.GONADS).mark == st.NOT_APPLICABLE
    assert {r.site for r in st.SITE_ROWS if r.mark == st.OUT_OF_SCOPE} == {
        Site.AXIAL_PRIMARY, Site.EXTRASKELETAL_PRIMARY, Site.SURFACE_VARIANT,
        Site.VISIBLE_SPREAD_AT_DIAGNOSIS}
    assert not set(st.occupied_sites()) & {Site.GONADS, Site.AXIAL_PRIMARY}


def test_organs_that_are_both_a_site_and_a_budget_are_named():
    jointly = st.organs_to_draw_jointly()
    for organ in ("bone marrow", "kidney", "heart", "lung"):
        assert organ in jointly
    assert "bladder" not in jointly          # injured, never occupied
    for c in st.COUPLED_ORGANS:
        for s in c.tumour_rows:
            assert isinstance(s, Site)


def test_a_bundled_source_keeps_both_rows():
    bundled = [r.site for r in st.SITE_ROWS if r.grade == st.BUNDLED]
    assert Site.MYOCARDIUM in bundled and Site.PERICARDIUM in bundled
    assert Site.MENINGES in bundled
    for s in bundled:
        assert s in st.occupied_sites()


def test_a_row_carrying_two_access_arguments_is_resolved():
    out = st.rows_bundling_two_access_arguments()
    assert out["rows_audited"] == len(st.ACCESS_ARGUMENTS) >= 9
    assert out["split_into_rows"] + out["resolved_another_way"] == out["rows_audited"]
    for site, arguments, resolution in st.ACCESS_ARGUMENTS:
        assert isinstance(site, Site)
        assert len(arguments) >= 2 and resolution


def test_a_bundled_barrier_label_with_no_resolution_raises(monkeypatch):
    rows = list(st.SITE_ROWS)
    i = [r.site for r in rows].index(Site.LUNG)
    monkeypatch.setitem(st.BARRIERS, "blood or airway or anything else", "invented for this test")
    rows[i] = dataclasses.replace(rows[i], barrier="blood or airway or anything else")
    monkeypatch.setattr(st, "SITE_ROWS", tuple(rows))
    monkeypatch.setattr(st, "ACCESS_ARGUMENTS",
                        tuple(a for a in st.ACCESS_ARGUMENTS if a[0] is not Site.LUNG))
    with pytest.raises(st.SiteNotDeclared, match="joins two access arguments"):
        st.rows_bundling_two_access_arguments()


def test_a_row_listed_as_bundled_without_two_arguments_raises(monkeypatch):
    monkeypatch.setattr(st, "ACCESS_ARGUMENTS", ((Site.LUNG, ("only one argument",), "resolved"),))
    with pytest.raises(st.SiteNotDeclared, match="without two arguments"):
        st.rows_bundling_two_access_arguments()
    monkeypatch.setattr(st, "ACCESS_ARGUMENTS", ((Site.LUNG, ("a", "b"), ""),))
    with pytest.raises(st.SiteNotDeclared, match="without two arguments"):
        st.rows_bundling_two_access_arguments()


def test_the_description_of_a_barrier_class_may_list_several_tissues():
    # "soft tissue or an organ with an ordinary blood supply" is one argument about several
    # tissues. Only a LABEL that says "or" is two arguments wearing one name.
    assert " or " in st.BARRIERS["open blood supply"]
    assert " or " not in "open blood supply"
    assert st.row(Site.PRIMARY_SOFT_TISSUE).barrier == "open blood supply"
