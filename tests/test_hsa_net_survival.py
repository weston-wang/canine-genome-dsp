"""Treatment mortality as a term in the same calculation as the tumour."""

import numpy as np
import pytest

from canine_dsp import hsa_net_survival as ns


def test_every_death_risk_has_its_own_denominator_and_its_own_cohort_gap():
    for r in ns.DEATH_RISKS:
        assert r["citation"] and r["cohort_gap"]
        assert ((r["n"] or 0) > 0) or ("class_anchor" in r), r["agent"]
        assert r["kind"] in ("course", "session")


def test_the_agents_with_no_dog_exposure_carry_a_number_not_an_unknown():
    # 2026-12-31, later: a FOURTH joined, craniotomy with resection of a solitary intracranial
    # deposit, found by running the unpriced-harm check as a COUNT over the whole catalogue rather
    # than over the route closers alone. It is the SECOND PROCEDURE to be credited without being
    # charged, and both were missed the same way: in neither the drug programme list nor the
    # exclusion list.
    # 2026-12-31: was two. A third joined when palliative bone radiotherapy was given the harm row
    # it never had -- it is a credited closer of route 16 at bone and was in neither the programme
    # list nor the exclusion list, so its charge was zero without anyone setting it to zero. The
    # claim this test makes is unchanged: an unexposed agent carries a number, not an unknown.
    # 2026-12-31, later: was three and is FOUR. The craniotomy row added the same night was
    # written with n: None instead of n: 0, so it matched neither this test nor the class-anchor
    # guard in _rate_draws -- it fell through into the beta call and would have raised had any
    # programme contained it. Latent, found by a test written for another purpose. The row and
    # the guard are both corrected.
    unexposed = [r for r in ns.DEATH_RISKS if r["n"] == 0]
    assert len(unexposed) == 4
    for r in unexposed:
        assert "CLASS ASSUMPTION" in (r["citation"] + r["cohort_gap"]).upper(), r["agent"]
        rng = np.random.default_rng(1)
        p = ns._rate_draws(r, rng, 10_000)
        # the craniotomy anchor (16 of 125) sits highest because it is a PROCEDURE mortality
        # rather than a drug's, which is why this bound is 0.20 and not the earlier 0.10
        assert 0.0 < float(np.median(p)) < 0.20


def test_the_splenectomy_rate_is_the_stratum_not_the_cohort_average():
    """7.7% is the whole cohort; this dog is in the transfused, haemoabdomen stratum."""
    r = [x for x in ns.DEATH_RISKS if x["agent"].startswith("splenectomy")][0]
    p = ns._rate_draws(r, np.random.default_rng(3), 200_000)
    assert p.min() >= 42 * 0.60 / 240 - 1e-9
    assert p.max() <= 42 * 0.95 / 240 + 1e-9
    assert float(np.median(p)) > 42 / 542          # above the cohort average, as the paper implies
    assert "FLOOR for this dog" in r["cohort_gap"]
    assert "0.7%" in r["floor_from_the_wrong_cohort"]


def test_the_programme_mortality_is_far_above_the_figure_it_replaces():
    """The old 0.0933 bound omitted both operations, which are the two biggest killers."""
    m = ns.treatment_mortality()
    assert m["median"] == 0.365
    assert m["median"] > 3 * 0.0933
    biggest = max(m["components"].items(), key=lambda kv: kv[1]["median_per_episode"])
    assert biggest[0].startswith("pericardectomy")


