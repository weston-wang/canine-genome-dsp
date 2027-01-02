"""Which agent's evidence is settled and by which commit, and the forward path kept from emptying."""

from canine_dsp.core import the_evidence_register as er


def test_every_in_hand_rate_names_the_commit_that_settled_it():
    """So the question is not re-asked. Wes has now asked it more than once."""
    for s in er.IN_HAND:
        assert len(s.settled_by) >= 7 and s.pointer.startswith(("PMID", "DOI"))
        assert s.kind in {"CONCENTRATION_AGAINST_POTENCY", "RESPONSE_DERIVED", "TIME_DERIVED",
                          "ASSERTED"}
    assert er.register()["agents_qualifying_for_closure"] == 2, (
        "exactly one in-hand agent has an endpoint that witnesses cells lost; if this changes the "
        "closure count changes with it and must be recomputed rather than inherited")


def test_the_forward_list_may_not_empty():
    """A buildable agent that does not exist yet has no measurement of cells lost BY CONSTRUCTION, so a
    strict readout rule plus 'no assumed rate enters the catalogue' could delete the whole forward
    track silently. Wes's standing rule is that an open corner is not an acceptable stopping point."""
    assert len(er.FORWARD) >= 7, "the forward path has been emptied"
    for name, row in er.FORWARD.items():
        assert row["why_it_can_be_built"] and row["what_it_would_close"]
        # RE-POINTED 2027-01-02. This required the word DERIVED or swept, and REJECTED A STRICTER ENTRY:
        # the paired arginine/autophagy route enters NO RATE AT ALL, because its readouts are a day-3
        # death fraction and a 24-day tumour volume in a flank xenograft, none of which is logs per day in
        # parenchyma. An entry with no rate is MORE conservative than one with a swept rate, and a guard
        # that fails it is pinned to a shape rather than to its reason. The reason is that a forward entry
        # must never be credited as measured; all three forms below satisfy it.
        assert ("DERIVED" in row["rate"] or "swept" in row["rate"]
                or "NO RATE IS ENTERED" in row["rate"]), (
            f"{name} must be derived and swept, or enter no rate at all, and never be credited as "
            "measured")
        if "NO RATE IS ENTERED" in row["rate"]:
            assert "not" in row["rate"].lower() or "NOT" in row["rate"], (
                f"{name} enters no rate, so it must say what the available readouts are NOT, or a later "
                "reader supplies one")
        assert row["kept_by"].endswith(".py")


def test_a_candidate_leaves_the_list_only_with_its_reason():
    assert len(er.DROPPED_WITH_REASONS) >= 4
    for name, why in er.DROPPED_WITH_REASONS.items():
        assert len(why) > 40, f"{name} was dropped without a recorded reason"
    assert not set(er.FORWARD) & set(er.DROPPED_WITH_REASONS), (
        "a candidate cannot be both live and dropped")


def test_the_two_tracks_do_not_merge():
    r = er.register()
    assert "barred from the in-hand catalogue" in r["the_two_tracks_do_not_merge"]
    assert "settled as asserted, not left unexamined" in r["why_this_is_not_a_pending_question"]


def test_every_candidate_the_history_named_is_live_or_dropped_with_a_reason():
    """The forward path was partly dropped: the register first written here carried three candidates
    while the history named a dozen. Every construct in the buildable screen and every to-build agent
    in the availability tiers must now be found on one list or the other."""
    from canine_dsp import availability_tiers as at
    from canine_dsp.core import buildable

    carried = " ".join(list(er.FORWARD) + list(er.DROPPED_WITH_REASONS)).lower()
    for needle in ("cd204", "cd18", "engager", "conjugate", "radionuclide", "rgn3067", "prmt5",
                   "paxalisib", "arginine", "csf1r", "mtorc1", "ponatinib"):
        assert needle in carried, f"{needle} fell out of the forward record"
    assert len(buildable.SCREEN) == 6 and len(at.to_build()) == 3, (
        "a construct or to-build agent was added or removed; carry it on one list or the other")


def test_the_forward_construct_is_solved_per_row_and_moves_no_in_hand_count():
    w = er.what_the_cell_therapy_would_have_to_supply()
    assert w["rows_examined"] == 12 and w["moves_the_in_hand_count"] is False
    for row in w["rows"].values():
        assert 0.0 <= row["share_of_the_grid_at_or_above"] <= 1.0
        assert row["potency_needed_per_day"] >= row["shortfall_per_day"]
    assert "antigen" in w["what_it_does_not_close"]
    assert "not reported as survivable" in w["what_is_not_yet_charged"]


def test_the_engager_is_rescored_outside_the_skull_and_is_weaker_than_the_cell():
    cell = er.what_the_cell_therapy_would_have_to_supply()
    engager = er.the_engager_outside_the_skull()
    assert engager["modality"] == "antibody" and engager["moves_the_in_hand_count"] is False
    assert engager["hardest_row_needs_per_day"] > cell["hardest_row_needs_per_day"]
    assert engager["rows_out_of_reach_of_the_whole_grid"] >= cell["rows_out_of_reach_of_the_whole_grid"]


def test_no_agent_qualifies_for_closure_on_an_abstract():
    """Mebendazole sat as 'not shown' for one commit because its paper had been read as an abstract.
    An agent that qualifies must have a source read in full; one that does not may rest on less."""
    for s in er.IN_HAND:
        depths = {d for d, _ in er.READ_DEPTH[s.agent].values()}
        if s.qualifies_for_closure:
            assert er.FULL_TEXT in depths, s.agent
            assert s.pointer in er.READ_DEPTH[s.agent]


def test_the_recovery_half_life_is_recorded_as_a_class_transfer():
    depth, note = er.READ_DEPTH["proteasome inhibitor (marizomib)"]["PMID 38619391"]
    assert depth == er.FULL_TEXT and "CLASS TRANSFER" in note and "carfilzomib" in note
