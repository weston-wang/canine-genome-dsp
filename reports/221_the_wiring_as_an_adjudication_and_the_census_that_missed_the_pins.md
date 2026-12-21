# Report 221 — The wiring, as an adjudication; and the census that missed the pins

**Status:** computationally_predicted. **Route:** L6 (sanctuary), canine lymphoma.
**Act:** report 220's measured equilibration time wired into `_decide_l6`; every recorded
conclusion that the barrier conjunct was unmet adjudicated; this report's own census found
incomplete and the gap recorded rather than quietly closed.
**Verdict movement:** none. The programme is **NOT DURABLE**, as it has been since report 111.

---

## 1. What was wired

Report 220 measured the quantity that the `barrier` conjunct was 7.05% short on, and
deliberately did not wire it. This report does.

Two edits in `lymphoma_closure_program._decide_l6`:

1. The deciding sweep moved from `l6_measured_population.sweep_measured_penetration(bar=…)`
   — which rests on the **ASSUMED** 1–60 min brain equilibration span — to
   `l6_measured_brain_equilibration.sweep_penetration_on_the_measured_equilibration()`, which
   rests on PMID 810575's measured BCNU transcapillary exchange half-time.
2. The `barrier` conjunct's `met` flag moved `False → True`, with its evidence string carrying
   the whole history rather than only the latest state: met in report 200 at 1.0224× the
   **unguarded** requirement → withdrawn in report 202 at 0.9295× the **guarded** one →
   met in report 221 against that same guarded bar, τ = 1.154 min against an allowance of
   49.05 min, a breaking factor of **42.5×**, after a declared tenfold adverse transfer penalty.

`MARGIN_GUARD` is unchanged. The bar is unchanged at 0.099/day. What changed is the estimator
the bar is applied to.

### Live state after the wiring

```
L6 sweep verdict      ROBUSTLY_CLOSED   closed fraction 1.0 (2002 samples)
L6 conjuncts          barrier True | magnitude False | binding_stratum_served False
L6 status             PARTIAL
closed   L1 L2 L3 L4 L5 L7 L8 L9 L10
partial  L6        open  ()        verdict  NOT DURABLE   conjunction_holds False
```

## 2. The result worth having: the gate operated on a live conjunct

Until this report, every demonstration that a ROBUSTLY_CLOSED sweep cannot promote a route
with an unmet conjunct came from `audit_closure_guards`, which **constructs** a decision in
order to probe the refusal. The package had never carried a ROBUSTLY_CLOSED L6 sweep in live
code. It does now:

> L6's deciding sweep is ROBUSTLY_CLOSED at a closed fraction of 1.0 and the route is PARTIAL.
> That is `_status_from_conjunction`'s monotone-downward gate operating on a **live** met
> conjunct: the strongest barrier evidence the package has ever carried cannot promote the
> route while `magnitude` and `binding_stratum_served` stand.

Invariant 7 is enforced here by construction, not by discipline. The retired estimator is
still callable and still reports `0.8447` — retiring an estimator at one route is not deleting
the evidence that a past act had the effect it claimed.

## 3. The adjudication

`barrier_conjunct_mentions()` scans the escape package line by line and classifies every
mention of the conjunct. **40 mentions across 11 modules**: 10 identifiers, 17 carrying no
status claim, **13 status claims**. Each of the 13 is hand-adjudicated in a table whose
coverage is computed, not hoped:

| verdict | n | meaning |
|---|---|---|
| CORRECTED IN PLACE | 9 | the line asserted something now false; annotated at its own site |
| STANDS AS HISTORY | 3 | a true statement about a past act, left alone |
| STANDS AS CURRENT | 1 | still true after the wiring |

13/13 matched exactly once; nothing unmatched, nothing ambiguous.

### 3a. A self-correction to report 220

Report 220 published "21 recorded conclusions across 33 modules" as the wiring's blast radius.
That figure came from a line-oriented grep that counted any line containing both *unmet* and
*barrier*, which matched every such line of `l6_blood_nerve_barrier_traversal` — whose **module
name** contains "barrier" — plus report 220's own prose. **Neither 21 nor 33 counts anything.**
The computed census replaces both. Report 220's substantive findings — the measurement, the
42.5× breaking factor, the three named transfers — are unaffected; only its inventory was wrong.

## 4. This report's own defect: the census's scope was the package, not the repository

