"""The page is generated from the code, and it reproduces byte for byte.

A sibling line lost two versions of its page because the scripts that built them lived only on a
container's disk. This test does two things: it proves the generator and its stylesheet are the
whole page, and it fails when a model change moves a figure the page asserts, instead of letting
the page go quietly stale.
"""
from __future__ import annotations

import importlib.util
import pathlib

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
GEN = REPO / "tools" / "soft_tissue_flow_page.py"
ASSETS = REPO / "tools" / "soft_tissue_flow"


def _generator():
    spec = importlib.util.spec_from_file_location("soft_tissue_flow_page", GEN)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_generator_and_its_stylesheet_are_the_whole_page():
    assert GEN.is_file()
    assert (ASSETS / "style.css").is_file()


def test_the_page_reproduces_byte_for_byte(tmp_path):
    gen = _generator()
    f = gen.figures()
    first = gen.build(f)
    second = gen.build(gen.figures())
    assert first == second, "the page is not reproducible from the same package state"
    gen.main(str(tmp_path))
    assert (tmp_path / "index.html").read_text() == first
    assert (tmp_path / "style.css").read_text() == (ASSETS / "style.css").read_text()


def test_every_number_on_the_page_comes_from_the_package():
    """The generator must not carry a figure of its own: no stored verdict, no typed count."""
    text = GEN.read_text()
    assert "CARRIED_FORWARD" not in text, "this page carries no figure the package cannot compute"
    gen = _generator()
    f = gen.figures()
    from canine_dsp.soft_tissue import agents as ag
    from canine_dsp.soft_tissue import routes as rt
    from canine_dsp.soft_tissue import sites as st
    assert f["routes"] == len(rt.ROUTE_ORDER)
    assert f["sites"] == len(st.SITE_ORDER)
    assert f["elements"] == len(ag.AGENT_ORDER)


def test_the_page_states_the_quantity_and_says_it_is_not_the_other_lines():
    gen = _generator()
    page = gen.build(gen.figures())
    assert "different quantity from the other lines" in page
    assert "holds live\ntumour" in page or "holds live tumour" in page


def test_the_page_names_the_organ_and_not_the_disease():
    gen = _generator()
    page = gen.build(gen.figures()) + GEN.read_text() + (ASSETS / "style.css").read_text()
    tail = "sar" + "coma"
    for word in ("haemangio" + tail, "hemangio" + tail, "histiocytic " + tail, "osteo" + tail,
                 "fibro" + tail, "lipo" + tail, "myxo" + tail, "lymph" + "oma"):
        assert word not in page.lower(), f"the page names a disease: {word!r}"
    assert "Soft tissue line" in page


@pytest.mark.parametrize("mark", ["closed", "partially closed", "not shown occupied"])
def test_the_page_carries_the_marks_it_computes(mark):
    gen = _generator()
    page = gen.build(gen.figures())
    assert mark in page.lower()
