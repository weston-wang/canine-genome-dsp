"""The deeper resection: scored, and found not scoreable as a closure."""

from canine_dsp.core import the_deeper_resection as dr


def test_the_residual_is_swept_not_measured_so_the_gap_closes_only_in_arithmetic():
    r = dr.how_the_residual_was_derived()
    assert not r["it_is_measured_in_a_dog"]
    assert r["swept_range_logs"] == 2.0
    assert r["the_gap_as_a_share_of_the_parameter_s_own_range"] == "11%"
    assert "NOT SCOREABLE AS A CLOSURE" in r["verdict"]
    assert "forbids closing on a derived residual" in r["verdict"]


def test_the_count_is_reported_across_the_range_and_not_at_one_point():
    r = dr.the_count_across_the_swept_residual()
    strict = [v["rows_closed_on_cells_lost_evidence"] for v in r["rows"].values()]
    assert strict == [2, 0, 0, 0, 0], (
        "zero everywhere but the sweep's most favourable end, where it is two of twenty-four")
    perm = [v["rows_closed_including_the_response_rate"] for v in r["rows"].values()]
    assert perm == [9, 7, 6, 5, 4], "the permissive count moves across the range too"


def test_the_requirement_is_stated_for_quoting():
    assert "0.002/day" in dr.THE_REQUIREMENT
    assert "EVIDENCE CLASS, NOT THE SIZE" in dr.THE_REQUIREMENT
