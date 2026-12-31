"""Every summed load must declare what kind of event it counts."""

import pytest

from canine_dsp import hsa_horizon as h


def test_every_load_declares_its_kind():
    assert set(h.EVENT_KIND) == set(h.LOADS)
    v = h.validate_event_kinds()
    assert v["declared"] == len(h.LOADS)
    assert v["budget_is_defined_on"] == "grade3plus_dog"


def test_a_missing_declaration_fails_rather_than_defaults():
    key = ("eBAT", "circulation")
    saved = h.EVENT_KIND.pop(key)
    try:
        with pytest.raises(h.UndeclaredEventKind):
            h.validate_event_kinds()
        with pytest.raises(h.UndeclaredEventKind):
            h.cumulative_toxicity(h.RECOMMENDED)
    finally:
        h.EVENT_KIND[key] = saved


def test_the_two_known_mismatches_are_named_with_their_reason():
    m = h.validate_event_kinds()["mismatched"]
    assert any("anygrade_dog" == v["kind"] for v in m.values())
    assert any("grade3to5_human" == v["kind"] for v in m.values())
    human = [v for v in m.values() if v["kind"] == "grade3to5_human"][0]
    assert "grade 5 is a DEATH" in human["why"]


def test_declaring_the_kinds_moved_no_number():
    """The field is declarative; re-running must reproduce the recorded loads exactly."""
    r = h.cumulative_toxicity(h.RECOMMENDED)
    assert r["axes"]["inflammation"]["expected"] == 0.228
    assert r["axes"]["immune"]["expected"] == 0.283
    assert r["worst"] == "immune"
