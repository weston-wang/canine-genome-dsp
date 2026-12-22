"""When each synergy null is valid: shape-blind nulls misclassify dose-additive combinations (invariant 6).

The platform exposes five synergy metrics (``hsa_excess``, ``bliss_excess``, ``loewe_combination_index``,
``chou_talalay_index``, ``zip_delta_score``). AGENTS.md invariant 6 -- beat a baseline or drop it -- demands
that a method earn its place. For synergy that is subtle: the metrics do not all answer the same question,
so "which beats which" is only meaningful once the reference null is fixed. This module fixes it to the
case that matters most for a target-driven platform -- combinations of agents that share a mechanism, where
the pharmacologically correct null is **Loewe (dose) additivity** -- and measures each metric's
misclassification rate against a ground truth that is defined, not fabricated.

Construction (software verification, not biology): for a single Hill curve ``C``, a same-mechanism
combination of two doses is the curve evaluated at the summed dose, ``fa_combo = C(dose_a + dose_b)``. By
construction this has **zero** pharmacodynamic interaction under Loewe additivity. Sweeping curve shapes
(Hill slope and EC50) and dose pairs gives a grid of truly-additive combinations; a correct metric should
call every cell "additive".

Result: the dose-based metrics are correct everywhere (Loewe CI = 1 exactly; Chou-Talalay recovers the
curve and agrees), misclassifying 0% of cells. The shape-blind nulls cannot: HSA calls synergy in 100% of
cells (any combination beats the better single agent), Bliss misclassifies about 84% (split between false
synergy in the accelerating regime and false antagonism in the saturating regime), and ZIP -- a Bliss null
on smoothed curves -- misclassifies every shape.

The honest reading is not that Bliss/HSA/ZIP are wrong and should be dropped: they answer the
**independent-targets** question and are valid when the agents act on independent targets. It is that the
reference must be chosen by mechanism, so for mechanism-overlapping pairs the dose-based Combination Index
is the valid synergy call, and reporting all metrics (methodological route M5) is what makes the
disagreement diagnostic rather than hidden. This is a DSP-primitive invariant-6 characterisation on
synthetic curves; it is not an escape-closure control, sets no clearance value, and moves no escape route.
"""

from __future__ import annotations

import numpy as np

from canine_onc.synergy import (
    HillCurve,
    bliss_excess,
    chou_talalay_index,
    classify,
    hsa_excess,
    loewe_combination_index,
    zip_delta_score,
)

__all__ = [
    "metric_misclassification_rates",
    "synthetic_dose_additive_combination",
    "what_this_validity_study_does_not_establish",
]

# Curve-shape and dose grids swept to build truly-additive combinations. Plain test data.
_SHAPE_HILL_SLOPES: tuple[float, ...] = (0.5, 1.0, 2.0, 4.0)
_SHAPE_EC50S: tuple[float, ...] = (0.5, 1.0, 2.0)
_DOSE_MULTIPLES: tuple[float, ...] = (0.5, 1.0, 2.0, 4.0)
_MONOTHERAPY_MULTIPLES: tuple[float, ...] = (0.25, 0.5, 1.0, 2.0, 4.0)


def synthetic_dose_additive_combination(
    curve: HillCurve, dose_a: float, dose_b: float
) -> tuple[float, float, float]:
    """A SYNTHETIC same-mechanism combination: both agents follow one curve, so the response is
    the curve at the summed dose.

    NOT biological data. Ground truth: zero pharmacodynamic interaction under Loewe (dose)
    additivity, because ``fa_combo = C(dose_a + dose_b)``. Returns ``(fa_a, fa_b, fa_combo)``.
    """
    fa_a = float(curve.effect(dose_a))
    fa_b = float(curve.effect(dose_b))
    fa_combo = float(curve.effect(dose_a + dose_b))
    return fa_a, fa_b, fa_combo


