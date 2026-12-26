# Report 278 — The emitted selectivity p-values are one correlated family, not independent confirmations (hatch M6)

**Claim level:** computationally_predicted (a MEASURED methodological control resolving M6's latent facet and
supplying the correction instrument; does **not** close M6; sets no clearance value, moves no escape route).
**Module:** `canine_onc.escape.the_emitted_pvalues_are_one_correlated_family`.

## The open site

Methodological route **M6** (multiple-hypothesis inflation) is PARTIAL: report 271 controlled the
selection-inflation facet, but the latent facet — `"p-value-correction-when-tests-are-emitted"` — stayed
open. The platform now emits hypothesis tests (271's one-sided tail probability; 272's six cells). This
report answers the correction question with the correct instrument and an honest reading.

## The family (computed live)

The complete family of emitted hypothesis-test p-values is **seven** numbers: report 271 plus report 272's
**2 null kinds × 3 seeds**. They are **not seven distinct hypotheses** — every one tests the single
hypothesis *"the observed frontier (size 8) is smaller than its null"* (selectivity):

- The **three seeds per null kind are Monte-Carlo-noise replicates** of the same tail probability
  (within-kind spread ≤ 0.01).
- The **two null kinds** (label-shuffle, bootstrap) are **correlated** constructions of the same null,
  conditioned on the identical observed frontier and data matrix.

So the number of **distinct hypotheses is one**, realized through correlated re-tests.

## Two consequences

1. **Family-wise correction for distinct hypotheses (Holm/Bonferroni over the seven) is the wrong
   instrument** — it would treat replicates and corroborations as independent discoveries and inflate the
   Type-II error. The correct report is a **single marginal result**: the primary one-sided p ≈ **0.026**
   (selective at 0.05).
2. **Honesty check.** If the seven were (wrongly) treated as a distinct family, **step-down Holm rejects
   none** of them — the smallest p (≈ 0.020) already exceeds α/7 = 0.0071. The selectivity claim survives
   **only** under the correct one-hypothesis model, and even there it is **marginal**.

The platform must therefore report selectivity as a single marginal test, **never stack the seven as
independent confirmations**, and apply the Holm instrument supplied here only to genuinely distinct
hypotheses it emits in future.

## Why this does not close M6

The multiplicity instrument now exists and the family is correctly characterized, so there is no
multiple-testing *inflation*. But the single selectivity result is **marginal and correction-fragile**
(p ≈ 0.026, would not survive a distinct-family correction). That honest residual keeps M6 **PARTIAL** — a
power limitation, not a multiplicity one. The methodological ledger is unchanged: 6 CLOSED / 2 PARTIAL
(M3, M6) / 1 OPEN (M1), verdict OPEN.

## Limitations

- Does not close M6; it stays PARTIAL with the residual named.
- Concerns multiplicity, not statistical power (which stays limited — one marginal p).
- The p-values are positively correlated; treating them as independent would overstate confidence.
- The Holm instrument is provided for future distinct-hypothesis families; none exist yet.
- Full limits in `what_this_multiplicity_analysis_does_not_establish()`; the last line asserts the report
  sets no clearance value and moves no escape route.

## Reproduce

```python
from canine_onc.escape.the_emitted_pvalues_are_one_correlated_family import multiplicity_assessment
a = multiplicity_assessment()
assert a["distinct_hypotheses"] == 1 and a["selective_under_correct_model"]
assert a["survives_holm_if_wrongly_treated_as_distinct"] is False and a["closes_m6"] is False
```

numpy-free (pure-Python Holm); reads p-values live from reports 271/272; no primary literature cited.