The 13-row adjudication covered **source prose**. The test suite is a second population of
recorded conclusions, and the census did not reach it. The full run found:

- **12 stale assertions across 7 tests**, and
- **1 stale recorded constant** — `sweep_resolution_audit.ROUTE_SWEEP_TRANSITIONS['_decide_l6']`
  — which **2 further tests** compare the live audit against. Nine failing tests in all.

Nine failed on the first full run; **one further assertion surfaced only on the second**, inside
a test that had already failed, because a failed assertion ends its test and masks every
assertion after it. Report 201's test held two pins on the same count and only the first could
fail.

The gap is one of **scope, not of volume or of care**. The suite does *not* mention the conjunct
more often than the package does — 29 mentions against 40, 9 status claims against 13 — but
prose is the population least able to hold a stale number, because nothing executes it, and the
pins are the population most able to. A grep over `src/` cannot see a pin in `tests/`, and
widening this census to `tests/` would catch the mentions and still miss most of the pins: 7 of
the 9 failing tests do not write the words *barrier conjunct* on the stale line at all. They
assert a set, a count, or a verdict string.

**Nothing in this repository found them. The test run did.** What would: a detector that scans
`tests/` for a literal compared against a live escape value and reports the pair — the
interprocedural kind inference report 199 named and nothing has built.

## 5. A loss, recorded as one

`ROUTE_SWEEP_TRANSITIONS['_decide_l6']` goes 1 → 0. Report 200 removed L6's interior transition;
report 202 restored it by raising the bar; report 221 removes it again — not by lowering the
bar, which is unchanged, but by moving the sweep onto a measured input the bracket clears
everywhere. With that, **every route sits at zero transitions**, so `audit_route_sweeps` can now
detect a boundary artefact **nowhere**. The constant's own note has warned since report 104 that
a route whose sweep never changes verdict is a route whose parameter has stopped being
load-bearing; that warning is now total. Only
`orthogonal_arm_closure.the_route_parameter_stops_mattering` reports the distinction.

Report 202's act was also made recomputable rather than only annotated:
`decide_margin_guard_application` now returns `l6_sweep_after_as_of_report_202`, re-running the
estimator report 202 had against the bar it raised. It is still PARAMETER_SENSITIVE. The live
key beside it reads ROBUSTLY_CLOSED. The two disagreeing is the point.

## 6. What this does not establish

Fourteen limits in `what_the_wiring_does_not_establish()`. The load-bearing ones:

- It does **not** close L6. Two conjuncts are unmet, and the programme verdict is unchanged.
- It does not make the barrier evidence canine. PMID 810575 is rhesus monkey caudate nucleus;
  the species transfer is **not argued tight** and is carried as a stipulated input.
- It does not resolve the direction-of-flux transfer, which **could run adverse**: efflux was
  measured, influx is bounded, and roughly 40-fold asymmetry would be needed to decide it. The
  tenfold penalty is a declared choice, not a derived one.
- It does not establish that its own census was complete — §4 is that limit, computed.
- It does not restore the resolution the sweep audit lost — §5.

## 7. The two conjuncts that remain

| conjunct | what holds it | nearest named act |
|---|---|---|
| `magnitude` | the deficit is inverted from PMID 30022475's 18-dog cohort, a **regimen-class** transfer whose authors decline to attribute outcome to modality; the two estimators of one quantity sit 31.9% apart | reconcile the two estimators, or price a resident-effector arm that clears 0.9002× guarded |
| `binding_stratum_served` | **one cell of sixteen** in report 219's mode-resolved access table — peripheral nerve, from blood, by cellular diapedesis — needing **0.8315%/cycle**; its physiological decomposition was formally refused (3 of 4 inputs unowned, the denominator refused by report 140) | report 219's `UNTESTED` cell: whether an intrathecally delivered cellular effector migrates from the subarachnoid space along nerve roots into distal endoneurium |

---

**Provenance.** `barrier_conjunct_wiring_claim()` is graded **DERIVED** — a wiring act, not a new
measurement — scope `stratum` at fraction 1.0, one stipulated input inherited from report 220's
symmetry stipulation, tagged `self-correction`. Report 220's measurement is graded TRANSFERRED.

**Direction.** Report 219 NEITHER · report 220 EASIER · reports 215/216 HARDER · report 217 EASIER.
This report: **NEITHER** — one conjunct met, one detector's resolution lost, no route moved.
