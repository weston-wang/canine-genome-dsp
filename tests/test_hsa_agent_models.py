import pytest

from canine_dsp import hsa_agent_models as M
from canine_dsp import hsa_what_closed_means as W


def test_lomustine_is_not_called_settled_on_another_line_s_commit():
    """The first version cited commit 99cb75a, which is on the histiocyte line, in another tumour."""
    a = M.AGENT_EVIDENCE["lomustine"]
    assert a["status"] == M.GENUINELY_OPEN
    assert "ANOTHER TUMOUR" in a["A_CORRECTION_TO_THIS_MODULE_S_FIRST_VERSION"]
    assert "CEILING" in a["the_transfer_done_properly"]["what_differs_and_which_way_it_pushes"]


def test_a_settling_commit_must_be_on_THIS_branch():
    """Made unaskable: `git log --all` spans every line, so a cited commit is checked for ancestry."""
    import re
    import subprocess
    for name, row in M.AGENT_EVIDENCE.items():
        for sha in re.findall(r"commit ([0-9a-f]{7})", row.get("settled_by", "")):
            ok = subprocess.run(["git", "merge-base", "--is-ancestor", sha, "HEAD"],
                                capture_output=True).returncode
            if ok not in (0, 1):
                pytest.skip("not a git checkout with history")
            assert ok == 0, (f"{name} is called settled by commit {sha}, which is not on this "
                             "branch; another line's commit is another disease's evidence")


def test_every_agent_row_names_the_commit_or_states_the_question_is_real():
    for name, row in M.AGENT_EVIDENCE.items():
        assert row["status"] in (M.SETTLED, M.GENUINELY_OPEN, M.NOT_IN_THE_PROGRAMME)
        if row["status"] != M.GENUINELY_OPEN:
            assert "settled_by" in row, f"{name} claims settled without naming the commit"


def test_both_alkylators_carry_a_prior_with_a_ceiling_below_growth():
    lom = M.AGENT_EVIDENCE["lomustine"]["the_transfer_done_properly"]
    tem = M.AGENT_EVIDENCE["temozolomide"]
    assert "U(0, 0.0445)" in lom["the_prior"] and "U(0, 0.0445)" in tem["the_prior_now_stated"]
    assert 0.0445 / 0.0912 < 1.0          # the ceiling is below growth at the median bar
    assert "CLASS ASSUMPTION" in tem["the_prior_now_stated"]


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
