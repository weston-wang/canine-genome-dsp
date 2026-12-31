"""The Soft tissue line's scope, routes and site table: the guards, each shown to bite."""
from __future__ import annotations

import dataclasses
import pathlib
import re

import numpy as np
import pytest

from canine_dsp.soft_tissue import enumeration as en
from canine_dsp.soft_tissue import evidence as ev
from canine_dsp.soft_tissue import routes as rt
from canine_dsp.soft_tissue import scope as sc
from canine_dsp.soft_tissue import sites as st

REPO = pathlib.Path(__file__).resolve().parents[1]
PACKAGE = REPO / "src" / "canine_dsp" / "soft_tissue"


def test_the_counts_are_what_the_record_says():
    """The counts are COMPUTED from the enumeration, never typed.

    They were typed once, as 18 routes and 25 sites, and splitting a bundled immune route into
    four and a bundled site row into two made the test fail while the record it was guarding was
    regenerated correctly. A literal here guards the last count, not the current one.
    """
    f = en.findings()
    routes, sites = len(rt.ROUTE_ORDER), len(st.SITE_ORDER)
    assert f["routes"]["routes"] == routes
    assert f["sites"]["sites"] == sites
    assert f["routes"]["cells"] == routes * sites
    assert sum(f["routes"]["letters"].values()) == routes * sites


def test_every_site_row_has_exactly_one_status():
    by = st.validate()["by_status"]
    assert sum(by.values()) == len(st.Site)
    assert by[st.OUT_OF_SCOPE] == len(sc.OUT_OF_SCOPE) == 7


def test_a_site_without_a_row_raises(monkeypatch):
    trimmed = dict(st.SITE_OCCUPANCY)
    trimmed.pop(st.Site.LUNG)
    monkeypatch.setattr(st, "SITE_OCCUPANCY", trimmed)
    with pytest.raises(st.SiteNotDeclared):
        st.validate()


def test_an_unknown_occupancy_status_raises(monkeypatch):
    bad = dict(st.SITE_OCCUPANCY)
    bad[st.Site.LUNG] = dataclasses.replace(bad[st.Site.LUNG], status="probably fine")
    monkeypatch.setattr(st, "SITE_OCCUPANCY", bad)
    with pytest.raises(st.UnknownOccupancy):
        st.validate()


def test_a_grid_row_that_is_one_site_short_raises(monkeypatch):
    bad = dict(rt.ROUTES)
    rec = bad[rt.Route.MARGIN_RESIDUAL]
    bad[rt.Route.MARGIN_RESIDUAL] = dataclasses.replace(rec, grid=rec.grid[:-1])
    monkeypatch.setattr(rt, "ROUTES", bad)
    with pytest.raises(rt.CellNotDeclared):
        rt.validate()


def test_a_route_operating_at_an_out_of_scope_site_raises(monkeypatch):
    bad = dict(rt.ROUTES)
    rec = bad[rt.Route.MARGIN_RESIDUAL]
    bad[rt.Route.MARGIN_RESIDUAL] = dataclasses.replace(rec, grid=rec.grid[:-1] + "Y")
    monkeypatch.setattr(rt, "ROUTES", bad)
    with pytest.raises(ValueError):
        rt.validate()


def test_an_in_scope_site_that_no_route_reaches_raises(monkeypatch):
    idx = st.SITE_ORDER.index(st.Site.EYE)
    bad = {r: dataclasses.replace(rec, grid=rec.grid[:idx] + "-" + rec.grid[idx + 1:])
           for r, rec in rt.ROUTES.items()}
    monkeypatch.setattr(rt, "ROUTES", bad)
    with pytest.raises(ValueError):
        rt.validate()


def test_unknown_names_raise_rather_than_default():
    with pytest.raises(rt.UnknownRoute):
        rt.route("NOT_A_ROUTE")
    with pytest.raises(ev.UnknownFigure):
        ev.figure("not_a_figure")
    with pytest.raises(st.SiteNotDeclared):
        st.occupancy("LUNG")
    with pytest.raises(ev.UnknownSource):
        ev.Figure(name="x", source="nobody2099", grade=ev.MEASURED, entity=ev.GROUP, k=1, n=2)


