"""Validation of synergy metrics against analytical / discriminating cases."""

import numpy as np
import pytest

from canine_onc import synergy
from canine_onc.synergy import HillCurve


def test_hill_roundtrip_inverse():
    c = HillCurve(ec50=2.0, hill=1.5, emax=0.9)
    doses = np.array([0.5, 1.0, 2.0, 4.0, 8.0])
    fa = c.effect(doses)
    back = c.dose_for_effect(fa)
    assert np.allclose(back, doses, rtol=1e-6)
    # at ec50 the effect is emax/2
    assert c.effect(2.0) == pytest.approx(0.45, rel=1e-6)


def test_dose_for_effect_unreachable_is_inf():
    c = HillCurve(ec50=1.0, hill=1.0, emax=0.6)
    assert np.isinf(c.dose_for_effect(0.6))  # == emax
    assert np.isinf(c.dose_for_effect(0.8))  # > emax


def test_median_effect_fit_recovers_clean_curve():
    truth = HillCurve(ec50=3.0, hill=2.0, emax=1.0)
    doses = np.array([0.5, 1.0, 2.0, 3.0, 6.0, 12.0])
    fa = truth.effect(doses)
    fit = synergy.fit_median_effect(doses, fa)
    assert fit.ec50 == pytest.approx(3.0, rel=1e-3)
    assert fit.hill == pytest.approx(2.0, rel=1e-3)


def test_bliss_zero_on_exact_independence():
    # observed == a+b-ab  =>  excess exactly 0
    fa_a, fa_b = 0.4, 0.5
    combo = fa_a + fa_b - fa_a * fa_b
    assert synergy.bliss_excess(fa_a, fa_b, combo) == pytest.approx(0.0, abs=1e-12)


def test_hsa_vs_bliss_disagree_by_design():
    # two independent agents: HSA sees synergy, Bliss sees none.
    fa_a, fa_b = 0.5, 0.5
    combo = fa_a + fa_b - fa_a * fa_b  # 0.75, true Bliss independence
    assert synergy.bliss_excess(fa_a, fa_b, combo) == pytest.approx(0.0, abs=1e-12)
    assert synergy.hsa_excess(fa_a, fa_b, combo) == pytest.approx(0.25, abs=1e-12)


def test_loewe_self_combination_is_additive():
    # A drug combined with itself MUST be additive (CI == 1) under Loewe,
    # the canonical sham-combination test that exposes Bliss's shape-blindness.
    c = HillCurve(ec50=2.0, hill=2.0, emax=1.0)
    dose_each = 1.0
    total = 2 * dose_each
    fa_combo = float(c.effect(total))
    ci = synergy.loewe_combination_index(c, c, dose_each, dose_each, fa_combo)
    assert float(ci) == pytest.approx(1.0, rel=1e-6)
    # Bliss, by contrast, calls the same sham combination "synergistic":
    fa_single = float(c.effect(dose_each))
    assert synergy.bliss_excess(fa_single, fa_single, fa_combo) > 0.01


def test_chou_talalay_matches_loewe_on_fitted_curves():
    ca = HillCurve(ec50=2.0, hill=1.5, emax=1.0)
    cb = HillCurve(ec50=5.0, hill=1.0, emax=1.0)
    da = np.array([0.5, 1, 2, 4, 8.0])
    db = np.array([1.0, 2, 5, 10, 20.0])
    fa_a, fa_b = ca.effect(da), cb.effect(db)
    dose_a, dose_b = 2.0, 5.0
    fa_combo = 0.85
    ct = synergy.chou_talalay_index(da, fa_a, db, fa_b, dose_a, dose_b, fa_combo)
    direct = float(synergy.loewe_combination_index(ca, cb, dose_a, dose_b, fa_combo))
    assert ct["combination_index"] == pytest.approx(direct, rel=1e-3)


def test_zip_equals_bliss_on_exact_bliss_surface():
    ca = HillCurve(ec50=2.0, hill=1.5, emax=1.0)
    cb = HillCurve(ec50=3.0, hill=2.0, emax=1.0)
    da = np.array([0.0, 1, 2, 4, 8.0])
    db = np.array([0.0, 1, 3, 9.0])
    resp = synergy.synthetic_dose_matrix(ca, cb, da, db, interaction=0.0)
    out = synergy.zip_delta_score(da, db, resp)
    # exact Bliss independence surface => ZIP delta-score ~ 0
    assert abs(out["score"]) < 1e-6


def test_zip_sign_tracks_injected_interaction():
    ca = HillCurve(ec50=2.0, hill=1.5, emax=1.0)
    cb = HillCurve(ec50=3.0, hill=2.0, emax=1.0)
    da = np.array([0.0, 1, 2, 4, 8.0])
    db = np.array([0.0, 1, 3, 9.0])
    syn = synergy.zip_delta_score(da, db, synergy.synthetic_dose_matrix(ca, cb, da, db, 0.6))
    ant = synergy.zip_delta_score(da, db, synergy.synthetic_dose_matrix(ca, cb, da, db, -0.6))
    assert syn["score"] > 0
    assert ant["score"] < 0


def test_classify():
    assert synergy.classify(0.5, "ci") == "synergy"
    assert synergy.classify(1.0, "ci") == "additive"
    assert synergy.classify(2.0, "ci") == "antagonism"
    assert synergy.classify(0.1, "excess") == "synergy"
    assert synergy.classify(0.0, "excess") == "additive"
    assert synergy.classify(-0.1, "excess") == "antagonism"


def test_report276_dose_based_metrics_are_exact_on_additive_combinations() -> None:
    """Report 276: Loewe and Chou-Talalay call every dose-additive combination 'additive'."""
    from canine_onc.synergy_validity import metric_misclassification_rates

    r = metric_misclassification_rates()
    assert r["dose_based_metrics_are_exact"] is True
    assert r["misclassification_rate"]["loewe"] == 0.0
    assert r["misclassification_rate"]["chou_talalay"] == 0.0


def test_report276_shape_blind_nulls_misclassify_dose_additive_combinations() -> None:
    """Report 276: HSA/ZIP misclassify 100% and Bliss the majority of truly-additive cells."""
    from canine_onc.synergy_validity import metric_misclassification_rates

    r = metric_misclassification_rates()
    rate = r["misclassification_rate"]
    assert rate["hsa"] == 1.0
    assert rate["zip"] == 1.0
    assert rate["bliss"] > 0.5
    # HSA's error is always a false synergy call (combo beats the better single agent).
    assert r["hsa_false_synergy_rate"] == 1.0
    # Bliss errs in both directions depending on curve regime.
    assert r["bliss_error_direction"]["false_synergy_rate"] > 0.0
    assert r["bliss_error_direction"]["false_antagonism_rate"] > 0.0
    assert r["shape_blind_metrics_misclassify"] is True


def test_report276_synthetic_combination_is_dose_additive_and_labelled() -> None:
    """The synthetic generator yields fa_combo = C(dose_a + dose_b) and is named synthetic."""
    from canine_onc.synergy_validity import (
        synthetic_dose_additive_combination,
        what_this_validity_study_does_not_establish,
    )

    c = HillCurve(ec50=1.0, hill=2.0, emax=1.0)
    fa_a, fa_b, fa_combo = synthetic_dose_additive_combination(c, 1.0, 1.0)
    assert fa_combo == pytest.approx(float(c.effect(2.0)))
    assert fa_combo > max(fa_a, fa_b)  # monotone: combo always beats the better single agent
    assert what_this_validity_study_does_not_establish()[-1] == (
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE."
    )
