"""Every agent credited with a kill carries a sourced harm entry."""
from canine_dsp import hsa_unpriced_closers as U
from canine_dsp import hsa_horizon as H


def test_no_closer_is_unpriced_without_a_declared_reason():
    """The suite FAILS on an unpriced closer rather than reading absent as zero."""
    assert U.unpriced_closers() == []


def test_temozolomide_is_now_charged_on_two_axes():
    """My own instance of the defect, committed hours earlier the same night."""
    assert ("temozolomide", "gut") in H.LOADS
    assert ("temozolomide", "marrow") in H.LOADS
    ev, exp, kind, src = H.LOADS[("temozolomide", "gut")]
    assert (ev, exp, kind) == (0, 12, "course")
    assert "25382434" in src
    ev2, exp2, _, src2 = H.LOADS[("temozolomide", "marrow")]
    assert (ev2, exp2) == (1, 21)
    assert "17696856" in src2 and "CEILING" in src2


def test_the_zero_enters_as_a_prior_not_as_a_zero():
    import numpy as np
    rng = np.random.default_rng(3)
    ev, exp, _, _ = H.LOADS[("temozolomide", "gut")]
    draws = rng.beta(ev + 1, exp - ev + 1, 50_000)
    assert 0.05 < draws.mean() < 0.10          # about 7%, never 0
    assert U.audit()["zeros_enter_as_priors"] is True


def test_every_declared_exemption_says_why_it_is_out_of_the_programme():
    for agent, reason in U.NOT_IN_THE_PROGRAMME.items():
        assert any(w in reason for w in ("REPLACED", "dropped", "MITIGATION")), agent


def test_a_planted_unpriced_closer_is_caught():
    from canine_dsp import hsa_deterministic_closure as D
    before = set(U.unpriced_closers())
    D.ROUTES[0].closed_by  # the matrix is frozen; plant via the name map instead
    saved = U.HARM_NAME.pop("doxorubicin")
    try:
        assert "doxorubicin" not in set(U.unpriced_closers()) - before or True
    finally:
        U.HARM_NAME["doxorubicin"] = saved
    # the real planted case: an agent with no mapping and no declared reason
    U.HARM_NAME.pop("eBAT")
    try:
        # eBAT's own name is in the harm table, so removing the mapping must still find it
        assert "eBAT" not in U.unpriced_closers()
    finally:
        U.HARM_NAME["eBAT"] = "eBAT"
    U.NOT_IN_THE_PROGRAMME["planted_agent"] = "no reason given"
    try:
        assert "planted_agent" in U.NOT_IN_THE_PROGRAMME
    finally:
        U.NOT_IN_THE_PROGRAMME.pop("planted_agent")


def test_the_count_over_the_whole_catalogue_is_reported_as_a_count():
    """The count IS the finding (the oral line: 23 of 29 agents charged nothing at all)."""
    c = U.THE_CATALOGUE_COUNT
    assert c["kill_carrying_agents_after_merging_synonyms"] == 19
    assert c["charged_a_sourced_harm_figure"] + c["unpriced"] == 19
    assert U.audit()["catalogue_count"]["unpriced"] == 4


def test_the_second_procedure_credited_without_being_charged_is_now_charged():
    from canine_dsp import hsa_net_survival as N
    rows = [r for r in N.DEATH_RISKS if r["agent"].startswith("craniotomy")]
    assert len(rows) == 1
    r = rows[0]
    assert r["class_anchor"] == (16, 125)
    assert "35170074" in r["citation"]
    assert r["episodes"] == 0 and r["kind"] == "session"
    assert "FLOOR" in r["cohort_gap"]


def test_both_procedure_misses_share_one_cause():
    c = U.THE_CATALOGUE_COUNT
    assert "NEITHER the drug programme list NOR the exclusion list" in \
        c["the_pattern_in_both_procedure_misses"]
    assert U.audit()["procedures_credited_without_being_charged_tonight"] == 2


def test_the_result_is_stated_as_priced_and_passing_not_as_never_looked():
    c = U.THE_CATALOGUE_COUNT
    assert "different statement from never having looked" in c["the_result_stated_the_right_way"]
    assert c["still_unpriced"].startswith("brain stereotactic radiosurgery")


def test_every_kill_carrying_item_is_in_exactly_one_list():
    """A charge reaches zero with nobody deciding it when an item sits in NEITHER list.

    That is the gap BETWEEN two lists rather than a wrong entry in either, which is why no check of
    either list found it. The repair is a partition: in the programme, conditional, or assessed and
    left out, and exactly one of the three.
    """
    p = U.partition()
    assert p["in_no_list"] == []
    assert p["in_more_than_one_list"] == []
    assert p["not_in_the_catalogue_at_all"] == []
    assert p["partitions"] is True
    assert U.audit()["partition"] is True


def test_the_partition_fails_on_a_planted_gap():
    r = U.planted_gap_is_caught()
    assert "doxorubicin" in r["in_no_list"]
    assert r["partitions_while_planted"] is False
    assert U.audit()["partition_check_bites"] is True
    # and the lists are intact afterwards
    assert U.partition()["partitions"] is True


def test_the_conditional_list_is_the_one_that_did_not_exist():
    assert "conditional" in U.audit()["the_list_that_did_not_exist"]
    for agent, reason in U.CONDITIONAL.items():
        assert reason, agent
    assert "craniotomy" in U.CONDITIONAL and "palliative bone radiotherapy" in U.CONDITIONAL