def test_one_tissue_types_figure_cannot_stand_for_the_group():
    mucinous = ev.figure("mucinous_recurrence")
    with pytest.raises(ev.FigureStandsForAnotherEntity):
        ev.consume(mucinous, ev.GROUP)
    moved = mucinous.as_transfer(ev.GROUP, ev.UPPER_BOUND, "the most aggressive type in the group")
    assert ev.consume(moved, ev.GROUP).grade == ev.TRANSFER
    with pytest.raises(ev.UngradedFigure):
        dataclasses.replace(mucinous, grade=ev.TRANSFER, direction=None).__post_init__()


def test_a_cohort_that_mixes_in_an_out_of_scope_entity_is_not_the_group():
    assert ev.SOURCES["selting2005"].entity == ev.GROUP_WITH_VISCERAL != ev.GROUP


def test_the_grade_of_a_figure_changes_the_number_it_contributes():
    """The flag is consumed: a transfer flagged as an upper bound is drawn below the measured value."""
    measured = ev.figure("recurrence_marginal_grade2")
    as_bound = measured.as_transfer(ev.GROUP, ev.UPPER_BOUND, "test")
    assert as_bound.central() < measured.central()
    rng = np.random.default_rng(7)
    a = measured.draw(rng, 20000).mean()
    b = as_bound.draw(np.random.default_rng(7), 20000).mean()
    assert b < a * 0.85
    lower = measured.as_transfer(ev.GROUP, ev.LOWER_BOUND, "test")
    assert lower.central() > measured.central()


def test_every_source_can_be_looked_up_and_every_figure_cites_one():
    for key, src in ev.SOURCES.items():
        assert src.pmid or src.doi or src.url, key
    for name, fig in ev.FIGURES.items():
        assert fig.grade in ev.GRADES, name
        assert fig.source in ev.SOURCES or fig.grade in (ev.PRIOR, ev.DERIVED), name


def test_the_line_imports_no_module_of_another_line():
    """Machinery is re-stated here; numbers are never inherited. Fails on any import of an older line."""
    pattern = re.compile(r"^\s*(from|import)\s+(canine_dsp(\.|\s)|\.\.)", re.M)
    older = re.compile("|".join(["hs" + "a_", "histio" + "cytic", "canine" + "_onc"]))
    for path in PACKAGE.glob("*.py"):
        text = path.read_text()
        assert not pattern.search(text), f"{path.name} imports from outside the subpackage"
        assert not older.search(text), f"{path.name} names a module of another line"


def _forbidden() -> list[str]:
    # Built by joining halves so that this file does not itself carry the words.
    parts = [("sar", "coma"), ("fibro", "sarc"), ("lipo", "sarc"), ("myxo", "sarc"), ("hemangio", "peri"),
             ("schwan", "noma"), ("lymph", "oma"), ("osteo", "sarc"), ("hemangio", "sarc"), ("S", "TS")]
    return [a + b for a, b in parts]


def test_the_organ_label_is_kept_and_the_disease_is_never_named():
    files = list(PACKAGE.glob("*.py")) + [REPO / "docs" / "SOFT_TISSUE_STATUS.md"]
    files += list((REPO / "tools").glob("soft_tissue*")) + list((REPO / "tools").glob("soft_tissue*/*"))
    files += [p for p in (REPO / "tests").glob("test_soft_tissue*.py")]
    checked = 0
    for path in files:
        if not path.is_file() or path.suffix in {".png", ".jpg"}:
            continue
        text = path.read_text()
        for word in _forbidden():
            hit = re.search(rf"\b{word}\b", text) if word.isupper() else re.search(word, text, re.I)
            assert not hit, f"{path.relative_to(REPO)} names the disease: {word[:3]}..."
        checked += 1
    assert checked >= 6


def test_the_status_document_carries_the_computed_enumeration():
    doc = (REPO / "docs" / "SOFT_TISSUE_STATUS.md").read_text()
    begin, end = "<!-- enumeration:begin -->\n", "<!-- enumeration:end -->"
    assert begin in doc and end in doc
    block = doc.split(begin, 1)[1].split(end, 1)[0]
    assert block == en.render_markdown(), "run tools/soft_tissue_status.py; the document is stale"
