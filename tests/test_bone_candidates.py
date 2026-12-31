"""The candidate treatment list of the Bone line: listed before anything is scored."""

import dataclasses

import pytest

from canine_dsp.bone import candidates as cu


def test_the_list_is_valid_and_nothing_is_scored():
    v = cu.validate()
    assert v == {"candidates": len(cu.CANDIDATES), "classes": len(cu.CLASSES)}
    h = cu.headline()
    assert h["scored"] == 0
    assert sum(h["by_tier"].values()) == h["candidates"]
    assert all(c.status == cu.NOT_YET_SCORED for c in cu.CANDIDATES)


def test_a_theoretical_candidate_never_counts_toward_closure():
    theoretical = [c for c in cu.CANDIDATES if c.tier == cu.THEORETICAL]
    assert theoretical, "the test needs at least one theoretical entry to mean anything"
    assert not any(cu.closure_eligible(c) for c in theoretical)
    assert len(cu.eligible_candidates()) == len(cu.CANDIDATES) - len(theoretical)
    assert cu.headline()["eligible_for_closure"] == len(cu.eligible_candidates())


def test_the_tier_is_read_by_the_function_not_decoration():
    c = cu.candidate_named("auranofin added to standard care")
    assert cu.closure_eligible(c)
    assert not cu.closure_eligible(dataclasses.replace(c, tier=cu.THEORETICAL))
    t = [x for x in cu.CANDIDATES if x.tier == cu.THEORETICAL][0]
    assert cu.closure_eligible(dataclasses.replace(t, tier=cu.NEAR_FUTURE))


def test_an_unrecognised_tier_raises():
    c = cu.candidate_named("auranofin added to standard care")
    with pytest.raises(cu.UnknownName):
        cu.closure_eligible(dataclasses.replace(c, tier="promising"))


@pytest.mark.parametrize("changes", [
    {"cls": "wishful"}, {"tier": "promising"}, {"negative_basis": "people say"},
    {"status": "CLOSED"}, {"evidence": ""},
])
def test_a_candidate_with_an_unrecognised_name_or_a_verdict_raises(monkeypatch, changes):
    bad = (dataclasses.replace(cu.CANDIDATES[0], **changes),) + cu.CANDIDATES[1:]
    monkeypatch.setattr(cu, "CANDIDATES", bad)
    with pytest.raises(cu.UnknownName):
        cu.validate()


def test_unknown_names_raise():
    with pytest.raises(cu.UnknownName):
        cu.candidate_named("a drug nobody listed")
    with pytest.raises(cu.UnknownName):
        cu.members("wishful")


def test_the_standing_minimum_list_of_classes_is_covered():
    cov = cu.rule_9_coverage()
    assert set(cov) == set(cu.RULE_9_MINIMUM)
    for need, v in cov.items():
        assert v["classes"], need
        assert v["members"] > 0 or v["searched_and_empty"], need


def test_dropping_a_class_from_the_standing_list_raises(monkeypatch):
    fewer = {k: v for k, v in cu.CLASSES.items() if k != "transplant"}
    monkeypatch.setattr(cu, "CLASSES", fewer)
    monkeypatch.setattr(cu, "SEARCHED_AND_EMPTY",
                        {k: v for k, v in cu.SEARCHED_AND_EMPTY.items() if k != "transplant"})
    with pytest.raises(cu.UnknownName, match="stem-cell and marrow transplant"):
        cu.rule_9_coverage()


def test_a_class_with_no_member_must_have_its_search_on_record(monkeypatch):
    for key in cu.CLASSES:
        assert cu.members(key) or key in cu.SEARCHED_AND_EMPTY
    monkeypatch.setattr(cu, "SEARCHED_AND_EMPTY",
                        {k: v for k, v in cu.SEARCHED_AND_EMPTY.items() if k != "bispecific"})
    with pytest.raises(cu.UnknownName, match="no recorded search"):
        cu.validate()


def test_a_class_recorded_as_empty_cannot_have_members(monkeypatch):
    monkeypatch.setattr(cu, "SEARCHED_AND_EMPTY", dict(cu.SEARCHED_AND_EMPTY, cytotoxic="x"))
    with pytest.raises(cu.UnknownName, match="recorded as empty"):
        cu.validate()


def test_negative_results_are_kept_with_how_the_comparison_was_made():
    negatives = cu.measured_negatives()
    assert len(negatives) == cu.headline()["with_a_negative_result_on_record"] >= 10
    for c in negatives:
        assert c.negative_basis in cu.NEGATIVE_BASES and c.negative_basis
    randomised = {c.name for c in negatives if c.negative_basis == cu.RANDOMISED}
    assert "sirolimus added to standard care" in randomised


def test_every_candidate_names_its_source():
    for c in cu.CANDIDATES:
        assert ("PMID " in c.evidence) or ("doi " in c.evidence) or ("trial page" in c.evidence), \
            c.name


def test_two_candidates_cannot_share_a_name(monkeypatch):
    monkeypatch.setattr(cu, "CANDIDATES", cu.CANDIDATES + (cu.CANDIDATES[0],))
    with pytest.raises(cu.UnknownName, match="share a name"):
        cu.validate()
