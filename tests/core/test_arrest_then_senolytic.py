"""Stop the cells, then kill the stopped ones: scored as a crossover, credited with nothing."""

from canine_dsp.core import arrest_then_senolytic as a
from canine_dsp.core import the_evidence_register as er


def test_it_can_raise_the_share_to_one_and_no_further():
    assert a.share_after(0.58, 1.0) == 1.0 and a.share_after(0.58, 5.0) == 1.0
    assert a.share_after(0.58, 0.0) == 0.58


def test_it_closes_nothing_at_its_ceiling_because_its_ceiling_is_a_share_of_one():
    """It read "closes brain tissue and nothing else" until the brain-row audit (commit 1161dd8).
    Brain tissue reached zero then only because a delivery gain was credited every day of the course.
    The reason is asserted, not the count: this axis caps at a cells-lost share of 1.0, and no place
    reaches zero at a share of 1.0."""
    from canine_dsp.core import escape_by_escape as ebe

    c = a.what_it_closes_at_the_ceiling()
    closed = [k for k, v in c.items() if v["closed_by_this_axis"]]
    at_a_share_of_one = [p["place"] for p in ebe.by_place() if p["rows"][0]["zero"]]
    assert closed == at_a_share_of_one == []
    assert not c["Bone marrow"]["moved_by_this_axis"]
    for place in ("Bone", "The blood-rich layer of the eye"):
        assert "short" in c[place]["with_it_at_its_ceiling"]


def test_the_harm_is_priced_and_leaves_room_for_part_of_the_dose_only():
    d = a.dose_intensity_the_budget_allows(n=4_000)
    lo, mid, hi = d["intensity_allowed_5th_50th_95th"]
    assert 0.0 < lo < mid < hi < 1.0          # never the full continuous dose


def test_the_verdict_is_reported_across_what_a_slipped_cell_is():
    b = a.brain_tissue(n=4_000)
    r = [v["robustness_closes_in"] for v in b["by_what_a_slipped_cell_is"].values()]
    assert len(r) == 3 and r[0] <= r[2]        # concurrent-only is never the easier reading
    # Since the brain-row audit the row is short at this axis's ceiling, so the conversion needed
    # exceeds every stopped cell and no reading of a slipped cell rescues it.
    assert not b["closes_at_this_axis_ceiling"]
    assert b["at_the_ceiling_per_day"] < b["needed_per_day"]
    assert b["conversion_needed_at_the_low_share"] > 1.0 and r == [0.0, 0.0, 0.0]
    assert "not the second drug's brain exposure" in b["dominant_unknown"]


def test_nothing_is_credited_and_the_forward_list_carries_it():
    assert any("BCL-xL" in k for k in er.FORWARD)
    assert all("BCL" not in s.agent and "navitoclax" not in s.agent for s in er.IN_HAND)
