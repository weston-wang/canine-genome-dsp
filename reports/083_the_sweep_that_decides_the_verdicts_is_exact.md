# 083 — The sweep that decides the verdicts is exact, and here is the proof

**Status:** computationally_predicted. **Ledger effect: none** — 3 CLOSED / 6 PARTIAL / 1 OPEN →
NOT DURABLE, every verdict standing exactly as recorded. This is a **negative result about the
platform's own machinery**, recorded because a check that finds nothing is still evidence.

---

## 0. A worry the package has carried since report 072

Reports 072–082 produced **nine resolution catches**: Monte Carlo cells reading unanimous at a
few hundred or a few thousand draws that were not unanimous at 20,000, or at a second seed. Each
time, the fix was more draws and more seeds. And each time, a note in
`combination_closure_search` repeated the same unresolved worry:

> *"`escape.robustness.sweep` still applies neither rule."*

Neither the ten-fold re-check, nor the 20,000-draw floor, nor multiple seeds — and that sweep is
what decides the **actual route verdicts**. If the worry were right, the ledger itself would be
under-resolved, and the three CLOSED routes would be the first thing to doubt.

I expected to find a problem. I did not, and the reason is structural.

## 1. Why `robustness.sweep` is not the same kind of object

| | flux sweeps (reports 072–082) | `robustness.sweep` |
|---|---|---|
| dimensions | **12 jointly** | **1** |
| endpoints | sampled, not guaranteed | **always evaluated** |
| failing set | a corner of small measure (≈1.5e−4) | a sub-interval |

A 12-dimensional corner of measure 1.5e−4 is exactly what 2,000 draws cannot see. A
one-dimensional threshold with **both endpoints evaluated** is a different situation: if the
decision function is monotone in the swept parameter, a monotone boolean sequence has **at most
one transition** and the endpoints bracket it, so the verdict is exact — for any sample count,
for any seed. More draws buy nothing.

The only way sampling can mislead in one dimension is an **interior band**: a region whose
verdict differs from both endpoints. That is not a theoretical worry — **report 082 found
exactly that shape**, closure against horizon being non-monotone once delivery attenuates. So the
property has to be checked, not assumed.

## 2. The audit

`canine_onc.escape.sweep_resolution_audit` intercepts every `robustness.sweep` call the lymphoma
route deciders make — they build their `closes` callables inline, so interception is the only way
to audit the *real* decision functions rather than reimplementations — and counts boolean
transitions on a 2,001-point log grid.

| route | status | transitions | swept parameter |
|---|---|---|---|
| L1 | CLOSED | — | no Monte Carlo; graded evidence |
| L2 | CLOSED | — | no Monte Carlo; graded evidence |
| L3 | PARTIAL | 1 | compensatory NF-κB gain |
| L4 | OPEN | 1 | anti-apoptotic buffer in TP53-null cells |
| L5 | PARTIAL | 1 | nitrosourea quiescent:cycling kill ratio |
| L6 | PARTIAL | 1 | systemic kill available to the CNS arm |
| L7 | PARTIAL | 1 | resistant subclone's retained sensitivity |
| L8 | PARTIAL | 1 | adherent (niche-protected) fraction |
| **L9** | **CLOSED** | **0** | measured canine anti-CD20 effector ceiling |
| L10 | PARTIAL | 1 | metabolic plasticity |

**Nought interior bands out of eight swept parameters.** Two routes never sample at all. L9 — the
only CLOSED route decided by a sweep — closes at *every* grid point, so its closure rests on no
sampling whatever.

## 3. What follows

1. **Every lymphoma route verdict is exact in its swept parameter.** Not "unanimous at n draws":
   exact. No sample count and no seed could change any of them.
2. **The remedy for the standing worry is not more draws.** It would buy nothing for any current
   route. What matters is that monotonicity stays true, which is now a test
   (`every_route_sweep_is_monotone`) rather than a hope.
3. **The guard is not vacuous.** `boolean_transitions` is checked against a known interior
   window and a known interior *failing* band (both endpoints closing, the middle not) — the
   dangerous shape — and returns 2 for each.
4. **The nine resolution catches were all in the joint flux sweeps**, which is where the
   dimensionality is. The distinction is not a convenience: it is why one family of sweeps needed
   20,000 draws across three seeds and the other needs none.

## 4. Limitations

Monotonicity is a property of the *current* decision functions, not a theorem about the models —
a future route decider carrying a window, as report 082's horizon does, would need the full
resolution discipline, and the test exists to catch that. The audit patches `sweep` in every
module holding a reference and restores it in a `finally` block; a module importing `sweep`
*during* the audited block would not be patched, though every current one is imported first. The
grid is log-uniform, matching how `sweep` itself samples, so a band narrower than one grid step
in log space would be missed — at 2,001 points over the widest route range that is far finer than
any threshold these models can produce.

## 5. Reproducing this

```python
from canine_onc.escape import audit_route_sweeps, boolean_transitions
audit_route_sweeps()["all_monotone"]          # True
audit_route_sweeps()["interior_bands"]        # ()
boolean_transitions(lambda v: not (10.0 <= v <= 100.0), 1.0, 1000.0)   # 2 -- the shape that bites
```
