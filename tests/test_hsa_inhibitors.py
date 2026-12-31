"""Tests for the inhibitor-class pass."""

from canine_dsp import hsa_inhibitors as i
from canine_dsp import hsa_routes as r


def test_every_class_carries_a_derived_or_bounded_rate():
    assert len(i.CLASSES) == 7
    for c in i.CLASSES:
        assert c["rate"], c["class"]
        # no class may be disposed of with "no usable rate" and nothing else
        assert c["rate"] != "no usable rate"
        assert c["corner_gate"]


def test_classes_are_excluded_on_evidence_or_scope_not_on_absent_canine_data():
    hdac = next(c for c in i.CLASSES if "deacetylase" in c["class"])
    assert "IN-VIVO NEGATIVE" in hdac["rate"]
    pi3k = next(c for c in i.CLASSES if "PI3K" in c["class"])
    assert "PREVALENCE" in pi3k["corner_gate"]
    kinase = next(c for c in i.CLASSES if "receptor tyrosine kinase" in c["class"])
    assert "DERIVED" in kinase["rate"] and "by definition" in kinase["corner_gate"]


def test_the_unbounded_class_names_what_was_searched():
    prot = next(c for c in i.CLASSES if "proteasome" in c["class"])
    assert prot["corner_gate"].startswith("NOT ASSESSABLE")
    assert "0 results" in prot["what_was_searched"]
    assert "Japanese" in prot["what_was_searched"] or "犬" in prot["what_was_searched"]


def test_the_pass_made_the_headline_worse_and_says_so():
    led = r.ledger()
    assert led["conservative_headline"]["corner_cleared"] == 0.675
    assert led["conservative_headline"]["whole_space_cleared"] == 0.946
    assert "C4" in led["conservative_headline"]["why_lower_than_0.780"]
    assert "PLATELETS" in i.MARROW_COLLISION["what_changed"]
    assert "RULE 15" in i.MARROW_COLLISION["transfer_direction"]


def test_every_condition_has_evidence_and_an_answer_if_it_fails():
    assert len(r.CONDITION_LEDGER) == 8
    for c in r.CONDITION_LEDGER:
        assert c["asserts"] and c["evidence"] and c["status"] and c["if_it_fails"]
    led = r.ledger()
    assert led["by_status"]["MET"] == ["C1", "C5", "C7"]
    # C3 was the only condition with nothing in the "what closes it if it fails" column.
    # The later pass (hsa_conditions) answered it -- by showing the recorded reason was wrong
    # rather than by finding an agent -- so the list is now empty and must stay empty.
    assert led["with_no_answer_at_all"] == []


def test_the_bleeding_condition_gained_a_candidate_from_the_inhibitor_pass():
    c8 = next(c for c in r.CONDITION_LEDGER if c["id"] == "C8")
    assert "39319370" in c8["if_it_fails"]
    statins = next(c for c in i.CLASSES if "statin" in c["class"])
    assert "C8" in statins["where_it_belongs_instead"]
