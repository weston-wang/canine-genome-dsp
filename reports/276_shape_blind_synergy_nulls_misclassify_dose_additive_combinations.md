# Report 276 — When each synergy null is valid: shape-blind nulls misclassify dose-additive combinations (invariant 6)

**Claim level:** computationally_predicted (a DSP-primitive invariant-6 characterization on synthetic
curves with a mathematically defined ground truth; not an escape-closure control — sets no clearance value,
moves no escape route).
**Module:** `canine_onc.synergy_validity` (standalone, outside the escape package).

## The question

The platform exposes five synergy metrics (HSA, Bliss, Loewe CI, Chou-Talalay, ZIP). Invariant 6 — *beat a
baseline or drop it* — requires each to earn its place, but the metrics do not answer the same question, so
"which beats which" is only meaningful once the reference null is fixed. This report fixes it to the case
that matters most for a **target-driven** platform: combinations of agents that **share a mechanism**,
where the pharmacologically correct null is **Loewe (dose) additivity**.

## Construction (software verification, not biology)

For a single Hill curve `C`, a same-mechanism two-dose combination is the curve at the summed dose:
`fa_combo = C(dose_a + dose_b)`. By construction this has **zero** pharmacodynamic interaction under Loewe
additivity. Sweeping Hill slopes {0.5, 1, 2, 4} × EC50 {0.5, 1, 2} × dose pairs gives **192** truly-additive
point-cells (and 12 dose matrices for ZIP). A correct metric must call every cell *additive*. Curves are
synthetic (`synthetic_dose_additive_combination`); no biological data is used.

## Result (deterministic)

| metric | misclassification rate on truly-additive combinations |
|---|---|
| **Loewe CI** | **0.000** (CI = 1 exactly) |
| **Chou-Talalay** | **0.000** (median-effect fit recovers the curve → CI = 1) |
| **Bliss** | **0.844** (false synergy 0.25, false antagonism 0.59) |
| **HSA** | **1.000** (all called synergy) |
| **ZIP** | **1.000** (Bliss null on smoothed curves → same blindness) |

- **Dose-based metrics are exact.** Loewe CI = `dose_a/D + dose_b/D` with `D = dose_a+dose_b`, so CI = 1
  identically; Chou-Talalay fits the same curve and agrees.
- **HSA is structurally incapable** of calling same-mechanism additivity: the combination always beats the
  better single agent, so HSA excess > 0 always → 100% false synergy.
- **Bliss errs in both directions** depending on curve regime — false synergy in the accelerating
  (low-dose, steep-Hill) regime, false antagonism in the saturating regime — misclassifying ~84% of cells.
- **ZIP inherits Bliss's blindness** (its null is Bliss on potency-smoothed curves).

## Interpretation (invariant 6)

The honest reading is **not** "drop Bliss/HSA/ZIP". They answer the **independent-targets** question and
are valid when the agents act on independent targets. The result is that **the reference must be chosen by
mechanism**: for mechanism-overlapping pairs the **dose-based Combination Index is the valid synergy call**,
and HSA/Bliss/ZIP will misreport. This is exactly why the platform (a) ranks combinations on mechanistic
structure rather than a shape-blind synergy score, and (b) **reports all metrics** (methodological route
M5) so the disagreement is diagnostic rather than hidden. The single `run_phase1` sham example is now a
quantified, shape-swept characterization.

## Limitations

- Synthetic software-verification data; the rates characterize the metrics, not any dog's tumour.
- Loewe/CT are exact here because the ground-truth curve is known; on measured data they inherit fit error,
  and Chou-Talalay assumes `emax = 1`.
- Does not bear on the combination engine's ranking (which uses mechanistic structure, not these scores).
- Full limits in `what_this_validity_study_does_not_establish()`; the last line asserts the report sets no
  clearance value and moves no escape route.

## Reproduce

```python
from canine_onc.synergy_validity import metric_misclassification_rates
r = metric_misclassification_rates()
assert r["dose_based_metrics_are_exact"] and r["shape_blind_metrics_misclassify"]
```

numpy-only; no primary literature cited.
