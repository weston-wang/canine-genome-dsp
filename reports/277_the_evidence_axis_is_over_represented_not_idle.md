# Report 277 — The evidence axis is over-represented, not idle (the swap test report 275 called for)

**Claim level:** computationally_predicted (an invariant-6 falsification test substantiating report 275's
redundancy flag; a measurement of the committed engine — flags, does not change it; sets no clearance value,
moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_evidence_axis_is_over_represented_not_idle`.

## The deferred test

Report 275 found `evidence_quality` and `uncertainty` near-collinear (Spearman −0.94) and flagged
`uncertainty` as a candidate to drop by invariant 6 — but explicitly did **not** assert whether dropping it
changes the Pareto frontier, deferring that to *"its own swap test."* This report is that test: recompute
the engine's Pareto front-0 with objective columns removed and compare to the full five-objective front.

## Result (deterministic)

| objectives used | front-0 size | Jaccard vs full | added | removed |
|---|---|---|---|---|
| all five | 8 | 1.00 | — | — |
| drop `uncertainty` (4) | 8 | **1.00** | 0 | 0 |
| drop `evidence_quality` (4) | 8 | **1.00** | 0 | 0 |
| drop **both** (3) | 11 | **0.46** | 5 | 2 |

- **Dropping either collinear objective leaves the front-0 identical** (and the *novel* frontier — front-0
  minus CHOP-reproducing — identical too). One dimension carries the whole frontier contribution of the
  other.
- **Dropping both changes the front materially** (Jaccard 0.46; 5 pairs enter, 2 leave).

## Interpretation (invariant 6)

The evidence axis is **over-represented, not idle**. It carries real decision weight — removing it entirely
reshapes the frontier — but it is represented **twice** when once would do. This substantiates and sharpens
report 275's recommendation: **drop exactly one** of the collinear pair (safe — the ranking output is
provably unchanged), **never both** (the axis matters). It is a falsification test of the redundancy flag,
not a change to the engine (the objective set is a separate contract decision). It does not reopen M5 (which
is CLOSED) and moves no escape route. Methodological ledger unchanged: 6 CLOSED / 2 PARTIAL / 1 OPEN.

## Limitations

- Substantiates a drop recommendation; does not itself change the engine.
- "Droppable" uses the strongest invariance (front-0 and novel-frontier index sets unchanged); a weaker
  ranking metric could still shift.
- The by-construction collinearity is catalogue-independent; the exact front sizes are lymphoma-specific.
- Full limits in `what_this_swap_test_does_not_establish()`; the last line asserts the report sets no
  clearance value and moves no escape route.

## Reproduce

```python
from canine_onc.escape.the_evidence_axis_is_over_represented_not_idle import (
    frontier_under_objective_drop)
r = frontier_under_objective_drop()
assert r["single_drop_leaves_frontier_identical"] and r["dropping_both_changes_frontier"]
```

numpy-only; reuses report 271's engine builder; no primary literature cited.
