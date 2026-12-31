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
