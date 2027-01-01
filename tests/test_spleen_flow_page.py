"""The page that carries this line's answer must read the verdict from the verdict store.

Written 2027-01-01 after the stale-page check. The page had read "nothing left open" for a day
while hsa_verdict.STORED held two rows open, and nothing caught it: the builder imported two of
the line's forty modules, one of them the layer the record marks stale, and its freshness check
asserted that nothing was open. A check that compares the page against what the builder reads
cannot see the model move.
"""
from __future__ import annotations

import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BUILDER = ROOT / "tools" / "spleen_flow_page.py"


def _load():
    sys.path.insert(0, str(BUILDER.parent))
    try:
        import importlib

        return importlib.import_module("spleen_flow_page")
    finally:
        sys.path.pop(0)


def test_the_builder_reads_the_verdict_store():
    """Not that it reads SOME module: that it reads the one holding the verdict."""
    src = BUILDER.read_text()
    assert "hsa_verdict" in src, "the page's builder does not import the verdict store"


def test_the_page_states_the_rows_the_store_states():
    from canine_dsp import hsa_verdict as hv

    page = _load().build()
    rows = hv.STORED["in_hand"]["body_sites"]
    cells = hv.STORED["in_hand"]["brain_largest_deposit_closed_cells"]
    # the open rows must be on the face of the page, not only in the ledger below it
    assert "rows open" in page, "the page does not lead with the open rows"
    for k in ("slow", "band", "fast"):
        assert str(cells[k]) in page, f"the brain deposit size for {k} is not on the page"
    assert rows["slow"] == "OPEN" and rows["fast"] == "CLOSED", rows
    # and the withdrawn headline may not come back under any wording
    assert "Nothing is left open" not in page


def test_no_guard_here_asserts_that_nothing_is_open():
    """The defect itself: a build guard pinned to the conclusion it was meant to protect."""
    src = BUILDER.read_text()
    live = [
        ln for ln in src.splitlines()
        if ln.strip().startswith("assert") and "open" in ln and "== 0" in ln
    ]
    for ln in live:
        # the one remaining open-count assertion must say it is not the headline
        assert "stale" in src[src.index(ln):src.index(ln) + 400], (
            "an open-count assertion without the reason attached is the defect being re-added: " + ln
        )


def test_the_builder_fails_rather_than_publishing_a_stale_page():
    """Plant the fault: move the store's row and the build must refuse."""
    from canine_dsp import hsa_verdict as hv

    mod = _load()
    rows = hv.STORED["in_hand"]["body_sites"]
    keep = rows["slow"]
    rows["slow"] = "CLOSED"
    try:
        with pytest.raises(AssertionError):
            mod.figures()
    finally:
        rows["slow"] = keep
