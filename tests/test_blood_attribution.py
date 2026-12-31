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


def test_the_second_derivation_is_independent_of_the_model_and_is_harsher():
    """Two canine derivations of how much of the growth the four-drug protocol was cancelling: one
    from the response rates the potency was pinned by, one from the ratio of treated to untreated
    survival in the same cohort, which uses no part of the model. They DISAGREE, and the
    survival-ratio one is harsher. A disagreement between two independent derivations is worth
    stating as one."""
    d = A.the_second_independent_derivation()
    assert d["do the two derivations overlap"] is False
    assert (d["implied share of growth the backbone cancelled"]
            > d["response-derived share"])
    assert d["ratio, i.e. untreated growth over treated net growth"] == pytest.approx(55 / 7.5)


def test_the_clearance_count_is_reported_across_the_band_not_at_its_top():
    """Another line reported three clearances at the top of its attribution band and none at the
    low end. Here the count is zero everywhere, which is the robust form of the answer."""
    out = A.clearance_across_the_band()
    assert out, "the band must be reported"
    assert all(row["programmes clearing"] == 0 for row in out.values())
