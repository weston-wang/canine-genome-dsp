from canine_dsp import hsa_closed_means_zero as Z


def test_no_cell_is_closed_unconditionally_under_the_new_definition():
    r = Z.recount_against_extinction(n=3_000)
    assert r["cells_closed_in_EVERY_dog"] == 0
    assert r["what_the_gradeable_ones_become"][
        "closed_under_the_new_definition_in_this_share_of_dogs"] < 1.0


def test_the_two_counts_add_up_to_the_old_closed_count():
    """A count is a claim: re-derive it rather than carry it."""
    r = Z.recount_against_extinction(n=3_000)
    assert (r["cells_that_CAN_be_graded_against_extinction"]
            + r["cells_that_CANNOT_be_graded_at_all"]) == r["the_old_count"]["CLOSED"]


def test_the_ungradeable_cells_name_the_closers_with_no_depth():
    r = Z.recount_against_extinction(n=3_000)
    named = {a for row in r["detail"]["ungradeable"]
             for a in row["closers_with_no_depth_anywhere"]}
    assert {"lomustine", "temozolomide", "losartan"} <= named


def test_the_bone_row_is_a_mitigation_and_not_a_closure():
    b = Z.NOT_REACHABLE_VERSUS_NOT_DEEP_ENOUGH["applied_to_the_bone_cell_read_first_as_asked"]
    assert "NOT A CLOSURE AT ALL" in b["under_the_new_definition"]
    assert "A fracture prevented is not" in b["under_the_new_definition"]


def test_the_old_matrix_declared_the_gate_it_did_not_apply():
    r = Z.recount_against_extinction(n=3_000)
    declared = " ".join(r["the_old_count"]["the_gates_it_declared_it_did_not_apply"])
    assert "clear-and-stop" in declared