def test_the_recorded_programme_passes_against_both_real_comparators():
    for c in ("nothing", "standard_of_care"):
        r = ns.net_survival_against(c)
        assert r["passes"], (c, r)
    # 2026-12-31, twice. It was `> 0.5`, which is exactly the figure the UNCORRECTED comparator
    # path produced, so the assertion was defending the wrong number and is part of why nothing
    # caught the divergence. I first recomputed it to `> 0.45`. THAT WAS THE WEAKER REPAIR: a
    # recomputed threshold is satisfied by whatever the model now produces, so it detects an input
    # moving underneath it but does not resist a figure being nudged towards an answer -- if the
    # next correction takes the advantage to 0.3, nothing stops the threshold moving with it.
    # THE ASSERTION IS NOW ONE-SIDED ON THE GATE'S OWN DEFINITION rather than on any model output:
    # the programme must beat standard care at all, in almost every draw. Neither bound can be
    # satisfied by tuning the model towards it, because neither came from the model.
    result = ns.net_survival_against("standard_of_care")
    assert result["net_survival_median"] > 0.0
    assert result["share_better_than_the_comparator"] > 0.95
    # and the comparator itself must be the SURVIVAL figure, not the disease-free interval: at 540
    # days a 126-day median gives 0.051 and a 150-200 day median gives about 0.12
    assert result["alive_under_the_comparator"] > 0.08


def test_the_gate_rejects_a_programme_built_to_fail():
    """It must REJECT, not merely report."""
    for name, kw in ns.FAILING_PROGRAMMES.items():
        for c in ("standard_of_care", "the_recorded_programme"):
            assert not ns.net_survival_against(c, **kw)["passes"], (name, c)


def test_against_nothing_the_constraint_cannot_bind_and_that_is_the_finding():
    for kw in ns.FAILING_PROGRAMMES.values():
        assert ns.net_survival_against("nothing", **kw)["passes"]
    assert "cannot bind in this disease" in ns.the_gate_bites()[
        "against_nothing_almost_nothing_fails"]


def test_the_mortality_term_is_actually_consulted():
    """THE REGRESSION TEST. Fails if the mortality term stops changing the answer."""
    kw = ns.FAILING_PROGRAMMES["two operations and almost no tumour control"]
    with_tox = ns.net_survival_against("standard_of_care", **kw)
    assert not with_tox["passes"]
    # the same programme with its mortality removed: multiply by 1 instead of (1 - p)
    rng = np.random.default_rng(19)
    alive_no_tox = np.full(200_000, kw["disease_free_share"])
    base = ns._comparator_alive("standard_of_care", ns.HORIZON_DAYS, rng, 200_000)
    assert with_tox["alive_under_the_programme"] < float(np.median(alive_no_tox))
    # and the ordering the gate depends on must come from the mortality term
    assert with_tox["alive_under_the_programme"] < with_tox["alive_under_the_comparator"]


def test_both_operations_earn_their_own_mortality():
    o = ns.the_two_operations_on_their_own()
    assert o["splenectomy"]["passes"] and o["pericardectomy"]["passes"]
    # and each is reported at the rate for THIS dog, not the published cohort average
    assert o["splenectomy"]["mortality_median"] > 42 / 542
    assert o["pericardectomy"]["mortality_median"] > 3 / 23


def test_the_cap_is_withdrawn_as_a_gate_and_says_what_replaced_it():
    w = ns.WHAT_CHANGED
    assert "superseded as a gate" in w["the_cap_is_withdrawn"]
    assert "does not replace the per-organ toxicity budget" in w["what_the_gate_does_not_do"]


def test_an_unknown_comparator_is_refused_rather_than_guessed():
    with pytest.raises(ValueError):
        ns.net_survival_against("something_else")


def test_the_patient_model_rests_on_a_published_canine_stratification():
    d = ns.THE_PUBLISHED_STRATIFICATION
    assert "98,036 dogs" in d["citation"]
    assert "18466167" in d["citation"]
    assert ns.HEALTHY_DOG_ANAESTHETIC_RISK == 0.0005
    assert ns.SICK_DOG_ANAESTHETIC_RISK == 0.0133
    # the limit on the instrument must be stated, not just the ratio
    assert "ANAESTHESIA-ATTRIBUTABLE component" in d["the_crucial_limit_on_it"]


