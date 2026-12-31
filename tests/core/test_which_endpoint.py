"""A cytostatic potency assay lands back at the ceiling. From the mammary line."""

from canine_dsp.core import which_endpoint as we


def test_the_strict_reading_is_computed_and_clearing_goes_to_zero():
    """The worst reading of this line's own endpoints, reported beside the favourable one."""
    r = we.verdict_under_the_strict_reading(n=1500)
    assert r["clear"] == 0, (
        "an arrest term multiplies a positive growth rate and can never reach zero, so if both "
        "concentration-derived kills are growth-inhibition endpoints nothing clears anywhere")
    assert 0 < r["hold"] < r["rows"], (
        "holding must survive in part, on the one kill whose endpoint is unambiguous")
    assert "signal below the time-zero value" in r["the_single_largest_open_item_on_this_line"], (
        "the open item has to name the figure that would settle it, not an assay to run")


def test_the_decomposition_survives_in_form_and_reverses_in_content():
    r = we.verdict_under_the_strict_reading(n=1500)
    assert "reverses in content" in r["what_does_not_collapse"]


def test_the_two_uncertainties_are_never_multiplied():
    """They decompose exactly, because clearing is binary (mammary line)."""
    p = we.the_two_uncertainties_are_reported_as_a_pair()
    assert p["never_multiplied"] is True
    assert "describes no world that exists" in p["why"]
    assert "about dogs" in p["aleatory"] and "PARAMETER SPACE" in p["epistemic"]


def test_clearing_is_gated_on_the_endpoint_and_defaults_to_refused():
    """Structural form adopted from the soft tissue line: a cytostatic readout and a response share
    both enter at the HOLDING reading and never at clearing."""
    a = we.clearing_is_admissible()
    assert a["clearing_admissible"] is False
    assert len(a["agents_refused_for_clearing"]) == 3, (
        "all three credited kills rest on endpoints satisfiable without losing a cell")
    assert "not an assay this line has to commission" in a["what_would_restore_it"]
    assert we.PERMITTED_FOR_CLEARING and not (
        we.PERMITTED_FOR_CLEARING & set(we.FORBIDDEN_FOR_CLEARING))


def test_the_two_published_shares_are_built_the_same_way_and_the_decision_survives():
    """From the mast cell line. ASSERTS WHY THE VERDICT HOLDS, not the numbers: the test does not pin
    either share, it pins that they are computed by ONE function and that the ordering Wes decided on
    survives recomputation."""
    from canine_dsp.core import chosen_programme as cp

    r = cp.recomputed_survivable_share(n=800)
    assert r["the_decision_is_unchanged"], (
        "Wes chose confidence over margin; if recomputation ever reversed the ordering the choice "
        "would have to go back to him rather than be quietly carried")
    assert r["gap_recomputed"] > r["gap_as_stored"], (
        "the gap widens on recomputation, so the decision is more right than the record said")
    assert r["chosen_recomputed"] < r["chosen_stored"], (
        "both stored literals predate two corrections and are too kind; if this ever flips, the "
        "stored pair has been edited and the note in this module is wrong")
    assert "STORED RECORD GRADED AGAINST ITSELF" in r["what_was_wrong_with_the_pair"]
