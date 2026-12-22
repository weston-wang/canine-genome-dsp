# Report 275 — The combination objective vector double-counts the evidence axis (invariant 6)

**Claim level:** computationally_predicted (an invariant-6 redundancy audit of the engine's objective set;
a measurement of the committed engine — flags, does not fix; sets no clearance value, moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_objective_vector_double_counts_the_evidence_axis`.

## The question

The combination engine ranks pairs on **five** objectives (`mechanistic_complementarity`,
`pathway_coverage`, `evidence_quality`, `overlapping_toxicity`, `uncertainty`). Invariant 6 — *beat a
baseline or drop it* — applies to objective **dimensions** too: an objective carrying the same information
as another is padding, inflates the nominal dimensionality (hence the Pareto front, cf. report 271), and
should be dropped or merged. Are the five objectives independent?

## Result (deterministic)

Pairwise |Spearman| among the five objectives, and the effective dimensionality:

| pair | Spearman |
|---|---|
| **evidence_quality vs uncertainty** | **−0.936** |
| mechanistic_complementarity vs pathway_coverage | +0.46 |
| pathway_coverage vs overlapping_toxicity | +0.36 |
| mechanistic_complementarity vs overlapping_toxicity | +0.29 |
| evidence_quality vs overlapping_toxicity | −0.21 |
| (others) | ≤ 0.10 |

- **`evidence_quality` and `uncertainty` are near-collinear (−0.94).** This is redundant *by
  construction*: `uncertainty = (1 − evidence_quality) + 0.25·mean(targets_inferred)`, capped at 1 — it is
  essentially the complement of `evidence_quality` plus a small inferred-targets penalty.
- **Participation ratio ≈ 3.24 of 5** — the five nominal objectives carry about **three** independent
  trade-off dimensions. The evidence axis is counted close to twice.

## Interpretation (invariant 6)

The objective vector is **partially padded**: `uncertainty` is a candidate to drop, or to fold its
inferred-targets penalty into `evidence_quality`, representing the same trade-off with less padding and a
less inflated front. This is **flagged, not silently fixed** — changing the engine's objective set is a
contract decision made separately (it would alter the Pareto ranking and many pinned tests). It refines,
without overturning, report 271: the frontier selectivity holds against the nominal five-objective null,
and the real trade-off the engine selects over is leaner than five.

It does **not** reopen methodological route **M5** (which is about *reporting* all metrics — still true);
this is a distinct observation about the objective set's dimensionality. The methodological ledger is
unchanged: 6 CLOSED / 2 PARTIAL / 1 OPEN.

## Limitations

- Reporting both objectives is not gaming (M5 closure holds); the finding is dimensional padding.
- Whether dropping `uncertainty` changes verdicts is **not** asserted — that needs its own swap test.
- Effective dimensionality ≈ 3.2 uses the participation ratio (one standard measure); the robust claim is
  "about three, not five."
- Does not reopen or change M5 or any grade.
- Full limits in `what_this_redundancy_finding_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_objective_vector_double_counts_the_evidence_axis import (
    the_most_redundant_objective_pair, effective_dimensionality)
assert set(the_most_redundant_objective_pair()["pair"]) == {"evidence_quality", "uncertainty"}
assert effective_dimensionality()["objective_vector_is_padded"] is True
```

Spearman is computed dependency-light in numpy (reused from report 273). No primary literature is cited.
