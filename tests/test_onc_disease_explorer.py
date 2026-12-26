"""Phase-2 verification + Phase-3 artifact guard.

These tests double as the standing proof that EVERY common and uncommon cancer in
the mission scope has an enumerated escape universe with a decided closure status,
and that the layman-readable explorer is built FROM those ledgers without
fabricating closure. If a disease stops resolving, or an OPEN route is silently
promoted to closed, or a route is closed with no evidence grade, these fail.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parent.parent
_SPEC = importlib.util.spec_from_file_location(
    "build_disease_explorer", _ROOT / "scripts" / "build_disease_explorer.py"
)
_mod = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_mod)  # type: ignore[union-attr]


@pytest.fixture(scope="module")
def data() -> dict:
    return _mod._collect()


def test_every_catalogued_cancer_is_enumerated(data: dict) -> None:
    """All 22 common+uncommon cancers resolve to a worked escape universe."""
    assert data["n_diseases"] == 22
    cats = {d["category"] for d in data["diseases"]}
    assert cats == {"common", "uncommon"}
    assert sum(1 for d in data["diseases"] if d["category"] == "common") == 8
    assert sum(1 for d in data["diseases"] if d["category"] == "uncommon") == 14
    # none is left without a real catalogue name (no raw registry keys leaked)
    for d in data["diseases"]:
        assert d["name"] and "_" not in d["name"], d["key"]


def test_every_route_has_a_decided_status_and_mechanism(data: dict) -> None:
    for d in data["diseases"]:
        assert d["n_routes"] >= 1, d["key"]
        for r in d["routes"]:
            assert r["status"] in {"OPEN", "CLOSED", "PARTIAL"}, (d["key"], r)
            assert r["name"] and r["mechanism"], (d["key"], r["tag"])
            assert r["axis"], (d["key"], r["tag"])


def test_closure_is_never_asserted_without_evidence(data: dict) -> None:
    """Invariant 7: a route is CLOSED/PARTIAL only with a named evidence grade; an OPEN
    route is never dressed up as supported.

    Report 032: an OPEN route MAY carry measured evidence that fails the bar -- that is
    how "analysed, and it does not close" is recorded. What must never happen is a reader
    mistaking that grade for support, so such a route must declare `evidence_meets_bar`
    false AND say so in its mechanism text.
    """
    for d in data["diseases"]:
        for r in d["routes"]:
            if r["status"] in {"CLOSED", "PARTIAL"}:
                assert r["evidence_grade"], (d["key"], r["tag"], "closed without a grade")
                assert r["evidence_meets_bar"] is True, (d["key"], r["tag"])
            else:  # OPEN
                assert r["closing_mechanism"].strip().lower().startswith("none"), (
                    d["key"], r["tag"], "an OPEN route must state what fails the bar"
                )
                if r["evidence_grade"] is not None:
                    assert r["evidence_meets_bar"] is False, (
                        d["key"], r["tag"], "sub-bar evidence must be flagged as such"
                    )


def test_verdict_is_consistent_with_route_counts(data: dict) -> None:
    """A disease verdict is CLOSED only if it truly has zero open routes; otherwise
    it must read OPEN. No open route is silently promoted."""
    for d in data["diseases"]:
        if d["n_open"] > 0 or d["n_partial"] > 0:
            assert d["verdict"] == "OPEN", (d["key"], d["verdict"])
        counts = d["n_closed"] + d["n_partial"] + d["n_open"]
        assert counts == d["n_routes"], (d["key"], counts, d["n_routes"])


def test_every_universe_records_taxonomy_completeness(data: dict) -> None:
    for d in data["diseases"]:
        assert isinstance(d["taxonomy_complete"], bool), d["key"]
        # if incomplete, the gaps must be named (silence is not allowed)
        if not d["taxonomy_complete"]:
            assert d["new_gaps"], d["key"]


def test_grounded_margins_are_surfaced_where_they_exist(data: dict) -> None:
    """The leveraged quantitative layers show up: lymphoma carries a computed
    priced margin, and at least the survival-anchored cancers carry a net-rate one."""
    by_key = {d["key"]: d for d in data["diseases"]}
    lym = by_key["lymphoma"]
    assert lym["priced"] is not None
    assert lym["priced"]["margins_per_day"]["systemic-bulk"] > 0
    assert lym["priced"]["margins_per_day"]["cns-sanctuary"] < 0
    assert sum(1 for d in data["diseases"] if d["survival"]) >= 5


def test_html_builds_and_embeds_every_disease(data: dict) -> None:
    html = _mod._render_html(data)
    assert html.startswith("<!DOCTYPE html>")
    assert "Canine Cancer Escape-Closure Explorer" in html
    # the data is embedded for the client to render
    for d in data["diseases"]:
        assert d["name"].split(" (")[0] in html, d["key"]
    # the honesty framing is present, not just the data
    assert "never report a single percentage chance of cure" in html
