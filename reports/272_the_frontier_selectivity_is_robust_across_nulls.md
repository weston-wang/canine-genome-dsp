# Report 272 — The frontier's selectivity is robust across null constructions and seeds (hatch M6)

**Claim level:** computationally_predicted (a robustness control hardening report 271; a measurement of the
platform's own ranking — sets no clearance value, moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_frontier_selectivity_is_robust_across_nulls`.

## The gap this closes

Report 271 showed the combination engine's Pareto "novel frontier" is selective — the observed front-0
(8 pairs) is smaller than a randomized-label null — controlling the live facet of methodological hatch M6.
It flagged one limitation explicitly: the tail probability came from a **single** null construction and a
single seed. A permutation-test result that moves with the null, or with the seed, is not a result. This
report re-tests the same question under a structurally different null and across seeds.

## The two nulls

Both nulls destroy the cross-objective concordance the real data carry while keeping each objective's
values; they differ in *how*:

- **permutation null** (report 271) — each objective column permuted **without** replacement (exact
  marginal preserved);
- **bootstrap-independence null** — each objective column resampled **with** replacement (independence by
  resampling, not reordering).

## Result (seed-fixed, deterministic; 300 draws/cell)

| null | seed | null median | one-sided p | selective |
|---|---|---|---|---|
| permutation | 12345 | 19 | 0.023 | ✓ |
| permutation | 1 | 18 | 0.027 | ✓ |
| permutation | 999 | 18 | 0.020 | ✓ |
| bootstrap | 12345 | 17.5 | 0.023 | ✓ |
| bootstrap | 1 | 19 | 0.020 | ✓ |
| bootstrap | 999 | 18 | 0.030 | ✓ |

The observed front-0 (8 pairs) is below the null median in **all six** cells, at one-sided
p ≤ 0.030. The selectivity is **not** an artefact of one null's construction or of one random seed.

## Effect on the self-audit

This **hardens** report 271's M6 selection-inflation control; it does **not** change M6's grade. M6 stays
**PARTIAL** (the p-value multiple-testing facet is still open until the platform emits a hypothesis test).
The methodological ledger is unchanged: 6 CLOSED / 2 PARTIAL (M3, M6) / 1 OPEN (M1), verdict OPEN.

## Limitations

- Robust selectivity means the ranking concentrates more than chance under multiple nulls, **not** that
  any combination is effective.
- M6 is not closed — only hardened; p-value correction is still required once a hypothesis test is emitted.
- Two dependence-breaking nulls and three seeds are checked; a parametric null with a different marginal
  model is not, and could differ in magnitude (not in sign, on this evidence).
- This adds no new finding — it re-tests report 271's single finding under more conditions, reusing the
  same engine and front-0 routine.
- Full limits in `what_this_robustness_check_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_frontier_selectivity_is_robust_across_nulls import (
    selectivity_is_robust_across_nulls)
r = selectivity_is_robust_across_nulls()
assert r["robust_across_all"] is True and r["max_one_sided_p"] < 0.05
```

No primary literature is cited (this is a statistical control), so the citation census is unchanged.