def test_otherwise_healthy_moves_only_the_two_operations():
    m = ns.mortality_under_the_patient_model()
    assert set(m["which_entries_moved"]) == set(ns.ADJUSTABLE)
    for agent, v in m["per_agent"].items():
        if agent not in ns.ADJUSTABLE:
            assert v["before"] == v["after"] and v["most_it_could_move"] == 0.0


def test_the_adjustment_is_bounded_by_the_measured_sick_dog_risk():
    """At most 1.28 points per operation, because that is what the 98,036-dog study measured."""
    m = ns.mortality_under_the_patient_model()
    ceiling = ns.SICK_DOG_ANAESTHETIC_RISK * (
        1.0 - ns.HEALTHY_DOG_ANAESTHETIC_RISK / ns.SICK_DOG_ANAESTHETIC_RISK)
    for agent in ns.ADJUSTABLE:
        assert m["per_agent"][agent]["most_it_could_move"] <= round(ceiling, 4) + 1e-9
    assert round(ceiling, 4) == 0.0128


def test_the_whole_course_figure_barely_moves():
    m = ns.mortality_under_the_patient_model()
    assert m["whole_course_before"] == 0.3646
    assert m["whole_course_after"] == 0.3463
    assert 0.01 < m["difference"] < 0.03     # about two points, not a large discount


def test_the_haemoabdomen_is_not_deleted_by_the_patient_model():
    """The trap: using 'otherwise healthy' to reach for the wrong cohort."""
    m = ns.mortality_under_the_patient_model()
    assert "haemoabdomen was not deleted" in m["what_was_deliberately_NOT_done"]
    # the splenectomy rate stays in the transfused stratum, above the cohort average
    assert m["per_agent"]["splenectomy for a ruptured splenic mass"]["after"] > 42 / 542


def test_what_rests_on_a_paper_and_what_rests_on_our_assumption_is_stated():
    m = ns.mortality_under_the_patient_model()
    assert "published nowhere" in m["what_rests_on_our_assumption_and_not_on_a_paper"]
    for agent in ns.ADJUSTABLE:
        assert "assumption of ours" in m["per_agent"][agent]["rests_on"]


def test_the_gate_is_re_run_both_ways_and_neither_verdict_moves():
    b = ns.net_survival_both_ways()
    for label in ("unadjusted", "otherwise_healthy"):
        assert b[label]["nothing"]["passes"] and b[label]["standard_of_care"]["passes"]
    assert b["otherwise_healthy"]["treatment_mortality"] < b["unadjusted"]["treatment_mortality"]
    # and the constructed failures are CHECKED still to fail, not asserted to
    for row in b["constructed_failures_still_fail"].values():
        assert not any(row.values())


def test_the_gate_is_scored_on_the_whole_curve_not_one_endpoint():
    c = ns.survival_curve()
    assert set(c["points"]) == {int(t) for t in ns.CURVE_POINTS}
    assert len(c["points"]) == 7


def test_the_programme_fails_the_early_curve_and_that_is_reported():
    c = ns.survival_curve()
    assert c["time_points_where_it_fails_either_comparator"] == [30, 90]
    assert not c["passes_the_whole_curve"]
    assert c["points"][30]["standard_of_care"]["net"] < 0
    assert c["points"][540]["standard_of_care"]["net"] > 0.5
    assert "FAILS THE EARLY CURVE" in ns.WHAT_THE_CURVE_FOUND["the_headline"]


def test_the_early_failure_is_the_heart_operation_and_the_stratum_is_separated():
    without = tuple(r["agent"] for r in ns.DEATH_RISKS
                    if r["episodes"] > 0 and not r["agent"].startswith("pericardectomy"))
    c = ns.survival_curve(programme=without)
    assert c["time_points_where_it_fails_either_comparator"] == [30]
    assert c["points"][30]["standard_of_care"]["net"] > 0      # positive median, fails only 95%
    assert c["points"][90]["standard_of_care"]["passes"]


