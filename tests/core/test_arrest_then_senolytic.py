"""Stop the cells, then kill the stopped ones: scored as a crossover, credited with nothing."""

from canine_dsp.core import arrest_then_senolytic as a
from canine_dsp.core import the_evidence_register as er


def test_it_can_raise_the_share_to_one_and_no_further():
    assert a.share_after(0.58, 1.0) == 1.0 and a.share_after(0.58, 5.0) == 1.0
    assert a.share_after(0.58, 0.0) == 0.58


def test_it_closes_brain_tissue_at_its_ceiling_and_nothing_else():
    c = a.what_it_closes_at_the_ceiling()
    closed = [k for k, v in c.items() if v["closed_by_this_axis"]]
    assert closed == ["Brain tissue around the removed mass"]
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
    assert r[0] < r[2]                         # concurrent-only is the hardest reading
    assert 0.0 < b["conversion_needed_at_the_low_share"] < 1.0
    assert "brain" in b["dominant_unknown"]


def test_nothing_is_credited_and_the_forward_list_carries_it():
    assert any("BCL-xL" in k for k in er.FORWARD)
    assert all("BCL" not in s.agent and "navitoclax" not in s.agent for s in er.IN_HAND)
