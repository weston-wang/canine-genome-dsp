from canine_dsp import hsa_closed_means_zero as Z


def test_no_cell_is_closed_unconditionally_under_the_new_definition():
    r = Z.recount_against_extinction(n=3_000)
    assert r["cells_closed_in_EVERY_dog"] == 0
    assert r["what_the_graded_ones_become"][
        "closed_under_the_new_definition_in_this_share_of_dogs"] < 1.0


def test_the_two_counts_add_up_to_the_old_closed_count():
    """A count is a claim: re-derive it rather than carry it."""
    r = Z.recount_against_extinction(n=3_000)
    assert (r["cells_graded_against_extinction"]
            + r["cells_OPEN_not_deep_enough"]) == r["the_old_count"]["CLOSED"]


def test_the_open_cells_are_the_ones_resting_on_the_alkylators():
    r = Z.recount_against_extinction(n=3_000)
    routes = {row[0] for row in r["detail"]["OPEN_not_deep_enough"]}
    assert routes == {"12b", "4", "8", "14"}
    for route, site, alk in r["detail"]["OPEN_not_deep_enough"]:
        assert set(alk) <= Z.BELOW_GROWTH_ACROSS_THE_WHOLE_PRIOR and alk
        if route != "12b":
            assert site == Z.CNS


def test_a_dropped_agent_is_never_counted_as_a_closer():
    assert {"losartan", "MEK_plus_TORC1_2"} <= Z.DROPPED_FROM_THE_PROGRAMME
    assert not (Z.DROPPED_FROM_THE_PROGRAMME & Z.AGENTS_WHOSE_KILL_IS_IN_THE_EXTINCTION_MODEL)


def test_the_bone_row_is_a_mitigation_and_not_a_closure():
    b = Z.NOT_REACHABLE_VERSUS_NOT_DEEP_ENOUGH["applied_to_the_bone_cell_read_first_as_asked"]
    assert "NOT A CLOSURE AT ALL" in b["under_the_new_definition"]
    assert "A fracture prevented is not" in b["under_the_new_definition"]


def test_the_old_matrix_declared_the_gate_it_did_not_apply():
    r = Z.recount_against_extinction(n=3_000)
    declared = " ".join(r["the_old_count"]["the_gates_it_declared_it_did_not_apply"])
    assert "clear-and-stop" in declared
