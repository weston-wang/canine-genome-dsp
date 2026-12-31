"""Tests for the growth bar. The bar gates every margin on this line, so these guard the derivation
itself rather than its output value."""
from __future__ import annotations

import numpy as np
import pytest

from canine_dsp import oral_evidence as ev
from canine_dsp import oral_growth as gr


def test_the_bar_is_computed_and_not_stored():
    """A stored bar graded against itself is this project's recurring failure. Changing an input must
    change the bar."""
    before = gr.bar()["median_per_day"]
    held = gr.RESIDUAL_CELLS.dist
    try:
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", ev.loguniform(1.0, 1e3))
        after = gr.bar()["median_per_day"]
    finally:
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", held)
    assert after > before, "shrinking the residual must raise the derived growth rate"
    assert gr.bar()["median_per_day"] == pytest.approx(before), "the input was not restored"


def test_a_cohort_whose_residual_was_measurable_cannot_carry_the_bar():
    bad = gr.Anchor("t_partial", "dogs with a partial response", 33, 210.0,
                    (gr.Stage.III,), False, ("32187017",))
    with pytest.raises(gr.GrowthError):
        gr.growth_draws(bad, np.random.default_rng(1), 16)


def test_every_anchor_names_a_cohort_a_denominator_and_a_source():
    assert len(gr.ANCHORS) >= 4
    for a in gr.ANCHORS:
        assert a.n > 0 and a.days > 0, a.key
        assert a.cohort.strip() and a.sources, a.key
        assert a.residual_is_microscopic, a.key
        assert a.stages, a.key


def test_excluded_cohorts_are_recorded_with_their_reason():
    """An exclusion must be a stated judgement, not a silent omission."""
    assert len(gr.EXCLUDED) >= 3
    for what, why in gr.EXCLUDED:
        assert what.strip() and len(why) > 60, what


def test_the_bar_passes_its_own_proliferation_ceiling():
    b = gr.bar()
    assert b["ceiling_check"].startswith("passes"), b["ceiling_check"]
    assert b["interval_5_95"][1] < b["ceiling_at_measured_labelling_index"]
    assert b["share_above_the_in_vitro_bound"] == 0.0


def test_the_ceiling_check_would_fail_on_an_impossible_bar():
    """The guard is only worth having if it fires."""
    held = gr.RESIDUAL_CELLS.dist
    try:
        # one surviving cell always, which maximises the ln ratio and so the derived rate
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", ev.point(1.0))
        held_days = gr.ANCHORS[0].days
        object.__setattr__(gr.ANCHORS[0], "days", 5.0)
        b = gr.bar()
        assert b["ceiling_check"].startswith("FAILS"), b
    finally:
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", held)
        object.__setattr__(gr.ANCHORS[0], "days", held_days)
    assert gr.bar()["ceiling_check"].startswith("passes")


def test_the_dominant_unknown_is_named_and_is_the_residual():
    d = gr.dominant_unknown()
    assert d["dominant"] == "residual_cells_after_clearance"
    assert d["variance_share_removed_by_freezing"][d["dominant"]] > 0


def test_the_stage_ratio_orders_the_stages_the_way_the_cohort_measured_them():
    r = gr.stage_ratio()["growth_ratio_against_stage_I"]
    assert r["I"] == 1.0
    assert r["II"] > r["I"] and r["III"] > r["II"] and r["IV"] >= r["III"]


def test_per_stage_bars_follow_the_measured_ordering_rather_than_anchor_availability():
    """Subsetting the anchors by stage gave stage III a LOWER bar than stage I, which contradicts
    every clinical measurement in this disease. The scaled derivation must not do that."""
    bars = {s.name: gr.bar_for_stage(s)["median_per_day"] for s in gr.Stage}
    assert bars["I"] < bars["II"] < bars["III"], bars
    assert bars["IV"] >= bars["III"], bars


def test_a_per_stage_bar_is_truncated_at_the_ceiling_and_says_how_much_was_cut():
    for s in gr.Stage:
        b = gr.bar_for_stage(s)
        assert b["interval_5_95"][1] <= b["ceiling_per_day"] + 1e-12, s
        assert 0.0 <= b["share_truncated_at_the_ceiling"] <= 1.0
        if b["share_truncated_at_the_ceiling"] > 0.05:
            assert "conservative" in b["why_the_ceiling_is_conservative_here"] or \
                   "HIGHER" in b["why_the_ceiling_is_conservative_here"]


def test_the_bar_is_a_plausible_doubling_time_for_this_tumour():
    """A sanity band, not a target: a tumour that kills a dog in months cannot be doubling yearly, and
    cannot be doubling hourly either."""
    d = gr.bar()["doubling_time_days_at_median"]
    assert 3.0 < d < 60.0, d


def test_pooling_refuses_a_stage_no_anchor_covers():
    with pytest.raises(gr.GrowthError):
        gr.pooled_growth_draws(np.random.default_rng(0), 16, stage="not a stage")