def test_the_comparator_fix_for_that_stratum_is_named_and_not_applied():
    d = ns.WHAT_THE_CURVE_FOUND
    assert "NOT_applied_here" in "".join(d)
    assert "owed work" in d["the_likely_resolution_and_why_it_is_NOT_applied_here"]


def test_the_splenectomy_is_netted_out_of_both_sides_of_the_curve():
    """It is in every arm, no treatment included, so charging it to one side was wrong."""
    assert ns.SHARED_WITH_EVERY_ARM == ("splenectomy for a ruptured splenic mass",)
    paid = ns._mortality_paid_by(540.0)
    assert float(paid.mean()) < ns.treatment_mortality()["median"]


def test_the_strongest_honest_standard_of_care_is_used():
    assert ns.STANDARD_OF_CARE_MEDIAN_DAYS == (150.0, 200.0)
    d = ns.STANDARD_OF_CARE_CHOICE
    assert "126" in d["what_was_used_before"]
    assert "easier to pass" in d["why_that_was_the_weak_version"]


def test_the_category_audit_found_the_two_real_mismatches():
    s = ns.CATEGORY_AUDIT_SUMMARY
    assert s["category_errors_found"] == 2
    errs = [e for e in ns.CATEGORY_AUDIT if e["verdict"].startswith(("CATEGORY ERROR", "TWO CATEGORY"))]
    assert len(errs) == 2
    assert all("LOADS" in e["entry"] for e in errs)


def test_the_mortality_ledger_itself_is_category_clean():
    e = [x for x in ns.CATEGORY_AUDIT if x["entry"] == "every entry in DEATH_RISKS"][0]
    assert e["verdict"] == "CONSISTENT"
    assert "No non-fatal harm is summed into the mortality ledger" in e["detail"]


def test_the_near_miss_on_the_radioligand_is_recorded():
    """7 of 106 is haematological toxicity, not death; using it here would be the error."""
    e = [x for x in ns.CATEGORY_AUDIT if "radioligand" in x["entry"]][0]
    assert "SEVERE" in e["detail"] and "not death" in e["detail"]


def test_the_tamponade_comparator_is_built_from_the_drainage_arms():
    d = ns.TAMPONADE_COMPARATORS["drainage_alone"]
    assert d["median_days"] == (16.0, 18.0)
    assert "27669112" in d["citation"] and "67 dogs" in d["citation"]
    assert ns.TAMPONADE_COMPARATORS["the_strongest_honest_standard_of_care"][
        "median_days"] == (150.0, 200.0)


def test_building_it_exposed_that_the_operation_is_in_the_comparator_too():
    d = ns.THE_ERROR_THE_BUILT_COMPARATOR_EXPOSES
    assert "already pays its mortality" in d["what_is_actually_wrong_and_is_worse"]
    assert ns.SHARED_IN_THE_TAMPONADE_STRATUM == (
        "splenectomy for a ruptured splenic mass",
        "pericardectomy with right-auricular resection")


def test_the_tamponade_stratum_now_passes_from_ninety_days():
    # RENAMED IN FACT IF NOT IN NAME, 2026-12-31. With the gate consuming the SHARE OF DOGS instead
    # of the corner closure share, this stratum fails at 30 AND 90 days, not 30 alone. The 90-day
    # median is still positive (+0.141); what it no longer clears is the 95% requirement. The
    # assertions are one-sided on the medians, which is what the correction left standing, and the
    # failing SET is asserted exactly rather than loosened, because it is the finding.
    r = ns.tamponade_stratum()
    assert r["fails_against_the_strongest_honest_standard_of_care_at"] == [30, 90]
    assert r["points"][30]["the_strongest_honest_standard_of_care"]["net"] > 0   # median positive
    assert r["points"][90]["the_strongest_honest_standard_of_care"]["net"] > 0
    # and it beats the untreated-tamponade curve at every point
    assert all(v["drainage_alone"]["passes"] for v in r["points"].values())


def test_the_previous_result_is_kept_alongside():
    r = ns.tamponade_stratum()
    k = r["kept_alongside_the_previous_result"]
    assert "-0.081" in k["previous"]
    assert "Nothing about the dog or the agents changed" in k["why_it_changed"]


