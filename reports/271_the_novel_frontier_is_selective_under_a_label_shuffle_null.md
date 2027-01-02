# Report 271 — The novel frontier is selective under a randomized-label null (hatch M6)

**Claim level:** computationally_predicted (an executable randomized-label control; a measurement of the
platform's own ranking behaviour — sets no clearance value, moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null`.

## The hatch

The methodological self-audit names **M6 — multiple-hypothesis inflation across the combination space**.
It was OPEN with *no control*: the stated reasoning was that the ranking is deterministic (emits no
p-values), so classical multiple-testing correction did not yet apply. But the combination engine *does*
select — it calls the Pareto front-0 set the **"novel frontier."** Selecting the non-dominated set over
many pairs on **five** objectives is itself a multiplicity problem: high-dimensional Pareto fronts grow
with the number of objectives, so a pair can land "on the frontier" largely by chance. If the frontier is
no smaller than chance would produce, "on the frontier" carries little information. That is M6's *live*
facet, and it is testable now.

## The control

This report builds the control the mission's validation mandate names directly (section 10:
*randomized-label controls*). On the real lymphoma combination universe it compares the **observed**
Pareto front-0 size against a null in which **each objective column is independently permuted across
pairs** — preserving every objective's marginal distribution while destroying the cross-objective
concordance the real data carry. A genuinely selective frontier is *smaller* than this null; an inflated
one is not. (The permutation shuffles real objective values; it is the randomized-label negative control,
never presented as biological data.)

Front-0 size is computed by a vectorised non-dominated-set routine verified to match
`canine_onc.pareto.pareto_rank` exactly on the observed matrix.

## Result (seed-fixed, deterministic)

| quantity | value |
|---|---|
| pairs enumerated | 300 |
| objectives | 5 |
| **observed front-0 ("novel frontier")** | **8 pairs** (2.7%) |
| null front-0 median (500 permutations) | 19 |
| null 5th–95th percentile | 10 – 27 |
| one-sided lower-tail p (observed ≤ null) | **0.026** |

The real frontier concentrates to roughly **half** the size of the randomized-label null and falls *below*
its 5th percentile, at one-sided p ≈ 0.026. "On the novel frontier" is therefore **selective, not mere
high-dimensional inflation** — the objectives are concordant enough that the non-dominated set is
genuinely informative, not an artefact of having five objectives.

## Effect on the self-audit

M6 moves **OPEN → PARTIAL**, citing this module as its control. The *live* facet (selection inflation in
the deterministic ranking) is controlled; the *latent* facet — p-value multiple-testing correction, which
does not arise until the platform emits a hypothesis test — stays open (site
`p-value-correction-when-tests-are-emitted`). The methodological verdict stays honestly **OPEN**: **M1**
(data leakage; no ML trained) is now the one fully-open hatch. Ledger: 6 CLOSED / 2 PARTIAL (M3, M6) /
1 OPEN (M1).

## Limitations

- Selectivity is about whether the ranking concentrates more than chance, **not** whether any combination
  is effective (efficacy is graded per claim elsewhere).
- Only M6's live facet is controlled; p-value correction is still required once any hypothesis test is
  emitted, so M6 is PARTIAL, not CLOSED.
- The tail probability is against one specific randomized-label null; a different null may give a different
  number but should agree in sign.
- "Selective" is relative to the null of the same marginals, not an absolute threshold on front size.
- Full limits in `what_this_null_does_not_establish()`; the last asserts the report **sets no clearance
  value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null import label_shuffle_null
r = label_shuffle_null()  # seed-fixed
assert r["observed_front0_size"] < r["null_median"] and r["one_sided_lower_tail_p"] < 0.05
```

No primary literature is cited (this is a statistical control, not a biological measurement), so the
citation census is unchanged.
