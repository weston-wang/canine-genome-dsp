"""Where the comparator arm's own effect went, and that the answer is reported rather than chosen."""

import math
import pytest

from canine_dsp import blood_attribution as A
from canine_dsp import blood_routes as R
from canine_dsp import blood_schedule as S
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


def test_this_lines_kill_is_already_normalised_by_growth_so_arrest_and_kill_share_one_scale():
    """PROVED, NOT ASSERTED, because a sibling line's fix would be wrong if imported here.

    Where a kill is carried as a MULTIPLE OF THE GROWTH RATE, kappa = k/g, the equation of motion
    is d(ln N)/dt = g(1 - sum kappa). An arrest of fraction `a` multiplies g and a kill of rate k
    subtracts from it, but both reach the margin through the same dimensionless kappa, so the two
    mechanisms are indistinguishable AT THE LEVEL OF THE MARGIN. That is exactly why reclassifying
    this line's cytostatic agent moved no number, and it is a property of the construction rather
    than a coincidence. What survives the equivalence is the CEILING: an arrest cannot exceed 1.0,
    so no stack of arresting agents can take a margin past the growth rate, however many are added.
    """
    from canine_dsp.blood_ledger import LEDGER as L
    from canine_dsp.blood_growth import reported_bar
    from canine_dsp import blood_schedule as S
    from canine_dsp import blood_routes as R
    g = reported_bar(Stratum.B_ALL)
    a = S.arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC)
    # every potency on the line is dimensionless: the delivered logs scale exactly with the bar
    assert math.isclose(a.delivered / g, sum(m * days for _k, m, days, _l in a.per_agent))
    # so a kill of multiple m and an arrest of fraction m act on the margin through one scale
    multiples = [m for _k, m, _d, _l in a.per_agent]
    assert multiples and all(m >= 0.0 for m in multiples)
    # AND THE CEILING BINDS: an arrest fraction is a share, so it can never exceed one
    e = L.entry("arrest_share_of_growth_kinase_inhibitor")
    assert e.hi <= 1.0, "an arrest cannot remove more than all of the growth rate"


def test_the_survival_derived_potency_sits_below_the_ceiling_a_survival_ratio_imposes():
    """A kappa whose evidence is a LENGTHENED SURVIVAL TIME is capped at 1.0 however much drug is
    given, because kappa = 1 - T0/T and T0/T is positive. This line has exactly one survival-derived
    quantity -- the second, independent derivation of the backbone's credited kill, from treated
    median 55 days against untreated 7.5 -- and it must sit below that cap or the derivation is
    self-contradictory."""
    out = A.the_second_independent_derivation()
    kappa = out["implied share of growth the backbone cancelled"]
    assert 0.0 < kappa < 1.0, "a survival-ratio kappa is bounded by one by construction"
    # and it is the HARSHER of the two derivations, which is the one a verdict must read
    assert kappa > out["response-derived share"]


def test_no_agent_carries_an_absolute_rate_so_a_rescaled_bar_cannot_make_a_kill_negative():
    """A sibling line spent each implied kill at its own site's bar and got NEGATIVE kills, which
    exposed a bar that had been SCALED for that site rather than derived from its cohort. This line
    applies one bar to all four strata from one derivation, so the fault is the one to check for --
    and it cannot arise, for a structural reason that is worth pinning rather than remembering:
    every potency here is a dimensionless MULTIPLE of the bar, so it rescales with whatever bar it
    is spent at and a positive multiple stays positive in every stratum. The test fails the moment
    an agent carries an absolute per-day rate, which is when the immunity would end."""
    from canine_dsp.blood_catalogue import CATALOGUE
    from canine_dsp.core.blood_regimen import Effect
    from canine_dsp.blood_ledger import LEDGER as L
    multiples = {"kill_multiple_of_the_bar", "kill_multiple_below_the_bar",
                 "bcl2_blockade_multiple_t_lineage"}
    for a in CATALOGUE:
        if a.effect is not Effect.RATE:
            continue
        for key in a.potency.values():
            assert key in multiples, f"{a.key} carries {key!r}, which is not a bar multiple"
            assert "multiple" in L.entry(key).unit
    # and spending the same multiples at every stratum's own bar never produces a negative kill
    for stratum in Stratum:
        a = S.arithmetic(R.BACKBONE, stratum, Compartment.SYSTEMIC)
        assert all(logs >= 0.0 for _k, _m, _d, logs in a.per_agent)


def test_the_register_says_which_rates_a_ceiling_flatters():
    """A percentile inside a survival-time-derived band is not evidence about the agent: the
    estimator is capped at the whole growth rate, so any effective treatment lands near the top."""
    out = A.which_rates_are_capped_by_construction()
    capped = out["capped by construction"][
        "the survival-ratio derivation of the backbone's credited kill"]
    assert capped["value as a share of growth"] < capped["ceiling"]
    assert "carries no confidence" in capped["what that costs the reading"]
    assert out["not capped"]["the response-derived credited kill"]["and it is the LOWER of the two"]
