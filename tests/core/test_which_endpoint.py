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
