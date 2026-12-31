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


def test_clearing_is_gated_on_the_endpoint_and_exactly_one_agent_passes_that_gate():
    """Structural form adopted from the soft tissue line: a cytostatic readout and a response share
    both enter at the HOLDING reading and never at clearing.

    WAS an assertion that NO agent passes, which was right while the proteasome inhibitor's figure
    was recorded as a viability IC50. Reading that study rather than its abstract showed it measures
    apoptosis directly, at 50-100 nM against an IC50 of 241/244 nM, with caspase cleavage and a
    pan-caspase rescue -- so the gate admits it and the two refusals that remain are the response
    share and the other viability figure. The gate is doing MORE work now, not less: it still refuses
    two of three."""
    a = we.clearing_is_admissible()
    assert a["clearing_admissible"] is True
    assert a["agents_whose_endpoint_permits_a_clearing_claim"] == ["proteasome inhibitor (marizomib)"]
    assert len(a["agents_refused_for_clearing"]) == 2, (
        "the other two kills still rest on endpoints satisfiable without losing a cell")
    assert "share of CELLS, not a depth" in a["the_caveats_that_travel_with_it"]
    assert "HUMAN GLIOBLASTOMA" in a["the_caveats_that_travel_with_it"], (
        "the species caveat must travel with the finding, not be dropped by it")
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


def test_the_entry_condition_is_after_debulking_and_its_harm_is_charged():
    """Wes, 2026-12-31: "yes this whole thing is meant to be after debulking". An entry condition is
    the easiest thing in a model to get for free, so both halves are checked rather than asserted."""
    from canine_dsp.core import net_survival as ns

    a = we.AFTER_DEBULKING_IS_THE_ENTRY_CONDITION
    assert "6 of 24" in a["the_clearing_count_already_assumes_it"]
    # the operation that delivers the entry condition is inside the mortality ledger
    names = [e.name for e in ns.PROGRAMME_OF_RECORD]
    assert any(n.startswith("craniotomy") for n in names)
    craniotomy = next(e for e in ns.PROGRAMME_OF_RECORD if e.name.startswith("craniotomy"))
    assert craniotomy.deaths / craniotomy.cohort > 0.1, (
        "if this stops being the largest term the claim in the record must be rechecked")
    assert "LARGEST SINGLE MORTALITY TERM" in a["the_harm_of_getting_there_IS_charged"]
    # and the one rate whose cohort state differs is the one already refused for clearing
    assert "BULK" in a["what_state_each_credited_rate_WAS_measured_in"]
    assert we.ENDPOINT_OF_EACH_CREDITED_KILL["lomustine at a reduced dose"] in we.FORBIDDEN_FOR_CLEARING
