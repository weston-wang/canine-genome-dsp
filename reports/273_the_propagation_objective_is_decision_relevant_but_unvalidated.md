# Report 273 — The network-propagation objective is decision-relevant but not baseline-validated (invariant 6)

**Claim level:** computationally_predicted (an invariant-6 baseline comparison; a measurement of the
platform's own objective vs a conventional baseline — sets no clearance value, moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_propagation_objective_is_decision_relevant_but_unvalidated`.

## The test

AGENTS.md invariant 6 — *beat a baseline or drop it* — says a DSP/ML method is retained only if it beats a
conventional baseline, not because it is novel. The combination engine's `mechanistic_complementarity`
objective is exactly such a method: it propagates each agent's targets by **random-walk-with-restart
(RWR)** over the interaction network and scores downstream convergence through distinct entry points. RWR
is the expensive, non-trivial part. This report runs the invariant-6 test the platform had never run on
itself.

**Baseline.** Swap *only* the propagation step: replace the multi-hop RWR downstream overlap with a
**1-hop direct-neighbour overlap** (self + immediate neighbours, no propagation), keeping the same
entry-distinctness factor. Then ask (1) is the RWR objective redundant with this baseline, and (2) does it
change the engine's decisions?

## Result (deterministic)

| quantity | value |
|---|---|
| pairs | 300 |
| Spearman(RWR, 1-hop baseline) | **0.67** |
| nonzero-complementarity pairs, RWR | **58** |
| nonzero-complementarity pairs, baseline | **26** |
| Pareto front-0 size, RWR | 8 |
| Pareto front-0 size, baseline | 10 |
| frontier Jaccard (RWR vs baseline) | **0.64** |

- **Not redundant.** Rank correlation 0.67 is well below 1; RWR reaches **more than twice** as many pairs
  (58 vs 26) because multi-hop paths connect target sets that share no direct neighbour.
- **Decision-relevant.** Swapping the objective changes the "novel frontier": the two frontiers overlap at
  Jaccard 0.64 (net 4 pairs differ).

## The honest edge of invariant 6

"Changes decisions" is **not** "beats the baseline." Whether the RWR-specific changes are *improvements*
cannot be adjudicated without canine combination ground-truth — which **does not exist** (precisely the
open site that keeps methodological route **M3** PARTIAL). So the RWR objective's retention over the
simpler baseline is **UNVALIDATED**: the platform keeps it as an explicitly hypothesis-generating
heuristic, not a validated predictor.

This does not fabricate a ground-truth to crown a winner, and it does not move M3 — it gives M3's PARTIAL
grade **teeth**: the missing biological baseline is decision-relevant (it would change 4 of ~8–10 frontier
pairs), not a formality. The methodological ledger is unchanged: 6 CLOSED / 2 PARTIAL (M3, M6) / 1 OPEN
(M1), verdict OPEN.

## Limitations

- The RWR objective is shown **non-redundant and decision-relevant, not superior** — no ground-truth
  exists to show its changes are improvements.
- Parsimony does not force the simpler baseline either; the honest status is that **neither is validated**.
- Measured on one network and catalogue; a different network could change the correlation and the delta.
- Does not close or move M3; adds evidence that the missing baseline matters.
- Full limits in `what_this_comparison_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_propagation_objective_is_decision_relevant_but_unvalidated import (
    compare_objective_to_baseline)
r = compare_objective_to_baseline()
assert r["decision_relevant"] and not r["redundant_with_baseline"] and not r["baseline_validated"]
```

Spearman is computed dependency-light in numpy (tie-averaged ranks), reproducing the scipy value. No
primary literature is cited.