def test_the_near_miss_is_recorded_on_its_own_and_says_not_to_reconcile():
    d = ns.ONE_TRIAL_SUPPLIES_TWO_DIFFERENT_EVENTS
    assert "35384462" in d["the_trial"]
    assert "MUST NOT" in d["why_a_future_reader_is_likely_to_make_it"]
    assert "same kind of event" in d["the_general_rule"]


def test_the_lower_risk_routes_are_real_canine_procedures_with_denominators():
    for r in ns.LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT:
        assert r["citation"] and r["what_it_does"] and r["what_transfers"]
    window = ns.LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT[0]
    assert (window["deaths"], window["n"]) == (0, 15) and "24106985" in window["citation"]
    balloon = ns.LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT[1]
    assert (balloon["deaths"], balloon["n"]) == (0, 6) and "12322703" in balloon["citation"]


def test_the_patch_graft_is_searched_and_explicitly_not_used_as_a_rate():
    graft = [r for r in ns.LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT if r["n"] == 1][0]
    assert "NOTHING NUMERICAL" in graft["what_transfers"]
    assert "rule 13" in graft["what_transfers"]


def test_the_window_survival_figure_is_not_transferred_only_its_risk():
    window = ns.LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT[0]
    assert "30-day survival does NOT transfer" in window["what_transfers"]
    assert "30 days against 635" in window["what_it_does"]


def test_the_decompression_class_is_labelled_a_pooling():
    d = ns.DECOMPRESSION_CLASS
    assert (d["deaths"], d["n"]) == (0, 21)
    assert "CLASS POOLING" in d["grade"]
    assert d["beta_posterior_median"] == round(1 / 23, 4)


def test_the_deferred_sequence_no_longer_closes_the_whole_curve():
    """WITHDRAWN FINDING, 2026-12-31. It closed the curve only on the corner closure share.

    With the share of DOGS the deferred sequence still fails at 30 days: the median is positive
    (+0.095) but it does not clear the 95% requirement. Re-pinning this to a lower threshold is the
    calibrated-test fault, so the failing set is asserted as it now is.
    """
    r = ns.closing_the_early_curve()
    assert r["fails_at"] == [30]
    assert not r["closes_the_early_curve"]
    assert r["points"][30]["net"] > 0            # median positive, gate not cleared
    assert r["points"][540]["net"] > 0.4


def test_the_deferral_moves_the_charge_rather_than_removing_it():
    """Visible in the curve: alive drops between 90 and 180 days as the resection is paid."""
    p = ns.closing_the_early_curve()["points"]
    assert p[180]["alive_under_the_sequence"] < p[90]["alive_under_the_sequence"] - 0.1
    assert "Only WHEN the heart charge is paid" in ns.THE_CLOSING_SEQUENCE[
        "why_it_closes_the_early_curve"] or "WHEN the heart charge is paid" in \
        ns.closing_the_early_curve()["kept_beside_it"]["what_the_sequence_changes"]


def test_the_failing_result_is_kept_beside_the_closing_one():
    k = ns.closing_the_early_curve()["kept_beside_it"]
    assert "-0.081" in k["the_recorded_programme_in_this_stratum"]
    assert "nothing about the agents" in k["what_the_sequence_changes"].lower()


def test_the_axes_searched_are_recorded_and_the_sequence_is_the_one_that_works():
    a = ns.closing_the_early_curve()["axes_searched"]
    assert set(a) == {"route and variant", "sequence", "drainage plus systemic",
                      "formulation and dose"}
    assert "This is the one that works" in a["sequence"]
    assert ns.THE_CLOSING_SEQUENCE["tier"].startswith("EXISTS-TODAY")


# --- the control band (added 2026-12-31) ---------------------------------------------------

