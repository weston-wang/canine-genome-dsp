"""Where the backbone's own measured effect is attributed."""
from canine_dsp import hsa_backbone_attribution as B
from canine_dsp import hsa_horizon as H


def test_the_backbone_is_credited_explicitly_as_a_named_parameter():
    p = H.draw(200, 41)
    assert "block_ratio" in p
    assert 1.5 <= p["block_ratio"].min() and p["block_ratio"].max() <= 2.6
    assert B.audit()["backbone_credited_explicitly"] is True


def test_the_bar_and_the_credit_come_from_different_arms():
    w = B.WHY_THE_FAULT_CANNOT_ARISE_HERE
    assert "SURGERY-ALONE" in w["the_bar"]
    assert "COMPARATOR IS NOT THE SUBTRACTION BASE" in w["the_structural_reason"]


def test_reported_both_ways_and_it_is_the_smallest_of_the_three_axes():
    t = B.clearance_by_backbone_credit(n=2500)
    lo = t["credited least (block_ratio 1.5)"]
    hi = t["credited most (block_ratio 2.6)"]
    assert lo < t["as swept U(1.5, 2.6)"] < hi
    assert hi - lo < 0.12                       # against 0.22 for growth and 0.52 for attribution
    assert B.audit()["smaller_than_the_growth_stratum"] is True


def test_the_missing_comparator_arm_is_named_as_a_gap():
    g = B.THE_GAP_THAT_IS_REAL
    assert "no switch to run the comparator arm" in g["what"]
    assert "Named rather than built" in g["why_not_built_tonight"]
    assert "block" not in H.Schedule.__dataclass_fields__   # the flag genuinely does not exist
