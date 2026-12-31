"""One unknown entering from both ends, and two derivations of one quantity."""
from canine_dsp import hsa_one_unknown_both_ends as O


def test_the_residual_is_already_swept_jointly_and_the_coupling_is_measured():
    c = O.coupling(n=50_000)
    assert c["swept_in_one_draw"] is True
    assert -0.85 < c["corr_log_left_g"] < -0.70
    assert "forced by the algebra" in c["why"]


def test_breaking_the_coupling_is_immaterial_to_the_headline():
    b = O.BREAKING_THE_COUPLING
    assert b["joint, as built"] == b["coupling broken (g permuted against log_left)"]
    assert "cancel almost exactly" in b["verdict"]
    assert O.audit()["breaking_the_coupling_moves_the_figure_by"] == 0.0


def test_the_residual_and_growth_strata_are_counted_as_one_axis_not_two():
    t = O.THE_RESIDUAL_AND_THE_GROWTH_STRATUM_ARE_ONE_AXIS
    assert "DOUBLE-COUNT" in t["the_point"]
    assert O.audit()["axes_of_the_ten_year_result"] == 3


def test_the_residual_terciles_run_the_expected_way():
    vals = list(O.CLEARANCE_BY_RESIDUAL_TERCILE.values())
    assert vals[0] > vals[1] > vals[2]


def test_three_quantities_have_two_derivations_and_one_pair_disagrees():
    a = O.audit()
    assert a["quantities_with_two_derivations"] == 3
    assert "activator" in a["the_one_that_disagrees"]
    disagreeing = [q for q in O.TWO_DERIVATIONS_OF_ONE_QUANTITY
                   if q["do_they_overlap"].startswith("NO")]
    assert len(disagreeing) == 1
    assert "37%" in disagreeing[0]["do_they_overlap"]


def test_the_value_in_use_is_checked_against_the_overlap_for_each():
    for q in O.TWO_DERIVATIONS_OF_ONE_QUANTITY:
        assert q["checked"] is True
        assert q["where_the_value_in_use_sits"]
    brake = O.TWO_DERIVATIONS_OF_ONE_QUANTITY[0]
    assert "midpoint, not the top" in brake["where_the_value_in_use_sits"]


def test_the_three_axis_statement_is_on_the_face_of_the_stored_result():
    from canine_dsp import hsa_horizon as H
    f = H.STORED["recommended"]["the_ten_year_figure_is_a_function_of_four_assumptions"]
    # CORRECTED the same hour: written as three, and it is four. The arrest discount is a fourth
    # swept assumption worth 0.236, larger than the growth stratum, and it was missed because it is
    # swept in the DEFAULT draw rather than held at one end.
    assert f["independent_assumptions"] == 4
    assert f["correlation_measured_not_assumed"] is True
    assert any("corr -0.794" in k for k in f)
    lo, hi = f["the whole space"]
    assert lo < 0.2 and hi > 0.85
    # each end named with the assumption that produces it
    for k, v in f.items():
        if isinstance(v, tuple):
            assert v[0] < v[1], k
