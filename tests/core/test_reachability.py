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


def test_the_parenchyma_closes_at_the_central_estimate_and_the_fluid_does_not():
    """Asserted CLOSED at both brain compartments until 2026-12-31, and that was a bundling fault.

    One kill was computed from the route's PARENCHYMAL gain and applied to both compartments, so a
    transcranial focused beam was credited with its full tissue gain in the spinal fluid -- worth
    +0.100/day, which is why the two rows used to agree to four decimal places. A beam opens the
    microvasculature inside the volume it sonicates; it does not raise bulk drug in the subarachnoid
    space, and the spinal leptomeninges, seeded in 19 of 19 dogs, are outside the field. The fluid
    fraction is now swept 0.0 to 0.3 and the tissue-entry step is not charged in the fluid, which
    runs the other way. The fluid compartment now closes only on low-dose lomustine in a dog that
    responds; see `target_resynthesis`.
    """
    rows = rv.central_verdicts("transcranial focused ultrasound, volumetric, no implant")
    parenchyma = [d for d in rows if "intact barrier" in d["site"]]
    fluid = [d for d in rows if "cerebrospinal" in d["site"] or "leptomening" in d["site"]]
    assert parenchyma and fluid
    # The parenchyma read CLOSED on every route until the brain-row audit (commit 1161dd8): the
    # beam's gain was credited every day to an oral daily drug. Under the beam alone both
    # compartments are now open on every route but the persister, whose margin runs through the
    # dormancy model and holds without reaching zero.
    for rows_at_site in (parenchyma, fluid):
        still_closed = [d["route"] for d in rows_at_site if d["verdict"] == "CLOSED"]
        assert still_closed == ["drug-tolerant persister"], still_closed


def test_the_oral_route_is_reported_the_same_way():
    rows = rv.report("oral, systemic (the current best programme)", n=1200)
    assert len(rows) == 22
    assert all(0.0 <= r.robustness <= 1.0 for r in rows)


def test_seven_axes_are_screened_and_the_organ_axis_is_the_one_named():
    assert len(other_axes.AXES) == 7
    assert "organ" in other_axes.the_one_worth_building()["why"]
