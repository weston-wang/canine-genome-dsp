"""The flow page's generator must reproduce the published page, and must fail on a stale figure.

The first two versions of that page were built by scripts that lived only on container disk, so the
page could not be regenerated. These tests exist so that cannot happen again: the generator, its
three asset files and the committed snapshot are checked against each other.
"""
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import spleen_flow_page as gen  # noqa: E402

SNAPSHOT = ROOT / "tools" / "spleen_flow" / "index.html"


def test_the_generator_reproduces_the_published_page_byte_for_byte():
    assert gen.build() == SNAPSHOT.read_text(), (
        "tools/spleen_flow/index.html is the page as published. Regenerate it with "
        "`PYTHONPATH=src python3 tools/spleen_flow_page.py tools/spleen_flow` and republish, "
        "rather than editing the snapshot by hand."
    )


def test_every_load_bearing_figure_comes_from_the_model():
    f = gen.figures()
    page = SNAPSHOT.read_text()
    assert f["open"] == 0
    for value in (str(f["routes"]), str(f["sites"]), str(f["route_cells"]),
                  str(f["closed"]), str(f["not_shown"])):
        assert value in page, f"{value} is computed but does not appear on the page"
    assert f"{float(f['bone_share']) * 100:.2f}%" in page


def test_a_figure_moving_in_the_model_fails_the_build_instead_of_staling_the_page():
    from canine_dsp import hsa_deterministic_closure as dc

    original = dict(dc.SITE_OCCUPANCY)
    try:
        # Flipping a site's occupancy moves cells, so the marks no longer match the page's prose.
        dc.SITE_OCCUPANCY[dc.Site.MARROW] = (True, "test override")
        with pytest.raises(AssertionError):
            gen.figures()
    finally:
        dc.SITE_OCCUPANCY.clear()
        dc.SITE_OCCUPANCY.update(original)


def test_the_page_keeps_the_organ_label_and_never_names_the_disease():
    """The repository is public and the standing instruction is to use organ labels."""
    page = SNAPSHOT.read_text().lower()
    assert "spleen" in page
    for forbidden in ("hemangiosarcoma", "haemangiosarcoma"):
        assert forbidden not in page