def metric_misclassification_rates() -> dict[str, object]:
    """Fraction of truly-additive (dose-additive) cells each metric fails to call 'additive'."""
    point_cells = 0
    misses = {"hsa": 0, "bliss": 0, "loewe": 0, "chou_talalay": 0}
    bliss_synergy = 0
    bliss_antagonism = 0
    hsa_synergy = 0

    for hill in _SHAPE_HILL_SLOPES:
        for ec50 in _SHAPE_EC50S:
            curve = HillCurve(ec50=ec50, hill=hill, emax=1.0)
            mono_doses = ec50 * np.array(_MONOTHERAPY_MULTIPLES, dtype=float)
            mono_fa = curve.effect(mono_doses)
            for mult_a in _DOSE_MULTIPLES:
                for mult_b in _DOSE_MULTIPLES:
                    dose_a = mult_a * ec50
                    dose_b = mult_b * ec50
                    fa_a, fa_b, fa_combo = synthetic_dose_additive_combination(curve, dose_a, dose_b)
                    point_cells += 1

                    call_bliss = classify(float(bliss_excess(fa_a, fa_b, fa_combo)), "excess")
                    call_hsa = classify(float(hsa_excess(fa_a, fa_b, fa_combo)), "excess")
                    call_loewe = classify(
                        float(loewe_combination_index(curve, curve, dose_a, dose_b, fa_combo)), "ci"
                    )
                    call_chou = classify(
                        chou_talalay_index(
                            mono_doses, mono_fa, mono_doses, mono_fa, dose_a, dose_b, fa_combo
                        )["combination_index"],
                        "ci",
                    )
                    for key, call in (
                        ("hsa", call_hsa),
                        ("bliss", call_bliss),
                        ("loewe", call_loewe),
                        ("chou_talalay", call_chou),
                    ):
                        if call != "additive":
                            misses[key] += 1
                    hsa_synergy += call_hsa == "synergy"
                    bliss_synergy += call_bliss == "synergy"
                    bliss_antagonism += call_bliss == "antagonism"

    # ZIP is a matrix-level metric: one truly-additive dose matrix per curve shape.
    zip_cells = 0
    zip_misses = 0
    for hill in _SHAPE_HILL_SLOPES:
        for ec50 in _SHAPE_EC50S:
            curve = HillCurve(ec50=ec50, hill=hill, emax=1.0)
            doses = np.concatenate([[0.0], ec50 * np.array(_MONOTHERAPY_MULTIPLES, dtype=float)])
            response = np.array(
                [[float(curve.effect(a + b)) for b in doses] for a in doses], dtype=float
            )
            score = zip_delta_score(doses, doses, response)["score"]
            zip_cells += 1
            if classify(score / 100.0, "excess") != "additive":
                zip_misses += 1

    return {
        "point_cells": point_cells,
        "zip_cells": zip_cells,
        "misclassification_rate": {
            "hsa": round(misses["hsa"] / point_cells, 4),
            "bliss": round(misses["bliss"] / point_cells, 4),
            "loewe": round(misses["loewe"] / point_cells, 4),
            "chou_talalay": round(misses["chou_talalay"] / point_cells, 4),
            "zip": round(zip_misses / zip_cells, 4),
        },
        "bliss_error_direction": {
            "false_synergy_rate": round(bliss_synergy / point_cells, 4),
            "false_antagonism_rate": round(bliss_antagonism / point_cells, 4),
        },
        "hsa_false_synergy_rate": round(hsa_synergy / point_cells, 4),
        "dose_based_metrics_are_exact": bool(misses["loewe"] == 0 and misses["chou_talalay"] == 0),
        "shape_blind_metrics_misclassify": bool(
            misses["hsa"] / point_cells > 0.5
            and misses["bliss"] / point_cells > 0.5
            and zip_misses / zip_cells > 0.5
        ),
    }


def what_this_validity_study_does_not_establish() -> tuple[str, ...]:
    """Limits of the synergy-metric validity study, stated before anything is read out of it."""
    return (
        ("That Bliss/HSA/ZIP are wrong and should be dropped. They answer the independent-targets "
        "question and are valid when agents act on independent targets; the study fixes the Loewe (dose) "
        "null, appropriate for mechanism-overlapping pairs."),
        ("That the misclassification rates are biological. The curves are synthetic software-verification "
        "data with a mathematically defined additive ground truth; the rates characterise the metrics, not "
        "any dog's tumour."),
        ("That dose-based metrics are exact on real data. Loewe CI is exact here because the ground-truth "
        "curve is known; on measured data it inherits fit error, and Chou-Talalay assumes emax=1."),
        ("That this bears on the combination engine's ranking. The engine ranks on mechanistic structure, "
        "not these synergy scores; this study concerns the synergy primitives themselves."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
