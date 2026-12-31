"""Tests for the corner-realisability check and the route-based verdict."""

from canine_dsp import hsa_routes as r


def test_the_corner_is_decided_by_the_hazard_ratio_not_by_tumour_biology():
    text = r.CORNER_IS_ONE_NUMBER["finding"]
    assert "0.002" in text          # growth rate is uncorrelated with being in the corner
    assert "hazard ratio" in text


def test_the_prior_reproduces_the_trials_own_p_value():
    # log HR ~ N(-0.80, 0.37) implies z = 2.16, two-sided p = 0.031; the trial
    # reported 0.029 and 0.037, so the prior is the trial's sampling distribution.
    from math import erfc, sqrt
    z = 0.80 / 0.37
    p = erfc(z / sqrt(2.0))
    assert 0.025 < p < 0.040
    assert "0.031" in r.TRIAL_ANCHOR["internal_check"]


def test_only_about_a_sixth_of_the_corner_is_excluded_by_the_trial():
    o = r.occupiability()
    assert 0.15 < o["share_of_corner_above_the_trials_own_95pc_upper_bound_0.928"] < 0.20
    assert o["corner_after_pruning_to_the_trial_ci"] < o["corner_as_drawn"]
    assert o["verdict"].startswith("MOSTLY OCCUPIABLE")


def test_the_truncation_artefact_is_named_rather_than_used():
    o = r.occupiability()
    assert o["share_of_corner_pinned_at_hazard_ratio_exactly_1"] > 0.10
    assert "artefact" in o["why_that_is_an_artefact"] or "convenience" in o["why_that_is_an_artefact"]


def test_every_axis_is_either_a_hit_or_excluded_for_a_stated_reason():
    assert len(r.AXES) >= 7
    for axis in r.AXES:
        assert axis["status"]
        assert any(k in axis for k in ("why", "why_excluded", "why_not_scored", "finding"))
    # Rule 13: a class may not be excluded merely because canine data are absent.
    synth = next(a for a in r.AXES if "SYNTHETIC LETHALITY" in a["axis"])
    assert "PREVALENCE" in synth["why_excluded"]


def test_the_sequencing_finding_is_carried_as_a_condition_not_as_an_effect_size():
    timing = next(a for a in r.AXES if "TIMING" in a["axis"])
    assert "9815961" in timing["finding"]
    assert "INDIRECT" in timing["limits"]
    names = [c[0] for c in r.CONDITIONS]
    assert any("same trial arm" in n for n in names)


def test_delaying_the_activator_was_run_and_costs_clearing():
    t = r.SEQUENCE_TEST
    conc = t["clearing_concurrent_as_recorded"]
    late = t["clearing_if_delayed_to_follow_the_block"]
    assert late["overall"] < conc["overall"]
    assert late["inside_the_corner"] < conc["inside_the_corner"]
    # the toxicity gate cannot distinguish them: the whole-course load counts days, not timing
    assert "0.283" in t["toxicity"]
    # and the earlier "free change" claim is corrected in the record rather than dropped
    assert "free change" in t["correction"]
    assert t["decision"].startswith("KEEP")


def test_the_verdict_is_routes_and_conditions_not_a_percentage():
    v = r.verdict()
    assert v["conditions_total"] == 8
    # C4 moved from UNKNOWN to NOT MET once the BET trials named its limiting organ, so the
    # count went 2 -> 3 while the condition itself became LESS important (hsa_conditions).
    assert v["conditions_by_grade"]["NOT MET"] == 3
    assert "UNKNOWN" not in v["conditions_by_grade"]
    assert "SENSITIVITY" in v["sensitivity_only"]
    assert r.CENTRAL_ESTIMATE_MATRIX["open_cells"] == 0


def test_the_stale_audit_layer_is_disclosed_not_silently_overwritten():
    assert "conjunction()" in r.STALE_LAYER
    assert "supersedes" in r.STALE_LAYER
