"""Where the comparator arm's own effect went, and that the answer is reported rather than chosen."""

import pytest

from canine_dsp import blood_attribution as A
from canine_dsp.blood_growth import reported_bar
from canine_dsp.core.blood_regimen import Compartment, Stratum


def test_the_two_attributions_differ_by_exactly_the_backbone_s_own_credited_kill():
    one, two = A.both_readings()
    assert one.margin_per_day > two.margin_per_day, "reading one must be the flattering one"
    assert (one.margin_per_day - two.margin_per_day) == pytest.approx(one.backbone_kill_per_day)
    assert two.true_growth_per_day == pytest.approx(
        one.true_growth_per_day + one.backbone_kill_per_day)


def test_the_split_is_declared_unidentifiable_rather_than_chosen():
    out = A.the_margin_is_not_invariant()
    assert out["identifiable from the record"] is False
    assert out["which reading flatters"] == "one"
    assert "two unknowns" in out["why not"]


def test_the_conclusion_survives_the_whole_sweep():
    """The split is not identifiable, so what has to hold is that the conclusion does not depend
    on it. It does not: the backbone falls short of eradication at every share, and the shortfall
    only grows. The unidentifiability forbids claiming a NEAR MISS, which under the flattering
    reading it would look like."""
    rows = A.sweep(steps=11)
    for share, growth, net, needed in rows:
        assert net < needed, (share, growth, net, needed)
    # harder as the share rises, monotonically
    nets = [net for _s, _g, net, _n in rows]
    assert nets == sorted(nets, reverse=True)


def test_the_bar_is_the_comparator_arms_own_net_rate():
    """Said plainly in code, because the whole fault is that this can be forgotten: the growth bar
    IS the rate at which the disease came back in dogs on the four-drug protocol. It is not an
    untreated growth rate and must not be described as one."""
    one, _two = A.both_readings()
    assert one.observed_net_per_day == pytest.approx(reported_bar(Stratum.B_ALL))
    assert one.true_growth_per_day == pytest.approx(one.observed_net_per_day)
