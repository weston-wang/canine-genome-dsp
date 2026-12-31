"""Whether the resistant corner is a state a real tumour can occupy."""

from canine_dsp.core import other_axes, reachability as rb, route_verdict as rv


def test_every_measured_panel_is_tighter_than_the_assumed_spread():
    d = rb.measured_lineage_sd()
    assert d["measured_range_log10"][1] < d["assumed_lineage_sd_log10"]
    assert len(d["panels"]) == 4


def test_the_two_excluded_mechanisms_are_excluded_by_measurement_in_these_cells():
    d = rb.reachable_fold_ceiling()
    assert len(d["mechanisms_excluded_by_measurement"]) == 2
    assert any("efflux" in m for m in d["mechanisms_excluded_by_measurement"])


def test_pruning_the_prior_improves_the_verdict_but_does_not_close_everything():
    d = rb.regate_with_the_pruned_prior(n=2500)
    assert d["with_route"]["pruned_midpoint"] > d["with_route"]["assumed"]
    assert d["with_route"]["edge_pruned"] < 1.0


def test_the_verdict_is_reported_as_discrete_routes_per_site():
    h = rv.headline(n=1500)
    for site, d in h["per_site"].items():
        assert d["closed"] + d["open"] == 11, site
    assert "not a probability" in h["how_to_read_the_robustness"]


def test_every_route_closes_at_the_central_estimate():
    for d in rv.central_verdicts("transcranial focused ultrasound, volumetric, no implant"):
        assert d["verdict"] == "CLOSED", d["route"]


def test_the_oral_route_is_reported_the_same_way():
    rows = rv.report("oral, systemic (the current best programme)", n=1200)
    assert len(rows) == 22
    assert all(0.0 <= r.robustness <= 1.0 for r in rows)


def test_seven_axes_are_screened_and_the_organ_axis_is_the_one_named():
    assert len(other_axes.AXES) == 7
    assert "organ" in other_axes.the_one_worth_building()["why"]
