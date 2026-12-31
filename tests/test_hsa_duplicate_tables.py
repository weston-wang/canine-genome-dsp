"""Two tables holding the same quantity under different names."""
from canine_dsp import hsa_duplicate_tables as D


def test_ten_shared_rows_and_not_one_matches_by_name():
    a = D.audit()
    assert a["shared_rows"] == 10
    assert a["rows_whose_names_match_themselves"] == 0


def test_seven_agree_once_matched_by_hand_and_three_do_not():
    a = D.audit()
    assert a["rows_with_the_same_numbers"] == 7


def test_one_row_disagrees_in_units_as_well_as_value():
    assert D.audit()["rows_disagreeing_in_units"] == ["inflammation"]
    d = D.disagreement_sizes(n=20_000)
    act = d["macrophage activator, inflammation"]
    assert act["ratio"] > 3.5
    assert "FLATTERING" in act["note"]


def test_the_two_largest_disagreements_run_in_opposite_directions():
    d = D.disagreement_sizes(n=20_000)
    act = d["macrophage activator, inflammation"]
    dox = d["doxorubicin, marrow"]
    assert act["live"] > act["audit_table"]        # live is the conservative one here
    assert dox["live"] < dox["audit_table"]        # and the generous one there
    assert dox["ratio"] > 4.0


def test_the_audit_table_still_describes_a_retired_programme():
    t = D.THE_AUDIT_TABLE_DESCRIBES_A_SUPERSEDED_PROGRAMME
    assert any("kinase pair" in r for r in t["only_in_the_audit_table"])
    assert "REPLACED" in t["why_that_matters"]
    assert any("vaccine" in r for r in t["only_in_the_live_table"])


def test_the_one_partial_sweep_without_a_reason_is_the_retired_flat_method():
    s = D.THE_SWEEP_OVER_PART_OF_A_RANGE
    assert "RETIRED" in s["the_one_instance"]
    assert "240-schedule search" in s["its_reach"]
    assert "NOT instances" in " ".join(s.keys()).replace("_", " ")
    assert D.audit()["partial_sweeps_without_a_stated_reason"] == 1


def test_the_clearance_contrast_names_what_it_turns_on():
    c = D.THE_CLEARANCE_CONTRAST
    assert "NON-RATE EFFECT" in c["what_the_difference_actually_turns_on"]
    assert "has an operation" in c["what_the_difference_actually_turns_on"]
