import pytest

from canine_dsp import hsa_agent_models as M
from canine_dsp import hsa_what_closed_means as W


def test_lomustine_is_recorded_as_settled_and_my_claim_as_wrong():
    a = M.AGENT_EVIDENCE["lomustine"]
    assert a["status"] == M.SETTLED
    assert a["so_my_claim_that_it_had_no_depth_was_WRONG"] is True
    assert "99cb75a" in a["settled_by"]


def test_every_agent_row_names_the_commit_or_states_the_question_is_real():
    for name, row in M.AGENT_EVIDENCE.items():
        assert row["status"] in (M.SETTLED, M.GENUINELY_OPEN, M.NOT_IN_THE_PROGRAMME)
        if row["status"] != M.GENUINELY_OPEN:
            assert "settled_by" in row, f"{name} claims settled without naming the commit"


def test_only_one_derivation_is_actually_outstanding():
    d = M.the_sixty_cells_broken_down()
    assert "ONE agent, temozolomide" in d["the_correction_to_my_own_report"]
    assert d["routes_6_and_15__losartan"]["the_agent_IS_in_the_live_programme"] is False


def test_the_forward_list_is_not_empty_and_every_drop_has_a_reason():
    f = M.THE_FORWARD_PATH_IS_NOT_DROPPED
    assert len(f["the_live_forward_list"]) >= 3, (
        "the forward list has emptied; a strict readout rule must not delete the forward path, "
        "because a buildable agent has no measurement of cells lost by construction")
    for name, row in f["the_live_forward_list"].items():
        assert row["readout_class"], f"{name} has no readout class"
        assert row["its_basis"], f"{name} has no basis"
    for name, reason in f["candidates_that_fell_out_of_the_live_record_and_why"].items():
        assert len(reason) > 20, f"{name} was dropped without a recorded reason"


def test_a_forward_candidate_may_not_be_graded_measured():
    f = M.THE_FORWARD_PATH_IS_NOT_DROPPED
    assert "never MEASURED" in f["the_two_tracks_stay_distinct_and_both_visible"]
    assert "may not move the" in f["the_two_tracks_stay_distinct_and_both_visible"]


def test_what_closed_means_is_stated_in_one_sentence():
    s = W.state_it()
    assert "if and only if" in s["definition"]
    assert len(s["all_three_must_hold"]) == 3
    assert "a kill rate that beats the growth rate" in s["not_a_closure"]


def test_extending_maintenance_buys_nothing_and_the_budget_caps_it():
    from canine_dsp import hsa_maintenance_axis as X
    r = X.does_extending_maintenance_buy_anything(n=2_500)["by_years_of_maintenance"]
    # one-sided on the mechanism: more maintenance may not make clearance materially better,
    # because the window is not the binding constraint on this line
    assert r[10]["cleared_share"] - r[2]["cleared_share"] < 0.03
    assert r[2]["toxicity_passes"] and not r[10]["toxicity_passes"]


def test_the_status_doc_opens_with_the_definition():
    import pathlib
    doc = pathlib.Path(__file__).resolve().parents[1] / "docs" / "SPLEEN_STATUS.md"
    head = doc.read_text()[:900]
    assert 'WHAT "CLOSED" MEANS' in head
    assert "if and only if" in head