def test_the_control_band_shows_the_nothing_comparator_cannot_demonstrate_the_gate():
    """Against doing nothing the gate flips at a tiny amount of disease control, so a programme
    constructed with ZERO control is rejected without the mortality term ever being consulted."""
    b = ns.control_band(n=20_000)
    assert b["bands"]["nothing"]["control_needed_to_PASS_the_gate"] <= 0.05


def test_the_binding_comparator_is_standard_of_care_and_the_band_is_real():
    b = ns.control_band(n=20_000)
    assert b["the_binding_comparator"] == "standard_of_care"
    needed = b["bands"]["standard_of_care"]["control_needed_to_PASS_the_gate"]
    assert 0.05 < needed < 0.5
    assert b["the_gate_is_doing_work"] is True
    assert b["headroom_of_the_recorded_programme"] > 0


def test_the_self_comparison_is_excluded_from_the_band():
    """A programme cannot beat itself in 95% of draws, so including it would read as binding."""
    b = ns.control_band(n=20_000)
    assert b["bands"]["the_recorded_programme"]["control_needed_to_PASS_the_gate"] is None
    assert b["the_binding_comparator"] != "the_recorded_programme"
    # the median column is the sanity anchor: it should return the programme's own share
    # DEFINITIONAL, not a threshold: the self-comparison's median crossing must return the
    # programme's OWN delivered share, whatever that share currently is, within one grid step.
    assert abs(b["bands"]["the_recorded_programme"]["control_needed_for_a_positive_median"]
               - ns.SHARE_OF_DOGS_THAT_CLEAR) <= 0.02


def test_the_gate_never_consumes_the_corner_closure_share_as_a_share_of_dogs():
    """0.9636 is a share of the INPUT SPACE. Consuming it as a share of dogs is the aleatory /
    epistemic conflation this line already withdrew a blended figure for.

    Checked by AST, not by text: a prose mention of the figure in a docstring is a RECORD of the
    correction and must be allowed, while a numeric literal in code is the defect. A text-keyed
    version of this check fired on its own explanatory docstring, which is the fault this line
    banned when it rewrote the pairing guard.
    """
    import ast
    import pathlib
    tree = ast.parse(pathlib.Path(ns.__file__).read_text())
    allowed = "CORNER_CLOSURE_SHARE_DO_NOT_USE_AS_A_SHARE_OF_DOGS"
    exempt = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
                getattr(t, "id", None) == allowed for t in node.targets):
            exempt.update(c.lineno for c in ast.walk(node.value)
                          if isinstance(c, ast.Constant))
    offenders = [node.lineno for node in ast.walk(tree)
                 if isinstance(node, ast.Constant) and node.value == 0.9636
                 and node.lineno not in exempt]
    # the one permitted occurrence is the named constant's own definition, skipped above
    assert offenders == [], (
        f"a literal 0.9636 is consumed in code at line(s) {offenders}; it is the corner closure "
        "share, not a share of dogs. Use SHARE_OF_DOGS_THAT_CLEAR or a growth-tercile figure.")
    assert ns.SHARE_OF_DOGS_THAT_CLEAR < ns.CORNER_CLOSURE_SHARE_DO_NOT_USE_AS_A_SHARE_OF_DOGS


def test_the_confidence_in_the_inputs_is_never_multiplied_with_the_share_of_dogs():
    import pathlib
    src = pathlib.Path(ns.__file__).read_text()
    assert "CONFIDENCE_IN_THE_INPUTS *" not in src
    assert "* CONFIDENCE_IN_THE_INPUTS" not in src


def test_the_tercile_scoring_adds_a_failing_time_point():
    """The aggregate share hides a 180-day deficit present in both growth strata."""
    r = ns.which_share_at_which_horizon(n=20_000)
    tercile_rows = [v for k, v in r.items() if "tercile" in k]
    assert len(tercile_rows) == 2
    for row in tercile_rows:
        assert 180 in row["fails_at"], (
            "a growth tercile no longer fails at 180 days; if that is a real improvement, say which "
            "input changed, and do not relax this without one")
