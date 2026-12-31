"""The page may not drift from the code, and may not name the disease.

Another line of this project published a page whose figures were typed by hand, and the page then
described a programme the code had replaced. These tests do not check that the page is right; they
check that it CANNOT be wrong in that particular way.
"""

from __future__ import annotations

import importlib.util
import pathlib
import re

_SPEC = importlib.util.spec_from_file_location(
    "oral_flow_page", pathlib.Path(__file__).resolve().parents[1] / "tools" / "oral_flow_page.py")
page = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(page)


def test_the_page_is_a_pure_function_of_the_figures():
    f = page.facts()
    assert page.render(f) == page.render(f), "rendering is not deterministic, so the page can drift"


def test_every_headline_number_on_the_page_comes_from_a_computation():
    f = page.facts()
    html = page.render(f)
    # The figures the page leads with must be the ones the functions return, to the digit shown.
    assert f"{f['arms'][-1][4]:.1%}" in html
    assert f"{f['bar']:.4f}" in html
    assert str(f["cells"]) in html
    assert str(f["sources"]) in html


def test_the_page_never_names_the_disease():
    html = page.render(page.facts()).lower()
    for word in ("melanoma", "melanocytic", "melanotic"):
        assert word not in html, f"the page names the disease: {word}"


def test_the_page_names_no_figure_that_is_not_in_the_facts():
    """A percentage on the page must be one the facts produce, not a typed literal."""
    f = page.facts()
    html = page.render(f)
    produced = set()
    for a in f["arms"]:
        produced.add(f"{a[4]:.1%}")
    for b in f["buys"]:
        produced.add(f"{b['share_clearing']:.1%}")
    shown = set(re.findall(r"<b>(\d+\.\d%)</b>", html))
    assert shown <= produced, f"typed percentages on the page: {sorted(shown - produced)}"
